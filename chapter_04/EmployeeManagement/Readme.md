# Chapter 04 – Employee Management API

## Technologies
- Python
- Django
- Django REST Framework
- MySQL
- Django ORM

## Concepts Covered
- Django Models and ORM
- Normal DRF Serializer (`serializers.Serializer`)
- Field-level and object-level validation
- Serializer `create()` and `update()`
- Read-only and write-only fields
- Nested serializers
- Function-Based Views (`@api_view`)
- Class-Based Views (`APIView`)
- CRUD operations
- Search, sorting and pagination
- Employee Department, Skills and Profile relationships

## Installation

```bash
python -m pip install -r requirements.txt
```

## MySQL Database

```sql
CREATE DATABASE employee_management_db;
```

Configure your MySQL username and password in `config/settings.py`.

## Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

## Run Server

```bash
python manage.py runserver
```

Base URL: `http://127.0.0.1:8000/`

## API Testing URLs

| Method | Endpoint | Description |
|---|---|---|
| GET, POST | `/api/departments/` | Department |
| GET, POST | `/api/skills/` | Skills |
| GET, POST | `/api/fbv/employees/` | Employee FBV |
| GET, PUT, PATCH, DELETE | `/api/fbv/employees/1/` | Employee FBV Detail |
| GET, POST | `/api/cbv/employees/` | Employee CBV |
| GET, PUT, PATCH, DELETE | `/api/cbv/employees/1/` | Employee CBV Detail |
| GET | `/api/employees/search/?name=Arun` | Search |
| GET | `/api/employees/sort/?sort_by=-salary` | Sorting |
| GET | `/api/employees/pagination/?page=1&page_size=5` | Pagination |
| GET, POST, PUT, DELETE | `/api/employees/1/profile/` | Employee Profile |

## Important

- Uses MySQL for permanent data storage.
- Uses normal `serializers.Serializer`.
- Does not use `ModelSerializer`.
- Both FBV and CBV use DRF `Response`.
- Create departments and skills before creating employees.

## Base URL
```text
http://127.0.0.1:8000/api/
```

## Postman Testing Records

### 1. Create Department
**POST** `/departments/`

```json
{
    "name": "IT",
    "description": "Information Technology"
}
```

### 2. Create Skills
**POST** `/skills/`

```json
{
    "name": "Python"
}
```

```json
{
    "name": "Django"
}
```

```json
{
    "name": "React"
}
```

### 3. Create Employee
**POST** `/employees/`

```json
{
    "name": "Arun Kumar",
    "email": "arun@gmail.com",
    "phone": "9876543210",
    "age": 25,
    "salary": "35000.00",
    "gender": "Male",
    "joining_date": "2026-01-10",
    "is_active": true,
    "department_id": 1,
    "skill_ids": [1, 2]
}
```

### 4. Get All Employees
**GET** `/employees/`

### 5. Get Employee by ID
**GET** `/employees/1/`

### 6. Update Employee (PUT)
**PUT** `/employees/1/`

```json
{
    "name": "Arun Kumar Updated",
    "email": "arun.updated@gmail.com",
    "phone": "9876543211",
    "age": 26,
    "salary": "40000.00",
    "gender": "Male",
    "joining_date": "2026-01-10",
    "is_active": true,
    "department_id": 1,
    "skill_ids": [1, 2, 3]
}
```

### 7. Partial Update (PATCH)
**PATCH** `/employees/1/`

```json
{
    "salary": "45000.00",
    "age": 27
}
```

### 8. Search Employees
**GET** `/employees/search/?name=Arun`

### 9. Sort Employees
**GET** `/employees/sort/?sort_by=salary`

### 10. Pagination
**GET** `/employees/pagination/?page=1&page_size=5`

### 11. Create Employee Profile
**POST** `/employee-profile/`

```json
{
    "employee_id": 1,
    "address": "Anna Nagar",
    "city": "Chennai",
    "state": "Tamil Nadu",
    "pincode": "600040"
}
```

### 12. Delete Employee
**DELETE** `/employees/1/`

## Important Notes

- Create the Department and Skills before creating an Employee.
- Use the generated Department ID and Skill IDs in the Employee request.
- The sample requests assume IDs start from `1`. Replace them with your actual database IDs if different.
- Select **Body → raw → JSON** in Postman for POST, PUT, and PATCH requests.
- Start the Django server before testing:

```bash
python manage.py runserver
```