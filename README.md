# Student Management API + AI Chat API

A RESTful API built with **FastAPI**, **SQLAlchemy**, **SQLite**, **JWT Authentication**, and **Groq LLM API integration**.

The project started as a basic Student Management CRUD API and was upgraded with:

* Database persistence
* User authentication
* JWT authorization
* Protected routes
* AI-powered chat endpoint using LLM API

---

# Features

## Student Management

* Create student
* Retrieve all students
* Retrieve student by ID
* Update student information
* Delete student
* SQLite database integration
* SQLAlchemy ORM
* Automatic timestamps
* User-specific student records

---

## Authentication

* User signup
* User login
* Password hashing
* JWT token generation
* Protected API routes
* Current user profile endpoint

---

## AI Chat API

* AI-powered `/chat` endpoint
* Accept user prompts
* Send prompts to Groq LLM API
* Generate AI responses using Llama model
* Secure API key handling using environment variables
* Error handling for AI service failures

---

# Tech Stack

* Python
* FastAPI
* SQLAlchemy
* SQLite
* Pydantic
* JWT
* Passlib
* Groq API
* Llama 3.3 70B
* Uvicorn

---

# Project Structure

```
student-management-api/

│
├── main.py              # FastAPI routes
├── ai.py                # Groq LLM integration
├── auth.py              # JWT and password functions
├── dependencies.py      # Authentication dependencies
├── models.py            # Database models
├── schemas.py           # Pydantic schemas
├── database.py          # Database configuration
├── requirements.txt     # Dependencies
├── .env                 # API keys
├── .gitignore
├── README.md
└── venv/
```

---

# Installation

Clone repository:

```bash
git clone <repository-url>
```

Navigate:

```bash
cd "Task 4 student-management-api"
```

Create virtual environment:

```bash
python -m venv venv
```

Activate:

Windows:

```powershell
.\venv\Scripts\Activate
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file:

```
GROQ_API_KEY=your_api_key_here
```

Never upload `.env` to GitHub.

---

# Run Application

Start server:

```powershell
uvicorn main:app --reload
```

API:

```
http://127.0.0.1:8000
```

Swagger Documentation:

```
http://127.0.0.1:8000/docs
```

---

# API Endpoints

| Method | Endpoint         | Description      |
| ------ | ---------------- | ---------------- |
| GET    | `/`              | Home             |
| POST   | `/signup`        | Register user    |
| POST   | `/login`         | Login user       |
| POST   | `/students`      | Create student   |
| GET    | `/students`      | Get all students |
| GET    | `/students/{id}` | Get student      |
| PUT    | `/students/{id}` | Update student   |
| DELETE | `/students/{id}` | Delete student   |
| GET    | `/profile`       | Current user     |
| POST   | `/chat`          | AI Chat endpoint |

---

# AI Chat API

Endpoint:

```
POST /chat
```

Request:

```json
{
  "prompt": "Explain machine learning in simple words"
}
```

Response:

```json
{
  "response": "Machine learning is..."
}
```

Flow:

```
User Prompt

      ↓

FastAPI /chat endpoint

      ↓

ai.py

      ↓

Groq API

      ↓

Llama 3.3 Model

      ↓

AI Response
```

---

# Authentication Flow

```
User Signup

↓

Password Hashing

↓

Database Storage

↓

Login

↓

JWT Token Generated

↓

Access Protected Routes
```

---

# Current Status

Completed:

✅ Student CRUD API
✅ SQLite Database
✅ JWT Authentication
✅ Protected Routes
✅ Groq LLM Integration
✅ AI Chat Endpoint
✅ Secure API Key Management

Upcoming Improvements:

* Streaming AI responses
* Conversation history storage
* React frontend chat interface

---

# Author

**Zarwan Zahid**
