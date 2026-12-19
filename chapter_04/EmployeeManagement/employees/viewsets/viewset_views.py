
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.exceptions import NotFound

from ..models import Employee
from ..serializers import EmployeeSerializer


class EmployeeViewSet(viewsets.ViewSet):

    def get_object(self, pk):

        try:
            return Employee.objects.select_related(
                "department"
            ).prefetch_related(
                "skills"
            ).get(pk=pk)

        except Employee.DoesNotExist:
            raise NotFound("Employee not found.")

    def list(self, request):

        employees = Employee.objects.select_related(
            "department"
        ).prefetch_related("skills")

        serializer = EmployeeSerializer(
            employees,
            many=True
        )

        return Response(serializer.data)

    def create(self, request):

        serializer = EmployeeSerializer(
            data=request.data
        )

        serializer.is_valid(raise_exception=True)

        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )

    def retrieve(self, request, pk=None):

        employee = self.get_object(pk)

        serializer = EmployeeSerializer(employee)

        return Response(serializer.data)

    def update(self, request, pk=None):

        employee = self.get_object(pk)

        serializer = EmployeeSerializer(
            employee,
            data=request.data
        )

        serializer.is_valid(raise_exception=True)

        serializer.save()

        return Response(serializer.data)

    def partial_update(self, request, pk=None):

        employee = self.get_object(pk)

        serializer = EmployeeSerializer(
            employee,
            data=request.data,
            partial=True
        )

        serializer.is_valid(raise_exception=True)

        serializer.save()

        return Response(serializer.data)

    def destroy(self, request, pk=None):

        employee = self.get_object(pk)

        employee.delete()

        return Response(
            status=status.HTTP_204_NO_CONTENT
        )
