# Chapter 03 – Employee Management API

## Technologies
- Python
- Django
- Django REST Framework
- MySQL
- Django ORM

## Features
- Django Models and ORM
- ForeignKey, OneToOneField, ManyToManyField
- Function-Based Views (`@api_view`)
- Class-Based Views (`APIView`)
- CRUD operations
- Manual request validation (No Serializers)
- Search and filtering
- Sorting
- Pagination
- Employee Profile management
- DRF Response and HTTP status codes

## Installation

```bash
python -m pip install -r requirements.txt
```

## MySQL Database

Create the database:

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

- Chapter 03 uses Django Models and MySQL.
- APIs are developed using Django REST Framework.
- No serializers or ModelSerializer are used.
- Employee records are permanently stored in MySQL.


## Testing Records – Postman

Base URL:

```text
http://127.0.0.1:8000
```

### 1. Create Department

**POST** `/api/departments/`

```json
{
    "name": "IT",
    "description": "Information Technology"
}
```

```json
{
    "name": "HR",
    "description": "Human Resources"
}
```

### 2. Create Skills

**POST** `/api/skills/`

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

### 3. Create Employee – FBV

**POST** `/api/fbv/employees/`

```json
{
    "name": "Arun Kumar",
    "email": "arun@gmail.com",
    "phone": "9876543210",
    "age": 25,
    "salary": "45000.00",
    "gender": "Male",
    "joining_date": "2026-12-16",
    "is_active": true,
    "department_id": 1,
    "skill_ids": [1, 2, 3]
}
```

### 4. Create Employee – CBV

**POST** `/api/cbv/employees/`

```json
{
    "name": "Priya",
    "email": "priya@gmail.com",
    "phone": "9876543211",
    "age": 24,
    "salary": "50000.00",
    "gender": "Female",
    "joining_date": "2026-12-16",
    "is_active": true,
    "department_id": 2,
    "skill_ids": [1, 2]
}
```

### 5. Employee GET APIs

```text
GET /api/fbv/employees/
GET /api/fbv/employees/1/
GET /api/cbv/employees/
GET /api/cbv/employees/1/
```

### 6. Update Employee – PUT

**PUT** `/api/fbv/employees/1/`

```json
{
    "name": "Arun Kumar",
    "email": "arun@gmail.com",
    "phone": "9876543210",
    "age": 26,
    "salary": "55000.00",
    "gender": "Male",
    "joining_date": "2026-12-16",
    "is_active": true,
    "department_id": 1,
    "skill_ids": [1, 2]
}
```

### 7. Partial Update – PATCH

**PATCH** `/api/fbv/employees/1/`

```json
{
    "salary": "60000.00",
    "is_active": false
}
```

### 8. Delete Employee

**DELETE** `/api/fbv/employees/1/`

### 9. Search Employees

```text
GET /api/employees/search/?name=Arun
GET /api/employees/search/?email=gmail
GET /api/employees/search/?department_id=1
GET /api/employees/search/?min_salary=30000&max_salary=60000
GET /api/employees/search/?is_active=true
```

### 10. Sort Employees

```text
GET /api/employees/sort/?sort_by=name
GET /api/employees/sort/?sort_by=salary
GET /api/employees/sort/?sort_by=-salary
```

### 11. Pagination

```text
GET /api/employees/pagination/?page=1&page_size=5
GET /api/employees/pagination/?page=2&page_size=5
```

### 12. Employee Profile

**POST** `/api/employees/1/profile/`

```json
{
    "address": "12 Main Road",
    "city": "Chennai",
    "state": "Tamil Nadu",
    "pincode": "600001"
}
```

**GET**

```text
GET /api/employees/1/profile/
```

**PUT** `/api/employees/1/profile/`

```json
{
    "address": "25 Anna Nagar",
    "city": "Chennai",
    "state": "Tamil Nadu",
    "pincode": "600002"
}
```

**DELETE**

```text
DELETE /api/employees/1/profile/
```

## Important Notes

- Create departments and skills before creating employees.
- The sample employee records assume department IDs 1 and 2, and skill IDs 1, 2 and 3.
- Use `Content-Type: application/json` in Postman.
- FBV uses `@api_view`.
- CBV uses `APIView`.
- No serializers are used.
- Data is stored permanently in MySQL.