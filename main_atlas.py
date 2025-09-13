from fastapi import FastAPI, HTTPException, Query
from pymongo import MongoClient
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

# Initialize FastAPI app
app = FastAPI(
    title="Employee Management API",
    description="A FastAPI application for managing employee records with MongoDB Atlas",
    version="1.0.0"
)

# MongoDB Atlas connection with your actual password
MONGODB_URL = "mongodb+srv://ayush:ayush@cluster0.w5f5csq.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"

client = MongoClient(MONGODB_URL)
db = client.assessment_db
employees_collection = db.employees

# Pydantic models
class Employee(BaseModel):
    employee_id: str = Field(..., description="Unique employee identifier")
    name: str = Field(..., description="Employee full name")
    department: str = Field(..., description="Employee department")
    salary: int = Field(..., description="Employee salary")
    joining_date: str = Field(..., description="Employee joining date (YYYY-MM-DD)")
    skills: List[str] = Field(..., description="List of employee skills")

class EmployeeUpdate(BaseModel):
    name: Optional[str] = None
    department: Optional[str] = None
    salary: Optional[int] = None
    joining_date: Optional[str] = None
    skills: Optional[List[str]] = None

class EmployeeResponse(BaseModel):
    employee_id: str
    name: str
    department: str
    salary: int
    joining_date: str
    skills: List[str]

class AverageSalaryResponse(BaseModel):
    department: str
    avg_salary: float

# Helper function to convert MongoDB document to EmployeeResponse
def document_to_employee(doc) -> EmployeeResponse:
    return EmployeeResponse(
        employee_id=doc["employee_id"],
        name=doc["name"],
        department=doc["department"],
        salary=doc["salary"],
        joining_date=doc["joining_date"],
        skills=doc["skills"]
    )

# Root endpoint
@app.get("/")
async def root():
    return {"message": "Employee Management API with MongoDB Atlas", "version": "1.0.0"}

# 1. Create Employee
@app.post("/employees", response_model=EmployeeResponse, status_code=201)
async def create_employee(employee: Employee):
    """
    Create a new employee record.
    Validates that employee_id is unique.
    """
    # Check if employee_id already exists
    existing_employee = employees_collection.find_one({"employee_id": employee.employee_id})
    if existing_employee:
        raise HTTPException(
            status_code=400, 
            detail=f"Employee with ID {employee.employee_id} already exists"
        )
    
    # Insert new employee
    employee_dict = employee.model_dump()
    result = employees_collection.insert_one(employee_dict)
    
    if result.inserted_id:
        return document_to_employee(employee_dict)
    else:
        raise HTTPException(status_code=500, detail="Failed to create employee")

# 2. Get Employee by ID
@app.get("/employees/{employee_id}", response_model=EmployeeResponse)
async def get_employee(employee_id: str):
    """
    Fetch employee details by employee_id.
    Returns 404 if not found.
    """
    employee = employees_collection.find_one({"employee_id": employee_id})
    if not employee:
        raise HTTPException(
            status_code=404, 
            detail=f"Employee with ID {employee_id} not found"
        )
    
    return document_to_employee(employee)

# 3. Update Employee
@app.put("/employees/{employee_id}", response_model=EmployeeResponse)
async def update_employee(employee_id: str, employee_update: EmployeeUpdate):
    """
    Update employee details.
    Allows partial updates (update only provided fields).
    """
    # Check if employee exists
    existing_employee = employees_collection.find_one({"employee_id": employee_id})
    if not existing_employee:
        raise HTTPException(
            status_code=404, 
            detail=f"Employee with ID {employee_id} not found"
        )
    
    # Prepare update data (only include non-None fields)
    update_data = {k: v for k, v in employee_update.model_dump().items() if v is not None}
    
    if not update_data:
        raise HTTPException(
            status_code=400, 
            detail="No fields provided for update"
        )
    
    # Update employee
    result = employees_collection.update_one(
        {"employee_id": employee_id},
        {"$set": update_data}
    )
    
    if result.modified_count > 0:
        # Return updated employee
        updated_employee = employees_collection.find_one({"employee_id": employee_id})
        return document_to_employee(updated_employee)
    else:
        raise HTTPException(status_code=500, detail="Failed to update employee")

# 4. Delete Employee
@app.delete("/employees/{employee_id}")
async def delete_employee(employee_id: str):
    """
    Delete employee record.
    Returns success/failure message.
    """
    # Check if employee exists
    existing_employee = employees_collection.find_one({"employee_id": employee_id})
    if not existing_employee:
        raise HTTPException(
            status_code=404, 
            detail=f"Employee with ID {employee_id} not found"
        )
    
    # Delete employee
    result = employees_collection.delete_one({"employee_id": employee_id})
    
    if result.deleted_count > 0:
        return {"message": f"Employee with ID {employee_id} deleted successfully"}
    else:
        raise HTTPException(status_code=500, detail="Failed to delete employee")

# 5. List Employees by Department
@app.get("/employees", response_model=List[EmployeeResponse])
async def list_employees_by_department(department: Optional[str] = Query(None, description="Filter by department")):
    """
    Return employees in a department, sorted by joining_date (newest first).
    If no department is specified, returns all employees.
    """
    query = {}
    if department:
        query["department"] = department
    
    # Sort by joining_date in descending order (newest first)
    employees = list(employees_collection.find(query).sort("joining_date", -1))
    
    return [document_to_employee(emp) for emp in employees]

# 6. Average Salary by Department
@app.get("/employees/avg-salary", response_model=List[AverageSalaryResponse])
async def get_average_salary_by_department():
    """
    Use MongoDB aggregation to compute average salary grouped by department.
    """
    pipeline = [
        {
            "$group": {
                "_id": "$department",
                "avg_salary": {"$avg": "$salary"}
            }
        },
        {
            "$project": {
                "department": "$_id",
                "avg_salary": {"$round": ["$avg_salary", 2]},
                "_id": 0
            }
        },
        {
            "$sort": {"avg_salary": -1}
        }
    ]
    
    result = list(employees_collection.aggregate(pipeline))
    return result

# 7. Search Employees by Skill
@app.get("/employees/search", response_model=List[EmployeeResponse])
async def search_employees_by_skill(skill: str = Query(..., description="Skill to search for")):
    """
    Return employees who have the given skill in their skills array.
    """
    employees = list(employees_collection.find({"skills": skill}))
    
    if not employees:
        return []
    
    return [document_to_employee(emp) for emp in employees]

# Health check endpoint
@app.get("/health")
async def health_check():
    """
    Health check endpoint to verify API and database connectivity.
    """
    try:
        # Test database connection
        client.admin.command('ping')
        return {"status": "healthy", "database": "MongoDB Atlas connected"}
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"Database connection failed: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
