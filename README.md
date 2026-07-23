# Student Management API

A RESTful Student Management API built with **FastAPI**, **SQLAlchemy**, **SQLite**, and **JWT Authentication**.

This project started as an in-memory CRUD API and was later upgraded with database persistence and authentication features.

The API supports student management operations with secure user authentication, password hashing, JWT-based authorization, Pydantic validation, and modular project structure.

---

# Features

## Student Management

- Create student
- Retrieve all students
- Retrieve single student by ID
- Update student
- Delete student
- SQLite database integration
- SQLAlchemy ORM
- Automatic created timestamp
- Associate students with logged-in users

## Authentication

- User signup
- User login
- Password hashing using Passlib
- JWT token generation
- Protected routes
- Authentication dependencies
- Token-based authorization

## Validation and Error Handling

- Pydantic request validation
- Duplicate email validation
- HTTPException handling
- Proper HTTP status codes
- Unauthorized access handling

---

# Tech Stack

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Passlib
- JWT
- Uvicorn

---

# Project Structure

```
student-management-api/

│
├── main.py              # FastAPI routes and application logic
├── database.py          # Database connection and session management
├── models.py            # SQLAlchemy database models
├── schemas.py           # Pydantic validation schemas
├── auth.py              # Password hashing and JWT functions
├── dependencies.py      # Authentication dependencies
├── requirements.txt     # Project dependencies
├── README.md            # Documentation
├── .gitignore           # Ignored files
├── students.db          # SQLite database
└── venv/                # Virtual environment
```

---

# Installation

## Clone Repository

```bash
git clone <repository-url>
```

---

## Navigate to Project Folder

```powershell
cd "Task 4 student-management-api"
```

---

## Create Virtual Environment

```powershell
python -m venv venv
```

---

## Activate Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate
```

---

## Install Dependencies

```powershell
pip install -r requirements.txt
```

---

# Run Application

Start FastAPI server:

```powershell
uvicorn main:app --reload
```

Application will run at:

```
http://127.0.0.1:8000
```

---

# API Documentation

Swagger UI:

```
http://127.0.0.1:8000/docs
```

ReDoc:

```
http://127.0.0.1:8000/redoc
```

---

# Authentication Flow

## Signup

Create a new user.

Endpoint:

```
POST /signup
```

Request:

```json
{
  "email": "zarwan@example.com",
  "password": "123456"
}
```

Response:

```json
{
  "message": "User created successfully"
}
```

---

## Login

Login user and generate JWT token.

Endpoint:

```
POST /login
```

Login requires:

```
username = email
password = password
```

Example:

```
username: zarwan@example.com
password: 123456
```

Response:

```json
{
  "access_token": "jwt_token",
  "token_type": "bearer"
}
```

---

# Using Protected Routes

Protected endpoints require JWT authentication.

Steps:

1. Open Swagger documentation

```
http://127.0.0.1:8000/docs
```

2. Click the 🔒 Authorize button

3. Enter login credentials

4. Swagger automatically sends the JWT token with requests

---

# API Endpoints

| Method | Endpoint | Authentication | Description |
|---|---|---|---|
| GET | `/` | No | Welcome message |
| POST | `/signup` | No | Register user |
| POST | `/login` | No | Login user |
| POST | `/students` | Yes | Create student |
| GET | `/students` | Yes | Get all students |
| GET | `/students/{id}` | Yes | Get student by ID |
| PUT | `/students/{id}` | Yes | Update student |
| DELETE | `/students/{id}` | Yes | Delete student |
| GET | `/profile` | Yes | Get current user profile |

---

# Example Student Request

## Create Student

Endpoint:

```
POST /students
```

Request Body:

```json
{
  "name": "Zarwan Zahid",
  "age": 22,
  "department": "Computer Science"
}
```

Response:

```json
{
  "id": 1,
  "name": "Zarwan Zahid",
  "age": 22,
  "department": "Computer Science",
  "created_at": "2026-07-23T10:00:00",
  "user_id": 1
}
```

---

# Database

The application uses SQLite for persistent data storage.

Database architecture:

```
FastAPI
   |
   |
SQLAlchemy ORM
   |
   |
SQLite Database
```

The database is automatically created when the application starts.

---

# Authentication Security

## Password Hashing

Passwords are never stored directly.

Flow:

```
User Password
        |
        |
Password Hashing
        |
        |
Database Storage
```

---

## JWT Authentication

Authentication flow:

```
User Login

     ↓

Verify Email and Password

     ↓

Generate JWT Token

     ↓

Access Protected Routes
```

---

# Validation

Input validation is handled using Pydantic.

Validation includes:

- Required fields
- Correct data types
- Email validation
- Password validation
- Request body validation

---

# HTTP Status Codes

| Status Code | Description |
|---|---|
| 200 | Successful request |
| 201 | Resource created successfully |
| 400 | Bad request |
| 401 | Unauthorized |
| 404 | Resource not found |
| 422 | Validation error |

---

# Requirements

Update dependencies:

```powershell
pip freeze > requirements.txt
```

---

# Git Commands

Initialize repository:

```powershell
git init
```

Add files:

```powershell
git add .
```

Commit:

```powershell
git commit -m "Added JWT authentication and protected student routes"
```

Add remote repository:

```powershell
git remote add origin https://github.com/<username>/<repository-name>.git
```

Push:

```powershell
git branch -M main
git push -u origin main
```

Future updates:

```powershell
git add .
git commit -m "Updated student management API"
git push
```

---

# Author

**Zarwan Zahid**