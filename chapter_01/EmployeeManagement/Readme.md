# Employee Management API – Chapter 01

## API Testing Documentation

This project demonstrates different ways to build REST APIs using Django REST Framework (DRF).

**Concepts Covered:**

1. Function-Based Views (FBV)
2. Class-Based Views (CBV) – APIView
3. Mixins
4. Generic Views
5. ViewSets
6. Types of ViewSets
7. Routers

**Important:** This chapter uses an in-memory Python list (`data_store.py`) to store employee records. It does not use Django Models, ORM, Serializers, or a database.

---

## 1. Project Setup

### Start Django Development Server

```bash
python manage.py runserver
```

**Base URL:**

```text
http://127.0.0.1:8000/
```

**API Base URL:**

```text
http://127.0.0.1:8000/api/
```

---

# 2. API Endpoints – Function-Based Views (FBV)

FBV uses Python functions to handle HTTP requests.

| Operation | Method | URL |
|---|---|---|
| Get All Employees | GET | `/api/fbv/employees/` |
| Get Employee by ID | GET | `/api/fbv/employees/1/` |
| Create Employee | POST | `/api/fbv/employees/create/` |
| Update Employee | PUT | `/api/fbv/employees/1/update/` |
| Delete Employee | DELETE | `/api/fbv/employees/1/delete/` |

# 3. API Endpoints – Class-Based Views (CBV)

CBV uses DRF's `APIView` class. HTTP methods are implemented using methods such as `get()`, `post()`, `put()`, `patch()`, and `delete()`.

| Operation | Method | URL |
|---|---|---|
| Get All Employees | GET | `/api/cbv/employees/` |
| Get Employee by ID | GET | `/api/cbv/employees/1/` |
| Create Employee | POST | `/api/cbv/employees/create/` |
| Update Employee | PUT | `/api/cbv/employees/1/update/` |
| Delete Employee | DELETE | `/api/cbv/employees/1/delete/` |

# 4. API Endpoints – Mixins

Mixins provide reusable functionality that can be combined with API view classes.

| Operation | Method | URL |
|---|---|---|
| Get All Employees | GET | `/api/mixins/employees/` |
| Get Employee by ID | GET | `/api/mixins/employees/1/` |
| Create Employee | POST | `/api/mixins/employees/create/` |
| Update Employee | PUT | `/api/mixins/employees/1/update/` |
| Delete Employee | DELETE | `/api/mixins/employees/1/delete/` |

# 5. API Endpoints – Generic Views

Generic Views provide ready-made API view classes for common operations.

| Operation | Method | URL |
|---|---|---|
| Get All Employees | GET | `/api/generic/employees/` |
| Get Employee by ID | GET | `/api/generic/employees/1/` |
| Create Employee | POST | `/api/generic/employees/create/` |
| Update Employee | PUT | `/api/generic/employees/1/update/` |
| Delete Employee | DELETE | `/api/generic/employees/1/delete/` |

# 6. API Endpoints – ViewSets

ViewSets group multiple API operations into a single class.

We use DRF's `DefaultRouter` to automatically generate API URLs.

| Operation | Method | URL |
|---|---|---|
| Get All Employees | GET | `/api/viewset/employees/` |
| Get Employee by ID | GET | `/api/viewset/employees/1/` |
| Create Employee | POST | `/api/viewset/employees/` |
| Update Employee | PUT | `/api/viewset/employees/1/` |
| Partial Update Employee | PATCH | `/api/viewset/employees/1/` |
| Delete Employee | DELETE | `/api/viewset/employees/1/` |

Notice that ViewSets use the same collection URL for GET and POST, and the same detail URL for GET, PUT, PATCH, and DELETE.

# 7. Types of ViewSets

DRF provides four commonly used types of ViewSets.

| ViewSet | Purpose |
|---|---|
| ViewSet | Manually implement actions |
| GenericViewSet | Provides GenericAPIView functionality with ViewSet routing |
| ModelViewSet | Provides standard CRUD actions through built-in mixins |
| ReadOnlyModelViewSet | Provides only GET operations through built-in read actions |

### 7.1 ViewSet

Manually implement the actions:

- `list()` – Get all employees.
- `retrieve()` – Get employee by ID.
- `create()` – Create employee.
- `update()` – Update employee.
- `partial_update()` – Partially update employee.
- `destroy()` – Delete employee.

**Testing URLs:**

```text
GET     /api/viewset/employees/
GET     /api/viewset/employees/1/
POST    /api/viewset/employees/
PUT     /api/viewset/employees/1/
PATCH   /api/viewset/employees/1/
DELETE  /api/viewset/employees/1/
```

### 7.2 GenericViewSet

Provides GenericAPIView functionality and ViewSet routing.

It can be combined with mixins to provide selected actions.

In this Chapter 01 implementation, we manually implement actions using `data_store.py`, without queryset or serializer functionality.

**Testing URLs:**

```text
GET     /api/generic-viewset/employees/
GET     /api/generic-viewset/employees/1/
POST    /api/generic-viewset/employees/
PUT     /api/generic-viewset/employees/1/
DELETE  /api/generic-viewset/employees/1/
```

### 7.3 ModelViewSet

Normally provides all standard CRUD actions through built-in mixins.

In this chapter, we override the actions manually to work with `data_store.py` instead of a Django Model.

**Testing URLs:**

```text
GET     /api/model-viewset/employees/
GET     /api/model-viewset/employees/1/
POST    /api/model-viewset/employees/
PUT     /api/model-viewset/employees/1/
PATCH   /api/model-viewset/employees/1/
DELETE  /api/model-viewset/employees/1/
```

### 7.4 ReadOnlyModelViewSet

