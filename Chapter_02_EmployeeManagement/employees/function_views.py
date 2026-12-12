
from django.http import HttpResponse

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from rest_framework.exceptions import (
    ValidationError,
    NotFound,
    PermissionDenied,
    NotAuthenticated,
    AuthenticationFailed,
    ParseError,
    UnsupportedMediaType,
    Throttled,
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
# 1. GET ALL EMPLOYEES
# =========================================

@api_view(['GET'])
def get_employees(request):

    serializer = EmployeeSerializer(
        employees,
        many=True
    )

    return Response(
        serializer.data,
        status=status.HTTP_200_OK
    )


# =========================================
# 2. GET EMPLOYEE BY ID
# =========================================

@api_view(['GET'])
def get_employee_by_id(request, pk):

    employee = get_employee(pk)

    serializer = EmployeeSerializer(employee)

    return Response(
        serializer.data,
        status=status.HTTP_200_OK
    )


# =========================================
# 3. MULTIPLE PATH PARAMETERS
# =========================================

@api_view(['GET'])
def get_employee_by_multiple_path(request, department, city):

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
# 4. THREE PATH PARAMETERS
# =========================================

@api_view(['GET'])
def employee_path_details(request, department, city, min_salary):

    result = []

    for employee in employees:

        if (
            employee["department"].lower() == department.lower()
            and employee["city"].lower() == city.lower()
            and employee["salary"] >= min_salary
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
# 5. CREATE EMPLOYEE - POST
# =========================================

@api_view(['POST'])
def create_employee(request):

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
# 6. UPDATE EMPLOYEE - PUT
# =========================================

@api_view(['PUT'])
def update_employee(request, pk):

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


# =========================================
# 7. PARTIAL UPDATE - PATCH
# =========================================

@api_view(['PATCH'])
def partial_update_employee(request, pk):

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


# =========================================
# 8. DELETE EMPLOYEE
# =========================================

@api_view(['DELETE'])
def delete_employee(request, pk):

    employee = get_employee(pk)

    employees.remove(employee)

    return Response(
        {
            "message": "Employee deleted successfully."
        },
        status=status.HTTP_200_OK
    )


# =========================================
# 9. DELETE WITH NO CONTENT
# =========================================

@api_view(['DELETE'])
def delete_employee_no_content(request, pk):

    employee = get_employee(pk)

    employees.remove(employee)

    return Response(
        status=status.HTTP_204_NO_CONTENT
    )


# =========================================
# 10. SINGLE QUERY PARAMETER
# =========================================

@api_view(['GET'])
def employee_search(request):

    name = request.query_params.get("name")

    if not name:

        raise ValidationError(
            "Name is required."
        )

    result = [
        emp for emp in employees
        if name.lower() in emp["name"].lower()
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
# 11. MULTIPLE QUERY PARAMETERS
# =========================================

@api_view(['GET'])
def employee_multiple_filters(request):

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
# 12. ADVANCED MULTIPLE FILTERS
# =========================================

@api_view(['GET'])
def advanced_employee_filter(request):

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
# 13. SORTING
# =========================================

@api_view(['GET'])
def employee_sort(request):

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
# 14. PAGINATION
# =========================================

@api_view(['GET'])
def employee_pagination(request):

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
# 15. FILTER + SORT + PAGINATION
# =========================================

@api_view(['GET'])
def employee_complete_search(request):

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
# 16. EMPLOYEE STATISTICS
# =========================================

@api_view(['GET'])
def employee_statistics(request):

    total = len(employees)

    active = sum(
        1 for emp in employees
        if emp["is_active"]
    )

    inactive = total - active

    total_salary = sum(
        emp["salary"] for emp in employees
    )

    average_salary = (
        total_salary / total if total else 0
    )

    return Response(
        {
            "total_employees": total,
            "active_employees": active,
            "inactive_employees": inactive,
            "total_salary": total_salary,
            "average_salary": average_salary
        },
        status=status.HTTP_200_OK
    )


# =========================================
# 17. BULK CREATE
# =========================================

@api_view(['POST'])
def bulk_create_employees(request):

    data = request.data

    if not isinstance(data, list) or not data:

        raise ValidationError(
            "Request body must be a non-empty list."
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
# 18. BULK DELETE
# =========================================

@api_view(['POST'])
def bulk_delete_employees(request):

    ids = request.data.get("ids")

    if not isinstance(ids, list) or not ids:

        raise ValidationError(
            "Provide a non-empty ids list."
        )

    if any(type(pk) is not int for pk in ids):

        raise ValidationError(
            "Every ID must be an integer."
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
            "One or more employees were not found."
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
# 19. EMPLOYEE EXISTS
# =========================================

@api_view(['GET'])
def employee_exists(request, pk):

    exists = any(
        emp["id"] == pk
        for emp in employees
    )

    return Response(
        {
            "id": pk,
            "exists": exists
        },
        status=status.HTTP_200_OK
    )


# =========================================
# 20. HEAD METHOD
# =========================================

@api_view(['GET', 'HEAD'])
def employee_head(request):

    if request.method == "HEAD":

        return Response(
            status=status.HTTP_200_OK
        )

    serializer = EmployeeSerializer(
        employees,
        many=True
    )

    return Response(
        serializer.data,
        status=status.HTTP_200_OK
    )


# =========================================
# 21. OPTIONS METHOD
# =========================================

@api_view(['GET', 'POST', 'OPTIONS'])
def employee_options(request):

    return Response(
        {
            "allowed_methods": [
                "GET",
                "POST",
                "OPTIONS"
            ]
        },
        status=status.HTTP_200_OK
    )


# =========================================
# 22. EXCEPTION EXAMPLES
# =========================================

@api_view(['GET'])
def exception_examples(request):

    exception_type = request.query_params.get("type")

    if exception_type == "validation":

        raise ValidationError("Invalid data.")

    elif exception_type == "not_found":

        raise NotFound("Employee not found.")

    elif exception_type == "permission":

        raise PermissionDenied("Access denied.")

    elif exception_type == "not_authenticated":

        raise NotAuthenticated("Login required.")

    elif exception_type == "authentication":

        raise AuthenticationFailed("Invalid credentials.")

    elif exception_type == "parse":

        raise ParseError("Invalid request format.")

    elif exception_type == "unsupported":

        raise UnsupportedMediaType("application/xml")

    elif exception_type == "throttled":

        raise Throttled(
            detail="Too many requests.",
            wait=60
        )

    elif exception_type == "server":

        raise APIException("Internal server error.")

    return Response(
        {
            "message": "No exception."
        },
        status=status.HTTP_200_OK
    )


# =========================================
# 23. CUSTOM EXCEPTION
# =========================================

class EmployeeConflict(APIException):

    status_code = status.HTTP_409_CONFLICT

    default_detail = "Employee conflict."

    default_code = "employee_conflict"


@api_view(['GET'])
def custom_exception_example(request):

    raise EmployeeConflict(
        "Employee information conflicts with existing data."
    )


# =========================================
# 24. REDIRECT STATUS CODES
# =========================================

@api_view(['GET'])
def redirect_examples(request):

    code = request.query_params.get(
        "code",
        "302"
    )

    allowed = [
        "301",
        "302",
        "303",
        "307",
        "308"
    ]

    if code not in allowed:

        raise ValidationError(
            "Invalid redirect status."
        )

    return Response(
        {
            "message": "Redirect demonstration."
        },
        status=int(code),
        headers={
            "Location": "/api/fbv/employees/"
        }
    )


# =========================================
# 25. HTTP STATUS CODE DEMONSTRATION
# =========================================

@api_view(['GET'])
def status_code_examples(request):

    code = request.query_params.get(
        "code",
        "200"
    )

    try:

        code = int(code)

    except ValueError:

        raise ValidationError(
            "Status code must be an integer."
        )

    registered_codes = {
        getattr(status, name)
        for name in dir(status)
        if name.startswith("HTTP_")
        and isinstance(getattr(status, name), int)
    }

    if code not in registered_codes:

        raise ValidationError(
            "Unknown HTTP status code."
        )

    if code in [204, 304] or 100 <= code < 200:

        return Response(
            status=code
        )

    return Response(
        {
            "message": "HTTP status demonstration.",
            "status_code": code
        },
        status=code
    )


# =========================================
# 26. SERVER ERROR DEMONSTRATION
# =========================================

@api_view(['GET'])
def server_error_example(request):

    raise APIException(
        "Internal server error demonstration."
    )
