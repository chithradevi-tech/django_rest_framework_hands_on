from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .data_store import employees

from .serializers import (
    EmployeeSerializer,
    EmployeeNestedSerializer
)


# =========================================
# 1. EMPLOYEE LIST AND CREATE
# =========================================

class EmployeeListAPIView(APIView):

    def get(self, request):

        serializer = EmployeeNestedSerializer(
            employees,
            many=True
        )

        return Response(serializer.data)

    def post(self, request):

        serializer = EmployeeSerializer(data=request.data)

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
# 2. EMPLOYEE DETAIL
# =========================================

class EmployeeDetailAPIView(APIView):

    def get_object(self, pk):

        return next(
            (item for item in employees if item["id"] == pk),
            None
        )

    def get(self, request, pk):

        employee = self.get_object(pk)

        if employee is None:
            return Response(
                {"error": "Employee not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = EmployeeNestedSerializer(employee)

        return Response(serializer.data)

    def put(self, request, pk):

        return self.update_employee(request, pk, partial=False)

    def patch(self, request, pk):

        return self.update_employee(request, pk, partial=True)

    def update_employee(self, request, pk, partial):

        employee = self.get_object(pk)

        if employee is None:
            return Response(
                {"error": "Employee not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = EmployeeSerializer(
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

        employee = self.get_object(pk)

        if employee is None:
            return Response(
                {"error": "Employee not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        employees.remove(employee)

        return Response({
            "message": "Employee deleted successfully."
        })