from rest_framework import generics

from ..models import Employee

from ..serializers import (
    EmployeeSerializer,
    EmployeeNestedSerializer
)


# =========================================
# 1. LIST AND CREATE
# =========================================

class EmployeeListCreateGenericView(
    generics.ListCreateAPIView
):

    queryset = Employee.objects.select_related(
        "department"
    ).prefetch_related(
        "skills"
    )

    serializer_class = EmployeeSerializer

    def get_serializer_class(self):

        if self.request.method == "GET":
            return EmployeeNestedSerializer

        return EmployeeSerializer

    def create(self, request, *args, **kwargs):

        serializer = self.get_serializer(
            data=request.data
        )

        serializer.is_valid(raise_exception=True)

        employee = serializer.save()

        output_serializer = EmployeeNestedSerializer(
            employee
        )

        from rest_framework.response import Response

        return Response(
            output_serializer.data,
            status=201
        )


# =========================================
# 2. RETRIEVE, UPDATE AND DELETE
# =========================================

class EmployeeRetrieveUpdateDestroyGenericView(
    generics.RetrieveUpdateDestroyAPIView
):

    queryset = Employee.objects.select_related(
        "department"
    ).prefetch_related(
        "skills"
    )

    serializer_class = EmployeeSerializer

    def get_serializer_class(self):

        if self.request.method == "GET":
            return EmployeeNestedSerializer

        return EmployeeSerializer

    def update(self, request, *args, **kwargs):

        partial = kwargs.pop("partial", False)

        employee = self.get_object()

        serializer = EmployeeSerializer(
            employee,
            data=request.data,
            partial=partial
        )

        serializer.is_valid(raise_exception=True)

        employee = serializer.save()

        output_serializer = EmployeeNestedSerializer(
            employee
        )

        from rest_framework.response import Response

        return Response(output_serializer.data)