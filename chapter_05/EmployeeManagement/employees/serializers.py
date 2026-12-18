from rest_framework import serializers

from .models import (
    Department,
    Skill,
    Employee,
    EmployeeProfile
)


# --------------------------------
# Department ModelSerializer
# --------------------------------

class DepartmentSerializer(serializers.ModelSerializer):

    employee_count = serializers.SerializerMethodField()

    class Meta:
        model = Department

        fields = [
            "id",
            "name",
            "description",
            "employee_count",
            "created_at",
        ]

        read_only_fields = [
            "id",
            "created_at",
            "employee_count",
        ]

    def get_employee_count(self, obj):
        return obj.employees.count()

    def validate_name(self, value):

        queryset = Department.objects.filter(
            name__iexact=value
        )

        if self.instance:
            queryset = queryset.exclude(
                id=self.instance.id
            )

        if queryset.exists():
            raise serializers.ValidationError(
                "Department already exists."
            )

        return value


# --------------------------------
# Skill ModelSerializer
# --------------------------------

class SkillSerializer(serializers.ModelSerializer):

    class Meta:
        model = Skill

        fields = "__all__"

        read_only_fields = ["id"]

    def validate_name(self, value):

        queryset = Skill.objects.filter(
            name__iexact=value
        )

        if self.instance:
            queryset = queryset.exclude(
                id=self.instance.id
            )

        if queryset.exists():
            raise serializers.ValidationError(
                "Skill already exists."
            )

        return value


# --------------------------------
# Employee Profile ModelSerializer
# --------------------------------

class EmployeeProfileSerializer(serializers.ModelSerializer):

    employee_name = serializers.CharField(
        source="employee.name",
        read_only=True
    )

    employee_id = serializers.PrimaryKeyRelatedField(
        queryset=Employee.objects.all(),
        source="employee"
    )

    class Meta:
        model = EmployeeProfile

        fields = [
            "id",
            "employee_id",
            "employee_name",
            "address",
            "city",
            "state",
            "pincode",
        ]

        read_only_fields = ["id", "employee_name"]

    def validate_pincode(self, value):

        if not value.isdigit():
            raise serializers.ValidationError(
                "Pincode must contain only digits."
            )

        if len(value) != 6:
            raise serializers.ValidationError(
                "Pincode must contain exactly 6 digits."
            )

        return value


# --------------------------------
# Employee ModelSerializer
# --------------------------------

class EmployeeSerializer(serializers.ModelSerializer):

    department_details = DepartmentSerializer(
        source="department",
        read_only=True
    )

    department_id = serializers.PrimaryKeyRelatedField(
        queryset=Department.objects.all(),
        source="department",
        write_only=True
    )

    skill_details = SkillSerializer(
        source="skills",
        many=True,
        read_only=True
    )

    skill_ids = serializers.PrimaryKeyRelatedField(
        queryset=Skill.objects.all(),
        source="skills",
        many=True,
        write_only=True,
        required=False
    )

    profile = EmployeeProfileSerializer(read_only=True)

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
            "department_id",
            "department_details",
            "skill_ids",
            "skill_details",
            "profile",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]

        extra_kwargs = {
            "email": {
                "required": True
            },
            "salary": {
                "min_value": 0
            },
            "age": {
                "min_value": 18
            },
        }

    # Field-level validation

    def validate_name(self, value):

        if len(value.strip()) < 3:
            raise serializers.ValidationError(
                "Employee name must contain at least 3 characters."
            )

        return value.strip()

    def validate_phone(self, value):

        if not value.isdigit():
            raise serializers.ValidationError(
                "Phone number must contain only digits."
            )

        if len(value) < 10 or len(value) > 15:
            raise serializers.ValidationError(
                "Phone number must contain 10 to 15 digits."
            )

        return value

    # Object-level validation

    def validate(self, data):

        age = data.get(
            "age",
            getattr(self.instance, "age", None)
        )

        if age is not None and age < 18:
            raise serializers.ValidationError({
                "age": "Employee must be at least 18 years old."
            })

        return data

    # Custom create method

    def create(self, validated_data):

        skills = validated_data.pop(
            "skills",
            []
        )

        employee = Employee.objects.create(
            **validated_data
        )

        employee.skills.set(skills)

        return employee

    # Custom update method

    def update(self, instance, validated_data):

        skills = validated_data.pop(
            "skills",
            None
        )

        for field, value in validated_data.items():
            setattr(instance, field, value)

        instance.save()

        if skills is not None:
            instance.skills.set(skills)

        return instance