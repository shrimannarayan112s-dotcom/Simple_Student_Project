from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import mysql.connector

app = FastAPI()

# Frontend connection permission
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# MySQL connection
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Shriman@2007",
        database="simple_student_db"
    )


# Home route
@app.get("/")
def home():
    return {"message": "Student Management API is running"}


# Add student
@app.post("/students")
def add_student(student: dict):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
        INSERT INTO students (name, email)
        VALUES (%s, %s)
    """

    cursor.execute(
        query,
        (student["name"], student["email"])
    )

    connection.commit()

    cursor.close()
    connection.close()

    return {"message": "Student added successfully"}


# View students
@app.get("/students")
def get_students():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    cursor.close()
    connection.close()

    return students