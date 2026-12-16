from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404

from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import (
    Department,
    Skill,
    Employee,
    EmployeeProfile
)

from .serializers import (
    DepartmentSerializer,
    SkillSerializer,
    EmployeeSerializer,
    EmployeeProfileSerializer
)


# =================================================
# 1. DEPARTMENT API - FBV
# =================================================

@api_view(["GET", "POST"])
def department_list(request):

    if request.method == "GET":

        departments = Department.objects.all()

        serializer = DepartmentSerializer(
            departments,
            many=True
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )


    if request.method == "POST":

        serializer = DepartmentSerializer(
            data=request.data
        )

        if serializer.is_valid():

            department = serializer.save()

            return Response(
                DepartmentSerializer(department).data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# =================================================
# 2. SKILL API - FBV
# =================================================

@api_view(["GET", "POST"])
def skill_list(request):

    if request.method == "GET":

        skills = Skill.objects.all()

        serializer = SkillSerializer(
            skills,
            many=True
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )


    if request.method == "POST":

        serializer = SkillSerializer(
            data=request.data
        )

        if serializer.is_valid():

            skill = serializer.save()

            return Response(
                SkillSerializer(skill).data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# =================================================
# 3. EMPLOYEE LIST AND CREATE - FBV
# =================================================

@api_view(["GET", "POST"])
def employee_list(request):

    if request.method == "GET":

        employees = Employee.objects.select_related(
            "department"
        ).prefetch_related(
            "skills"
        )

        serializer = EmployeeSerializer(
            employees,
            many=True
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )


    if request.method == "POST":

        serializer = EmployeeSerializer(
            data=request.data
        )

        if serializer.is_valid():

            employee = serializer.save()

            return Response(
                EmployeeSerializer(employee).data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# =================================================
# 4. EMPLOYEE DETAIL - FBV
# =================================================

@api_view(["GET", "PUT", "PATCH", "DELETE"])
def employee_detail(request, pk):

    employee = get_object_or_404(
        Employee,
        id=pk
    )


    if request.method == "GET":

        serializer = EmployeeSerializer(employee)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )


    if request.method == "PUT":

        serializer = EmployeeSerializer(
            employee,
            data=request.data
        )

        if serializer.is_valid():

            employee = serializer.save()

            return Response(
                EmployeeSerializer(employee).data,
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


    if request.method == "PATCH":

        serializer = EmployeeSerializer(
            employee,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():

            employee = serializer.save()

            return Response(
                EmployeeSerializer(employee).data,
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


    if request.method == "DELETE":

        employee.delete()

        return Response(
            {"message": "Employee deleted successfully."},
            status=status.HTTP_200_OK
        )


# =================================================
# 5. EMPLOYEE SEARCH - FBV
# =================================================

@api_view(["GET"])
def employee_search(request):

    employees = Employee.objects.select_related(
        "department"
    ).prefetch_related(
        "skills"
    )

    name = request.query_params.get("name")
    email = request.query_params.get("email")
    department_id = request.query_params.get("department_id")

    if name:

        employees = employees.filter(
            name__icontains=name
        )

    if email:

        employees = employees.filter(
            email__icontains=email
        )

    if department_id:

        try:

            employees = employees.filter(
                department_id=int(department_id)
            )

        except ValueError:

            return Response(
                {"error": "Invalid department ID."},
                status=status.HTTP_400_BAD_REQUEST
            )

    serializer = EmployeeSerializer(
        employees,
        many=True
    )

    return Response(
        serializer.data,
        status=status.HTTP_200_OK
    )


# =================================================
# 6. EMPLOYEE SORTING - FBV
# =================================================

@api_view(["GET"])
def employee_sort(request):

    sort_by = request.query_params.get(
        "sort_by",
        "name"
    )

    allowed_fields = [
        "name",
        "age",
        "salary",
        "joining_date"
    ]

    if sort_by.lstrip("-") not in allowed_fields:

        return Response(
            {"error": "Invalid sorting field."},
            status=status.HTTP_400_BAD_REQUEST
        )

    employees = Employee.objects.order_by(sort_by)

    serializer = EmployeeSerializer(
        employees,
        many=True
    )

    return Response(
        serializer.data,
        status=status.HTTP_200_OK
    )


# =================================================
# 7. EMPLOYEE PAGINATION - FBV
# =================================================

@api_view(["GET"])
def employee_pagination(request):

    try:

        page = int(request.query_params.get("page", 1))

        page_size = int(
            request.query_params.get("page_size", 5)
        )

        if page < 1 or page_size < 1 or page_size > 100:
            raise ValueError

    except ValueError:

        return Response(
            {"error": "Invalid page or page_size."},
            status=status.HTTP_400_BAD_REQUEST
        )

    employees = Employee.objects.all().order_by("id")

    paginator = Paginator(
        employees,
        page_size
    )

    page_obj = paginator.get_page(page)

    serializer = EmployeeSerializer(
        page_obj.object_list,
        many=True
    )

    return Response(
        {
            "total_employees": paginator.count,
            "total_pages": paginator.num_pages,
            "current_page": page_obj.number,
            "page_size": page_size,
            "next_page": (
                page_obj.next_page_number()
                if page_obj.has_next()
                else None
            ),
            "previous_page": (
                page_obj.previous_page_number()
                if page_obj.has_previous()
                else None
            ),
            "results": serializer.data
        },
        status=status.HTTP_200_OK
    )


# =================================================
# 8. EMPLOYEE PROFILE - FBV
# =================================================

@api_view(["GET", "POST", "PUT", "DELETE"])
def employee_profile(request, employee_id):

    employee = get_object_or_404(
        Employee,
        id=employee_id
    )


    if request.method == "GET":

        try:
            profile = employee.profile

        except EmployeeProfile.DoesNotExist:

            return Response(
                {"error": "Profile not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = EmployeeProfileSerializer(profile)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )


    if request.method == "POST":

        serializer = EmployeeProfileSerializer(
            data={
                **request.data,
                "employee_id": employee.id
            }
        )

        if serializer.is_valid():

            profile = serializer.save()

            return Response(
                EmployeeProfileSerializer(profile).data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


    if request.method == "PUT":

        try:
            profile = employee.profile

        except EmployeeProfile.DoesNotExist:

            return Response(
                {"error": "Profile not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = EmployeeProfileSerializer(
            profile,
            data={
                **request.data,
                "employee_id": employee.id
            }
        )

        if serializer.is_valid():

            profile = serializer.save()

            return Response(
                EmployeeProfileSerializer(profile).data,
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


    if request.method == "DELETE":

        try:
            employee.profile.delete()

        except EmployeeProfile.DoesNotExist:

            return Response(
                {"error": "Profile not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        return Response(
            {"message": "Profile deleted successfully."},
            status=status.HTTP_200_OK
        )


# =================================================
# 9. EMPLOYEE LIST AND CREATE - CBV
# =================================================

class EmployeeListAPIView(APIView):

    def get(self, request):

        employees = Employee.objects.select_related(
            "department"
        ).prefetch_related(
            "skills"
        )

        serializer = EmployeeSerializer(
            employees,
            many=True
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )


    def post(self, request):

        serializer = EmployeeSerializer(
            data=request.data
        )

        if serializer.is_valid():

            employee = serializer.save()

            return Response(
                EmployeeSerializer(employee).data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# =================================================
# 10. EMPLOYEE DETAIL - CBV
# =================================================

class EmployeeDetailAPIView(APIView):

    def get_employee(self, pk):

        return get_object_or_404(
            Employee,
            id=pk
        )


    def get(self, request, pk):

        employee = self.get_employee(pk)

        serializer = EmployeeSerializer(employee)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )


    def put(self, request, pk):

        employee = self.get_employee(pk)

        serializer = EmployeeSerializer(
            employee,
            data=request.data
        )

        if serializer.is_valid():

            employee = serializer.save()

            return Response(
                EmployeeSerializer(employee).data,
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


    def patch(self, request, pk):

        employee = self.get_employee(pk)

        serializer = EmployeeSerializer(
            employee,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():

            employee = serializer.save()

            return Response(
                EmployeeSerializer(employee).data,
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


    def delete(self, request, pk):

        employee = self.get_employee(pk)

        employee.delete()

        return Response(
            {"message": "Employee deleted successfully."},
            status=status.HTTP_200_OK
        )