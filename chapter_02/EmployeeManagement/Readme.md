# Employee Management API – Testing Guide

## 1. Start the Django Server

Activate your virtual environment:

```bash
venv\Scripts\activate
```

Start the development server:

```bash
python manage.py runserver
```

**Base URL:**

```text
http://127.0.0.1:8000/api/
```

Open Postman to test the APIs.

---

## 2. Employee API Endpoints

Use the following endpoints to test each DRF implementation.

| DRF Approach | List / Create Endpoint | Detail Endpoint |
|---|---|---|
| Function-Based Views (FBV) | `/api/fbv/employees/` | `/api/fbv/employees/1/` |
| Class-Based Views (CBV) | `/api/cbv/employees/` | `/api/cbv/employees/1/` |
| Mixins | `/api/mixins/employees/` | `/api/mixins/employees/1/` |
| Generic Views | `/api/generic/employees/` | `/api/generic/employees/1/` |
| ViewSet | `/api/viewset/employees/` | `/api/viewset/employees/1/` |
| GenericViewSet | `/api/generic-viewset/employees/` | `/api/generic-viewset/employees/1/` |
| ModelViewSet | `/api/model-viewset/employees/` | `/api/model-viewset/employees/1/` |
| ReadOnlyModelViewSet | `/api/readonly-viewset/employees/` | `/api/readonly-viewset/employees/1/` |

**Note:** These paths must match the URL patterns and router registrations in your project.

---

## 3. Sample Employee Request Body

Use this JSON body for employee creation.

**Method:** POST

**Body → raw → JSON**

```json
{
    "name": "Arun Kumar",
    "email": "arun@example.com",
    "phone": "9876543210",
    "age": 25,
    "salary": "45000.00",
    "gender": "Male",
    "joining_date": "2026-12-19",
    "is_active": true,
    "department_id": 1,
    "skill_ids": [1, 3, 5]
}
```

Expected result:

- Status: `201 Created`
- Employee record should be created.
- Response should contain employee details, including department and skills.

---

## 4. Function-Based Views (FBV) Testing

**Endpoint:** `/api/fbv/employees/`

| Test | Method | URL | Expected Status |
|---|---|---|---|
| Get all employees | GET | `/api/fbv/employees/` | 200 |
| Create employee | POST | `/api/fbv/employees/` | 201 |
| Get employee by ID | GET | `/api/fbv/employees/1/` | 200 |
| Update employee | PUT | `/api/fbv/employees/1/` | 200 |
| Partially update employee | PATCH | `/api/fbv/employees/1/` | 200 |
| Delete employee | DELETE | `/api/fbv/employees/1/` | 204 |

### Test sequence

1. Send GET to check the employee list.
2. Send POST with the sample JSON.
3. Send GET to retrieve the created employee.
4. Send PUT with all required employee fields to update the employee.
5. Send PATCH with only the fields you want to change.
6. Send DELETE to remove the employee.
7. Send GET again to verify deletion.

---

## 5. Class-Based Views (CBV) Testing

**Endpoint:** `/api/cbv/employees/`

| Test | Method | URL | Expected Status |
|---|---|---|---|
| Get all employees | GET | `/api/cbv/employees/` | 200 |
| Create employee | POST | `/api/cbv/employees/` | 201 |
| Get employee by ID | GET | `/api/cbv/employees/1/` | 200 |
| Update employee | PUT | `/api/cbv/employees/1/` | 200 |
| Partially update employee | PATCH | `/api/cbv/employees/1/` | 200 |
| Delete employee | DELETE | `/api/cbv/employees/1/` | 204 |

Repeat the same testing sequence used for FBV.

---

## 6. DRF Mixins Testing

**Endpoint:** `/api/mixins/employees/`

| Test | Method | URL | Expected Status |
|---|---|---|---|
| List employees | GET | `/api/mixins/employees/` | 200 |
| Create employee | POST | `/api/mixins/employees/` | 201 |
| Retrieve employee | GET | `/api/mixins/employees/1/` | 200 |
| Update employee | PUT | `/api/mixins/employees/1/` | 200 |
| Partial update | PATCH | `/api/mixins/employees/1/` | 200 |
| Delete employee | DELETE | `/api/mixins/employees/1/` | 204 |

### Mixins covered

- ListModelMixin
- CreateModelMixin
- RetrieveModelMixin
- UpdateModelMixin
- DestroyModelMixin

Test each operation and verify the response.

---

## 7. Generic Views Testing

**Endpoint:** `/api/generic/employees/`

| Test | Method | URL | Expected Status |
|---|---|---|---|
| List employees | GET | `/api/generic/employees/` | 200 |
| Create employee | POST | `/api/generic/employees/` | 201 |
| Retrieve employee | GET | `/api/generic/employees/1/` | 200 |
| Update employee | PUT | `/api/generic/employees/1/` | 200 |
| Partial update | PATCH | `/api/generic/employees/1/` | 200 |
| Delete employee | DELETE | `/api/generic/employees/1/` | 204 |

### Generic Views covered

- ListAPIView
- CreateAPIView
- ListCreateAPIView
- RetrieveAPIView
- UpdateAPIView
- DestroyAPIView
- RetrieveUpdateAPIView
- RetrieveDestroyAPIView
- RetrieveUpdateDestroyAPIView

---

