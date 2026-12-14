
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status

from .models import Employee, Department, Skill

from .serializers import (
    EmployeeSerializer,
    EmployeeModelSerializer,
    EmployeeNestedSerializer,
    AllFieldsSerializer,
    AdvancedFieldsSerializer,
    EmployeeRelationshipSerializer,
    DepartmentSerializer,
    SkillSerializer,
    EmployeeProfileSerializer
)


# =====================================================
# PART 1: FUNCTION-BASED VIEWS (NORMAL SERIALIZER)
# =====================================================


# -----------------------------------------------------
# 1. EMPLOYEE LIST - GET
# 2. EMPLOYEE CREATE - POST
# -----------------------------------------------------

@api_view(["GET", "POST"])
def employee_list(request):

    if request.method == "GET":

        employees = Employee.objects.all()

        serializer = EmployeeSerializer(
            employees,
            many=True
        )

        return Response(serializer.data)

    elif request.method == "POST":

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


# -----------------------------------------------------
# 3. EMPLOYEE DETAIL - GET
# 4. EMPLOYEE UPDATE - PUT
# 5. EMPLOYEE PARTIAL UPDATE - PATCH
# 6. EMPLOYEE DELETE - DELETE
# -----------------------------------------------------

@api_view(["GET", "PUT", "PATCH", "DELETE"])
def employee_detail(request, pk):

    try:

        employee = Employee.objects.get(pk=pk)

    except Employee.DoesNotExist:

        return Response(
            {"error": "Employee not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    # GET
    if request.method == "GET":

        serializer = EmployeeSerializer(employee)

        return Response(serializer.data)

    # PUT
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

    # PATCH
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

    # DELETE
    elif request.method == "DELETE":

        employee.delete()

        return Response(
            {
                "message": "Employee deleted successfully"
            },
            status=status.HTTP_200_OK
        )


# =====================================================
# PART 2: CLASS-BASED VIEWS (MODELSERIALIZER)
# =====================================================


# -----------------------------------------------------
# 7. EMPLOYEE LIST - GET
# 8. EMPLOYEE CREATE - POST
# -----------------------------------------------------

class EmployeeListAPIView(APIView):

    def get(self, request):

        employees = Employee.objects.all()

        serializer = EmployeeModelSerializer(
            employees,
            many=True
        )

        return Response(serializer.data)

    def post(self, request):

        serializer = EmployeeModelSerializer(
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


# -----------------------------------------------------
# 9. EMPLOYEE DETAIL - GET
# 10. EMPLOYEE UPDATE - PUT
# 11. EMPLOYEE PARTIAL UPDATE - PATCH
# 12. EMPLOYEE DELETE - DELETE
# -----------------------------------------------------

class EmployeeDetailAPIView(APIView):

    def get_object(self, pk):

        try:

            return Employee.objects.get(pk=pk)

        except Employee.DoesNotExist:

            return None

    # GET
    def get(self, request, pk):

        employee = self.get_object(pk)

        if employee is None:

            return Response(
                {"error": "Employee not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = EmployeeModelSerializer(employee)

        return Response(serializer.data)

    # PUT
    def put(self, request, pk):

        employee = self.get_object(pk)

        if employee is None:

            return Response(
                {"error": "Employee not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = EmployeeModelSerializer(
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

    # PATCH
    def patch(self, request, pk):

        employee = self.get_object(pk)

        if employee is None:

            return Response(
                {"error": "Employee not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = EmployeeModelSerializer(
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

    # DELETE
    def delete(self, request, pk):

        employee = self.get_object(pk)

        if employee is None:

            return Response(
                {"error": "Employee not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        employee.delete()

        return Response(
            {
                "message": "Employee deleted successfully"
            },
            status=status.HTTP_200_OK
        )


# =====================================================
# PART 3: NESTED SERIALIZER APIs
# =====================================================


# -----------------------------------------------------
# 13. NESTED EMPLOYEE LIST - FBV
# -----------------------------------------------------

@api_view(["GET"])
def employee_nested_list(request):

    employees = Employee.objects.select_related(
        "department",
        "profile"
    ).prefetch_related("skills")

    serializer = EmployeeNestedSerializer(
        employees,
        many=True
    )

    return Response(serializer.data)


# -----------------------------------------------------
# 14. NESTED EMPLOYEE LIST - CBV
# -----------------------------------------------------

class EmployeeNestedAPIView(APIView):

    def get(self, request):

        employees = Employee.objects.select_related(
            "department",
            "profile"
        ).prefetch_related("skills")

        serializer = EmployeeNestedSerializer(
            employees,
            many=True
        )

        return Response(serializer.data)


# =====================================================
# PART 4: ALL SERIALIZER FIELD EXAMPLES
# =====================================================


# -----------------------------------------------------
# 15. TEST ALL SERIALIZER FIELDS
# -----------------------------------------------------

@api_view(["POST"])
def serializer_fields_demo(request):

    serializer = AllFieldsSerializer(
        data=request.data
    )

    if serializer.is_valid():

        return Response(
            {
                "message": "All fields are valid",
                "validated_data": serializer.validated_data,
                "serialized_data": serializer.data
            },
            status=status.HTTP_200_OK
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# =====================================================
# PART 5: ADVANCED SERIALIZER FIELD EXAMPLES
# =====================================================


# -----------------------------------------------------
# 16. TEST ADVANCED FIELDS
# -----------------------------------------------------

@api_view(["POST"])
def advanced_fields_demo(request):

    serializer = AdvancedFieldsSerializer(
        data=request.data
    )

    if serializer.is_valid():

        return Response(
            {
                "message": "Advanced fields validated",
                "validated_data": serializer.validated_data
            },
            status=status.HTTP_200_OK
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# =====================================================
# PART 6: RELATIONSHIP SERIALIZER
# =====================================================


# -----------------------------------------------------
# 17. EMPLOYEE RELATIONSHIP LIST
# -----------------------------------------------------

@api_view(["GET"])
def employee_relationship_list(request):

    employees = Employee.objects.select_related(
        "department"
    )

    serializer = EmployeeRelationshipSerializer(
        employees,
        many=True
    )

    return Response(serializer.data)


# -----------------------------------------------------
# 18. CREATE EMPLOYEE USING RELATIONSHIP SERIALIZER
# -----------------------------------------------------

@api_view(["POST"])
def employee_relationship_create(request):

    serializer = EmployeeRelationshipSerializer(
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


# =====================================================
# PART 7: DEPARTMENT APIs
# =====================================================


# -----------------------------------------------------
# 19. DEPARTMENT LIST - GET
# 20. DEPARTMENT CREATE - POST
# -----------------------------------------------------

@api_view(["GET", "POST"])
def department_list(request):

    if request.method == "GET":

        departments = Department.objects.all()

        serializer = DepartmentSerializer(
            departments,
            many=True
        )

        return Response(serializer.data)

    elif request.method == "POST":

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


# =====================================================
# PART 8: SKILL APIs
# =====================================================


# -----------------------------------------------------
# 21. SKILL LIST - GET
# 22. SKILL CREATE - POST
# -----------------------------------------------------

@api_view(["GET", "POST"])
def skill_list(request):

    if request.method == "GET":

        skills = Skill.objects.all()

        serializer = SkillSerializer(
            skills,
            many=True
        )

        return Response(serializer.data)

    elif request.method == "POST":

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
