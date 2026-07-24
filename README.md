# Student Management API + AI Chat API

A RESTful API built with **FastAPI**, **SQLAlchemy**, **SQLite**, **JWT Authentication**, and **Groq LLM API integration**.

This project started as a basic Student Management CRUD API and was upgraded into an AI-powered backend application with:

- Database persistence
- User authentication
- JWT-based authorization
- Protected routes
- AI chat functionality using Groq LLM API
- Conversation history management

---

# Features

## Student Management

- Create student records
- Retrieve all students
- Retrieve student by ID
- Update student information
- Delete student records
- SQLite database integration
- SQLAlchemy ORM
- Automatic timestamps
- User-specific student records

---

# Authentication

- User signup
- User login
- Password hashing using Passlib
- JWT token generation
- OAuth2 password flow
- Protected API routes
- Current user profile endpoint

---

# AI Chat API

The project includes an AI-powered chat system using the Groq LLM API.

Features:

- Accept user prompts
- Send prompts to Groq LLM API
- Generate responses using Llama 3.3 model
- Return AI-generated responses
- Secure API key handling using `.env`
- AI service error handling
- Conversation history storage
- Maintain previous conversation context

---

# Tech Stack

## Backend

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Uvicorn

## Authentication

- JWT
- Passlib
- OAuth2 Password Authentication

## AI Integration

- Groq API
- Llama 3.3 70B Model
- python-dotenv

---

# Project Structure

```
student-management-api/

│
├── main.py              # FastAPI routes and application logic
├── ai.py                # Groq LLM integration
├── auth.py              # Password hashing and JWT functions
├── dependencies.py      # Authentication dependencies
├── models.py            # SQLAlchemy database models
├── schemas.py           # Pydantic request/response schemas
├── database.py          # Database configuration
├── students.db          # SQLite database
├── .env                 # Environment variables
├── .gitignore           # Ignored files
├── requirements.txt     # Project dependencies
├── README.md            # Documentation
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

# Environment Variables

Create a file named:

```
.env
```

Add your Groq API key:

```
GROQ_API_KEY=your_api_key_here
```

Example:

```
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxx
```

Never upload `.env` to GitHub.

---

# Run Application

Start the FastAPI server:

```powershell
uvicorn main:app --reload
```

Application URL:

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

# API Endpoints

| Method | Endpoint | Authentication | Description |
|---|---|---|---|
| GET | `/` | No | Home endpoint |
| POST | `/signup` | No | Register new user |
| POST | `/login` | No | Login and generate JWT |
| POST | `/students` | Yes | Create student |
| GET | `/students` | Yes | Retrieve all students |
| GET | `/students/{id}` | Yes | Retrieve student by ID |
| PUT | `/students/{id}` | Yes | Update student |
| DELETE | `/students/{id}` | Yes | Delete student |
| GET | `/profile` | Yes | Get current user |
| POST | `/chat` | Yes | AI chat endpoint |

---

# Authentication Flow

```
User Signup

        ↓

Password Hashing

        ↓

Database Storage

        ↓

User Login

        ↓

JWT Token Generated

        ↓

Access Protected Routes
```

---

# Using Protected Routes

1. Open Swagger:

```
http://127.0.0.1:8000/docs
```

2. Click the 🔒 Authorize button

3. Enter:

```
username = your email
password = your password
```

4. Swagger will automatically attach the JWT token to protected requests.

---

# AI Chat API

## Endpoint

```
POST /chat
```

---

## Request

```json
{
  "prompt": "Explain machine learning in simple words"
}
```

---

## Response

```json
{
  "response": "Machine learning is..."
}
```

---

# AI Request Flow

```
User Prompt

        ↓

FastAPI /chat Endpoint

        ↓

ai.py

        ↓

Groq API

        ↓

Llama 3.3 Model

        ↓

AI Response

        ↓

Store Conversation History

        ↓

Return Response
```

---

# Conversation History

The application stores previous conversations to maintain chat context.

Flow:

```
User Message

        ↓

Save User Prompt

        ↓

Send Context + Prompt to LLM

        ↓

Receive AI Response

        ↓

Save AI Response

        ↓

Return Response
```

This allows the AI assistant to remember previous messages during conversations.

---

# Database Architecture

```
FastAPI

   |

SQLAlchemy ORM

   |

SQLite Database
```

The database is automatically created when the application starts.

---

# Security Implementation

Implemented security features:

- Passwords are hashed before storing
- JWT tokens protect private endpoints
- API keys stored using environment variables
- `.env` excluded from GitHub
- User data isolation using authenticated user ID

---

# Error Handling

The application handles:

- Invalid authentication
- Invalid user credentials
- Missing resources
- Database errors
- AI API failures
- Invalid requests

Proper HTTP status codes are returned for different errors.

---

# Future Improvements

## Streaming AI Responses

Implement streaming responses so users receive AI-generated text gradually instead of waiting for the complete response.

Example:

```
User:

Explain FastAPI


AI:

FastAPI is...

FastAPI is a modern...

FastAPI provides...
```

---

## Frontend Chat Interface

Build a frontend application with:

- React
- Chat UI
- Message history
- Loading indicators
- Error handling
- User authentication

Architecture:

```
React Frontend

        ↓

FastAPI Backend

        ↓

Groq LLM API

        ↓

AI Response
```

---

# Current Project Status

Completed:

✅ Student CRUD API  
✅ SQLite Database Integration  
✅ SQLAlchemy ORM  
✅ JWT Authentication  
✅ Protected Routes  
✅ Password Hashing  
✅ Groq LLM Integration  
✅ Llama 3.3 AI Chat Endpoint  
✅ Secure API Key Management  
✅ AI Error Handling  
✅ Conversation History Storage  

---

# Author

**Zarwan Zahid**