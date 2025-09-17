from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy import insert, select, update, delete
from sqlalchmeybasics import student_table, get_session

app = FastAPI()

class Student(BaseModel):
    id: int
    Name: str
    Age: int
    Degree: str

@app.post("/students/")
def create_student(student: Student):
    with get_session() as session:
        stmt = insert(student_table).values(**student.dict())
        session.execute(stmt)
        session.commit()
    return {"Student added successfully"}

@app.get("/students/")
def get_students():
    with get_session() as session:
        result = session.execute(select(student_table)).all()
        return [tuple(row) for row in result]

@app.put("/students/{id}")
def update_student(id: int, student: Student):
    with get_session() as session:
        stmt = update(student_table).where(student_table.c.id == id).values(**student.dict())
        result = session.execute(stmt)
        session.commit()
        if result.rowcount == 0:
            raise HTTPException(status_code=404, detail="Student not found")
    return {f"Student {id} updated successfully"}

@app.delete("/students/{id}")
def delete_student(id: int):
    with get_session() as session:
        stmt = delete(student_table).where(student_table.c.id == id)
        result = session.execute(stmt)
        session.commit()
        if result.rowcount == 0:
            raise HTTPException(status_code=404, detail="Student not found")
    return {f"Student {id} deleted successfully"}
