# API Testing URLs – Chapter 01

Start the Django development server:

```bash
python manage.py runserver
```

**Base URL:** `http://127.0.0.1:8000/`

## API Endpoints

| Operation | Method | URL |
|---|---|---|
| Get All Employees | GET | `/api/employees/` |
| Get Employee by ID | GET | `/api/employees/1/` |
| Create Employee | POST | `/api/employees/create/` |
| Update Employee | PUT | `/api/employees/1/update/` |
| Delete Employee | DELETE | `/api/employees/1/delete/` |

## POST – Create Employee

**URL:** `/api/employees/create/`

**Method:** POST

**Request Body:**

```json
{
    "name": "Ravi",
    "age": 27,
    "department": "Development"
}
```

## PUT – Update Employee

**URL:** `/api/employees/1/update/`

**Method:** PUT

**Request Body:**

```json
{
    "name": "Arun Kumar",
    "age": 26,
    "department": "Development"
}
```
