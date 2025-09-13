# Employee Management API

A FastAPI application for managing employee records with MongoDB integration.

## Features

- **CRUD Operations**: Create, Read, Update, Delete employee records
- **Advanced Querying**: Search by department, skills, and salary aggregation
- **Data Validation**: Pydantic models for request/response validation
- **MongoDB Integration**: Local MongoDB database with proper indexing
- **API Documentation**: Automatic OpenAPI/Swagger documentation

## Prerequisites

- Python 3.8+
- MongoDB (running locally on port 27017)
- pip (Python package manager)

## Installation

1. **Clone or download the project files**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Start MongoDB**:
   - Make sure MongoDB is running on your local machine
   - Default connection: `mongodb://localhost:27017/`

4. **Run the application**:
   ```bash
   python main.py
   ```
   
   Or using uvicorn directly:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

5. **Access the API**:
   - API Base URL: `http://localhost:8000`
   - Interactive API Documentation: `http://localhost:8000/docs`
   - Alternative API Documentation: `http://localhost:8000/redoc`

## API Endpoints

### Core CRUD Operations

1. **Create Employee**
   - `POST /employees`
   - Creates a new employee record
   - Validates unique employee_id

2. **Get Employee by ID**
   - `GET /employees/{employee_id}`
   - Retrieves employee details by ID
   - Returns 404 if not found

3. **Update Employee**
   - `PUT /employees/{employee_id}`
   - Updates employee details
   - Supports partial updates

4. **Delete Employee**
   - `DELETE /employees/{employee_id}`
   - Deletes employee record
   - Returns success/failure message

### Querying & Aggregation

5. **List Employees by Department**
   - `GET /employees?department=Engineering`
   - Returns employees in a department
   - Sorted by joining_date (newest first)

6. **Average Salary by Department**
   - `GET /employees/avg-salary`
   - Uses MongoDB aggregation
   - Groups by department

7. **Search Employees by Skill**
   - `GET /employees/search?skill=Python`
   - Returns employees with specific skill

### Additional Endpoints

- `GET /` - API information
- `GET /health` - Health check and database connectivity

## Sample Data Structure

```json
{
  "employee_id": "E123",
  "name": "John Doe",
  "department": "Engineering",
  "salary": 75000,
  "joining_date": "2023-01-15",
  "skills": ["Python", "MongoDB", "APIs"]
}
```

## Testing the API

### Using curl:

1. **Create an employee**:
   ```bash
   curl -X POST "http://localhost:8000/employees" \
        -H "Content-Type: application/json" \
        -d '{
          "employee_id": "E001",
          "name": "John Doe",
          "department": "Engineering",
          "salary": 75000,
          "joining_date": "2023-01-15",
          "skills": ["Python", "MongoDB", "APIs"]
        }'
   ```

2. **Get employee by ID**:
   ```bash
   curl -X GET "http://localhost:8000/employees/E001"
   ```

3. **Update employee**:
   ```bash
   curl -X PUT "http://localhost:8000/employees/E001" \
        -H "Content-Type: application/json" \
        -d '{"salary": 80000}'
   ```

4. **Search by department**:
   ```bash
   curl -X GET "http://localhost:8000/employees?department=Engineering"
   ```

5. **Get average salary by department**:
   ```bash
   curl -X GET "http://localhost:8000/employees/avg-salary"
   ```

6. **Search by skill**:
   ```bash
   curl -X GET "http://localhost:8000/employees/search?skill=Python"
   ```

### Using the Interactive Documentation:

Visit `http://localhost:8000/docs` to use the Swagger UI for testing all endpoints interactively.

## Database Information

- **Database**: `assessment_db`
- **Collection**: `employees`
- **Connection**: `mongodb://localhost:27017/`

## Error Handling

The API includes comprehensive error handling:
- 400: Bad Request (validation errors, duplicate employee_id)
- 404: Not Found (employee not found)
- 500: Internal Server Error (database errors)
- 503: Service Unavailable (database connection issues)

## Code Explanation

### Project Structure

- `main.py`: Main FastAPI application with all endpoints
- `config.py`: Configuration settings
- `requirements.txt`: Python dependencies
- `README.md`: This documentation

### Key Components

1. **Pydantic Models**: 
   - `Employee`: For creating new employees
   - `EmployeeUpdate`: For partial updates
   - `EmployeeResponse`: For API responses
   - `AverageSalaryResponse`: For aggregation results

2. **MongoDB Integration**:
   - Uses PyMongo for database operations
   - Proper error handling for database connections
   - Aggregation pipelines for complex queries

3. **FastAPI Features**:
   - Automatic request/response validation
   - Interactive API documentation
   - Type hints for better code quality
   - HTTP status codes and error responses

4. **API Design**:
   - RESTful endpoints
   - Query parameters for filtering
   - Proper HTTP methods (GET, POST, PUT, DELETE)
   - Consistent response formats

## Troubleshooting

1. **MongoDB Connection Issues**:
   - Ensure MongoDB is running: `mongod`
   - Check if port 27017 is available
   - Verify connection string in config

2. **Port Already in Use**:
   - Change port in main.py or use: `uvicorn main:app --port 8001`

3. **Import Errors**:
   - Ensure all dependencies are installed: `pip install -r requirements.txt`
   - Check Python version compatibility

4. **Database Errors**:
   - Check MongoDB logs
   - Verify database permissions
   - Test connection with MongoDB Compass or mongo shell
