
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

from .serializers import EmployeeSerializer

from .helpers import (
    get_employee,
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

        serializer = EmployeeSerializer(
            employees,
            many=True
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    # POST

    def post(self, request):

        serializer = EmployeeSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        new_employee = {
            "id": max(
                [emp["id"] for emp in employees],
                default=0
            ) + 1,

            **serializer.validated_data
        }

        employees.append(new_employee)

        return Response(
            EmployeeSerializer(new_employee).data,
            status=status.HTTP_201_CREATED
        )


# =========================================
# 2. EMPLOYEE DETAIL
# =========================================

class EmployeeDetailAPIView(APIView):

    # GET

    def get(self, request, pk):

        employee = get_employee(pk)

        serializer = EmployeeSerializer(employee)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    # PUT

    def put(self, request, pk):

        employee = get_employee(pk)

        serializer = EmployeeSerializer(
            employee,
            data=request.data,
            context={
                "employee_id": pk
            }
        )

        serializer.is_valid(
            raise_exception=True
        )

        employee.update(
            serializer.validated_data
        )

        return Response(
            EmployeeSerializer(employee).data,
            status=status.HTTP_200_OK
        )

    # PATCH

    def patch(self, request, pk):

        employee = get_employee(pk)

        serializer = EmployeeSerializer(
            employee,
            data=request.data,
            partial=True,
            context={
                "employee_id": pk
            }
        )

        serializer.is_valid(
            raise_exception=True
        )

        employee.update(
            serializer.validated_data
        )

        return Response(
            EmployeeSerializer(employee).data,
            status=status.HTTP_200_OK
        )

    # DELETE

    def delete(self, request, pk):

        employee = get_employee(pk)

        employees.remove(employee)

        return Response(
            {
                "message": "Employee deleted successfully."
            },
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

        serializer = EmployeeSerializer(
            result,
            many=True
        )

        return Response(
            serializer.data,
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

                raise ValidationError(
                    "Invalid min_age."
                )

            result = [
                emp for emp in result
                if emp["age"] >= min_age
            ]

        serializer = EmployeeSerializer(
            result,
            many=True
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )


# =========================================
# 5. ADVANCED FILTER
# =========================================

class EmployeeAdvancedFilterAPIView(APIView):

    def get(self, request):

        result = filter_employees(
            request.query_params
        )

        serializer = EmployeeSerializer(
            result,
            many=True
        )

        return Response(
            {
                "total": len(result),
                "results": serializer.data
            },
            status=status.HTTP_200_OK
        )


# =========================================
# 6. SORT
# =========================================

class EmployeeSortAPIView(APIView):

    def get(self, request):

        sort_by = request.query_params.get(
            "sort_by",
            "id"
        )

        order = request.query_params.get(
            "order",
            "asc"
        )

        result = sort_employees(
            employees.copy(),
            sort_by,
            order
        )

        serializer = EmployeeSerializer(
            result,
            many=True
        )

        return Response(
            serializer.data,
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

        result["results"] = EmployeeSerializer(
            result["results"],
            many=True
        ).data

        return Response(
            result,
            status=status.HTTP_200_OK
        )


# =========================================
# 8. FILTER + SORT + PAGINATION
# =========================================

class EmployeeCompleteSearchAPIView(APIView):

    def get(self, request):

        result = filter_employees(
            request.query_params
        )

        sort_by = request.query_params.get(
            "sort_by",
            "id"
        )

        order = request.query_params.get(
            "order",
            "asc"
        )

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

        result["results"] = EmployeeSerializer(
            result["results"],
            many=True
        ).data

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
                "average_salary": (
                    total_salary / total if total else 0
                )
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

            raise ValidationError(
                "Provide a non-empty list."
            )

        if len(data) > 100:

            raise ValidationError(
                "Maximum 100 employees allowed."
            )

        serializer = EmployeeSerializer(
            data=data,
            many=True
        )

        serializer.is_valid(
            raise_exception=True
        )

        created = []

        next_id = max(
            [emp["id"] for emp in employees],
            default=0
        ) + 1

        for item in serializer.validated_data:

            new_employee = {
                "id": next_id,
                **item
            }

            employees.append(new_employee)

            created.append(new_employee)

            next_id += 1

        return Response(
            EmployeeSerializer(
                created,
                many=True
            ).data,
            status=status.HTTP_201_CREATED
        )


# =========================================
# 11. BULK DELETE
# =========================================

class EmployeeBulkDeleteAPIView(APIView):

    def post(self, request):

        ids = request.data.get("ids")

        if not isinstance(ids, list) or not ids:

            raise ValidationError(
                "Provide employee IDs."
            )

        if any(type(pk) is not int for pk in ids):

            raise ValidationError(
                "IDs must be integers."
            )

        if len(ids) != len(set(ids)):

            raise ValidationError(
                "Duplicate IDs are not allowed."
            )

        found = [
            emp for emp in employees
            if emp["id"] in ids
        ]

        if len(found) != len(ids):

            raise NotFound(
                "One or more employees not found."
            )

        for employee in found:

            employees.remove(employee)

        return Response(
            {
                "message": "Employees deleted successfully."
            },
            status=status.HTTP_200_OK
        )


# =========================================
# 12. EXCEPTION HANDLING
# =========================================

class EmployeeExceptionAPIView(APIView):

    def get(self, request):

        exception_type = request.query_params.get("type")

        if exception_type == "validation":

            raise ValidationError(
                "Invalid employee details."
            )

        elif exception_type == "not_found":

            raise NotFound(
                "Employee not found."
            )

        elif exception_type == "permission":

            raise PermissionDenied(
                "Permission denied."
            )

        elif exception_type == "server":

            raise APIException(
                "Server error."
            )

        return Response(
            {
                "message": "No exception."
            },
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

        serializer = EmployeeSerializer(
            employees,
            many=True
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    def head(self, request):

        return Response(
            status=status.HTTP_200_OK
        )
