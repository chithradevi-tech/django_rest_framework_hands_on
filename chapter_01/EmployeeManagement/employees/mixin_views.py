
from rest_framework import mixins, status
from rest_framework.generics import GenericAPIView
from rest_framework.response import Response

from .data_store import employees


# =====================================
# GET ALL EMPLOYEES
# =====================================

class EmployeeListView(
    mixins.ListModelMixin,
    GenericAPIView
):

    def get_queryset(self):
        return employees

    def get(self, request):
        return Response(
            self.get_queryset(),
            status=status.HTTP_200_OK
        )


# =====================================
# GET EMPLOYEE BY ID
# =====================================

class EmployeeDetailView(
    mixins.RetrieveModelMixin,
    GenericAPIView
):

    def get_object(self):

        for employee in employees:

            if employee['id'] == int(self.kwargs['employee_id']):
                return employee

        return None

    def get(self, request, employee_id):

        employee = self.get_object()

        if employee is None:
            return Response(
                {"error": "Employee not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        return Response(
            employee,
            status=status.HTTP_200_OK
        )


# =====================================
# CREATE EMPLOYEE
# =====================================

class EmployeeCreateView(
    mixins.CreateModelMixin,
    GenericAPIView
):

    def post(self, request):

        name = request.data.get('name')
        age = request.data.get('age')
        department = request.data.get('department')

        if not name:
            return Response(
                {"error": "Name is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        if age is None:
            return Response(
                {"error": "Age is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            age = int(age)
        except (ValueError, TypeError):
            return Response(
                {"error": "Age must be a number"},
                status=status.HTTP_400_BAD_REQUEST
            )

        if age <= 0:
            return Response(
                {"error": "Age must be greater than zero"},
                status=status.HTTP_400_BAD_REQUEST
            )

        if not department:
            return Response(
                {"error": "Department is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        new_employee = {
            "id": max(
                [employee['id'] for employee in employees],
                default=0
            ) + 1,
            "name": name,
            "age": age,
            "department": department
        }

        employees.append(new_employee)

        return Response(
            new_employee,
            status=status.HTTP_201_CREATED
        )


# =====================================
# UPDATE EMPLOYEE
# =====================================

class EmployeeUpdateView(
    mixins.UpdateModelMixin,
    GenericAPIView
):

    def put(self, request, employee_id):

        employee = next(
            (
                emp for emp in employees
                if emp['id'] == employee_id
            ),
            None
        )

        if employee is None:
            return Response(
                {"error": "Employee not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        name = request.data.get('name')
        age = request.data.get('age')
        department = request.data.get('department')

        if not name or not department or age is None:
            return Response(
                {"error": "All fields are required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            age = int(age)
        except (ValueError, TypeError):
            return Response(
                {"error": "Age must be a number"},
                status=status.HTTP_400_BAD_REQUEST
            )

        if age <= 0:
            return Response(
                {"error": "Age must be greater than zero"},
                status=status.HTTP_400_BAD_REQUEST
            )

        employee['name'] = name
        employee['age'] = age
        employee['department'] = department

        return Response(
            employee,
            status=status.HTTP_200_OK
        )


# =====================================
# DELETE EMPLOYEE
# =====================================

class EmployeeDeleteView(
    mixins.DestroyModelMixin,
    GenericAPIView
):

    def delete(self, request, employee_id):

        employee = next(
            (
                emp for emp in employees
                if emp['id'] == employee_id
            ),
            None
        )

        if employee is None:
            return Response(
                {"error": "Employee not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        employees.remove(employee)

        return Response(
            {"message": "Employee deleted successfully"},
            status=status.HTTP_200_OK
        )
