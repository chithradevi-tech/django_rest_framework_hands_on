# Chapter 01 – Employee Management API using Django REST Framework

## 1. Project Overview

In this chapter, we build an Employee Management REST API using Django REST Framework (DRF).

The project demonstrates API development using:

- Function-Based Views (FBV)
- Class-Based Views (CBV)
- HTTP methods
- Path parameters
- Multiple path parameters
- Query parameters
- Multiple query parameters
- Manual validation
- HTTP status codes
- Exception handling
- Custom exceptions
- Search, filtering, sorting and pagination
- Bulk operations
- Different response types

### Important

This project intentionally does not use:

- Django Models
- Django ORM
- DRF Serializers
- Database integration

Employee information is stored using Python lists and dictionaries.

---

## 2. Technologies Used

- Python
- Django
- Django REST Framework
- Postman
- Git
- GitHub

---

## 3. Project Folder Structure

```text
DRF_Hands_On/
│
├── .gitignore
├── requirements.txt
│
└── Chapter_01_EmployeeManagement/
    │
    ├── EmployeeManagement/
    │   ├── __init__.py
    │   ├── settings.py
    │   └── urls.py
    │
    ├── employees/
    │   ├── __init__.py
    │   ├── data_store.py
    │   ├── helpers.py
    │   ├── function_views.py
    │   ├── class_views.py
    │   ├── urls.py
    │   └── urls_class.py
    │
    └── manage.py
```

### File Responsibilities

| File | Responsibility |
|---|---|
| settings.py | Django and DRF configuration |
| urls.py | Main project URL configuration |
| data_store.py | Employee data using Python lists and dictionaries |
| helpers.py | Reusable functions and manual validations |
| function_views.py | Function-Based API Views |
| class_views.py | Class-Based API Views |
| employees/urls.py | FBV URL configuration |
| employees/urls_class.py | CBV URL configuration |
| manage.py | Django management commands |

---

## 4. Requirements

Create `requirements.txt`:

```text
Django
djangorestframework
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

---

## 5. Project Setup

### Step 1: Create Virtual Environment

```bash
python -m venv venv
```

### Step 2: Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### Step 3: Create Django Project

```bash
python -m django startproject EmployeeManagement .
```

### Step 4: Create Django Application

```bash
python manage.py startapp employees
```

### Step 5: Configure settings.py

Add the following applications to `INSTALLED_APPS`:

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    'rest_framework',
    'employees',
]
```

### Step 6: Run Development Server

```bash
python manage.py runserver
```

Server address:

```text
http://127.0.0.1:8000/
```

Django automatically reloads the server when Python files are saved.

---

## 6. Employee Data Storage

Employee records are stored in `data_store.py`.

Example:

```python
employees = [
    {
        "id": 1,
        "name": "Arun",
        "age": 25,
        "department": "IT",
        "city": "Chennai",
        "salary": 45000,
        "email": "arun@gmail.com"
    },
    {
        "id": 2,
        "name": "Priya",
        "age": 28,
        "department": "HR",
        "city": "Bangalore",
        "salary": 55000,
        "email": "priya@gmail.com"
    }
]
```

### Concepts Covered

- Python lists
- Python dictionaries
- Dictionary access
- Dictionary insertion
- Dictionary updates
- Dictionary deletion
- List filtering
- List sorting
- List comprehensions

**Note:** This is temporary in-memory storage. Data resets when the application restarts. Multiple server processes do not share the same in-memory list.

---

## 7. Function-Based Views (FBV)

Function-Based Views handle HTTP requests using Python functions.

DRF provides the `@api_view` decorator.

Example:

```python
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def employee_list(request):
    return Response(employees)
```

### FBV Topics

- GET all employees
- GET employee by ID
- POST employee creation
- PUT full update
- PATCH partial update
- DELETE employee
- Multiple path parameters
- Multiple query parameters
- Search
- Filtering
- Sorting
- Pagination
- Combined filtering, sorting and pagination
- Statistics
- Bulk creation
- Bulk deletion
- Employee existence checking
- Manual validation
- Exception handling
- Custom exceptions
- HTTP status codes
- HEAD
- OPTIONS
- TRACE demonstration
- Redirect responses

---

## 8. Class-Based Views (CBV)

Class-Based Views organize API request handling inside Python classes.

DRF provides `APIView`.

Example:

