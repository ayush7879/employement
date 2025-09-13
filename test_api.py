"""
Test script for the Employee Management API
Run this script to test all API endpoints
"""

import requests
import json
from datetime import datetime

# API base URL
BASE_URL = "http://localhost:8000"

def test_api():
    print("🚀 Testing Employee Management API")
    print("=" * 50)
    
    # Test data
    test_employee = {
        "employee_id": "E001",
        "name": "John Doe",
        "department": "Engineering",
        "salary": 75000,
        "joining_date": "2023-01-15",
        "skills": ["Python", "MongoDB", "APIs"]
    }
    
    test_employee2 = {
        "employee_id": "E002",
        "name": "Jane Smith",
        "department": "Engineering",
        "salary": 85000,
        "joining_date": "2023-02-20",
        "skills": ["Python", "Django", "React"]
    }
    
    test_employee3 = {
        "employee_id": "E003",
        "name": "Bob Johnson",
        "department": "HR",
        "salary": 60000,
        "joining_date": "2023-03-10",
        "skills": ["Communication", "Recruitment", "Python"]
    }
    
    try:
        # 1. Test health check
        print("1. Testing health check...")
        response = requests.get(f"{BASE_URL}/health")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
        print()
        
        # 2. Test root endpoint
        print("2. Testing root endpoint...")
        response = requests.get(f"{BASE_URL}/")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
        print()
        
        # 3. Create employees
        print("3. Creating test employees...")
        employees = [test_employee, test_employee2, test_employee3]
        for emp in employees:
            response = requests.post(f"{BASE_URL}/employees", json=emp)
            print(f"   Created {emp['name']}: {response.status_code}")
            if response.status_code != 201:
                print(f"   Error: {response.json()}")
        print()
        
        # 4. Test duplicate employee creation
        print("4. Testing duplicate employee creation...")
        response = requests.post(f"{BASE_URL}/employees", json=test_employee)
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
        print()
        
        # 5. Get employee by ID
        print("5. Getting employee by ID...")
        response = requests.get(f"{BASE_URL}/employees/E001")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
        print()
        
        # 6. Test employee not found
        print("6. Testing employee not found...")
        response = requests.get(f"{BASE_URL}/employees/E999")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
        print()
        
        # 7. Update employee
        print("7. Updating employee...")
        update_data = {"salary": 80000, "skills": ["Python", "MongoDB", "APIs", "FastAPI"]}
        response = requests.put(f"{BASE_URL}/employees/E001", json=update_data)
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
        print()
        
        # 8. List employees by department
        print("8. Listing employees by department...")
        response = requests.get(f"{BASE_URL}/employees?department=Engineering")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
        print()
        
        # 9. List all employees
        print("9. Listing all employees...")
        response = requests.get(f"{BASE_URL}/employees")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
        print()
        
        # 10. Average salary by department
        print("10. Getting average salary by department...")
        response = requests.get(f"{BASE_URL}/employees/avg-salary")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
        print()
        
        # 11. Search employees by skill
        print("11. Searching employees by skill...")
        response = requests.get(f"{BASE_URL}/employees/search?skill=Python")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
        print()
        
        # 12. Search by non-existent skill
        print("12. Searching by non-existent skill...")
        response = requests.get(f"{BASE_URL}/employees/search?skill=JavaScript")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
        print()
        
        # 13. Delete employee
        print("13. Deleting employee...")
        response = requests.delete(f"{BASE_URL}/employees/E003")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
        print()
        
        # 14. Verify deletion
        print("14. Verifying deletion...")
        response = requests.get(f"{BASE_URL}/employees/E003")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
        print()
        
        print("✅ All tests completed!")
        
    except requests.exceptions.ConnectionError:
        print("❌ Error: Could not connect to the API. Make sure the server is running on http://localhost:8000")
    except Exception as e:
        print(f"❌ Error: {str(e)}")

if __name__ == "__main__":
    test_api()
