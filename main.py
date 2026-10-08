from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError

from database import (
    create_table,
    create_student,
    get_students,
    get_student,
    update_student,
    delete_student
)

from schemas import StudentCreate, StudentResponse, LoginRequest


app = FastAPI(
    title="Student Management REST API",
    description="A REST API built using FastAPI and SQLite",
    version="1.0.0"
)


# JWT configuration
SECRET_KEY = "student-management-secret-key"
ALGORITHM = "HS256"

security = HTTPBearer()


# Create database table when application starts
create_table()


# ---------------- HOME ----------------

@app.get("/")
def home():
    return {
        "message": "Student Management REST API is running"
    }


# ---------------- LOGIN ----------------

@app.post("/login")
def login(login_data: LoginRequest):

    # Basic demo credentials
    if login_data.username == "admin" and login_data.password == "admin123":

        token = jwt.encode(
            {
                "sub": login_data.username
            },
            SECRET_KEY,
            algorithm=ALGORITHM
        )

        return {
            "access_token": token,
            "token_type": "bearer"
        }

    raise HTTPException(
        status_code=401,
        detail="Invalid username or password"
    )


# ---------------- AUTHENTICATION ----------------

def verify_token(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    token = credentials.credentials

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        username = payload.get("sub")

        if username is None:
            raise HTTPException(
                status_code=401,
                detail="Invalid token"
            )

        return username

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )


# ---------------- CREATE STUDENT ----------------

@app.post("/students", response_model=StudentResponse)
def add_student(
    student: StudentCreate,
    username: str = Depends(verify_token)
):

    try:
        student_id = create_student(
            student.name,
            student.email,
            student.course,
            student.age
        )

        return {
            "id": student_id,
            "name": student.name,
            "email": student.email,
            "course": student.course,
            "age": student.age
        }

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Email already exists or invalid data"
        )


# ---------------- GET ALL STUDENTS ----------------

@app.get("/students")
def get_all_students(
    username: str = Depends(verify_token)
):
    return get_students()


# ---------------- GET STUDENT BY ID ----------------

@app.get("/students/{student_id}")
def get_student_by_id(
    student_id: int,
    username: str = Depends(verify_token)
):

    student = get_student(student_id)

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


# ---------------- UPDATE STUDENT ----------------

@app.put("/students/{student_id}")
def edit_student(
    student_id: int,
    student: StudentCreate,
    username: str = Depends(verify_token)
):

    existing_student = get_student(student_id)

    if not existing_student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    try:
        update_student(
            student_id,
            student.name,
            student.email,
            student.course,
            student.age
        )

        return {
            "message": "Student updated successfully",
            "student": get_student(student_id)
        }

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Email already exists or invalid data"
        )


# ---------------- DELETE STUDENT ----------------

@app.delete("/students/{student_id}")
def remove_student(
    student_id: int,
    username: str = Depends(verify_token)
):

    existing_student = get_student(student_id)

    if not existing_student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    delete_student(student_id)

    return {
        "message": "Student deleted successfully"
    }