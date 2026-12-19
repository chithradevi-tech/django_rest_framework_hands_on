from rest_framework import generics, mixins
from rest_framework.response import Response
from rest_framework import status

from .data_store import employees

from .serializers import (
    EmployeeSerializer,
    EmployeeNestedSerializer
)


# =========================================
# 1. LIST AND CREATE MIXINS
# =========================================

class EmployeeListMixin(
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
    generics.GenericAPIView
):

    serializer_class = EmployeeSerializer

    def get_queryset(self):
        return employees

    def get_serializer(self, *args, **kwargs):

        if self.request.method == "GET":
            kwargs["context"] = self.get_serializer_context()

        return super().get_serializer(*args, **kwargs)

    def get(self, request):

        return self.list(request)

    def post(self, request):

        return self.create(request)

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

    def list(self, request, *args, **kwargs):

        serializer = EmployeeNestedSerializer(
            self.get_queryset(),
            many=True
        )

        return Response(serializer.data)


# =========================================
# 2. RETRIEVE, UPDATE AND DELETE MIXINS
# =========================================

class EmployeeDetailMixin(
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin,
    generics.GenericAPIView
):

    serializer_class = EmployeeSerializer

    lookup_field = "id"
    lookup_url_kwarg = "pk"

    def get_queryset(self):
        return employees

    def get_object(self):

        pk = int(self.kwargs["pk"])

        employee = next(
            (item for item in employees if item["id"] == pk),
            None
        )

        return employee

    def get(self, request, pk):

        employee = self.get_object()

        if employee is None:
            return Response(
                {"error": "Employee not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        return Response(
            EmployeeNestedSerializer(employee).data
        )

    def put(self, request, pk):

        return self.update_employee(request, partial=False)

    def patch(self, request, pk):

        return self.update_employee(request, partial=True)

    def update_employee(self, request, partial):

        employee = self.get_object()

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

    def delete(self, request, pk):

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