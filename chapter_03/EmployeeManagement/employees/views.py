from datetime import date
from decimal import Decimal, InvalidOperation

from django.core.paginator import Paginator
from django.db import IntegrityError
from django.db.models import Q
from django.shortcuts import get_object_or_404

from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import (
    Department,
    Skill,
    Employee,
    EmployeeProfile
)


# =====================================================
# COMMON HELPER FUNCTIONS
# =====================================================

def employee_to_dict(employee):

    return {
        "id": employee.id,
        "name": employee.name,
        "email": employee.email,
        "phone": employee.phone,
        "age": employee.age,
        "salary": str(employee.salary),
        "gender": employee.gender,
        "joining_date": employee.joining_date.isoformat(),
        "is_active": employee.is_active,

        "department": {
            "id": employee.department.id,
            "name": employee.department.name,
        },

        "skills": [
            {
                "id": skill.id,
                "name": skill.name,
            }
            for skill in employee.skills.all()
        ],

        "created_at": employee.created_at.isoformat(),
        "updated_at": employee.updated_at.isoformat(),
    }


def validate_employee_data(data, employee=None, partial=False):

    errors = {}

    allowed_fields = {
        "name",
        "email",
        "phone",
        "age",
        "salary",
        "gender",
        "joining_date",
        "is_active",
        "department_id",
        "skill_ids",
    }

    required_fields = {
        "name",
        "email",
        "age",
        "salary",
        "gender",
        "joining_date",
        "department_id",
    }

    for field in data.keys():

        if field not in allowed_fields:
            errors[field] = "Unknown field."


    if not partial:

        for field in required_fields:

            if field not in data:
                errors[field] = "This field is required."


    cleaned_data = {}


    # NAME VALIDATION

    if "name" in data:

        name = data["name"]

        if not isinstance(name, str) or not name.strip():
            errors["name"] = "Name cannot be empty."

        else:
            cleaned_data["name"] = name.strip()


    # EMAIL VALIDATION

    if "email" in data:

        email = data["email"]

        if not isinstance(email, str) or "@" not in email:
            errors["email"] = "Enter a valid email address."

        else:

            email = email.strip().lower()

            existing = Employee.objects.filter(
                email=email
            )

            if employee:
                existing = existing.exclude(id=employee.id)

            if existing.exists():
                errors["email"] = "Email already exists."

            cleaned_data["email"] = email


    # PHONE VALIDATION

    if "phone" in data:

        phone = data["phone"]

        if not isinstance(phone, str):
            errors["phone"] = "Phone must be a string."

        elif len(phone) > 15:
            errors["phone"] = "Phone cannot exceed 15 characters."

        else:
            cleaned_data["phone"] = phone


    # AGE VALIDATION

    if "age" in data:

        try:

            age = int(data["age"])

            if age <= 0 or age > 120:
                errors["age"] = "Age must be between 1 and 120."

            else:
                cleaned_data["age"] = age

        except (ValueError, TypeError):
            errors["age"] = "Age must be a valid integer."


    # SALARY VALIDATION

    if "salary" in data:

        try:

            salary = Decimal(str(data["salary"]))

            if not salary.is_finite() or salary < 0:
                errors["salary"] = "Salary must be a non-negative number."

            elif salary > Decimal("99999999.99"):
                errors["salary"] = "Salary exceeds the allowed maximum."

            else:
                cleaned_data["salary"] = salary

        except (InvalidOperation, ValueError, TypeError):
            errors["salary"] = "Enter a valid salary."


    # GENDER VALIDATION

    if "gender" in data:

        gender = data["gender"]

        allowed_genders = ["Male", "Female", "Other"]

        if gender not in allowed_genders:
            errors["gender"] = "Gender must be Male, Female, or Other."

        else:
            cleaned_data["gender"] = gender


    # JOINING DATE VALIDATION

    if "joining_date" in data:

        try:

            joining_date = date.fromisoformat(
                data["joining_date"]
            )

            cleaned_data["joining_date"] = joining_date

        except (ValueError, TypeError):
            errors["joining_date"] = "Use YYYY-MM-DD format."


    # ACTIVE STATUS VALIDATION

    if "is_active" in data:

        is_active = data["is_active"]

        if not isinstance(is_active, bool):
            errors["is_active"] = "Must be true or false."

        else:
            cleaned_data["is_active"] = is_active


    # DEPARTMENT VALIDATION

    if "department_id" in data:

        try:

            department_id = int(data["department_id"])

            department = Department.objects.get(
                id=department_id
            )

            cleaned_data["department"] = department

        except (ValueError, TypeError, Department.DoesNotExist):
            errors["department_id"] = "Invalid department ID."


    # SKILLS VALIDATION

    if "skill_ids" in data:

        skill_ids = data["skill_ids"]

        if not isinstance(skill_ids, list):

            errors["skill_ids"] = "Skills must be a list."

        else:

            if any(
                isinstance(item, bool) or not isinstance(item, int)
                for item in skill_ids
            ):
                errors["skill_ids"] = "Skill IDs must be integers."

            elif len(skill_ids) != len(set(skill_ids)):
                errors["skill_ids"] = "Duplicate skill IDs are not allowed."

            else:

                skills = Skill.objects.filter(
                    id__in=skill_ids
                )

                if skills.count() != len(skill_ids):
                    errors["skill_ids"] = "One or more skill IDs are invalid."

                else:
                    cleaned_data["skills"] = list(skills)


    if errors:
        return None, errors

    return cleaned_data, None