```python
from rest_framework.views import APIView
from rest_framework.response import Response

class EmployeeListView(APIView):

    def get(self, request):
        return Response(employees)
```

### CBV Topics

- APIView
- GET
- POST
- PUT
- PATCH
- DELETE
- Multiple path parameters
- Multiple query parameters
- Search
- Filtering
- Sorting
- Pagination
- Combined search
- Statistics
- Bulk operations
- Manual validation
- Exception handling
- Custom exceptions
- HTTP status codes
- HEAD and TRACE demonstrations

---

## 9. Path Parameters

Path parameters are passed directly through the URL.

### Single Path Parameter

```text
/api/fbv/employees/1/
```

### Multiple Path Parameters

```text
/api/fbv/employees/department/IT/city/Chennai/
```

### Three Path Parameters

```text
/api/fbv/employees/details/IT/Chennai/30000/
```

Concepts:

- Integer path parameters
- String path parameters
- Multiple path parameters
- Combining multiple conditions

---

## 10. Query Parameters

Query parameters are passed after the `?` symbol.

### Single Query Parameter

```text
/api/fbv/employees/?department=IT
```

### Multiple Query Parameters

```text
/api/fbv/employees/?department=IT&city=Chennai
```

### Advanced Query Parameters

```text
/api/fbv/employees/?department=IT&city=Chennai&min_salary=30000&max_salary=60000
```

Concepts:

- Single query parameter
- Multiple query parameters
- Department filtering
- City filtering
- Minimum salary
- Maximum salary
- Age filtering
- Name searching
- Sorting
- Pagination
- Combined filtering and sorting

---

# 11. Complete API URL Testing – Postman

Base URL:

```text
http://127.0.0.1:8000
```

## A. Function-Based View (FBV) Testing

Prefix:

```text
/api/fbv/
```

### 1. CRUD Operations

| No. | Method | URL | Purpose |
|---:|---|---|---|
| 1 | GET | `/api/fbv/employees/` | Get all employees |
| 2 | GET | `/api/fbv/employees/1/` | Get employee by ID |
| 3 | POST | `/api/fbv/employees/create/` | Create employee |
| 4 | PUT | `/api/fbv/employees/update/1/` | Full update |
| 5 | PATCH | `/api/fbv/employees/patch/1/` | Partial update |
| 6 | DELETE | `/api/fbv/employees/delete/1/` | Delete employee |
| 7 | DELETE | `/api/fbv/employees/delete-no-content/1/` | Delete with 204 |

### 2. Path Parameter Testing

| No. | Method | URL | Purpose |
|---:|---|---|---|
| 8 | GET | `/api/fbv/employees/department/IT/city/Chennai/` | Two path parameters |
| 9 | GET | `/api/fbv/employees/details/IT/Chennai/30000/` | Three path parameters |

### 3. Query Parameter Testing

| No. | Method | URL | Purpose |
|---:|---|---|---|
| 10 | GET | `/api/fbv/employees/search/?name=Arun` | Search by name |
| 11 | GET | `/api/fbv/employees/filter/?department=IT` | Filter by department |
| 12 | GET | `/api/fbv/employees/advanced-filter/?department=IT&city=Chennai&min_salary=30000&max_salary=60000` | Multiple filters |
| 13 | GET | `/api/fbv/employees/sort/?sort_by=salary&order=desc` | Sort employees |
| 14 | GET | `/api/fbv/employees/pagination/?page=1&page_size=5` | Pagination |
| 15 | GET | `/api/fbv/employees/complete-search/?department=IT&city=Chennai&sort_by=salary&order=desc&page=1&page_size=5` | Combined search |

### 4. Additional Scenarios

| No. | Method | URL | Purpose |
|---:|---|---|---|
| 16 | GET | `/api/fbv/employees/statistics/` | Employee statistics |
| 17 | POST | `/api/fbv/employees/bulk-create/` | Bulk employee creation |
| 18 | DELETE | `/api/fbv/employees/bulk-delete/` | Bulk employee deletion |
| 19 | GET | `/api/fbv/employees/exists/1/` | Check employee existence |
| 20 | HEAD | `/api/fbv/employees/` | Header-only response |
| 21 | OPTIONS | `/api/fbv/employees/` | Supported methods |

### 5. Exception and Status Code Scenarios

