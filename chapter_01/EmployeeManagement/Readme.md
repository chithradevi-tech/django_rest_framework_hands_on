# API Testing URLs – Chapter 01

## Start Django Development Server

```bash
python manage.py runserver
```

**Base URL:** `http://127.0.0.1:8000/`

## API Endpoints – Function-Based Views (FBV)

| Operation | Method | URL |
|---|---|---|
| Get All Employees | GET | `/api/fbv/employees/` |
| Get Employee by ID | GET | `/api/fbv/employees/1/` |
| Create Employee | POST | `/api/fbv/employees/create/` |
| Update Employee | PUT | `/api/fbv/employees/1/update/` |
| Delete Employee | DELETE | `/api/fbv/employees/1/delete/` |

## API Endpoints – Class-Based Views (CBV)

| Operation | Method | URL |
|---|---|---|
| Get All Employees | GET | `/api/cbv/employees/` |
| Get Employee by ID | GET | `/api/cbv/employees/1/` |
| Create Employee | POST | `/api/cbv/employees/create/` |
| Update Employee | PUT | `/api/cbv/employees/1/update/` |
| Delete Employee | DELETE | `/api/cbv/employees/1/delete/` |

---

## POST – Create Employee

**FBV URL:** `/api/fbv/employees/create/`

**CBV URL:** `/api/cbv/employees/create/`

**Method:** POST

**Request Body:**

```json
{
    "name": "Ravi",
    "age": 27,
    "department": "Development"
}
```

**Expected Status Code:** `201 Created`

## PUT – Update Employee

**FBV URL:** `/api/fbv/employees/1/update/`

**CBV URL:** `/api/cbv/employees/1/update/`

**Method:** PUT

**Request Body:**

```json
{
    "name": "Arun Kumar",
    "age": 26,
    "department": "Development"
}
```

**Expected Status Code:** `200 OK`

## GET – Get All Employees

**FBV URL:** `/api/fbv/employees/`

**CBV URL:** `/api/cbv/employees/`

**Method:** GET

**Expected Status Code:** `200 OK`

## GET – Get Employee by ID

**FBV URL:** `/api/fbv/employees/1/`

**CBV URL:** `/api/cbv/employees/1/`

**Method:** GET

**Expected Status Code:** `200 OK`

**If Employee Does Not Exist:** `404 Not Found`

## DELETE – Delete Employee

**FBV URL:** `/api/fbv/employees/1/delete/`

**CBV URL:** `/api/cbv/employees/1/delete/`

**Method:** DELETE

**Expected Response:**

```json
{
    "message": "Employee deleted successfully"
}
```

**Expected Status Code:** `200 OK`

---



