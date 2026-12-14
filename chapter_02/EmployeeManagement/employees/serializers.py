
from rest_framework import serializers

from .models import (
    Employee,
    Department,
    Skill,
    EmployeeProfile
)

from .validators import (
    validate_employee_age,
    validate_employee_salary,
    validate_employee_name
)


# =====================================================
# PART 1: NORMAL SERIALIZER
# =====================================================

class EmployeeSerializer(serializers.Serializer):

    # String fields
    name = serializers.CharField(
        max_length=100,
        validators=[validate_employee_name]
    )

    email = serializers.EmailField()

    phone = serializers.CharField(
        max_length=15,
        required=False,
        allow_blank=True
    )

    # Numeric fields
    age = serializers.IntegerField(
        validators=[validate_employee_age]
    )

    salary = serializers.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[validate_employee_salary]
    )

    # Choice field
    gender = serializers.ChoiceField(
        choices=["Male", "Female", "Other"]
    )

    # Date field
    joining_date = serializers.DateField()

    # Boolean field
    is_active = serializers.BooleanField(
        default=True
    )

    # Relationship field
    department = serializers.PrimaryKeyRelatedField(
        queryset=Department.objects.all()
    )

    # Field-level validation
    def validate_email(self, value):

        if Employee.objects.filter(email=value).exists():
            raise serializers.ValidationError(
                "Email already exists."
            )

        return value

    # Object-level validation
    def validate(self, attrs):

        if attrs["salary"] < 1000:
            raise serializers.ValidationError(
                "Salary must be at least 1000."
            )

        return attrs

    # Create employee
    def create(self, validated_data):

        return Employee.objects.create(**validated_data)

    # Update employee
    def update(self, instance, validated_data):

        for field, value in validated_data.items():
            setattr(instance, field, value)

        instance.save()

        return instance


# =====================================================
# PART 2: MODEL SERIALIZER
# =====================================================

class EmployeeModelSerializer(serializers.ModelSerializer):

    # Custom field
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

    # Read-only field
    department_name = serializers.CharField(
        source="department.name",
        read_only=True
    )

    class Meta:

        model = Employee

        fields = "__all__"

        read_only_fields = [
            "created_at",
            "updated_at"
        ]

    # Field-level validation
    def validate_email(self, value):

        queryset = Employee.objects.filter(email=value)

        if self.instance:
            queryset = queryset.exclude(
                pk=self.instance.pk
            )

        if queryset.exists():
            raise serializers.ValidationError(
                "Email already exists."
            )

        return value

    # Object-level validation
    def validate(self, attrs):

        salary = attrs.get(
            "salary",
            self.instance.salary if self.instance else None
        )

        if salary is not None and salary < 1000:
            raise serializers.ValidationError(
                "Salary must be at least 1000."
            )

        return attrs


# =====================================================
# PART 3: DEPARTMENT SERIALIZER
# =====================================================

class DepartmentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Department
        fields = "__all__"


# =====================================================
# PART 4: SKILL SERIALIZER
# =====================================================

class SkillSerializer(serializers.ModelSerializer):

    class Meta:
        model = Skill
        fields = "__all__"


# =====================================================
# PART 5: EMPLOYEE PROFILE SERIALIZER
# =====================================================

class EmployeeProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = EmployeeProfile

        fields = [
            "address",
            "city",
            "state",
            "pincode"
        ]


# =====================================================
# PART 6: NESTED SERIALIZER
# =====================================================

class EmployeeNestedSerializer(serializers.ModelSerializer):

    department = DepartmentSerializer(
        read_only=True
    )

    skills = SkillSerializer(
        many=True,
        read_only=True
    )

    profile = EmployeeProfileSerializer(
        read_only=True
    )

    class Meta:
        model = Employee

        fields = "__all__"


# =====================================================
# PART 7: ALL SERIALIZER FIELD EXAMPLES
# =====================================================

class AllFieldsSerializer(serializers.Serializer):

    # String fields
    name = serializers.CharField(max_length=100)

    description = serializers.CharField(
        required=False,
        allow_blank=True
    )

    email = serializers.EmailField()

    url = serializers.URLField()

    slug = serializers.SlugField()

    regex_code = serializers.RegexField(
        regex=r"^[A-Z]{3}[0-9]{3}$"
    )

    # Numeric fields
    age = serializers.IntegerField()

    rating = serializers.FloatField()

    salary = serializers.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    # Boolean
    is_active = serializers.BooleanField()

    # Date and time
    joining_date = serializers.DateField()

    created_at = serializers.DateTimeField()

    start_time = serializers.TimeField()

    duration = serializers.DurationField()

    # Choice fields
    gender = serializers.ChoiceField(
        choices=["Male", "Female", "Other"]
    )

    skills = serializers.MultipleChoiceField(
        choices=["Python", "Django", "React", "SQL"]
    )

    # Other fields
    employee_uuid = serializers.UUIDField()

    ip_address = serializers.IPAddressField()

    # List field
    marks = serializers.ListField(
        child=serializers.IntegerField()
    )

    # Dictionary field
    address = serializers.DictField(
        child=serializers.CharField()
    )

    # JSON field
    extra_data = serializers.JSONField()

    # Read-only
    status = serializers.CharField(
        read_only=True,
        default="Submitted"
    )

    # Write-only
    password = serializers.CharField(
        write_only=True
    )

    # Default
    country = serializers.CharField(
        default="India"
    )


# =====================================================
# PART 8: ADVANCED SERIALIZER FIELDS
# =====================================================

class AdvancedFieldsSerializer(serializers.Serializer):

    document = serializers.FileField(
        required=False
    )

    profile_image = serializers.ImageField(
        required=False
    )

    employee_id = serializers.IntegerField(
        read_only=True
    )

    secret_key = serializers.CharField(
        write_only=True
    )

    full_name = serializers.SerializerMethodField()

    def get_full_name(self, obj):

        return obj.name.upper()


# =====================================================
# PART 9: RELATIONSHIP FIELD EXAMPLES
# =====================================================

class EmployeeRelationshipSerializer(serializers.ModelSerializer):

    department = serializers.PrimaryKeyRelatedField(
        queryset=Department.objects.all()
    )

    department_name = serializers.StringRelatedField(
        source="department",
        read_only=True
    )

    department_by_name = serializers.SlugRelatedField(
        source="department",
        slug_field="name",
        queryset=Department.objects.all(),
        write_only=True,
        required=False
    )

    class Meta:

        model = Employee

        fields = [
            "id",
            "name",
            "department",
            "department_name",
            "department_by_name"
        ]
