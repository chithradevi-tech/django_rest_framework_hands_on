
from rest_framework import status
from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response

from .data_store import employees


class EmployeeModelViewSet(ModelViewSet):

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

    # CREATE employee
    def create(self, request):

        name = request.data.get('name')
        age = request.data.get('age')
        department = request.data.get('department')

        if not name or age is None or not department:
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

        new_employee = {
            "id": max(
                [emp['id'] for emp in employees],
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

    # UPDATE employee
    def update(self, request, pk=None):

        employee = next(
            (emp for emp in employees if emp['id'] == int(pk)),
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

        if not name or age is None or not department:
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

        employee.update({
            "name": name,
            "age": age,
            "department": department
        })

        return Response(employee)

    # PARTIAL UPDATE employee
    def partial_update(self, request, pk=None):

        employee = next(
            (emp for emp in employees if emp['id'] == int(pk)),
            None
        )

        if employee is None:
            return Response(
                {"error": "Employee not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        if 'name' in request.data:
            employee['name'] = request.data['name']

        if 'department' in request.data:
            employee['department'] = request.data['department']

        if 'age' in request.data:
            try:
                age = int(request.data['age'])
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

            employee['age'] = age

        return Response(employee)

    # DELETE employee
    def destroy(self, request, pk=None):

        employee = next(
            (emp for emp in employees if emp['id'] == int(pk)),
            None
        )

        if employee is None:
            return Response(
                {"error": "Employee not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        employees.remove(employee)

        return Response(
            {"message": "Employee deleted successfully"}
        )
