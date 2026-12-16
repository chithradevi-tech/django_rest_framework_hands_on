from decimal import Decimal, InvalidOperation

from rest_framework import serializers

from .models import (
    Department,
    Skill,
    Employee,
    EmployeeProfile
)


# ======================================
# 1. DEPARTMENT SERIALIZER
# ======================================

class DepartmentSerializer(serializers.Serializer):

    id = serializers.IntegerField(read_only=True)

    name = serializers.CharField(
        max_length=100
    )

    description = serializers.CharField(
        required=False,
        allow_blank=True,
        allow_null=True
    )

    created_at = serializers.DateTimeField(read_only=True)

    def validate_name(self, value):

        value = value.strip()

        if not value:
            raise serializers.ValidationError(
                "Department name cannot be empty."
            )

        existing = Department.objects.filter(name__iexact=value)

        if self.instance:
            existing = existing.exclude(id=self.instance.id)

        if existing.exists():
            raise serializers.ValidationError(
                "Department already exists."
            )

        return value

    def create(self, validated_data):

        return Department.objects.create(**validated_data)

    def update(self, instance, validated_data):

        instance.name = validated_data.get(
            "name",
            instance.name
        )

        instance.description = validated_data.get(
            "description",
            instance.description
        )

        instance.save()

        return instance


# ======================================
# 2. SKILL SERIALIZER
# ======================================

class SkillSerializer(serializers.Serializer):

    id = serializers.IntegerField(read_only=True)

    name = serializers.CharField(max_length=100)

    def validate_name(self, value):

        value = value.strip()

        if not value:
            raise serializers.ValidationError(
                "Skill name cannot be empty."
            )

        existing = Skill.objects.filter(name__iexact=value)

        if self.instance:
            existing = existing.exclude(id=self.instance.id)

        if existing.exists():
            raise serializers.ValidationError(
                "Skill already exists."
            )

        return value

    def create(self, validated_data):

        return Skill.objects.create(**validated_data)

    def update(self, instance, validated_data):

        instance.name = validated_data.get(
            "name",
            instance.name
        )

        instance.save()

        return instance


# ======================================
# 3. EMPLOYEE SERIALIZER
# ======================================

class EmployeeSerializer(serializers.Serializer):

    id = serializers.IntegerField(read_only=True)

    name = serializers.CharField(
        max_length=100
    )

    email = serializers.EmailField()

    phone = serializers.CharField(
        max_length=15,
        required=False,
        allow_blank=True
    )

    age = serializers.IntegerField(
        min_value=1,
        max_value=120
    )

    salary = serializers.DecimalField(
        max_digits=10,
        decimal_places=2,
        min_value=Decimal("0.00")
    )

    gender = serializers.ChoiceField(
        choices=["Male", "Female", "Other"]
    )

    joining_date = serializers.DateField()

    is_active = serializers.BooleanField(
        required=False,
        default=True
    )

    # Read-only nested department details
    department = DepartmentSerializer(read_only=True)

    # Write-only department ID
    department_id = serializers.IntegerField(
        write_only=True
    )

    # Read-only skill details
    skill_details = serializers.SerializerMethodField()

    # Write-only skill IDs
    skill_ids = serializers.ListField(
        child=serializers.IntegerField(),
        write_only=True,
        required=False
    )

    created_at = serializers.DateTimeField(read_only=True)

    updated_at = serializers.DateTimeField(read_only=True)


    # FIELD LEVEL VALIDATION
    def validate_name(self, value):

        value = value.strip()

        if not value:
            raise serializers.ValidationError(
                "Name cannot be empty."
            )

        return value


    def validate_email(self, value):

        existing = Employee.objects.filter(
            email__iexact=value
        )

        if self.instance:
            existing = existing.exclude(
                id=self.instance.id
            )

        if existing.exists():
            raise serializers.ValidationError(
                "Email already exists."
            )

        return value.lower()


    def validate_phone(self, value):

        if value and not value.isdigit():
            raise serializers.ValidationError(
                "Phone must contain only digits."
            )

        return value


    # OBJECT LEVEL VALIDATION
    def validate(self, data):

        department_id = data.get("department_id")

        try:

            department = Department.objects.get(
                id=department_id
            )

            data["department"] = department

        except Department.DoesNotExist:

            raise serializers.ValidationError({
                "department_id": "Invalid department ID."
            })


        skill_ids = data.get("skill_ids", [])

        if len(skill_ids) != len(set(skill_ids)):

            raise serializers.ValidationError({
                "skill_ids": "Duplicate skill IDs are not allowed."
            })

        skills = Skill.objects.filter(
            id__in=skill_ids
        )

        if skills.count() != len(skill_ids):

            raise serializers.ValidationError({
                "skill_ids": "One or more skill IDs are invalid."
            })

        data["skills"] = list(skills)

        return data


    # SERIALIZER METHOD FIELD
    def get_skill_details(self, obj):

        return [
            {
                "id": skill.id,
                "name": skill.name
            }
            for skill in obj.skills.all()
        ]


    # CREATE METHOD
    def create(self, validated_data):

        skills = validated_data.pop("skills", [])

        validated_data.pop("department_id", None)
        validated_data.pop("skill_ids", None)

        employee = Employee.objects.create(
            **validated_data
        )

        employee.skills.set(skills)

        return employee


    # UPDATE METHOD
    def update(self, instance, validated_data):

        skills = validated_data.pop(
            "skills",
            None
        )

        validated_data.pop("department_id", None)
        validated_data.pop("skill_ids", None)

        for field, value in validated_data.items():

            setattr(instance, field, value)

        instance.save()

        if skills is not None:
            instance.skills.set(skills)

        return instance


# ======================================
# 4. EMPLOYEE PROFILE SERIALIZER
# ======================================

class EmployeeProfileSerializer(serializers.Serializer):

    id = serializers.IntegerField(read_only=True)

    employee_id = serializers.IntegerField(
        write_only=True
    )

    employee_name = serializers.CharField(
        source="employee.name",
        read_only=True
    )

    address = serializers.CharField()

    city = serializers.CharField(max_length=100)

    state = serializers.CharField(max_length=100)

    pincode = serializers.CharField(max_length=10)


    def validate_employee_id(self, value):

        if not Employee.objects.filter(id=value).exists():

            raise serializers.ValidationError(
                "Invalid employee ID."
            )

        return value


    def create(self, validated_data):

        employee_id = validated_data.pop("employee_id")

        employee = Employee.objects.get(
            id=employee_id
        )

        profile, created = EmployeeProfile.objects.update_or_create(
            employee=employee,
            defaults=validated_data
        )

        return profile


    def update(self, instance, validated_data):

        validated_data.pop("employee_id", None)

        for field, value in validated_data.items():

            setattr(instance, field, value)

        instance.save()

        return instance