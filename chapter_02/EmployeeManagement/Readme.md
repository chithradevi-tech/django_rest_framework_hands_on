# Chapter 02 – DRF Serializers

## Overview

Employee Management REST API using Django REST Framework `serializers.Serializer`.

- No Django Models or ModelSerializer.
- No database.
- Data stored temporarily using Python lists and dictionaries.

## Installation

```bash
python -m pip install -r requirements.txt
python manage.py runserver
```

## Base URL

```text
http://127.0.0.1:8000/api/
```

## API Testing URLs

| Method | Endpoint | Description |
|---|---|---|
| GET, POST | `/fbv/employees/` | Employee list and create |
| GET, PUT, PATCH, DELETE | `/fbv/employees/1/` | Employee detail |
| GET, POST | `/cbv/employees/` | Employee list and create |
| GET, PUT, PATCH, DELETE | `/cbv/employees/1/` | Employee detail |
| GET | `/fbv/employees/nested/` | Nested employee data |
| GET | `/cbv/employees/nested/` | Nested employee data |
| GET | `/employees/method-field/` | SerializerMethodField |
| POST | `/serializer-fields/` | Serializer fields |
| POST | `/advanced-fields/` | Advanced fields |
| GET, POST | `/departments/` | Department APIs |
| GET, POST | `/skills/` | Skill APIs |

## Testing Data

### 1. Create Employee

**POST** `/fbv/employees/`

```json
{
    "name": "Arun Kumar",
    "email": "arun@gmail.com",
    "phone": "9876543210",
    "age": 25,
    "salary": "45000.00",
    "gender": "Male",
    "joining_date": "2026-12-15",
    "is_active": true,
    "department_id": 1,
    "skill_ids": [1, 2, 3]
}
```

### 2. Create Another Employee

**POST** `/fbv/employees/`

```json
{
    "name": "Priya Sharma",
    "email": "priya@gmail.com",
    "phone": "9876543211",
    "age": 28,
    "salary": "65000.00",
    "gender": "Female",
    "joining_date": "2026-11-10",
    "is_active": true,
    "department_id": 2,
    "skill_ids": [2, 4]
}
```

### 3. Update Employee

**PUT** `/fbv/employees/1/`

```json
{
    "name": "Arun Kumar",
    "email": "arun@gmail.com",
    "phone": "9999999999",
    "age": 26,
    "salary": "50000.00",
    "gender": "Male",
    "joining_date": "2026-12-15",
    "is_active": true,
    "department_id": 1,
    "skill_ids": [1, 3]
}
```

### 4. Partial Update

**PATCH** `/fbv/employees/1/`

```json
{
    "salary": "55000.00",
    "is_active": false
}
```

### 5. Validation Testing

Try these invalid values:

| Field | Invalid Value |
|---|---|
| name | `"AB"` |
| email | `"wrong-email"` |
| age | `15` |
| age | `65` |
| salary | `-1000` |
| salary | `500` |
| gender | `"Unknown"` |
| department_id | `99` |
| skill_ids | `[99]` |

## Important Note

Data is stored in Python memory. Newly created employees, departments, and skills will be lost when the server restarts.