def save_employee(data, employee=None):

    cleaned_data, errors = validate_employee_data(
        data,
        employee=employee,
        partial=(employee is not None)
    )

    if errors:
        return None, errors

    if employee is None:
        employee = Employee()

    for field, value in cleaned_data.items():

        if field == "skills":
            continue

        setattr(employee, field, value)

    try:

        employee.save()

        if "skills" in cleaned_data:
            employee.skills.set(cleaned_data["skills"])

    except IntegrityError:
        return None, {
            "error": "Database constraint failed. Check unique fields and relationships."
        }

    return employee, None


# =====================================================
# 1. DEPARTMENT API - FUNCTION BASED VIEW
# =====================================================

@api_view(["GET", "POST"])
def department_list(request):

    if request.method == "GET":

        departments = Department.objects.all()

        data = [
            {
                "id": department.id,
                "name": department.name,
                "description": department.description,
            }
            for department in departments
        ]

        return Response(data, status=status.HTTP_200_OK)


    if request.method == "POST":

        name = request.data.get("name")
        description = request.data.get("description", "")

        if not isinstance(name, str) or not name.strip():

            return Response(
                {"error": "Department name is required."},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:

            department = Department.objects.create(
                name=name.strip(),
                description=description
            )

        except IntegrityError:

            return Response(
                {"error": "Department already exists."},
                status=status.HTTP_409_CONFLICT
            )

        return Response(
            {
                "message": "Department created successfully.",
                "id": department.id,
                "name": department.name,
            },
            status=status.HTTP_201_CREATED
        )


# =====================================================
# 2. SKILL API - FUNCTION BASED VIEW
# =====================================================

@api_view(["GET", "POST"])
def skill_list(request):

    if request.method == "GET":

        skills = Skill.objects.all()

        data = [
            {
                "id": skill.id,
                "name": skill.name,
            }
            for skill in skills
        ]

        return Response(data, status=status.HTTP_200_OK)


    if request.method == "POST":

        name = request.data.get("name")

        if not isinstance(name, str) or not name.strip():

            return Response(
                {"error": "Skill name is required."},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:

            skill = Skill.objects.create(
                name=name.strip()
            )

        except IntegrityError:

            return Response(
                {"error": "Skill already exists."},
                status=status.HTTP_409_CONFLICT
            )

        return Response(
            {
                "message": "Skill created successfully.",
                "id": skill.id,
                "name": skill.name,
            },
            status=status.HTTP_201_CREATED
        )


# =====================================================
# 3. EMPLOYEE CRUD - FUNCTION BASED VIEW
# =====================================================

@api_view(["GET", "POST"])
def employee_list(request):

    # GET - LIST EMPLOYEES

    if request.method == "GET":

        employees = Employee.objects.select_related(
            "department"
        ).prefetch_related(
            "skills"
        )

        data = [
            employee_to_dict(employee)
            for employee in employees
        ]

        return Response(
            data,
            status=status.HTTP_200_OK
        )


    # POST - CREATE EMPLOYEE

    if request.method == "POST":

        employee, errors = save_employee(request.data)

        if errors:

            return Response(
                {"errors": errors},
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response(
            {
                "message": "Employee created successfully.",
                "employee": employee_to_dict(employee),
            },
            status=status.HTTP_201_CREATED
        )


# =====================================================
# 4. EMPLOYEE DETAIL - FUNCTION BASED VIEW
# =====================================================

@api_view(["GET", "PUT", "PATCH", "DELETE"])
def employee_detail(request, pk):

    employee = get_object_or_404(
        Employee.objects.select_related(
            "department"
        ).prefetch_related(
            "skills"
        ),
        pk=pk
    )


    # GET

    if request.method == "GET":

        return Response(
            employee_to_dict(employee),
            status=status.HTTP_200_OK
        )


    # PUT - FULL UPDATE

    if request.method == "PUT":

        employee, errors = save_employee(
            request.data,
            employee=employee
        )

        if errors:

            return Response(
                {"errors": errors},
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response(
            {
                "message": "Employee updated successfully.",
                "employee": employee_to_dict(employee),
            },
            status=status.HTTP_200_OK
        )


    # PATCH - PARTIAL UPDATE

    if request.method == "PATCH":

        employee, errors = save_employee(
            request.data,
            employee=employee
        )

        if errors:

            return Response(
                {"errors": errors},
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response(
            {
                "message": "Employee partially updated successfully.",
                "employee": employee_to_dict(employee),
            },
            status=status.HTTP_200_OK
        )


    # DELETE

    if request.method == "DELETE":

        employee.delete()

        return Response(
            {"message": "Employee deleted successfully."},
            status=status.HTTP_200_OK
        )


# =====================================================
# 5. EMPLOYEE SEARCH API
# =====================================================

@api_view(["GET"])
def employee_search(request):

    employees = Employee.objects.select_related(
        "department"
    ).prefetch_related(
        "skills"
    )

    name = request.query_params.get("name")
    email = request.query_params.get("email")
    department_id = request.query_params.get("department_id")
    min_salary = request.query_params.get("min_salary")
    max_salary = request.query_params.get("max_salary")
    is_active = request.query_params.get("is_active")


    if name:
        employees = employees.filter(
            name__icontains=name
        )

    if email:
        employees = employees.filter(
            email__icontains=email
        )

    if department_id:

        try:

            employees = employees.filter(
                department_id=int(department_id)
            )

        except ValueError:

            return Response(
                {"error": "Invalid department ID."},
                status=status.HTTP_400_BAD_REQUEST
            )


    if min_salary:

        try:
            employees = employees.filter(
                salary__gte=Decimal(min_salary)
            )

        except InvalidOperation:

            return Response(
                {"error": "Invalid minimum salary."},
                status=status.HTTP_400_BAD_REQUEST
            )


    if max_salary:

        try:
            employees = employees.filter(
                salary__lte=Decimal(max_salary)
            )

        except InvalidOperation:

            return Response(
                {"error": "Invalid maximum salary."},
                status=status.HTTP_400_BAD_REQUEST
            )


    if is_active is not None:

        if is_active.lower() not in ["true", "false"]:

            return Response(
                {"error": "is_active must be true or false."},
                status=status.HTTP_400_BAD_REQUEST
            )

        employees = employees.filter(
            is_active=(is_active.lower() == "true")
        )


    data = [
        employee_to_dict(employee)
        for employee in employees
    ]

    return Response(
        data,
        status=status.HTTP_200_OK
    )


# =====================================================
# 6. EMPLOYEE SORTING API
# =====================================================

@api_view(["GET"])
def employee_sort(request):

    sort_by = request.query_params.get(
        "sort_by",
        "name"
    )

    allowed_fields = [
        "name",
        "age",
        "salary",
        "joining_date",
    ]

    field = sort_by.lstrip("-")

    if field not in allowed_fields:

        return Response(
            {
                "error": "Invalid sorting field.",
                "allowed_fields": allowed_fields,
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    employees = Employee.objects.select_related(
        "department"
    ).prefetch_related(
        "skills"
    ).order_by(sort_by)

    data = [
        employee_to_dict(employee)
        for employee in employees
    ]

    return Response(
        data,
        status=status.HTTP_200_OK
    )


# =====================================================
# 7. EMPLOYEE PAGINATION API
# =====================================================

@api_view(["GET"])
def employee_pagination(request):

    try:

        page_number = int(
            request.query_params.get("page", 1)
        )

        page_size = int(
            request.query_params.get("page_size", 5)
        )

        if page_number < 1 or page_size < 1 or page_size > 100:
            raise ValueError

    except ValueError:

        return Response(
            {
                "error": "Page must be positive and page_size must be between 1 and 100."
            },
            status=status.HTTP_400_BAD_REQUEST
        )


    employees = Employee.objects.select_related(
        "department"
    ).prefetch_related(
        "skills"
    ).order_by("id")

    paginator = Paginator(
        employees,
        page_size
    )

    page_obj = paginator.get_page(page_number)

    data = [
        employee_to_dict(employee)
        for employee in page_obj.object_list
    ]

    return Response(
        {
            "total_employees": paginator.count,
            "total_pages": paginator.num_pages,
            "current_page": page_obj.number,
            "page_size": page_size,
            "next_page": (
                page_obj.next_page_number()
                if page_obj.has_next()
                else None
            ),
            "previous_page": (
                page_obj.previous_page_number()
                if page_obj.has_previous()
                else None
            ),
            "results": data,
        },
        status=status.HTTP_200_OK
    )


# =====================================================
# 8. EMPLOYEE PROFILE API
# =====================================================

@api_view(["GET", "POST", "PUT", "DELETE"])
def employee_profile(request, employee_id):

    employee = get_object_or_404(
        Employee,
        id=employee_id
    )


    if request.method == "GET":

        try:
            profile = employee.profile

        except EmployeeProfile.DoesNotExist:

            return Response(
                {"error": "Employee profile not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        return Response(
            {
                "employee_id": employee.id,
                "employee_name": employee.name,
                "address": profile.address,
                "city": profile.city,
                "state": profile.state,
                "pincode": profile.pincode,
            },
            status=status.HTTP_200_OK
        )


    if request.method in ["POST", "PUT"]:

        address = request.data.get("address")
        city = request.data.get("city")
        state = request.data.get("state")
        pincode = request.data.get("pincode")

        if not all([
            isinstance(address, str) and address.strip(),
            isinstance(city, str) and city.strip(),
            isinstance(state, str) and state.strip(),
            isinstance(pincode, str) and pincode.strip(),
        ]):

            return Response(
                {
                    "error": "address, city, state and pincode are required."
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        profile, created = EmployeeProfile.objects.update_or_create(
            employee=employee,
            defaults={
                "address": address.strip(),
                "city": city.strip(),
                "state": state.strip(),
                "pincode": pincode.strip(),
            }
        )

        return Response(
            {
                "message": (
                    "Profile created successfully."
                    if created
                    else "Profile updated successfully."
                ),
                "employee_id": employee.id,
                "city": profile.city,
            },
            status=(
                status.HTTP_201_CREATED
                if created
                else status.HTTP_200_OK
            )
        )


    if request.method == "DELETE":

        try:
            employee.profile.delete()

        except EmployeeProfile.DoesNotExist:

            return Response(
                {"error": "Employee profile not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        return Response(
            {"message": "Employee profile deleted successfully."},
            status=status.HTTP_200_OK
        )


# =====================================================
# 9. EMPLOYEE CRUD - CLASS BASED VIEW
# =====================================================

class EmployeeListAPIView(APIView):

    # GET - LIST

    def get(self, request):

        employees = Employee.objects.select_related(
            "department"
        ).prefetch_related(
            "skills"
        )

        data = [
            employee_to_dict(employee)
            for employee in employees
        ]

        return Response(
            data,
            status=status.HTTP_200_OK
        )


    # POST - CREATE

    def post(self, request):

        employee, errors = save_employee(request.data)

        if errors:

            return Response(
                {"errors": errors},
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response(
            {
                "message": "Employee created successfully.",
                "employee": employee_to_dict(employee),
            },
            status=status.HTTP_201_CREATED
        )


# =====================================================
# 10. EMPLOYEE DETAIL - CLASS BASED VIEW
# =====================================================

class EmployeeDetailAPIView(APIView):

    def get_employee(self, pk):

        return get_object_or_404(
            Employee.objects.select_related(
                "department"
            ).prefetch_related(
                "skills"
            ),
            pk=pk
        )


    # GET

    def get(self, request, pk):

        employee = self.get_employee(pk)

        return Response(
            employee_to_dict(employee),
            status=status.HTTP_200_OK
        )


    # PUT

    def put(self, request, pk):

        employee = self.get_employee(pk)

        employee, errors = save_employee(
            request.data,
            employee=employee
        )

        if errors:

            return Response(
                {"errors": errors},
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response(
            {
                "message": "Employee updated successfully.",
                "employee": employee_to_dict(employee),
            },
            status=status.HTTP_200_OK
        )


    # PATCH

    def patch(self, request, pk):

        employee = self.get_employee(pk)

        employee, errors = save_employee(
            request.data,
            employee=employee
        )

        if errors:

            return Response(
                {"errors": errors},
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response(
            {
                "message": "Employee partially updated successfully.",
                "employee": employee_to_dict(employee),
            },
            status=status.HTTP_200_OK
        )


    # DELETE

    def delete(self, request, pk):

        employee = self.get_employee(pk)

        employee.delete()

        return Response(
            {"message": "Employee deleted successfully."},
            status=status.HTTP_200_OK
        )