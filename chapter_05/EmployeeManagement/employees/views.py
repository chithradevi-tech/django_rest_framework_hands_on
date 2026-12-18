from django.db.models import Q

from rest_framework.decorators import api_view
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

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


# ==========================================
# DEPARTMENT - FUNCTION BASED VIEW
# ==========================================

@api_view(["GET", "POST"])
def department_list(request):

    if request.method == "GET":

        departments = Department.objects.all()

        serializer = DepartmentSerializer(
            departments,
            many=True
        )

        return Response(serializer.data)

    serializer = DepartmentSerializer(
        data=request.data
    )

    if serializer.is_valid():
        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# ==========================================
# SKILL - FUNCTION BASED VIEW
# ==========================================

@api_view(["GET", "POST"])
def skill_list(request):

    if request.method == "GET":

        skills = Skill.objects.all()

        serializer = SkillSerializer(
            skills,
            many=True
        )

        return Response(serializer.data)

    serializer = SkillSerializer(
        data=request.data
    )

    if serializer.is_valid():
        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# ==========================================
# EMPLOYEE CRUD - FUNCTION BASED VIEW
# ==========================================

@api_view(["GET", "POST"])
def employee_list(request):

    if request.method == "GET":

        employees = Employee.objects.select_related(
            "department"
        ).prefetch_related(
            "skills",
            "profile"
        )

        serializer = EmployeeSerializer(
            employees,
            many=True
        )

        return Response(serializer.data)

    serializer = EmployeeSerializer(
        data=request.data
    )

    if serializer.is_valid():
        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


@api_view(["GET", "PUT", "PATCH", "DELETE"])
def employee_detail(request, pk):

    try:
        employee = Employee.objects.select_related(
            "department"
        ).prefetch_related(
            "skills",
            "profile"
        ).get(pk=pk)

    except Employee.DoesNotExist:

        return Response(
            {"error": "Employee not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    if request.method == "GET":

        serializer = EmployeeSerializer(employee)

        return Response(serializer.data)

    elif request.method == "PUT":

        serializer = EmployeeSerializer(
            employee,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    elif request.method == "PATCH":

        serializer = EmployeeSerializer(
            employee,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    elif request.method == "DELETE":

        employee.delete()

        return Response(
            {"message": "Employee deleted successfully"},
            status=status.HTTP_200_OK
        )


# ==========================================
# EMPLOYEE SEARCH
# ==========================================

@api_view(["GET"])
def employee_search(request):

    name = request.query_params.get("name")

    email = request.query_params.get("email")

    employees = Employee.objects.all()

    if name:
        employees = employees.filter(
            name__icontains=name
        )

    if email:
        employees = employees.filter(
            email__icontains=email
        )

    serializer = EmployeeSerializer(
        employees,
        many=True
    )

    return Response(serializer.data)


# ==========================================
# EMPLOYEE SORT
# ==========================================

@api_view(["GET"])
def employee_sort(request):

    sort_by = request.query_params.get(
        "sort_by",
        "id"
    )

    allowed_fields = [
        "id",
        "name",
        "salary",
        "age",
        "joining_date",
    ]

    if sort_by not in allowed_fields:

        return Response(
            {
                "error": "Invalid sort field",
                "allowed_fields": allowed_fields
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    employees = Employee.objects.order_by(sort_by)

    serializer = EmployeeSerializer(
        employees,
        many=True
    )

    return Response(serializer.data)


# ==========================================
# EMPLOYEE PAGINATION
# ==========================================

@api_view(["GET"])
def employee_pagination(request):

    page = request.query_params.get("page", 1)

    page_size = request.query_params.get(
        "page_size",
        5
    )

    try:
        page = int(page)
        page_size = int(page_size)

        if page < 1 or page_size < 1 or page_size > 100:
            raise ValueError

    except (ValueError, TypeError):

        return Response(
            {"error": "Invalid page or page_size"},
            status=status.HTTP_400_BAD_REQUEST
        )

    start = (page - 1) * page_size

    end = start + page_size

    employees = Employee.objects.all()

    total_count = employees.count()

    employees = employees[start:end]

    serializer = EmployeeSerializer(
        employees,
        many=True
    )

    return Response({
        "total_count": total_count,
        "page": page,
        "page_size": page_size,
        "results": serializer.data
    })


# ==========================================
# EMPLOYEE PROFILE - FUNCTION BASED VIEW
# ==========================================

@api_view(["GET", "POST", "PUT", "PATCH", "DELETE"])
def employee_profile(request, employee_id):

    try:
        employee = Employee.objects.get(
            id=employee_id
        )

    except Employee.DoesNotExist:

        return Response(
            {"error": "Employee not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    profile = EmployeeProfile.objects.filter(
        employee=employee
    ).first()

    if request.method == "GET":

        if profile is None:
            return Response(
                {"error": "Profile not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = EmployeeProfileSerializer(profile)

        return Response(serializer.data)

    if request.method == "POST":

        if profile is not None:
            return Response(
                {"error": "Profile already exists"},
                status=status.HTTP_400_BAD_REQUEST
            )

        data = request.data.copy()
        data["employee_id"] = employee.id

        serializer = EmployeeProfileSerializer(
            data=data
        )

        if serializer.is_valid():
            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    if request.method in ["PUT", "PATCH"]:

        if profile is None:
            return Response(
                {"error": "Profile not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = EmployeeProfileSerializer(
            profile,
            data=request.data,
            partial=(request.method == "PATCH")
        )

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    if request.method == "DELETE":

        if profile is None:
            return Response(
                {"error": "Profile not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        profile.delete()

        return Response(
            {"message": "Profile deleted successfully"},
            status=status.HTTP_200_OK
        )


# ==========================================
# EMPLOYEE LIST - CLASS BASED VIEW
# ==========================================

class EmployeeListAPIView(APIView):

    def get(self, request):

        employees = Employee.objects.select_related(
            "department"
        ).prefetch_related(
            "skills",
            "profile"
        )

        serializer = EmployeeSerializer(
            employees,
            many=True
        )

        return Response(serializer.data)

    def post(self, request):

        serializer = EmployeeSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# ==========================================
# EMPLOYEE DETAIL - CLASS BASED VIEW
# ==========================================

class EmployeeDetailAPIView(APIView):

    def get_object(self, pk):

        try:
            return Employee.objects.select_related(
                "department"
            ).prefetch_related(
                "skills",
                "profile"
            ).get(pk=pk)

        except Employee.DoesNotExist:
            return None

    def get(self, request, pk):

        employee = self.get_object(pk)

        if employee is None:
            return Response(
                {"error": "Employee not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = EmployeeSerializer(employee)

        return Response(serializer.data)

    def put(self, request, pk):

        employee = self.get_object(pk)

        if employee is None:
            return Response(
                {"error": "Employee not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = EmployeeSerializer(
            employee,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def patch(self, request, pk):

        employee = self.get_object(pk)

        if employee is None:
            return Response(
                {"error": "Employee not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = EmployeeSerializer(
            employee,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, pk):

        employee = self.get_object(pk)

        if employee is None:
            return Response(
                {"error": "Employee not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        employee.delete()

        return Response(
            {"message": "Employee deleted successfully"},
            status=status.HTTP_200_OK
        )