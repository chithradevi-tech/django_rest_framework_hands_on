# Chapter 02 – Employee Management API using Django REST Framework

## Overview

This project demonstrates how to build an Employee Management REST API using Django REST Framework (DRF).

It covers serializers, ModelSerializer, field validation, nested serializers, relationship serializers, and both Function-Based Views (FBV) and Class-Based Views (CBV).

## Concepts Covered

1. Django REST Framework Serializers
2. Serializer vs ModelSerializer
3. Field-level validation
4. Object-level validation
5. Custom validators
6. Create and Update methods
7. Read-only and Write-only fields
8. Default field values
9. Different serializer field types
10. FileField and ImageField
11. SerializerMethodField
12. Nested serializers
13. ForeignKey relationships
14. OneToOne relationships
15. ManyToMany relationships
16. Function-Based Views (FBV)
17. Class-Based Views (CBV)
18. GET, POST, PUT, PATCH and DELETE methods
19. API response and status codes

## Project Structure

```text
Chapter_02_EmployeeManagement/
│
├── config/
│   ├── settings.py
│   └── urls.py
│
├── employees/
│   ├── migrations/
│   ├── models.py
│   ├── validators.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── manage.py
└── requirements.txt
```

## Installation

### 1. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 2. Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Create Superuser

```bash
python manage.py createsuperuser
```

### 4. Run Development Server

```bash
python manage.py runserver
```

## API Testing URLs

Base URL:

```text
http://127.0.0.1:8000/api/
```

| Method | Endpoint | Description |
|---|---|---|
| GET | `/fbv/employees/` | List employees |
| POST | `/fbv/employees/` | Create employee |
| GET | `/fbv/employees/1/` | Retrieve employee |
| PUT | `/fbv/employees/1/` | Update employee |
| PATCH | `/fbv/employees/1/` | Partially update employee |
| DELETE | `/fbv/employees/1/` | Delete employee |
| GET | `/cbv/employees/` | List employees using CBV |
| POST | `/cbv/employees/` | Create employee using CBV |
| GET | `/cbv/employees/1/` | Retrieve employee using CBV |
| PUT | `/cbv/employees/1/` | Update employee using CBV |
| PATCH | `/cbv/employees/1/` | Partially update employee using CBV |
| DELETE | `/cbv/employees/1/` | Delete employee using CBV |
| GET | `/fbv/employees/nested/` | Nested employee data using FBV |
| GET | `/cbv/employees/nested/` | Nested employee data using CBV |
| POST | `/serializer-fields/` | Test serializer field types |
| POST | `/advanced-fields/` | Test advanced serializer fields |
| GET | `/employees/relationships/` | Employee relationship data |
| POST | `/employees/relationships/create/` | Create employee with relationships |
| GET | `/departments/` | List departments |
| POST | `/departments/` | Create department |
| GET | `/skills/` | List skills |
| POST | `/skills/` | Create skill |

Replace `1` with the required employee ID.

## Django Admin

```text
http://127.0.0.1:8000/admin/
```

## Testing Tools

- Postman
- Django REST Framework Browsable API
- Browser (for GET requests)

## Technologies Used

- Python
- Django
- Django REST Framework
- SQLite
- Pillow

## Learning Objective

By completing this project, you will understand how to use DRF serializers to validate, convert, create, update, and represent data in REST APIs using both FBV and CBV approaches.