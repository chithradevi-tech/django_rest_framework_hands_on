from rest_framework import viewsets, status
from rest_framework.response import Response

from ..data_store import employees

from ..serializers import (
    EmployeeSerializer,
    EmployeeNestedSerializer
)


class EmployeeModelViewSet(viewsets.ModelViewSet):

    serializer_class = EmployeeSerializer

    def get_queryset(self):
        return employees

    def get_employee(self, pk):

        return next(
            (
                item for item in employees
                if item["id"] == int(pk)
            ),
            None
        )

    # =====================================
    # LIST
    # =====================================

    def list(self, request):

        serializer = EmployeeNestedSerializer(
            employees,
            many=True
        )

        return Response(serializer.data)

    # =====================================
    # CREATE
    # =====================================

    def create(self, request):

        serializer = self.get_serializer(data=request.data)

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

    # =====================================
    # RETRIEVE
    # =====================================

    def retrieve(self, request, pk=None):

        employee = self.get_employee(pk)

        if employee is None:
            return Response(
                {"error": "Employee not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        return Response(
            EmployeeNestedSerializer(employee).data
        )

    # =====================================
    # UPDATE
    # =====================================

    def update(self, request, pk=None):

        return self.update_employee(request, pk, False)

    # =====================================
    # PARTIAL UPDATE
    # =====================================

    def partial_update(self, request, pk=None):

        return self.update_employee(request, pk, True)

    # =====================================
    # DELETE
    # =====================================

    def destroy(self, request, pk=None):

        employee = self.get_employee(pk)

        if employee is None:
            return Response(
                {"error": "Employee not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        employees.remove(employee)

        return Response({
            "message": "Employee deleted successfully."
        })

    # =====================================
    # HELPER
    # =====================================

    def update_employee(self, request, pk, partial):

        employee = self.get_employee(pk)

        if employee is None:
            return Response(
                {"error": "Employee not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = self.get_serializer(
            employee,
            data=request.data,
            partial=partial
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