Provides only two actions:

- `list()` – Get all employees.
- `retrieve()` – Get employee by ID.

**Testing URLs:**

```text
GET     /api/readonly-viewset/employees/
GET     /api/readonly-viewset/employees/1/
```

POST, PUT, PATCH, and DELETE are not available.

---

# 8. Common API Testing Examples

The following request bodies can be used to test FBV, CBV, Mixins, Generic Views, and ViewSets.

## POST – Create Employee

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

Example URLs:

```text
/api/fbv/employees/create/
/api/cbv/employees/create/
/api/mixins/employees/create/
/api/generic/employees/create/
/api/viewset/employees/
/api/generic-viewset/employees/
/api/model-viewset/employees/
```

## PUT – Update Employee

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

Example URLs:

```text
/api/fbv/employees/1/update/
/api/cbv/employees/1/update/
/api/mixins/employees/1/update/
/api/generic/employees/1/update/
/api/viewset/employees/1/
/api/generic-viewset/employees/1/
/api/model-viewset/employees/1/
```

## PATCH – Partially Update Employee

**Method:** PATCH

**Request Body:**

```json
{
    "department": "Finance"
}
```

**Expected Status Code:** `200 OK`

Example URLs:

```text
/api/viewset/employees/1/
/api/model-viewset/employees/1/
```

PATCH is available only where the corresponding action is implemented and routed in this chapter.

## GET – Get All Employees

**Method:** GET

**Expected Status Code:** `200 OK`

Example URLs:

```text
/api/fbv/employees/
/api/cbv/employees/
/api/mixins/employees/
/api/generic/employees/
/api/viewset/employees/
/api/generic-viewset/employees/
/api/model-viewset/employees/
/api/readonly-viewset/employees/
```

## GET – Get Employee by ID

**Method:** GET

**Expected Status Code:** `200 OK`

**If Employee Does Not Exist:** `404 Not Found`

Example URLs:

```text
/api/fbv/employees/1/
/api/cbv/employees/1/
/api/mixins/employees/1/
/api/generic/employees/1/
/api/viewset/employees/1/
/api/generic-viewset/employees/1/
/api/model-viewset/employees/1/
/api/readonly-viewset/employees/1/
```

## DELETE – Delete Employee

**Method:** DELETE

**Expected Response:**

```json
{
    "message": "Employee deleted successfully"
}
```

**Expected Status Code:** `200 OK`

Example URLs:

```text
/api/fbv/employees/1/delete/
/api/cbv/employees/1/delete/
/api/mixins/employees/1/delete/
/api/generic/employees/1/delete/
/api/viewset/employees/1/
/api/generic-viewset/employees/1/
/api/model-viewset/employees/1/
```

---

# 9. HTTP Status Codes Used

| Status Code | Description |
|---|---|
| 200 OK | Request completed successfully |
| 201 Created | Employee created successfully |
| 400 Bad Request | Invalid input or missing required fields |
| 404 Not Found | Employee does not exist |
| 405 Method Not Allowed | HTTP method is not supported by the endpoint |

# 10. Learning Roadmap – Django REST Framework

Follow this learning sequence:

| No. | Topic | What You Learn |
|---|---|---|
| 1 | Function-Based Views (FBV) | Basic CRUD API implementation |
| 2 | Class-Based Views (APIView) | HTTP methods: get, post, put, patch, delete |
| 3 | Mixins | Reusable API operations |
| 4 | Generic Views | Ready-made API view classes |
| 5 | ViewSets | Group multiple API actions in one class |
| 6 | Types of ViewSets | ViewSet, GenericViewSet, ModelViewSet, ReadOnlyModelViewSet |
| 7 | Routers | Automatically generate API URLs |

# 11. Complete Comparison – FBV vs APIView vs Mixins vs Generic Views vs ViewSets

| Feature | FBV | APIView | Mixins | Generic Views | ViewSets |
|---|---|---|---|---|---|
| Structure | Function | Class | Classes combined with API views | Class | Class |
| CRUD implementation | Manual | Manual | Reusable action methods | Ready-made generic classes | Depends on ViewSet type |
| Inheritance | No view-class inheritance | Yes | Yes | Yes | Yes |
| HTTP method handling | Decorator and function | HTTP method methods | Combined with API view methods | Built-in HTTP method handlers | Action methods |
| Automatic routing | No | No | No | No | With Routers |
| Code reuse | Helpers and decorators | Inheritance and helpers | Reusable mixins | Generic classes | Actions and inheritance |
| Best suited for | Simple APIs | Custom APIs | Custom combinations | Standard API operations | Grouping resource operations |

### Important Differences

**FBV:**
- Uses Python functions.
- Uses `@api_view()` to define supported HTTP methods.
- Good for simple APIs.

**APIView:**
- Uses a class.
- Implements HTTP methods such as `get()`, `post()`, `put()`, `patch()`, and `delete()`.
- Good for custom API logic.

**Mixins:**
- Provide reusable action methods.
- Examples: `ListModelMixin`, `CreateModelMixin`, `RetrieveModelMixin`, `UpdateModelMixin`, `DestroyModelMixin`.
- Usually combined with `GenericAPIView`.

**Generic Views:**
- Provide ready-made classes for common API operations.
- Examples: `ListAPIView`, `CreateAPIView`, `RetrieveAPIView`, `UpdateAPIView`, `DestroyAPIView`, `ListCreateAPIView`.
- Reduce repetitive code.

**ViewSets:**
- Group related API actions into a single class.
- Use actions such as `list()`, `retrieve()`, `create()`, `update()`, and `destroy()`.
- Routers automatically generate URL patterns.

---


