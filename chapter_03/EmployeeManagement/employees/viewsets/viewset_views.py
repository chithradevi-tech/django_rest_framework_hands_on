from rest_framework import viewsets, status
from rest_framework.response import Response

from ..models import Employee

from ..serializers import (
    EmployeeSerializer,
    EmployeeNestedSerializer
)


# =========================================
# EMPLOYEE VIEWSET
# =========================================

class EmployeeViewSet(viewsets.ViewSet):

    def get_queryset(self):

        return Employee.objects.select_related(
            "department"
        ).prefetch_related(
            "skills"
        )

    # GET ALL
    def list(self, request):

        employees = self.get_queryset()

        serializer = EmployeeNestedSerializer(
            employees,
            many=True
        )

        return Response(serializer.data)

    # CREATE
    def create(self, request):

        serializer = EmployeeSerializer(
            data=request.data
        )

        if serializer.is_valid():

            employee = serializer.save()

            output_serializer = EmployeeNestedSerializer(
                employee
            )

            return Response(
                output_serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    # GET SINGLE
    def retrieve(self, request, pk=None):

        employee = self.get_queryset().filter(
            pk=pk
        ).first()

        if employee is None:

            return Response(
                {"message": "Employee not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = EmployeeNestedSerializer(
            employee
        )

        return Response(serializer.data)

    # COMPLETE UPDATE
    def update(self, request, pk=None):

        employee = self.get_queryset().filter(
            pk=pk
        ).first()

        if employee is None:

            return Response(
                {"message": "Employee not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = EmployeeSerializer(
            employee,
            data=request.data
        )

        if serializer.is_valid():

            employee = serializer.save()

            output_serializer = EmployeeNestedSerializer(
                employee
            )

            return Response(output_serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    # PARTIAL UPDATE
    def partial_update(self, request, pk=None):

        employee = self.get_queryset().filter(
            pk=pk
        ).first()

        if employee is None:

            return Response(
                {"message": "Employee not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = EmployeeSerializer(
            employee,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():

            employee = serializer.save()

            output_serializer = EmployeeNestedSerializer(
                employee
            )

            return Response(output_serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    # DELETE
    def destroy(self, request, pk=None):

        employee = self.get_queryset().filter(
            pk=pk
        ).first()

        if employee is None:

            return Response(
                {"message": "Employee not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        employee.delete()

        return Response(
            {"message": "Employee deleted successfully."},
            status=status.HTTP_204_NO_CONTENT
        )