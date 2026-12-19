
from django.shortcuts import get_object_or_404

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Employee
from .serializers import EmployeeSerializer


@api_view(["GET", "POST"])
def employee_list_create(request):

    if request.method == "GET":

        employees = Employee.objects.select_related(
            "department"
        ).prefetch_related(
            "skills"
        )

        serializer = EmployeeSerializer(
            employees,
            many=True
        )

        return Response(serializer.data)

    serializer = EmployeeSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


@api_view(["GET", "PUT", "PATCH", "DELETE"])
def employee_detail(request, pk):

    employee = get_object_or_404(
        Employee,
        pk=pk
    )

    if request.method == "GET":

        serializer = EmployeeSerializer(employee)

        return Response(serializer.data)

    if request.method in ["PUT", "PATCH"]:

        serializer = EmployeeSerializer(
            employee,
            data=request.data,
            partial=request.method == "PATCH"
        )

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    employee.delete()

    return Response(
        {"message": "Employee deleted successfully."},
        status=status.HTTP_200_OK
    )
