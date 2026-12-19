
from rest_framework.generics import (
    ListAPIView,
    RetrieveAPIView,
    CreateAPIView,
    UpdateAPIView,
    DestroyAPIView
)

from rest_framework.response import Response
from rest_framework import status

from .data_store import employees


# =====================================
# GET ALL EMPLOYEES
# =====================================

class EmployeeListView(ListAPIView):

    def get(self, request, *args, **kwargs):

        return Response(
            employees,
            status=status.HTTP_200_OK
        )


# =====================================
# GET EMPLOYEE BY ID
# =====================================

class EmployeeDetailView(RetrieveAPIView):

    def get(self, request, employee_id):

        for employee in employees:

            if employee['id'] == employee_id:

                return Response(
                    employee,
                    status=status.HTTP_200_OK
                )

        return Response(
            {"error": "Employee not found"},
            status=status.HTTP_404_NOT_FOUND
        )


# =====================================
# CREATE EMPLOYEE
# =====================================

class EmployeeCreateView(CreateAPIView):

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

class EmployeeUpdateView(UpdateAPIView):

    def put(self, request, employee_id):

        for employee in employees:

            if employee['id'] == employee_id:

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

        return Response(
            {"error": "Employee not found"},
            status=status.HTTP_404_NOT_FOUND
        )


# =====================================
# DELETE EMPLOYEE
# =====================================

class EmployeeDeleteView(DestroyAPIView):

    def delete(self, request, employee_id):

        for employee in employees:

            if employee['id'] == employee_id:

                employees.remove(employee)

                return Response(
                    {"message": "Employee deleted successfully"},
                    status=status.HTTP_200_OK
                )

        return Response(
            {"error": "Employee not found"},
            status=status.HTTP_404_NOT_FOUND
        )
