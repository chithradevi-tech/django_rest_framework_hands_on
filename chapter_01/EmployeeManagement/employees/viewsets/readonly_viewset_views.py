
from rest_framework import status
from rest_framework.viewsets import ReadOnlyModelViewSet
from rest_framework.response import Response

from .data_store import employees


class EmployeeReadOnlyViewSet(ReadOnlyModelViewSet):

    # GET all employees
    def list(self, request):
        return Response(employees)

    # GET employee by ID
    def retrieve(self, request, pk=None):

        employee = next(
            (emp for emp in employees if emp['id'] == int(pk)),
            None
        )

        if employee is None:
            return Response(
                {"error": "Employee not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        return Response(employee)
