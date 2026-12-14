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


class EmployeeSerializer(serializers.Serializer):

    name = serializers.CharField(
        max_length=100,
        validators=[validate_employee_name]
    )

    age = serializers.IntegerField(
        validators=[validate_employee_age]
    )

    email = serializers.EmailField()

    phone = serializers.CharField(
        max_length=15,
        required=False,
        allow_blank=True
    )

    salary = serializers.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[validate_employee_salary]
    )

    gender = serializers.ChoiceField(
        choices=["Male", "Female", "Other"]
    )

    joining_date = serializers.DateField()

    is_active = serializers.BooleanField(default=True)

    department = serializers.PrimaryKeyRelatedField(
        queryset=Department.objects.all()
    )

    def validate_email(self, value):

        if Employee.objects.filter(email=value).exists():
            raise serializers.ValidationError(
                "Email already exists."
            )

        return value

    def validate(self, attrs):

        if attrs["salary"] < 1000:
            raise serializers.ValidationError(
                "Salary must be at least 1000."
            )

        return attrs

    def create(self, validated_data):

        return Employee.objects.create(**validated_data)

    def update(self, instance, validated_data):

        for field, value in validated_data.items():

            setattr(instance, field, value)

        instance.save()

        return instance