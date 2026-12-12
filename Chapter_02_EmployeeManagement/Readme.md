# Chapter 01 – Employee Management API using Django REST Framework

## 1. Project Overview

This project demonstrates how to build an Employee Management REST API using Django REST Framework (DRF).

The project uses an in-memory Python list and dictionaries to store employee records. It does not use Django Models, ORM, or a database.

It covers both Function-Based Views (FBV) and Class-Based Views (CBV), along with serializers, CRUD operations, filtering, sorting, pagination, exception handling, and HTTP response status codes.

## 2. Technologies Used

- Python
- Django
- Django REST Framework
- REST API
- Python Lists and Dictionaries

## 3. Project Structure

```text
EmployeeManagement/
│
├── EmployeeManagement/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── employees/
│   ├── __init__.py
│   ├── data_store.py
│   ├── serializers.py
│   ├── helpers.py
│   ├── function_views.py
│   ├── class_views.py
│   ├── urls.py
│   └── urls_class.py
│
├── manage.py
├── requirements.txt
└── README.md
```

## 4. Installation and Setup

### Step 1: Create a virtual environment

```bash
python -m venv venv
```

### Step 2: Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### Step 3: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Run the development server

```bash
python manage.py runserver
```

Server URL:

```text
http://127.0.0.1:8000/
```

## 5. Requirements

The `requirements.txt` file contains:

```text
Django
djangorestframework
```

## 6. API Architecture

This project provides two separate API implementations.

### Function-Based Views (FBV)

Base URL:

```text
http://127.0.0.1:8000/api/fbv/
```

Uses:
- `@api_view`
- Function-based API views
- DRF Response
- EmployeeSerializer

### Class-Based Views (CBV)

Base URL:

```text
http://127.0.0.1:8000/api/cbv/
```

Uses:
- `APIView`
- Class-based API views
- HTTP method handlers
- EmployeeSerializer

## 7. Employee Data Structure

Each employee contains the following fields:

| Field | Description |
|---|---|
| id | Unique employee ID |
| name | Employee name |
| age | Employee age |
| email | Employee email |
| department | Employee department |
| salary | Employee salary |
| city | Employee city |
| experience | Years of experience |
| is_active | Employee active status |

Employee records are stored in `data_store.py` using a Python list of dictionaries.

## 8. Serializer and Validation

The project uses `EmployeeSerializer` to validate employee request data and serialize employee objects into JSON responses.

### Serializer responsibilities

- Validate required fields.
- Validate employee name.
- Validate age range.
- Validate email format.
- Check email uniqueness.
- Validate department and city.
- Validate salary.
- Validate experience.
- Validate boolean fields.
- Reject unknown fields.
- Support partial updates using `partial=True`.
- Support bulk employee creation using `many=True`.

### Validation examples

| Field | Validation |
|---|---|
| name | Minimum 3 characters |
| age | Between 18 and 65 |
| email | Valid and unique |
| department | Cannot be empty |
| salary | Must be zero or greater |
| city | Cannot be empty |
| experience | Cannot be negative |
| is_active | Boolean value |

### Create validation

```python
serializer = EmployeeSerializer(data=request.data)

serializer.is_valid(raise_exception=True)

validated_data = serializer.validated_data
```

### Update validation

```python
serializer = EmployeeSerializer(
    instance=employee,
    data=request.data,
    partial=True
)

serializer.is_valid(raise_exception=True)

employee.update(serializer.validated_data)
```

### Bulk validation

```python
serializer = EmployeeSerializer(
    data=request.data,
    many=True
)

serializer.is_valid(raise_exception=True)
```

All submitted records are validated before they are added to the in-memory store.

## 9. Function-Based View API Endpoints

Base URL:

```text
/api/fbv/
```

| Method | Endpoint | Description |
|---|---|---|
| GET | employees/ | Get all employees |
| GET | employees/{id}/ | Get employee by ID |
| POST | employees/create/ | Create employee |
| PUT | employees/update/{id}/ | Update employee |
| PATCH | employees/patch/{id}/ | Partially update employee |
| DELETE | employees/delete/{id}/ | Delete employee |
| DELETE | employees/delete-no-content/{id}/ | Delete with 204 response |
| GET | employees/department/{department}/city/{city}/ | Filter by path parameters |
| GET | employees/details/{department}/{city}/{min_salary}/ | Filter using multiple path parameters |
| GET | employees/search/ | Search employees |
| GET | employees/filter/ | Filter employees |
| GET | employees/advanced-filter/ | Advanced filtering |
| GET | employees/sort/ | Sort employees |
| GET | employees/pagination/ | Paginate employees |
| GET | employees/complete-search/ | Combined search and filtering |
| GET | employees/statistics/ | Employee statistics |
| POST | employees/bulk-create/ | Create multiple employees |
| POST | employees/bulk-delete/ | Delete multiple employees |
| GET | employees/exists/{id}/ | Check employee existence |
| HEAD | employees/head/ | HEAD request example |
| OPTIONS | employees/options/ | OPTIONS request example |
| GET | exceptions/ | Exception examples |
| GET | custom-exception/ | Custom exception example |
| GET | server-error/ | Server error example |
| GET | redirect/ | Redirect response examples |
| GET | status-code/ | HTTP status code examples |

