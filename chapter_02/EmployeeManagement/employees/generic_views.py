from rest_framework import generics
from rest_framework.response import Response
from rest_framework import status

from .data_store import employees

from .serializers import (
    EmployeeSerializer,
    EmployeeNestedSerializer
)


# =========================================
# 1. LIST AND CREATE
# =========================================

class EmployeeListGenericView(generics.ListCreateAPIView):

    serializer_class = EmployeeSerializer

    def get_queryset(self):
        return employees

    def list(self, request, *args, **kwargs):

        serializer = EmployeeNestedSerializer(
            employees,
            many=True
        )

        return Response(serializer.data)

    def create(self, request, *args, **kwargs):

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


# =========================================
# 2. RETRIEVE, UPDATE AND DELETE
# =========================================

class EmployeeDetailGenericView(
    generics.RetrieveUpdateDestroyAPIView
):

    serializer_class = EmployeeSerializer

    lookup_field = "id"
    lookup_url_kwarg = "pk"

    def get_queryset(self):
        return employees

    def get_object(self):

        pk = int(self.kwargs["pk"])

        return next(
            (item for item in employees if item["id"] == pk),
            None
        )

    def retrieve(self, request, *args, **kwargs):

        employee = self.get_object()

        if employee is None:
            return Response(
                {"error": "Employee not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        return Response(
            EmployeeNestedSerializer(employee).data
        )

    def update(self, request, *args, **kwargs):

        employee = self.get_object()

        if employee is None:
            return Response(
                {"error": "Employee not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        partial = kwargs.pop("partial", False)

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

    def destroy(self, request, *args, **kwargs):

        employee = self.get_object()

        if employee is None:
            return Response(
                {"error": "Employee not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        employees.remove(employee)

        return Response({
            "message": "Employee deleted successfully."
        })