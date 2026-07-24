from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from ai import get_ai_response

import models
import schemas

from auth import (
    hash_password,
    verify_password,
    create_access_token
)

from dependencies import (
    get_db,
    get_current_user
)

from database import create_tables


app = FastAPI()


create_tables()


@app.get("/")
def home():
    return {
        "message": "Welcome to Student Management API"
    }


# ---------------------------
# User Signup
# ---------------------------

@app.post(
    "/signup",
    status_code=status.HTTP_201_CREATED
)
def signup(
    user: schemas.UserCreate,
    db: Session = Depends(get_db)
):

    existing_user = db.query(models.User).filter(
        models.User.email == user.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    new_user = models.User(
        email=user.email,
        hashed_password=hash_password(user.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "message": "User created successfully"
    }


# ---------------------------
# User Login
# ---------------------------

@app.post("/login")
def login(
    user: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):

    db_user = db.query(models.User).filter(
        models.User.email == user.username
    ).first()

    if not db_user:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    if not verify_password(
        user.password,
        db_user.hashed_password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    token = create_access_token(
        {
            "user_id": db_user.id
        }
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }


# ---------------------------
# Create Student (Protected)
# ---------------------------

@app.post(
    "/students",
    response_model=schemas.StudentResponse,
    status_code=status.HTTP_201_CREATED
)
def create_student(
    student: schemas.StudentCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):

    new_student = models.Student(
        name=student.name,
        age=student.age,
        department=student.department,
        user_id=current_user.id
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student


# ---------------------------
# Get All Students (Protected)
# ---------------------------

@app.get(
    "/students",
    response_model=list[schemas.StudentResponse]
)
def get_students(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):

    students = db.query(models.Student).filter(
        models.Student.user_id == current_user.id
    ).all()

    return students


# ---------------------------
# Get Student By ID (Protected)
# ---------------------------

@app.get(
    "/students/{student_id}",
    response_model=schemas.StudentResponse
)
def get_student(
    student_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):

    student = db.query(models.Student).filter(
        models.Student.id == student_id,
        models.Student.user_id == current_user.id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


# ---------------------------
# Update Student (Protected)
# ---------------------------

@app.put(
    "/students/{student_id}",
    response_model=schemas.StudentResponse
)
def update_student(
    student_id: int,
    student_data: schemas.StudentCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):

    student = db.query(models.Student).filter(
        models.Student.id == student_id,
        models.Student.user_id == current_user.id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )


    student.name = student_data.name
    student.age = student_data.age
    student.department = student_data.department


    db.commit()
    db.refresh(student)

    return student



# ---------------------------
# Delete Student (Protected)
# ---------------------------

@app.delete("/students/{student_id}")
def delete_student(
    student_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):

    student = db.query(models.Student).filter(
        models.Student.id == student_id,
        models.Student.user_id == current_user.id
    ).first()


    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )


    db.delete(student)
    db.commit()


    return {
        "message": "Student deleted successfully"
    }



# ---------------------------
# Get Current User
# ---------------------------

@app.get("/profile")
def profile(
    current_user: models.User = Depends(get_current_user)
):

    return {
        "id": current_user.id,
        "email": current_user.email
    }

# ---------------------------
# AI Chat Endpoint
# ---------------------------

@app.post("/chat")
def chat(
    request: schemas.ChatRequest,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):

    try:

        ai_response = get_ai_response(
            request.prompt
        )


        chat_record = models.ChatHistory(
            prompt=request.prompt,
            response=ai_response,
            user_id=current_user.id
        )


        db.add(chat_record)
        db.commit()
        db.refresh(chat_record)


        return {
            "response": ai_response
        }


    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"AI service error: {str(e)}"
        )

# ---------------------------
# Chat History
# ---------------------------

@app.get("/chat/history")
def chat_history(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):

    chats = db.query(models.ChatHistory).filter(
        models.ChatHistory.user_id == current_user.id
    ).all()


    return chats