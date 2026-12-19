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

# Employee Management API – Testing Data

## 1. Create Department

**Method:** POST

**Endpoint:**
```text
/api/fbv/employees/
```

Create the department using Django Admin.

Example:

```json
{
    "name": "IT",
    "description": "Information Technology Department"
}
```

## 2. Create Skills

Create these skills using Django Admin.

**Skill 1**
```json
{
    "name": "Python"
}
```

**Skill 2**
```json
{
    "name": "React"
}
```

**Skill 3**
```json
{
    "name": "Django"
}
```

Assume the database contains:

| Record | ID |
|---|---:|
| IT Department | 1 |
| Python | 1 |
| React | 2 |
| Django | 3 |

## 3. Create Employee

**Method:** POST

**Endpoint:**
```text
http://127.0.0.1:8000/api/fbv/employees/
```

**Request Body:**

```json
{
    "name": "John Smith",
    "email": "john@example.com",
    "phone": "9876543210",
    "age": 25,
    "salary": "45000.00",
    "gender": "Male",
    "joining_date": "2025-01-15",
    "is_active": true,
    "department_id": 1,
    "skill_ids": [1, 2, 3]
}
```

## 4. Create Another Employee

```json
{
    "name": "Priya Sharma",
    "email": "priya@example.com",
    "phone": "9876543211",
    "age": 28,
    "salary": "65000.00",
    "gender": "Female",
    "joining_date": "2024-06-10",
    "is_active": true,
    "department_id": 1,
    "skill_ids": [1, 3]
}
```

## 5. Get All Employees

**Method:** GET

```text
http://127.0.0.1:8000/api/fbv/employees/
```

## 6. Get Employee By ID

**Method:** GET

```text
http://127.0.0.1:8000/api/fbv/employees/1/
```

## 7. Update Employee – PUT

**Method:** PUT

```text
http://127.0.0.1:8000/api/fbv/employees/1/
```

**Request Body:**

```json
{
    "name": "John Smith",
    "email": "john@example.com",
    "phone": "9876543210",
    "age": 26,
    "salary": "55000.00",
    "gender": "Male",
    "joining_date": "2025-01-15",
    "is_active": true,
    "department_id": 1,
    "skill_ids": [1, 2]
}
```

## 8. Partial Update Employee – PATCH

**Method:** PATCH

```text
http://127.0.0.1:8000/api/fbv/employees/1/
```

**Request Body:**

```json
{
    "salary": "70000.00",
    "is_active": false
}
```

## 9. Delete Employee

**Method:** DELETE

```text
http://127.0.0.1:8000/api/fbv/employees/1/
```

---

## 10. Validation Testing Data

### Invalid Name

```json
{
    "name": "Jo"
}
```

Expected error:
```text
Name must contain at least 3 characters.
```

### Invalid Email

```json
{
    "email": "invalid-email"
}
```

Expected: Invalid email format.

### Duplicate Email

Use an email address that already exists:

```json
{
    "email": "john@example.com"
}
```

Expected error:
```text
Email already exists.
```

### Invalid Age – Below 18

```json
{
    "age": 16
}
```

Expected error:
```text
Employee must be at least 18 years old.
```

### Invalid Age – Above 60

```json
{
    "age": 65
}
```

Expected error:
```text
Employee age cannot exceed 60.
```

### Invalid Salary

```json
{
    "salary": "500.00"
}
```

Expected error:
```text
Salary must be at least 1000.
```

### Invalid Gender

```json
{
    "gender": "Unknown"
}
```

Expected: Select Male, Female, or Other.

### Invalid Department ID

```json
{
    "department_id": 999
}
```

Expected error:
```text
Invalid department ID.
```

### Invalid Skill IDs

```json
{
    "skill_ids": [1, 2, 999]
}
```

Expected error:
```text
Invalid skill IDs: [999]
```

---

## 11. Testing Other View Types

Use the same request bodies with the following endpoints.

| View Type | List/Create Endpoint |
|---|---|
| Function-Based Views | `/api/fbv/employees/` |
| Class-Based Views | `/api/cbv/employees/` |
| Mixins | `/api/mixins/employees/` |
| Generic Views | `/api/generic/employees/` |
| ViewSet | `/api/viewset/employees/` |
| GenericViewSet | `/api/generic-viewset/employees/` |
| ModelViewSet | `/api/model-viewset/employees/` |
| ReadOnlyModelViewSet | `/api/readonly-viewset/employees/` |

**Note:** ReadOnlyModelViewSet supports only GET requests (list and retrieve). Use the other endpoints to test create, update, and delete operations.