# Student Management API

A RESTful Student Management API built with **FastAPI**, **SQLAlchemy**, and **SQLite**.

This project demonstrates building a database-backed API with CRUD operations, request validation using Pydantic, error handling, and modular project organization.

## Features

- Create students
- Retrieve all students
- Retrieve a single student by ID
- Update student information
- Delete students
- SQLite database integration
- SQLAlchemy ORM
- Pydantic request validation
- Duplicate student ID validation
- Automatic creation timestamp
- Proper HTTP status codes
- Error handling using HTTPException
- Interactive Swagger API documentation

---

## Tech Stack

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Uvicorn

---

## Project Structure

```
student-management-api/

│
├── main.py              # FastAPI routes and API logic
├── database.py          # Database connection and session management
├── models.py            # SQLAlchemy database models
├── schemas.py           # Pydantic validation schemas
├── requirements.txt     # Project dependencies
├── README.md            # Documentation
├── .gitignore           # Ignored files
└── venv/                # Virtual environment
```

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
```

### Navigate to Project

```bash
cd "Task 4 student-management-api"
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Application

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

The API will run at:

```
http://127.0.0.1:8000
```

---

## API Documentation

Swagger UI:

```
http://127.0.0.1:8000/docs
```

ReDoc:

```
http://127.0.0.1:8000/redoc
```

---

# API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Welcome message |
| POST | `/students` | Create a student |
| GET | `/students` | Retrieve all students |
| GET | `/students/{id}` | Retrieve student by ID |
| PUT | `/students/{id}` | Update student |
| DELETE | `/students/{id}` | Delete student |

---

# Example Request

## Create Student

POST:

```
/students
```

Request Body:

```json
{
  "id": 1,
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
  "created_at": "2026-07-23T10:00:00"
}
```

---

# Database

The application uses SQLite for persistent data storage.

Database flow:

```
FastAPI
   |
   |
SQLAlchemy ORM
   |
   |
SQLite Database
```

The database file is created automatically when the application starts.

---

# Validation

The API validates incoming requests using Pydantic models.

Validation includes:

- Required fields
- Correct data types
- Duplicate student ID checking

---

# HTTP Status Codes

| Status Code | Description |
|-------------|-------------|
| 200 | Successful request |
| 201 | Student created successfully |
| 400 | Duplicate student ID |
| 404 | Student not found |
| 422 | Validation error |

---

## Author

**Zarwan Zahid**