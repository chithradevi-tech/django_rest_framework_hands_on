from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.exceptions import (
    ValidationError,
    NotFound,
    PermissionDenied,
    APIException
)

from .data_store import employees

from .helpers import (
    get_employee,
    validate_employee_data,
    filter_employees,
    sort_employees,
    paginate_employees
)


# =========================================
# 1. EMPLOYEE LIST
# =========================================

class EmployeeListAPIView(APIView):

    # GET

    def get(self, request):

        return Response(
            employees,
            status=status.HTTP_200_OK
        )


    # POST

    def post(self, request):

        data = validate_employee_data(
            dict(request.data)
        )

        new_employee = {

            "id": max(
                [emp["id"] for emp in employees],
                default=0
            ) + 1,

            "name": data["name"],
            "age": data["age"],
            "email": data["email"],
            "department": data["department"],
            "salary": data["salary"],
            "city": data["city"],
            "experience": data["experience"],
            "is_active": data.get("is_active", True)

        }

        employees.append(new_employee)

        return Response(
            new_employee,
            status=status.HTTP_201_CREATED
        )


# =========================================
# 2. EMPLOYEE DETAIL
# =========================================

class EmployeeDetailAPIView(APIView):

    # GET

    def get(self, request, pk):

        employee = get_employee(pk)

        return Response(
            employee,
            status=status.HTTP_200_OK
        )


    # PUT

    def put(self, request, pk):

        employee = get_employee(pk)

        data = validate_employee_data(
            dict(request.data),
            employee_id=pk
        )

        employee.update(data)

        return Response(
            employee,
            status=status.HTTP_200_OK
        )


    # PATCH

    def patch(self, request, pk):

        employee = get_employee(pk)

        data = validate_employee_data(
            dict(request.data),
            partial=True,
            employee_id=pk
        )

        employee.update(data)

        return Response(
            employee,
            status=status.HTTP_200_OK
        )


    # DELETE

    def delete(self, request, pk):

        employee = get_employee(pk)

        employees.remove(employee)

        return Response(
            {"message": "Employee deleted successfully."},
            status=status.HTTP_200_OK
        )


# =========================================
# 3. MULTIPLE PATH PARAMETERS
# =========================================

class EmployeePathFilterAPIView(APIView):

    def get(self, request, department, city):

        result = []

        for employee in employees:

            if (
                employee["department"].lower() == department.lower()
                and employee["city"].lower() == city.lower()
            ):

                result.append(employee)

        return Response(
            result,
            status=status.HTTP_200_OK
        )


# =========================================
# 4. MULTIPLE QUERY PARAMETERS
# =========================================

class EmployeeQueryFilterAPIView(APIView):

    def get(self, request):

        department = request.query_params.get("department")

        city = request.query_params.get("city")

        min_age = request.query_params.get("min_age")

        result = employees.copy()

        if department:

            result = [
                emp for emp in result
                if emp["department"].lower() == department.lower()
            ]

        if city:

            result = [
                emp for emp in result
                if emp["city"].lower() == city.lower()
            ]

        if min_age:

            try:
                min_age = int(min_age)

            except ValueError:
                raise ValidationError("Invalid min_age.")

            result = [
                emp for emp in result
                if emp["age"] >= min_age
            ]

        return Response(
            result,
            status=status.HTTP_200_OK
        )


# =========================================
# 5. ADVANCED FILTER
# =========================================

class EmployeeAdvancedFilterAPIView(APIView):

    def get(self, request):

        result = filter_employees(request.query_params)

        return Response(
            {
                "total": len(result),
                "results": result
            },
            status=status.HTTP_200_OK
        )


# =========================================
# 6. SORT
# =========================================

class EmployeeSortAPIView(APIView):

    def get(self, request):

        sort_by = request.query_params.get("sort_by", "id")

        order = request.query_params.get("order", "asc")

        result = sort_employees(
            employees.copy(),
            sort_by,
            order
        )

        return Response(
            result,
            status=status.HTTP_200_OK
        )


# =========================================
# 7. PAGINATION
# =========================================

class EmployeePaginationAPIView(APIView):

    def get(self, request):

        page = request.query_params.get("page", 1)

        limit = request.query_params.get("limit", 5)

        result = paginate_employees(
            employees,
            page,
            limit
        )

        return Response(
            result,
            status=status.HTTP_200_OK
        )


