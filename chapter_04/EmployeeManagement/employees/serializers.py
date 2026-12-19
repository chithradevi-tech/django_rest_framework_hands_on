
from decimal import Decimal

from rest_framework import serializers

from .models import (
    Department,
    Skill,
    Employee,
    EmployeeProfile
)

from .validators import (
    validate_employee_name,
    validate_employee_age,
    validate_employee_salary
)


# ==========================================
# 1. DEPARTMENT MODEL SERIALIZER
# ==========================================

class DepartmentSerializer(serializers.ModelSerializer):

    name = serializers.CharField(
        max_length=100,
        validators=[validate_employee_name]
    )

    class Meta:
        model = Department

        fields = [
            "id",
            "name",
            "description",
            "created_at"
        ]

        read_only_fields = ["id", "created_at"]


# ==========================================
# 2. SKILL MODEL SERIALIZER
# ==========================================

class SkillSerializer(serializers.ModelSerializer):

    class Meta:
        model = Skill

        fields = [
            "id",
            "name"
        ]

        read_only_fields = ["id"]


# ==========================================
# 3. EMPLOYEE MODEL SERIALIZER
# ==========================================

class EmployeeSerializer(serializers.ModelSerializer):

    name = serializers.CharField(
        max_length=100,
        validators=[validate_employee_name]
    )

    age = serializers.IntegerField(
        validators=[validate_employee_age]
    )

    salary = serializers.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[validate_employee_salary]
    )

    # Nested department response
    department = DepartmentSerializer(read_only=True)

    # Nested skills response
    skills = SkillSerializer(
        many=True,
        read_only=True
    )

    # Department ID for POST, PUT and PATCH
    department_id = serializers.PrimaryKeyRelatedField(
        queryset=Department.objects.all(),
        source="department",
        write_only=True
    )

    # Skill IDs for POST, PUT and PATCH
    skill_ids = serializers.PrimaryKeyRelatedField(
        queryset=Skill.objects.all(),
        source="skills",
        many=True,
        required=False,
        write_only=True
    )

    class Meta:
        model = Employee

        fields = [
            "id",
            "name",
            "email",
            "phone",
            "age",
            "salary",
            "gender",
            "joining_date",
            "is_active",
            "department",
            "department_id",
            "skills",
            "skill_ids",
            "created_at",
            "updated_at"
        ]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at"
        ]

    # ======================================
    # EMAIL VALIDATION
    # ======================================

    def validate_email(self, value):

        queryset = Employee.objects.filter(
            email__iexact=value
        )

        if self.instance:
            queryset = queryset.exclude(
                id=self.instance.id
            )

        if queryset.exists():
            raise serializers.ValidationError(
                "Email already exists."
            )

        return value.lower()

    # ======================================
    # OBJECT LEVEL VALIDATION
    # ======================================

    def validate(self, attrs):

        age = attrs.get(
            "age",
            self.instance.age if self.instance else None
        )

        salary = attrs.get(
            "salary",
            self.instance.salary if self.instance else None
        )

        if age is not None and age < 18:
            raise serializers.ValidationError({
                "age": "Employee must be at least 18 years old."
            })

        if salary is not None and salary < Decimal("1000"):
            raise serializers.ValidationError({
                "salary": "Salary must be at least 1000."
            })

        return attrs


# ==========================================
# 4. EMPLOYEE PROFILE MODEL SERIALIZER
# ==========================================

class EmployeeProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = EmployeeProfile

        fields = [
            "id",
            "employee",
            "address",
            "city",
            "state",
            "pincode"
        ]

        read_only_fields = ["id"]
