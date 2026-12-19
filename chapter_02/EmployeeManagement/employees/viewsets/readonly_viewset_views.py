from rest_framework import viewsets, status
from rest_framework.response import Response

from ..data_store import employees

from ..serializers import EmployeeNestedSerializer


class EmployeeReadOnlyViewSet(
    viewsets.ReadOnlyModelViewSet
):

    def get_queryset(self):
        return employees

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
    # RETRIEVE
    # =====================================

    def retrieve(self, request, pk=None):

        employee = next(
            (
                item for item in employees
                if item["id"] == int(pk)
            ),
            None
        )

        if employee is None:
            return Response(
                {"error": "Employee not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = EmployeeNestedSerializer(employee)

        return Response(serializer.data)