# =========================================
# 8. FILTER + SORT + PAGINATION
# =========================================

class EmployeeCompleteSearchAPIView(APIView):

    def get(self, request):

        result = filter_employees(request.query_params)

        sort_by = request.query_params.get("sort_by", "id")

        order = request.query_params.get("order", "asc")

        result = sort_employees(
            result,
            sort_by,
            order
        )

        page = request.query_params.get("page", 1)

        limit = request.query_params.get("limit", 5)

        result = paginate_employees(
            result,
            page,
            limit
        )

        return Response(
            result,
            status=status.HTTP_200_OK
        )


# =========================================
# 9. STATISTICS
# =========================================

class EmployeeStatisticsAPIView(APIView):

    def get(self, request):

        total = len(employees)

        active = sum(
            1 for emp in employees
            if emp["is_active"]
        )

        total_salary = sum(
            emp["salary"] for emp in employees
        )

        return Response(
            {
                "total": total,
                "active": active,
                "inactive": total - active,
                "total_salary": total_salary,
                "average_salary": total_salary / total if total else 0
            },
            status=status.HTTP_200_OK
        )


# =========================================
# 10. BULK CREATE
# =========================================

class EmployeeBulkCreateAPIView(APIView):

    def post(self, request):

        data = request.data

        if not isinstance(data, list) or not data:

            raise ValidationError("Provide a non-empty list.")

        if len(data) > 100:
            raise ValidationError("Maximum 100 employees allowed.")

        validated_records = []

        # Validate all records before adding any.

        for item in data:

            validated = validate_employee_data(dict(item))

            validated_records.append(validated)

        created = []

        for item in validated_records:

            new_employee = {

                "id": max(
                    [emp["id"] for emp in employees],
                    default=0
                ) + 1,

                "name": item["name"],
                "age": item["age"],
                "email": item["email"],
                "department": item["department"],
                "salary": item["salary"],
                "city": item["city"],
                "experience": item["experience"],
                "is_active": item.get("is_active", True)

            }

            employees.append(new_employee)

            created.append(new_employee)

        return Response(
            created,
            status=status.HTTP_201_CREATED
        )


# =========================================
# 11. BULK DELETE
# =========================================

class EmployeeBulkDeleteAPIView(APIView):

    def post(self, request):

        ids = request.data.get("ids")

        if not isinstance(ids, list) or not ids:
            raise ValidationError("Provide employee IDs.")

        if any(type(pk) is not int for pk in ids):
            raise ValidationError("IDs must be integers.")

        if len(ids) != len(set(ids)):
            raise ValidationError("Duplicate IDs are not allowed.")

        found = [
            emp for emp in employees
            if emp["id"] in ids
        ]

        if len(found) != len(ids):
            raise NotFound("One or more employees not found.")

        for employee in found:
            employees.remove(employee)

        return Response(
            {"message": "Employees deleted successfully."},
            status=status.HTTP_200_OK
        )


# =========================================
# 12. EXCEPTION HANDLING
# =========================================

class EmployeeExceptionAPIView(APIView):

    def get(self, request):

        exception_type = request.query_params.get("type")

        if exception_type == "validation":
            raise ValidationError("Invalid employee details.")

        elif exception_type == "not_found":
            raise NotFound("Employee not found.")

        elif exception_type == "permission":
            raise PermissionDenied("Permission denied.")

        elif exception_type == "server":
            raise APIException("Server error.")

        return Response(
            {"message": "No exception."},
            status=status.HTTP_200_OK
        )


# =========================================
# 13. CUSTOM EXCEPTION
# =========================================

class EmployeeConflict(APIException):

    status_code = status.HTTP_409_CONFLICT

    default_detail = "Employee conflict."

    default_code = "employee_conflict"


class EmployeeCustomExceptionAPIView(APIView):

    def get(self, request):

        raise EmployeeConflict(
            "Employee already exists."
        )


# =========================================
# 14. HEAD
# =========================================

class EmployeeHeadAPIView(APIView):

    def get(self, request):

        return Response(
            employees,
            status=status.HTTP_200_OK
        )

    def head(self, request):

        return Response(
            status=status.HTTP_200_OK
        )


# =========================================
# 15. TRACE
# =========================================

class EmployeeTraceAPIView(APIView):

    def trace(self, request):

        return Response(
            {"message": "TRACE received."},
            status=status.HTTP_200_OK
        )