from django.shortcuts import get_object_or_404

from rest_framework.views import APIView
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

class EmployeeListCreateView(APIView):

    def get(self, request):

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

    def post(self, request):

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

class EmployeeDetailView(APIView):

    def get_object(self, pk):

        return get_object_or_404(
            Employee,
            pk=pk
        )

    def get(self, request, pk):

        employee = self.get_object(pk)

        serializer = EmployeeNestedSerializer(
            employee
        )

        return Response(serializer.data)

    def put(self, request, pk):

        employee = self.get_object(pk)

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

    def patch(self, request, pk):

        employee = self.get_object(pk)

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

    def delete(self, request, pk):

        employee = self.get_object(pk)

        employee.delete()

        return Response(
            {"message": "Employee deleted successfully."},
            status=status.HTTP_204_NO_CONTENT
        )