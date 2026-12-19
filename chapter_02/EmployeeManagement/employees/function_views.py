from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .data_store import employees, departments, skills

from .serializers import (
    EmployeeSerializer,
    EmployeeNestedSerializer,
    EmployeeMethodSerializer,
    AllFieldsSerializer,
    AdvancedFieldsSerializer,
    DepartmentSerializer,
    SkillSerializer
)


# =========================================
# 1. EMPLOYEE LIST AND CREATE
# =========================================

@api_view(["GET", "POST"])
def employee_list(request):

    if request.method == "GET":

        serializer = EmployeeNestedSerializer(
            employees,
            many=True
        )

        return Response(serializer.data)

    serializer = EmployeeSerializer(data=request.data)

    if serializer.is_valid():

        employee = serializer.save()

        return Response(
            EmployeeNestedSerializer(employee).data,
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# =========================================
# 2. EMPLOYEE DETAIL
# =========================================

@api_view(["GET", "PUT", "PATCH", "DELETE"])
def employee_detail(request, pk):

    employee = next(
        (item for item in employees if item["id"] == pk),
        None
    )

    if employee is None:
        return Response(
            {"error": "Employee not found."},
            status=status.HTTP_404_NOT_FOUND
        )

    if request.method == "GET":

        serializer = EmployeeNestedSerializer(employee)

        return Response(serializer.data)

    if request.method in ["PUT", "PATCH"]:

        serializer = EmployeeSerializer(
            employee,
            data=request.data,
            partial=(request.method == "PATCH")
        )

        if serializer.is_valid():

            employee = serializer.save()

            return Response(
                EmployeeNestedSerializer(employee).data
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    employees.remove(employee)

    return Response(
        {"message": "Employee deleted successfully."},
        status=status.HTTP_200_OK
    )


# =========================================
# 3. NESTED SERIALIZER
# =========================================

@api_view(["GET"])
def employee_nested_list(request):

    serializer = EmployeeNestedSerializer(
        employees,
        many=True
    )

    return Response(serializer.data)


# =========================================
# 4. SERIALIZER METHOD FIELD
# =========================================

@api_view(["GET"])
def employee_method_list(request):

    serializer = EmployeeMethodSerializer(
        employees,
        many=True
    )

    return Response(serializer.data)


# =========================================
# 5. ALL SERIALIZER FIELD TYPES
# =========================================

@api_view(["POST"])
def serializer_fields_demo(request):

    serializer = AllFieldsSerializer(data=request.data)

    if serializer.is_valid():

        return Response({
            "message": "All fields validated successfully.",
            "validated_data": serializer.validated_data
        })

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# =========================================
# 6. ADVANCED SERIALIZER FIELDS
# =========================================

@api_view(["POST"])
def advanced_fields_demo(request):

    serializer = AdvancedFieldsSerializer(data=request.data)

    if serializer.is_valid():

        return Response({
            "message": "Advanced fields validated successfully.",
            "validated_data": serializer.validated_data
        })

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# =========================================
# 7. DEPARTMENT LIST AND CREATE
# =========================================

@api_view(["GET", "POST"])
def department_list(request):

    if request.method == "GET":

        serializer = DepartmentSerializer(
            departments,
            many=True
        )

        return Response(serializer.data)

    serializer = DepartmentSerializer(data=request.data)

    if serializer.is_valid():

        new_department = {
            "id": max(
                [item["id"] for item in departments],
                default=0
            ) + 1,
            **serializer.validated_data
        }

        departments.append(new_department)

        return Response(
            new_department,
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# =========================================
# 8. SKILL LIST AND CREATE
# =========================================

@api_view(["GET", "POST"])
def skill_list(request):

    if request.method == "GET":

        serializer = SkillSerializer(
            skills,
            many=True
        )

        return Response(serializer.data)

    serializer = SkillSerializer(data=request.data)

    if serializer.is_valid():

        new_skill = {
            "id": max(
                [item["id"] for item in skills],
                default=0
            ) + 1,
            **serializer.validated_data
        }

        skills.append(new_skill)

        return Response(
            new_skill,
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )