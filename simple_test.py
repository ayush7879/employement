import requests
import json

# Test data
test_employee = {
    "employee_id": "E001",
    "name": "John Doe",
    "department": "Engineering",
    "salary": 75000,
    "joining_date": "2023-01-15",
    "skills": ["Python", "MongoDB", "APIs"]
}

try:
    print("Testing POST /employees endpoint...")
    response = requests.post(
        "http://localhost:8000/employees",
        json=test_employee,
        headers={"Content-Type": "application/json"}
    )
    
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
    
    if response.status_code == 201:
        print("✅ Employee created successfully!")
    else:
        print("❌ Error creating employee")
        
except Exception as e:
    print(f"Error: {e}")