| No. | Method | URL | Purpose |
|---:|---|---|---|
| 22 | GET | `/api/fbv/employees/exceptions/` | DRF exception demonstrations |
| 23 | GET | `/api/fbv/employees/custom-exception/` | Custom exception |
| 24 | GET | `/api/fbv/employees/server-error/` | Server error demonstration |
| 25 | GET | `/api/fbv/employees/redirect/` | Redirect response |
| 26 | GET | `/api/fbv/employees/status-code/` | Status code demonstration |

## B. Class-Based View (CBV) Testing

Prefix:

```text
/api/cbv/
```

### 1. CRUD Operations

| No. | Method | URL | Purpose |
|---:|---|---|---|
| 1 | GET | `/api/cbv/employees/` | Get all employees |
| 2 | POST | `/api/cbv/employees/` | Create employee |
| 3 | GET | `/api/cbv/employees/1/` | Get employee by ID |
| 4 | PUT | `/api/cbv/employees/1/` | Full update |
| 5 | PATCH | `/api/cbv/employees/1/` | Partial update |
| 6 | DELETE | `/api/cbv/employees/1/` | Delete employee |

### 2. Path and Query Parameters

| No. | Method | URL | Purpose |
|---:|---|---|---|
| 7 | GET | `/api/cbv/employees/department/IT/city/Chennai/` | Multiple path parameters |
| 8 | GET | `/api/cbv/employees/search/?name=Arun` | Search |
| 9 | GET | `/api/cbv/employees/filter/?department=IT` | Filtering |
| 10 | GET | `/api/cbv/employees/advanced-filter/?department=IT&city=Chennai` | Multiple filters |
| 11 | GET | `/api/cbv/employees/sort/?sort_by=salary&order=desc` | Sorting |
| 12 | GET | `/api/cbv/employees/pagination/?page=1&page_size=5` | Pagination |
| 13 | GET | `/api/cbv/employees/complete-search/?department=IT&city=Chennai` | Combined search |

### 3. Additional Scenarios

| No. | Method | URL | Purpose |
|---:|---|---|---|
| 14 | GET | `/api/cbv/employees/statistics/` | Employee statistics |
| 15 | POST | `/api/cbv/employees/bulk-create/` | Bulk creation |
| 16 | DELETE | `/api/cbv/employees/bulk-delete/` | Bulk deletion |
| 17 | GET | `/api/cbv/employees/exceptions/` | Exception handling |
| 18 | GET | `/api/cbv/employees/custom-exception/` | Custom exception |
| 19 | HEAD | `/api/cbv/employees/` | Header-only response |
| 20 | OPTIONS | `/api/cbv/employees/` | Supported methods |

**Important:** These are the planned testing paths based on the earlier project outline. Confirm every route against the actual `employees/urls.py` and `employees/urls_class.py` before using them. A route must exist in the URL configuration and have a matching view implementation. Do not assume an endpoint exists just because it appears in this table.

---

## 12. Request Body Testing

In Postman, select:

- Method: POST, PUT or PATCH
- Body
- Raw
- JSON

### Create Employee – POST

```json
{
    "name": "Kumar",
    "age": 27,
    "department": "IT",
    "city": "Chennai",
    "salary": 50000,
    "email": "kumar@gmail.com"
}
```

### Full Update – PUT

```json
{
    "name": "Kumar Raj",
    "age": 28,
    "department": "IT",
    "city": "Bangalore",
    "salary": 60000,
    "email": "kumar@gmail.com"
}
```

### Partial Update – PATCH

```json
{
    "salary": 65000
}
```

### Bulk Create – POST

```json
[
    {
        "name": "Ravi",
        "age": 25,
        "department": "IT",
        "city": "Chennai",
        "salary": 40000,
        "email": "ravi@gmail.com"
    },
    {
        "name": "Meena",
        "age": 29,
        "department": "HR",
        "city": "Bangalore",
        "salary": 55000,
        "email": "meena@gmail.com"
    }
]
```

---

## 13. HTTP Methods

| Method | Purpose |
|---|---|
| GET | Retrieve information |
| POST | Create a resource |
| PUT | Completely update a resource |
| PATCH | Partially update a resource |
| DELETE | Delete a resource |
| HEAD | Retrieve headers without a response body |
| OPTIONS | Discover supported methods |
| TRACE | Diagnostic method demonstration |

---

## 14. HTTP Status Codes

### 1xx – Informational

| Code | Meaning |
|---:|---|
| 100 | Continue |
| 101 | Switching Protocols |
| 102 | Processing |
| 103 | Early Hints |

### 2xx – Success

