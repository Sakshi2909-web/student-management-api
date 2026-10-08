# Student Management REST API

## Project Overview

Student Management REST API is a Python-based backend application developed using FastAPI and SQLite. It provides secure and structured APIs for managing student records.

## Features

- REST API development using FastAPI
- SQLite database integration
- CRUD operations
- JWT-based authentication
- Pydantic schema validation
- API endpoint testing using Swagger UI
- Structured API endpoints
- Error handling

## Technologies Used

- Python
- FastAPI
- SQLite
- Pydantic
- JWT Authentication
- Uvicorn

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /login | User authentication |
| POST | /students | Create student |
| GET | /students | Get all students |
| GET | /students/{id} | Get student by ID |
| PUT | /students/{id} | Update student |
| DELETE | /students/{id} | Delete student |

## Authentication

The API uses Bearer Token authentication.

Demo login credentials:

Username: admin

Password: admin123

## Database

SQLite is used for storing student information.

Student fields:

- ID
- Name
- Email
- Course
- Age

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt