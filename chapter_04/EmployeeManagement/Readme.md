# Chapter 04 – Employee Management API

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

# Employee Management API – Testing Data

## 1. Create Department

Create departments through Django Admin.

**Admin URL:**
```text
http://127.0.0.1:8000/admin/
```

Example:

```json
{
    "name": "IT",
    "description": "Information Technology Department"
}
```

## 2. Create Skills

Create these skills through Django Admin.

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

Assume the following database IDs:

| Record | ID |
|---|---:|
| IT Department | 1 |
| Python | 1 |
| React | 2 |
| Django | 3 |

---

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

**Expected Response:**

```json
{
    "id": 1,
    "name": "John Smith",
    "email": "john@example.com",
    "phone": "9876543210",
    "age": 25,
    "salary": "45000.00",
    "gender": "Male",
    "joining_date": "2025-01-15",
    "is_active": true,
    "department": {
        "id": 1,
        "name": "IT",
        "description": "Information Technology Department",
        "created_at": "2026-12-19T10:00:00Z"
    },
    "skills": [
        {
            "id": 1,
            "name": "Python"
        },
        {
            "id": 2,
            "name": "React"
        },
        {
            "id": 3,
            "name": "Django"
        }
    ],
    "created_at": "2026-12-19T10:00:00Z",
    "updated_at": "2026-12-19T10:00:00Z"
}
```

*Note: The timestamps in the sample response are illustrative.*

---

## 4. Create Another Employee

**Method:** POST

```text
http://127.0.0.1:8000/api/fbv/employees/
```

**Request Body:**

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

---

## 5. Get All Employees

**Method:** GET

```text
http://127.0.0.1:8000/api/fbv/employees/
```

---

## 6. Get Employee By ID

**Method:** GET

```text
http://127.0.0.1:8000/api/fbv/employees/1/
```

---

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

---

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

Only the supplied fields are updated. Existing skills remain unchanged when `skill_ids` is omitted.

---

## 9. Delete Employee

**Method:** DELETE

```text
http://127.0.0.1:8000/api/fbv/employees/1/
```

---

# Validation Testing

## 10. Invalid Name

```json
{
    "name": "Jo"
}
```

Expected error:

```json
{
    "name": [
        "Name must contain at least 3 characters."
    ]
}
```

## 11. Invalid Email

```json
{
    "email": "invalid-email"
}
```

Expected: Invalid email format.

## 12. Duplicate Email

Use an email address that already exists.

```json
{
    "email": "john@example.com"
}
```

Expected error:

```json
{
    "email": [
        "Email already exists."
    ]
}
```

## 13. Invalid Age – Below 18

```json
{
    "age": 16
}
```

Expected error:

```json
{
    "age": [
        "Employee must be at least 18 years old."
    ]
}
```

## 14. Invalid Age – Above 60

```json
{
    "age": 65
}
```

Expected error:

```json
{
    "age": [
        "Employee age cannot exceed 60."
    ]
}
```

## 15. Invalid Salary

```json
{
    "salary": "500.00"
}
```

Expected error:

```json
{
    "salary": [
        "Salary must be at least 1000."
    ]
}
```

## 16. Invalid Gender

```json
{
    "gender": "Unknown"
}
```

Expected: Select Male, Female, or Other.

## 17. Invalid Department ID

```json
{
    "department_id": 999
}
```

Expected: Invalid primary key error because the department does not exist.

## 18. Invalid Skill IDs

```json
{
    "skill_ids": [1, 2, 999]
}
```

Expected: Invalid primary key error because the skill does not exist.

---

# Testing Different DRF View Types

Use the same request bodies with these endpoints.

| View Type | Endpoint |
|---|---|
| Function-Based Views | `/api/fbv/employees/` |
| Class-Based Views | `/api/cbv/employees/` |
| Mixins | `/api/mixins/employees/` |
| Generic Views | `/api/generic/employees/` |
| ViewSet | `/api/viewset/employees/` |
| GenericViewSet | `/api/generic-viewset/employees/` |
| ModelViewSet | `/api/model-viewset/employees/` |
| ReadOnlyModelViewSet | `/api/readonly-viewset/employees/` |

