from rest_framework import serializers


def validate_employee_name(value):

    if len(value.strip()) < 3:
        raise serializers.ValidationError(
            "Name must contain at least 3 characters."
        )

    return value.strip()


def validate_employee_age(value):

    if value < 18:
        raise serializers.ValidationError(
            "Employee must be at least 18 years old."
        )

    if value > 60:
        raise serializers.ValidationError(
            "Employee age cannot exceed 60."
        )

    return value


def validate_employee_salary(value):

    if value <= 0:
        raise serializers.ValidationError(
            "Salary must be greater than zero."
        )

    return value