
from rest_framework import serializers

from .data_store import employees


class EmployeeListSerializer(serializers.ListSerializer):

    def validate(self, data):

        emails = [
            item["email"].lower()
            for item in data
        ]

        if len(emails) != len(set(emails)):

            raise serializers.ValidationError(
                "Duplicate emails in the request are not allowed."
            )

        return data


class EmployeeSerializer(serializers.Serializer):

    id = serializers.IntegerField(read_only=True)

    name = serializers.CharField(
        min_length=3,
        max_length=100
    )

    age = serializers.IntegerField(
        min_value=18,
        max_value=65
    )

    email = serializers.EmailField()

    department = serializers.CharField(
        max_length=100
    )

    salary = serializers.FloatField(
        min_value=0
    )

    city = serializers.CharField(
        max_length=100
    )

    experience = serializers.IntegerField(
        min_value=0
    )

    is_active = serializers.BooleanField(
        required=False,
        default=True
    )

    class Meta:
        list_serializer_class = EmployeeListSerializer

    # =====================================
    # UNKNOWN FIELD VALIDATION
    # =====================================

    def to_internal_value(self, data):

        if hasattr(data, "keys"):

            allowed_fields = set(self.fields.keys())

            unknown_fields = set(data.keys()) - allowed_fields

            if unknown_fields:

                raise serializers.ValidationError({
                    field: "Unknown employee field."
                    for field in unknown_fields
                })

        return super().to_internal_value(data)

    # =====================================
    # FIELD-LEVEL VALIDATION
    # =====================================

    def validate_email(self, value):

        employee_id = self.context.get("employee_id")

        for employee in employees:

            if (
                employee["email"].lower() == value.lower()
                and employee["id"] != employee_id
            ):

                raise serializers.ValidationError(
                    "Email already exists."
                )

        return value

    # =====================================
    # OBJECT-LEVEL VALIDATION
    # =====================================

    def validate(self, data):

        existing_data = {}

        if isinstance(self.instance, dict):
            existing_data = self.instance

        combined_data = {
            **existing_data,
            **data
        }

        age = combined_data.get("age")

        experience = combined_data.get("experience")

        if age is not None and experience is not None:

            if experience > age - 18:

                raise serializers.ValidationError(
                    "Experience cannot exceed working age."
                )

        return data
