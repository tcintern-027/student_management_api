# Student Management API

A simple RESTful Student Management API built with **FastAPI**. This project demonstrates the fundamentals of building APIs using FastAPI, including routing, path parameters, request and response models, input validation with Pydantic, and appropriate HTTP status codes.

## Features

* Retrieve all students
* Retrieve a student by ID
* Add a new student
* Update an existing student
* Delete a student
* Request validation using Pydantic
* Proper HTTP status codes
* Interactive API documentation with Swagger UI

## Tech Stack

* Python
* FastAPI
* Uvicorn
* Pydantic

## Project Structure

```text
student-management-api/
│── venv/
│── main.py
│── requirements.txt
│── README.md
└── .gitignore
```

## Installation

1. Clone the repository:

```bash
git clone <repository-url>
```

2. Navigate to the project directory:

```bash
cd student-management-api
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment.

**Windows (PowerShell)**

```powershell
.\venv\Scripts\Activate
```

**Windows (Command Prompt)**

```cmd
venv\Scripts\activate
```

5. Install the dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

Start the development server:

```bash
uvicorn main:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

## API Documentation

FastAPI automatically generates interactive documentation.

* Swagger UI: `http://127.0.0.1:8000/docs`
* ReDoc: `http://127.0.0.1:8000/redoc`

## API Endpoints

| Method | Endpoint         | Description                |
| ------ | ---------------- | -------------------------- |
| GET    | `/`              | Welcome message            |
| GET    | `/students`      | Retrieve all students      |
| GET    | `/students/{id}` | Retrieve a student by ID   |
| POST   | `/students`      | Add a new student          |
| PUT    | `/students/{id}` | Update an existing student |
| DELETE | `/students/{id}` | Delete a student           |

## Example Request

### POST `/students`

```json
{
  "id": 3,
  "name": "Ahmed",
  "age": 22,
  "department": "Information Technology"
}
```

## HTTP Status Codes

* **200 OK** – Request completed successfully
* **201 Created** – Student created successfully
* **404 Not Found** – Student not found

## Author

**Zarwan Zahid**
