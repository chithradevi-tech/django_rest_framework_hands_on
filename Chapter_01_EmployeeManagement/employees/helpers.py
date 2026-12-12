from rest_framework.exceptions import (
    ValidationError,
    NotFound
)

from .data_store import employees


# =====================================
# GET EMPLOYEE BY ID
# =====================================

def get_employee(pk):

    for employee in employees:

        if employee["id"] == pk:
            return employee

    raise NotFound("Employee not found.")


# =====================================
# CONVERT EMPLOYEE TO DICTIONARY
# =====================================

def employee_to_dict(employee):

    return dict(employee)


# =====================================
# VALIDATE EMAIL
# =====================================

def validate_email(email):

    if not isinstance(email, str):
        raise ValidationError("Invalid email.")

    if "@" not in email or "." not in email:
        raise ValidationError("Enter a valid email.")

    return email


# =====================================
# VALIDATE EMPLOYEE DATA
# =====================================

def validate_employee_data(data, partial=False, employee_id=None):

    allowed_fields = [
        "name",
        "age",
        "email",
        "department",
        "salary",
        "city",
        "experience",
        "is_active"
    ]

    required_fields = [
        "name",
        "age",
        "email",
        "department",
        "salary",
        "city",
        "experience"
    ]

    for field in data:

        if field not in allowed_fields:

            raise ValidationError({
                field: "Unknown employee field."
            })

    if not partial:

        for field in required_fields:

            if field not in data or data[field] in [None, ""]:

                raise ValidationError({
                    field: f"{field} is required."
                })

    if "name" in data:

        if not isinstance(data["name"], str):
            raise ValidationError("Name must be a string.")

        if len(data["name"].strip()) < 3:
            raise ValidationError("Name must contain at least 3 characters.")

    if "age" in data:

        try:
            data["age"] = int(data["age"])

        except (ValueError, TypeError):
            raise ValidationError("Age must be an integer.")

        if data["age"] < 18 or data["age"] > 65:
            raise ValidationError("Age must be between 18 and 65.")

    if "email" in data:

        validate_email(data["email"])

        for employee in employees:

            if (
                employee["email"] == data["email"]
                and employee["id"] != employee_id
            ):

                raise ValidationError({
                    "email": "Email already exists."
                })

    if "department" in data:

        if not isinstance(data["department"], str) or not data["department"].strip():
            raise ValidationError("Invalid department.")

    if "salary" in data:

        try:
            data["salary"] = float(data["salary"])

        except (ValueError, TypeError):
            raise ValidationError("Salary must be a number.")

        if data["salary"] < 0:
            raise ValidationError("Salary cannot be negative.")

    if "city" in data:

        if not isinstance(data["city"], str) or not data["city"].strip():
            raise ValidationError("Invalid city.")

    if "experience" in data:

        try:
            data["experience"] = int(data["experience"])

        except (ValueError, TypeError):
            raise ValidationError("Experience must be an integer.")

        if data["experience"] < 0:
            raise ValidationError("Experience cannot be negative.")

    if "is_active" in data:

        if not isinstance(data["is_active"], bool):
            raise ValidationError("is_active must be true or false.")

    return data


# =====================================
# MULTIPLE FIELD FILTERING
# =====================================

def filter_employees(query_params):

    result = employees.copy()

    name = query_params.get("name")
    department = query_params.get("department")
    city = query_params.get("city")

    min_age = query_params.get("min_age")
    max_age = query_params.get("max_age")

    min_salary = query_params.get("min_salary")
    max_salary = query_params.get("max_salary")

    min_experience = query_params.get("min_experience")
    is_active = query_params.get("is_active")

    # Name filter

    if name:
        result = [
            emp for emp in result
            if name.lower() in emp["name"].lower()
        ]

    # Department filter

    if department:
        result = [
            emp for emp in result
            if emp["department"].lower() == department.lower()
        ]

    # City filter

    if city:
        result = [
            emp for emp in result
            if emp["city"].lower() == city.lower()
        ]

    # Minimum age

    if min_age:

        try:
            min_age = int(min_age)

        except ValueError:
            raise ValidationError("min_age must be an integer.")

        result = [
            emp for emp in result
            if emp["age"] >= min_age
        ]

    # Maximum age

    if max_age:

        try:
            max_age = int(max_age)

        except ValueError:
            raise ValidationError("max_age must be an integer.")

        result = [
            emp for emp in result
            if emp["age"] <= max_age
        ]

    # Minimum salary

    if min_salary:

        try:
            min_salary = float(min_salary)

        except ValueError:
            raise ValidationError("min_salary must be a number.")

        result = [
            emp for emp in result
            if emp["salary"] >= min_salary
        ]

    # Maximum salary

    if max_salary:

        try:
            max_salary = float(max_salary)

        except ValueError:
            raise ValidationError("max_salary must be a number.")

        result = [
            emp for emp in result
            if emp["salary"] <= max_salary
        ]

    # Experience

    if min_experience:

        try:
            min_experience = int(min_experience)

        except ValueError:
            raise ValidationError("min_experience must be an integer.")

        result = [
            emp for emp in result
            if emp["experience"] >= min_experience
        ]

    # Active status

    if is_active is not None:

        if is_active.lower() not in ["true", "false"]:
            raise ValidationError("is_active must be true or false.")

        active_value = is_active.lower() == "true"

        result = [
            emp for emp in result
            if emp["is_active"] == active_value
        ]

    return result


# =====================================
# SORT EMPLOYEES
# =====================================

def sort_employees(result, sort_by, order):

    allowed_sort_fields = [
        "id",
        "name",
        "age",
        "salary",
        "experience",
        "department"
    ]

    if sort_by not in allowed_sort_fields:

        raise ValidationError({
            "sort_by": "Invalid sorting field."
        })

    if order not in ["asc", "desc"]:

        raise ValidationError({
            "order": "Order must be asc or desc."
        })

    return sorted(
        result,
        key=lambda emp: emp[sort_by],
        reverse=(order == "desc")
    )


# =====================================
# PAGINATION
# =====================================

def paginate_employees(result, page, limit):

    try:
        page = int(page)
        limit = int(limit)

    except (ValueError, TypeError):
        raise ValidationError("Page and limit must be integers.")

    if page < 1:
        raise ValidationError("Page must be at least 1.")

    if limit < 1 or limit > 100:
        raise ValidationError("Limit must be between 1 and 100.")

    total = len(result)

    start = (page - 1) * limit
    end = start + limit

    return {
        "total_records": total,
        "page": page,
        "limit": limit,
        "total_pages": (total + limit - 1) // limit,
        "results": result[start:end]
    }