## 8. ViewSet Testing

**Endpoint:** `/api/viewset/employees/`

| Test | Method | URL | Expected Status |
|---|---|---|---|
| List employees | GET | `/api/viewset/employees/` | 200 |
| Create employee | POST | `/api/viewset/employees/` | 201 |
| Retrieve employee | GET | `/api/viewset/employees/1/` | 200 |
| Update employee | PUT | `/api/viewset/employees/1/` | 200 |
| Partial update | PATCH | `/api/viewset/employees/1/` | 200 |
| Delete employee | DELETE | `/api/viewset/employees/1/` | 204 |

### ViewSet actions covered

- `list()`
- `create()`
- `retrieve()`
- `update()`
- `partial_update()`
- `destroy()`

---

## 9. GenericViewSet Testing

**Endpoint:** `/api/generic-viewset/employees/`

| Test | Method | URL | Expected Status |
|---|---|---|---|
| List employees | GET | `/api/generic-viewset/employees/` | 200 |
| Create employee | POST | `/api/generic-viewset/employees/` | 201 |
| Retrieve employee | GET | `/api/generic-viewset/employees/1/` | 200 |
| Update employee | PUT | `/api/generic-viewset/employees/1/` | 200 |
| Partial update | PATCH | `/api/generic-viewset/employees/1/` | 200 |
| Delete employee | DELETE | `/api/generic-viewset/employees/1/` | 204 |

Verify that all manually implemented actions work correctly.

---

## 10. ModelViewSet Testing

**Endpoint:** `/api/model-viewset/employees/`

| Test | Method | URL | Expected Status |
|---|---|---|---|
| List employees | GET | `/api/model-viewset/employees/` | 200 |
| Create employee | POST | `/api/model-viewset/employees/` | 201 |
| Retrieve employee | GET | `/api/model-viewset/employees/1/` | 200 |
| Update employee | PUT | `/api/model-viewset/employees/1/` | 200 |
| Partial update | PATCH | `/api/model-viewset/employees/1/` | 200 |
| Delete employee | DELETE | `/api/model-viewset/employees/1/` | 204 |

Verify all six CRUD operations.

**Important:** This project customizes ModelViewSet to work with an in-memory Python list. It does not use the normal database-backed ModelViewSet implementation.

---

## 11. ReadOnlyModelViewSet Testing

**Endpoint:** `/api/readonly-viewset/employees/`

| Test | Method | URL | Expected Status |
|---|---|---|---|
| List employees | GET | `/api/readonly-viewset/employees/` | 200 |
| Retrieve employee | GET | `/api/readonly-viewset/employees/1/` | 200 |
| Try creating employee | POST | `/api/readonly-viewset/employees/` | 405 |
| Try updating employee | PUT | `/api/readonly-viewset/employees/1/` | 405 |
| Try partial update | PATCH | `/api/readonly-viewset/employees/1/` | 405 |
| Try deleting employee | DELETE | `/api/readonly-viewset/employees/1/` | 405 |

**Expected behavior:** Only GET operations should be allowed. Write operations should return `405 Method Not Allowed`.

---

## 12. Employee Validation Testing

Test the following invalid inputs using the POST endpoint.

| Test Case | Sample Input | Expected Result |
|---|---|---|
| Name too short | `"name": "AB"` | 400 Bad Request |
| Invalid email | `"email": "arun123"` | 400 Bad Request |
| Duplicate email | Existing employee email | 400 Bad Request |
| Age below minimum | `"age": 17` | 400 Bad Request |
| Age above maximum | `"age": 61` | 400 Bad Request |
| Invalid salary | `"salary": "500"` | 400 Bad Request |
| Invalid department | `"department_id": 99` | 400 Bad Request |
| Invalid skill | `"skill_ids": [99]` | 400 Bad Request |
| Invalid gender | `"gender": "Unknown"` | 400 Bad Request |
| Missing required field | Remove `name` | 400 Bad Request |

The expected validation responses should contain field-specific error messages.

---

## 13. Employee Update Testing

### PUT – Full Update

**Method:** PUT

**URL:**

```text
http://127.0.0.1:8000/api/fbv/employees/1/
```

Send all required employee fields.

```json
{
    "name": "Arun Kumar Updated",
    "email": "arun.updated@example.com",
    "phone": "9876543210",
    "age": 28,
    "salary": "55000.00",
    "gender": "Male",
    "joining_date": "2026-12-19",
    "is_active": true,
    "department_id": 2,
    "skill_ids": [2, 4]
}
```

### PATCH – Partial Update

**Method:** PATCH

**URL:**

```text
http://127.0.0.1:8000/api/fbv/employees/1/
```

Send only the fields that need updating.

```json
{
    "salary": "60000.00",
    "is_active": false
}
```

Expected result: Only the specified fields should be updated. Other employee details should remain unchanged.

---

## 14. Department and Skill API Testing

If your project includes department and skill endpoints, test them separately.

### Departments

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/departments/` | List departments |
| POST | `/api/departments/` | Create department |

Sample POST body:

```json
{
    "name": "Operations",
    "description": "Operations Department"
}
```

### Skills

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/skills/` | List skills |
| POST | `/api/skills/` | Create skill |

Sample POST body:

```json
{
    "name": "Java"
}
```

Use the actual department and skill URL patterns configured in your `urls.py`.

---

