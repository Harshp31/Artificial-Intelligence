from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

#Temporary in-memory storage for students
students = {
    1: {"name": "Harsh Panwar", "course": "B.Tech"},
    2: {"name": "John Doe", "course": "M.Tech"}
}

#Request data Validation 
class Student(BaseModel):
    name: str
    couse: str
    
# 1. GET - Retrieve all students
@app.get("/students") #Decorator to define a GET endpoint for retrieving all students
def get_students():
    return students

# 2. GET - Retrieve one student
@app.get("/students/{student_id}")
def get_student(student_id: int):
    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        ) 
    return students[student_id]

# 3. POST - Create a new student
@app.post("/students", status_code=201)
def create_student(student: Student):  #student: Student tells fastAPI to expect a request body that matching our Pydantic Model.
    new_id = max(students.keys(), default=0) + 1 #Generating a new Student ID.
    #It is a Pydantic method that returns the data as a python dictionary from the Pydantic model instance.
    students[new_id] = student.model_dump()  # Saving the new student data.
    
    return {
        "message": "Student created successfully",
        "student_id": new_id
    }
    
# 4. PUT - Update/Replace an existing student
@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )
    
    students[student_id] = student.model_dump()
    
    return {
        "message": "Student updated successfully",
        "student_id": student_id
    }
    
# 5. DELETE - Remove a student
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )
        
    del students[student_id]
    
    return {
        "message": "Student deleted successfully",
        "student_id": student_id
    } 
    
@app.get("/")
def root():
    return {
        "message": "Welcome to the Student Management API"
    }
    
        