## 10. Class-Based View API Endpoints

Base URL:

```text
/api/cbv/
```

| Method | Endpoint | Description |
|---|---|---|
| GET | employees/ | Get all employees |
| POST | employees/ | Create employee |
| GET | employees/{id}/ | Get employee by ID |
| PUT | employees/{id}/ | Update employee |
| PATCH | employees/{id}/ | Partially update employee |
| DELETE | employees/{id}/ | Delete employee |
| GET | employees/department/{department}/city/{city}/ | Filter by path parameters |
| GET | employees/filter/ | Filter employees |
| GET | employees/advanced-filter/ | Advanced filtering |
| GET | employees/sort/ | Sort employees |
| GET | employees/pagination/ | Paginate employees |
| GET | employees/complete-search/ | Combined search and filtering |
| GET | employees/statistics/ | Employee statistics |
| POST | employees/bulk-create/ | Create multiple employees |
| POST | employees/bulk-delete/ | Delete multiple employees |
| GET | exceptions/ | Exception examples |
| GET | custom-exception/ | Custom exception example |
| GET/HEAD | employees/head/ | HEAD request example |

## 11. Example API Requests

### Get all employees

```http
GET /api/fbv/employees/
```

### Create employee

```http
POST /api/fbv/employees/create/
Content-Type: application/json
```

Request body:

```json
{
    "name": "John Smith",
    "age": 28,
    "email": "john@example.com",
    "department": "IT",
    "salary": 50000,
    "city": "Chennai",
    "experience": 4,
    "is_active": true
}
```

### Update employee

```http
PUT /api/fbv/employees/update/1/
```

### Partially update employee

```http
PATCH /api/fbv/employees/patch/1/
```

Request body:

```json
{
    "salary": 60000
}
```

### Filter employees

```http
GET /api/fbv/employees/filter/?department=IT&city=Chennai
```

### Sort employees

```http
GET /api/fbv/employees/sort/?sort_by=salary&order=desc
```

### Pagination

```http
GET /api/fbv/employees/pagination/?page=1&limit=5
```

### Bulk create

```http
POST /api/fbv/employees/bulk-create/
```

Request body:

```json
[
    {
        "name": "John Smith",
        "age": 28,
        "email": "john@example.com",
        "department": "IT",
        "salary": 50000,
        "city": "Chennai",
        "experience": 4
    },
    {
        "name": "David Kumar",
        "age": 30,
        "email": "david@example.com",
        "department": "HR",
        "salary": 45000,
        "city": "Bangalore",
        "experience": 5
    }
]
```

## 12. HTTP Status Codes

The project demonstrates common HTTP status codes:

| Status Code | Meaning |
|---|---|
| 200 | OK |
| 201 | Created |
| 202 | Accepted |
| 204 | No Content |
| 301 | Moved Permanently |
| 302 | Found |
| 303 | See Other |
| 307 | Temporary Redirect |
| 308 | Permanent Redirect |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 422 | Unprocessable Content |
| 429 | Too Many Requests |
| 500 | Internal Server Error |

## 13. Exception Handling

The project demonstrates DRF exception handling using:

- ValidationError
- NotFound
- PermissionDenied
- NotAuthenticated
- AuthenticationFailed
- ParseError
- UnsupportedMediaType
- Throttled
- APIException

It also includes a custom exception class that returns HTTP 409 Conflict.

## 14. Important Concepts Covered

- Django REST Framework introduction
- Function-Based Views
- Class-Based Views
- APIView
- `@api_view`
- DRF Response
- HTTP methods
- Path parameters
- Query parameters
- Request body
- Serializers
- Serializer validation
- Custom field validation
- Email uniqueness validation
- Partial updates
- ListSerializer and bulk validation
- CRUD operations
- Search and filtering
- Advanced filtering
- Sorting
- Pagination
- Bulk create and delete
- Employee statistics
- Exception handling
- Custom API exceptions
- HTTP status codes
- HEAD and OPTIONS methods
- Redirect responses

## 15. Important Note

This is a learning project that uses an in-memory Python list and dictionaries instead of a database.

Employee data is temporary. When the Django development server restarts, changes made to the in-memory data are lost.

The purpose of this chapter is to understand Django REST Framework views, serializers, request handling, validation, and API development before moving to database-backed projects.