from fastapi import FastAPI, HTTPException

app = FastAPI()

employees = [
    {"id": 1, "name": "Ashish", "department": "IT"},
    {"id": 2, "name": "Rahul", "department": "HR"}
]

@app.get("/")
def home():
    return {"message": "Employee API running successfully"}

@app.get("/employees")
def get_employees():
    return employees

@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):

    for employee in employees:
        if employee["id"] == employee_id:
            return employee

    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )