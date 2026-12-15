from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView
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
# 1. FBV - EMPLOYEE LIST AND CREATE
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

        serializer.save()

        return Response(
            EmployeeNestedSerializer(serializer.instance).data,
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# =========================================
# 2. FBV - EMPLOYEE DETAIL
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

            serializer.save()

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
# 3. CBV - EMPLOYEE LIST AND CREATE
# =========================================

class EmployeeListAPIView(APIView):

    def get(self, request):

        serializer = EmployeeNestedSerializer(
            employees,
            many=True
        )

        return Response(serializer.data)

    def post(self, request):

        serializer = EmployeeSerializer(data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response(
                EmployeeNestedSerializer(serializer.instance).data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# =========================================
# 4. CBV - EMPLOYEE DETAIL
# =========================================

class EmployeeDetailAPIView(APIView):

    def get_object(self, pk):

        return next(
            (item for item in employees if item["id"] == pk),
            None
        )

    def get(self, request, pk):

        employee = self.get_object(pk)

        if employee is None:
            return Response(
                {"error": "Employee not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = EmployeeNestedSerializer(employee)

        return Response(serializer.data)

    def put(self, request, pk):

        return self.update_employee(request, pk, partial=False)

    def patch(self, request, pk):

        return self.update_employee(request, pk, partial=True)

    def update_employee(self, request, pk, partial):

        employee = self.get_object(pk)

        if employee is None:
            return Response(
                {"error": "Employee not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = EmployeeSerializer(
            employee,
            data=request.data,
            partial=partial
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                EmployeeNestedSerializer(employee).data
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, pk):

        employee = self.get_object(pk)

        if employee is None:
            return Response(
                {"error": "Employee not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        employees.remove(employee)

        return Response(
            {"message": "Employee deleted successfully."},
            status=status.HTTP_200_OK
        )


# =========================================
# 5. NESTED SERIALIZER - FBV
# =========================================

@api_view(["GET"])
def employee_nested_list(request):

    serializer = EmployeeNestedSerializer(
        employees,
        many=True
    )

    return Response(serializer.data)


# =========================================
# 6. NESTED SERIALIZER - CBV
# =========================================

class EmployeeNestedAPIView(APIView):

    def get(self, request):

        serializer = EmployeeNestedSerializer(
            employees,
            many=True
        )

        return Response(serializer.data)


# =========================================
# 7. SERIALIZER METHOD FIELD
# =========================================

@api_view(["GET"])
def employee_method_list(request):

    serializer = EmployeeMethodSerializer(
        employees,
        many=True
    )

    return Response(serializer.data)


# =========================================
# 8. ALL SERIALIZER FIELDS DEMO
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
# 9. ADVANCED SERIALIZER FIELDS DEMO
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
# 10. DEPARTMENT LIST AND CREATE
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
# 11. SKILL LIST AND CREATE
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