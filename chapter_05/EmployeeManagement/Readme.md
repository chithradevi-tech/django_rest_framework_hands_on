# Chapter 05 – Employee Management API using ModelSerializer

## Technologies
- Python
- Django
- Django REST Framework
- MySQL
- Django ORM
- Postman

## Concepts Covered
- Django Models and ORM
- ModelSerializer
- ForeignKey, OneToOneField, ManyToManyField
- `fields = "__all__"`
- `read_only_fields` and `extra_kwargs`
- Field-level and object-level validation
- Custom `create()` and `update()`
- Nested serializers
- SerializerMethodField
- Function-Based Views (`@api_view`)
- Class-Based Views (`APIView`)
- CRUD, Search, Sorting and Pagination

## Installation

```bash
python -m pip install -r requirements.txt
```

## MySQL Database

Create the database:

```sql
CREATE DATABASE employee_management_db;
```

Update your MySQL username and password in `config/settings.py`.

## Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Base URL

```text
http://127.0.0.1:8000/api/
```

# Postman Testing Records

Select **Body → raw → JSON** for POST, PUT and PATCH requests.

## 1. Create Department

**POST** `/departments/`

```json
{
    "name": "IT",
    "description": "Information Technology Department"
}
```

Create another department:

```json
{
    "name": "HR",
    "description": "Human Resources Department"
}
```

## 2. Get All Departments

**GET** `/departments/`

## 3. Create Skills

**POST** `/skills/`

```json
{
    "name": "Python"
}
```

```json
{
    "name": "Django"
}
```

```json
{
    "name": "React"
}
```

```json
{
    "name": "SQL"
}
```

## 4. Get All Skills

**GET** `/skills/`

## 5. Create Employee

**POST** `/employees/`

```json
{
    "name": "Arun Kumar",
    "email": "arun@gmail.com",
    "phone": "9876543210",
    "age": 25,
    "salary": "35000.00",
    "gender": "Male",
    "joining_date": "2026-01-10",
    "is_active": true,
    "department_id": 1,
    "skill_ids": [1, 2]
}
```

Create another employee:

```json
{
    "name": "Priya Sharma",
    "email": "priya@gmail.com",
    "phone": "9876543211",
    "age": 27,
    "salary": "45000.00",
    "gender": "Female",
    "joining_date": "2026-02-15",
    "is_active": true,
    "department_id": 2,
    "skill_ids": [2, 3, 4]
}
```

## 6. Get All Employees

**GET** `/employees/`

## 7. Get Employee by ID

**GET** `/employees/1/`

## 8. Update Employee – PUT

**PUT** `/employees/1/`

```json
{
    "name": "Arun Kumar Updated",
    "email": "arun.updated@gmail.com",
    "phone": "9876543212",
    "age": 26,
    "salary": "40000.00",
    "gender": "Male",
    "joining_date": "2026-01-10",
    "is_active": true,
    "department_id": 1,
    "skill_ids": [1, 2, 3]
}
```

## 9. Partial Update Employee – PATCH

**PATCH** `/employees/1/`

```json
{
    "salary": "50000.00",
    "age": 28
}
```

To replace the employee's skills:

```json
{
    "skill_ids": [1, 3]
}
```

## 10. Delete Employee

**DELETE** `/employees/1/`

## 11. Search Employees

**GET** `/employees/search/?name=Arun`

Search by email:

**GET** `/employees/search/?email=gmail.com`

## 12. Sort Employees

Sort by salary:

**GET** `/employees/sort/?sort_by=salary`

Sort by name:

**GET** `/employees/sort/?sort_by=name`

Sort by joining date:

**GET** `/employees/sort/?sort_by=joining_date`

## 13. Employee Pagination

**GET** `/employees/pagination/?page=1&page_size=5`

Next page:

**GET** `/employees/pagination/?page=2&page_size=5`

## 14. Create Employee Profile

**POST** `/employees/1/profile/`

```json
{
    "address": "Anna Nagar",
    "city": "Chennai",
    "state": "Tamil Nadu",
    "pincode": "600040"
}
```

## 15. Get Employee Profile

**GET** `/employees/1/profile/`

## 16. Update Employee Profile – PUT

**PUT** `/employees/1/profile/`

```json
{
    "address": "Velachery",
    "city": "Chennai",
    "state": "Tamil Nadu",
    "pincode": "600042"
}
```

## 17. Partial Update Employee Profile – PATCH

**PATCH** `/employees/1/profile/`

```json
{
    "city": "Coimbatore",
    "pincode": "641001"
}
```

## 18. Delete Employee Profile

**DELETE** `/employees/1/profile/`

## 19. Test Class-Based Views

Create employee:

**POST** `/class-employees/`

Use the same JSON as the employee creation example.

Get all employees:

**GET** `/class-employees/`

Get employee by ID:

**GET** `/class-employees/1/`

Update employee:

**PUT** `/class-employees/1/`

Partial update:

**PATCH** `/class-employees/1/`

Delete employee:

**DELETE** `/class-employees/1/`

# Important Notes

1. Create Departments and Skills before creating Employees.
2. Use the actual generated Department IDs and Skill IDs in employee requests. The sample assumes IDs start at 1.
3. Create the Employee before creating the Employee Profile.
4. Each Employee can have only one EmployeeProfile.
5. Use `PUT` for full updates and `PATCH` for partial updates.
6. `skill_ids` is optional. If omitted in a PATCH request, existing skills are preserved. Sending an empty list removes all skills.
7. Department and Skill names must be unique.
8. Employee email must be unique.
9. Pincode must contain exactly six digits.
10. The project uses ModelSerializer, not normal Serializer.

## Chapter 04 vs Chapter 05

| Chapter 04 | Chapter 05 |
|---|---|
| `serializers.Serializer` | `serializers.ModelSerializer` |
| Manually define fields | Generate fields from models |
| Manually integrate ORM | Automatic model integration |
| More code | Less code |
| Custom create/update commonly needed | Default create/update available |

**Chapter 05 Goal:** Build an Employee Management REST API using Django Models and DRF ModelSerializer, and test all operations using Postman.