| Code | Meaning |
|---:|---|
| 200 | OK |
| 201 | Created |
| 202 | Accepted |
| 203 | Non-Authoritative Information |
| 204 | No Content |
| 205 | Reset Content |
| 206 | Partial Content |
| 207 | Multi-Status |
| 208 | Already Reported |
| 226 | IM Used |

### 3xx – Redirection

| Code | Meaning |
|---:|---|
| 300 | Multiple Choices |
| 301 | Moved Permanently |
| 302 | Found |
| 303 | See Other |
| 304 | Not Modified |
| 307 | Temporary Redirect |
| 308 | Permanent Redirect |

### 4xx – Client Errors

| Code | Meaning |
|---:|---|
| 400 | Bad Request |
| 401 | Unauthorized |
| 402 | Payment Required |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 406 | Not Acceptable |
| 407 | Proxy Authentication Required |
| 408 | Request Timeout |
| 409 | Conflict |
| 410 | Gone |
| 411 | Length Required |
| 412 | Precondition Failed |
| 413 | Content Too Large |
| 414 | URI Too Long |
| 415 | Unsupported Media Type |
| 416 | Range Not Satisfiable |
| 417 | Expectation Failed |
| 418 | I'm a Teapot |
| 421 | Misdirected Request |
| 422 | Unprocessable Content |
| 423 | Locked |
| 424 | Failed Dependency |
| 425 | Too Early |
| 426 | Upgrade Required |
| 428 | Precondition Required |
| 429 | Too Many Requests |
| 431 | Request Header Fields Too Large |
| 451 | Unavailable For Legal Reasons |

### 5xx – Server Errors

| Code | Meaning |
|---:|---|
| 500 | Internal Server Error |
| 501 | Not Implemented |
| 502 | Bad Gateway |
| 503 | Service Unavailable |
| 504 | Gateway Timeout |
| 505 | HTTP Version Not Supported |
| 506 | Variant Also Negotiates |
| 507 | Insufficient Storage |
| 508 | Loop Detected |
| 510 | Not Extended |
| 511 | Network Authentication Required |

**Note:** This is a reference list of HTTP status codes. Not every code is a meaningful response in this employee API. Some require specific HTTP semantics, headers or server support.

---

## 15. Exception Handling

### Common DRF Exceptions

| Exception | Purpose |
|---|---|
| APIException | Base exception |
| ValidationError | Invalid input |
| ParseError | Invalid request body |
| AuthenticationFailed | Authentication failure |
| NotAuthenticated | Authentication missing |
| PermissionDenied | Permission denied |
| NotFound | Resource not found |
| MethodNotAllowed | Unsupported HTTP method |
| NotAcceptable | Unsupported response format |
| UnsupportedMediaType | Unsupported content type |
| Throttled | Request rate limit exceeded |

### Custom Exception Scenarios

- Duplicate employee email
- Employee already exists
- Employee not found
- Invalid employee data
- Invalid salary
- Invalid age

Example:

```text
409 Conflict
```

---

## 16. Manual Validation Without Serializers

All validations are implemented manually using Python functions.

### Validation Scenarios

- Required fields
- Name validation
- Age validation
- Email validation
- Salary validation
- Department validation
- Duplicate email validation
- Employee existence
- PUT full update validation
- PATCH partial update validation
- Bulk creation validation

Example:

```python
from rest_framework.exceptions import ValidationError

def validate_email(email):

    if not email:
        raise ValidationError("Email is required")

    if "@" not in email:
        raise ValidationError("Invalid email address")
```

---

## 17. Response Types

| Response Type | Purpose |
|---|---|
| Response | DRF API response |
| JsonResponse | Django JSON response |
| HttpResponse | Standard HTTP response |
| StreamingHttpResponse | Stream response |
| FileResponse | Return file content |
| Redirect response | Redirect to another URL |

Also explore:

- Custom response headers
- Content types
- Empty responses
- Redirect status codes
- JSON responses

---

## 18. Negative Testing Scenarios

| Scenario | Expected status |
|---|---:|
| Employee not found | 404 |
| Missing required fields | 400 |
| Invalid email | 400 |
| Invalid age | 400 |
| Duplicate email | 409 |
| Unsupported HTTP method | 405 |
| Invalid JSON | 400 |
| Unsupported content type | 415 |
| Authentication missing, when enforced | 401 |
| Insufficient permissions, when enforced | 403 |

---




