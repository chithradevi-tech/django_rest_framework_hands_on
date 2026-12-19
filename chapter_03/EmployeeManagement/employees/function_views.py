from django.shortcuts import get_object_or_404

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Employee

from .serializers import (
    EmployeeSerializer,
    EmployeeNestedSerializer
)


# =========================================
# 1. EMPLOYEE LIST AND CREATE
# =========================================

@api_view(["GET", "POST"])
def employee_list_create(request):

    # GET - Retrieve all employees
    if request.method == "GET":

        employees = Employee.objects.select_related(
            "department"
        ).prefetch_related(
            "skills"
        )

        serializer = EmployeeNestedSerializer(
            employees,
            many=True
        )

        return Response(serializer.data)

    # POST - Create employee
    elif request.method == "POST":

        serializer = EmployeeSerializer(
            data=request.data
        )

        if serializer.is_valid():

            employee = serializer.save()

            response_serializer = EmployeeNestedSerializer(
                employee
            )

            return Response(
                response_serializer.data,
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

    employee = get_object_or_404(
        Employee,
        pk=pk
    )

    # GET - Retrieve employee
    if request.method == "GET":

        serializer = EmployeeNestedSerializer(
            employee
        )

        return Response(serializer.data)

    # PUT - Complete update
    elif request.method == "PUT":

        serializer = EmployeeSerializer(
            employee,
            data=request.data
        )

        if serializer.is_valid():

            employee = serializer.save()

            response_serializer = EmployeeNestedSerializer(
                employee
            )

            return Response(response_serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    # PATCH - Partial update
    elif request.method == "PATCH":

        serializer = EmployeeSerializer(
            employee,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():

            employee = serializer.save()

            response_serializer = EmployeeNestedSerializer(
                employee
            )

            return Response(response_serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    # DELETE - Delete employee
    elif request.method == "DELETE":

        employee.delete()

        return Response(
            {"message": "Employee deleted successfully."},
            status=status.HTTP_204_NO_CONTENT
        )