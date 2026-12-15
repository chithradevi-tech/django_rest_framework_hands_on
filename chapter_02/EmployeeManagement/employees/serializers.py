from rest_framework import serializers

from .data_store import (
    employees,
    departments,
    skills
)

from .validators import (
    validate_employee_name,
    validate_employee_age,
    validate_employee_salary
)


# =========================================
# 1. DEPARTMENT SERIALIZER
# =========================================

class DepartmentSerializer(serializers.Serializer):

    id = serializers.IntegerField(read_only=True)

    name = serializers.CharField(
        max_length=100,
        validators=[validate_employee_name]
    )

    description = serializers.CharField(
        required=False,
        allow_blank=True
    )


# =========================================
# 2. SKILL SERIALIZER
# =========================================

class SkillSerializer(serializers.Serializer):

    id = serializers.IntegerField(read_only=True)

    name = serializers.CharField(max_length=100)


# =========================================
# 3. EMPLOYEE SERIALIZER
# =========================================

class EmployeeSerializer(serializers.Serializer):

    id = serializers.IntegerField(read_only=True)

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

    age = serializers.IntegerField(
        validators=[validate_employee_age]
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

    department_id = serializers.IntegerField(write_only=True)

    skill_ids = serializers.ListField(
        child=serializers.IntegerField(),
        required=False,
        write_only=True
    )

    created_at = serializers.DateTimeField(read_only=True)

    # -------------------------------------
    # FIELD LEVEL VALIDATION
    # -------------------------------------

    def validate_email(self, value):

        current_id = None

        if self.instance:
            current_id = self.instance["id"]

        for employee in employees:

            if (
                employee["email"].lower() == value.lower()
                and employee["id"] != current_id
            ):
                raise serializers.ValidationError(
                    "Email already exists."
                )

        return value.lower()

    # -------------------------------------
    # OBJECT LEVEL VALIDATION
    # -------------------------------------

    def validate(self, attrs):

        age = attrs.get(
            "age",
            self.instance["age"] if self.instance else None
        )

        salary = attrs.get(
            "salary",
            self.instance["salary"] if self.instance else None
        )

        if age is not None and age < 18:
            raise serializers.ValidationError(
                {"age": "Employee must be at least 18 years old."}
            )

        if salary is not None and salary < 1000:
            raise serializers.ValidationError(
                {"salary": "Salary must be at least 1000."}
            )

        department_id = attrs.get(
            "department_id",
            self.instance["department"]["id"] if self.instance else None
        )

        if department_id is not None:

            department = next(
                (
                    item for item in departments
                    if item["id"] == department_id
                ),
                None
            )

            if department is None:
                raise serializers.ValidationError(
                    {"department_id": "Invalid department ID."}
                )

        skill_ids = attrs.get(
            "skill_ids",
            (
                [skill["id"] for skill in self.instance["skills"]]
                if self.instance else []
            )
        )

        valid_skill_ids = {skill["id"] for skill in skills}

        invalid_ids = [
            skill_id for skill_id in skill_ids
            if skill_id not in valid_skill_ids
        ]

        if invalid_ids:
            raise serializers.ValidationError(
                {"skill_ids": f"Invalid skill IDs: {invalid_ids}"}
            )

        return attrs

    # -------------------------------------
    # CREATE METHOD
    # -------------------------------------

    def create(self, validated_data):

        from . import data_store

        department_id = validated_data.pop("department_id")

        skill_ids = validated_data.pop("skill_ids", [])

        department = next(
            item for item in departments
            if item["id"] == department_id
        )

        selected_skills = [
            item for item in skills
            if item["id"] in skill_ids
        ]

        employee = {
            "id": data_store.next_employee_id,
            **validated_data,
            "department": department,
            "skills": selected_skills,
            "created_at": "2026-12-15"
        }

        employees.append(employee)

        data_store.next_employee_id += 1

        return employee

    # -------------------------------------
    # UPDATE METHOD
    # -------------------------------------

    def update(self, instance, validated_data):

        department_id = validated_data.pop(
            "department_id",
            instance["department"]["id"]
        )

        skill_ids = validated_data.pop(
            "skill_ids",
            [skill["id"] for skill in instance["skills"]]
        )

        department = next(
            item for item in departments
            if item["id"] == department_id
        )

        selected_skills = [
            item for item in skills
            if item["id"] in skill_ids
        ]

        instance.update(validated_data)

        instance["department"] = department

        instance["skills"] = selected_skills

        return instance


# =========================================
# 4. NESTED EMPLOYEE SERIALIZER
# =========================================

class EmployeeNestedSerializer(serializers.Serializer):

    id = serializers.IntegerField(read_only=True)

    name = serializers.CharField()

    email = serializers.EmailField()

    age = serializers.IntegerField()

    salary = serializers.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    department = DepartmentSerializer(read_only=True)

    skills = SkillSerializer(many=True, read_only=True)

    is_active = serializers.BooleanField()


# =========================================
# 5. SERIALIZER METHOD FIELD DEMO
# =========================================

class EmployeeMethodSerializer(serializers.Serializer):

    id = serializers.IntegerField()

    name = serializers.CharField()

    email = serializers.EmailField()

    full_name = serializers.SerializerMethodField()

    salary_category = serializers.SerializerMethodField()

    def get_full_name(self, obj):

        return obj["name"].upper()

    def get_salary_category(self, obj):

        salary = float(obj["salary"])

        if salary >= 50000:
            return "High Salary"

        return "Normal Salary"


# =========================================
# 6. ALL SERIALIZER FIELD TYPES DEMO
# =========================================

class AllFieldsSerializer(serializers.Serializer):

    name = serializers.CharField(max_length=100)

    email = serializers.EmailField()

    website = serializers.URLField(required=False)

    slug = serializers.SlugField(required=False)

    age = serializers.IntegerField()

    rating = serializers.FloatField(required=False)

    salary = serializers.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    is_active = serializers.BooleanField(default=True)

    joining_date = serializers.DateField()

    joining_time = serializers.TimeField(required=False)

    joining_datetime = serializers.DateTimeField(required=False)

    duration = serializers.DurationField(required=False)

    gender = serializers.ChoiceField(
        choices=["Male", "Female", "Other"]
    )

    skills = serializers.MultipleChoiceField(
        choices=["Python", "React", "Django"],
        required=False
    )

    tags = serializers.ListField(
        child=serializers.CharField(),
        required=False
    )

    details = serializers.DictField(
        child=serializers.CharField(),
        required=False
    )

    extra_data = serializers.JSONField(required=False)

    password = serializers.CharField(write_only=True)

    country = serializers.CharField(default="India")

    status = serializers.CharField(
        default="Active",
        read_only=True
    )


# =========================================
# 7. ADVANCED SERIALIZER FIELDS
# =========================================

class AdvancedFieldsSerializer(serializers.Serializer):

    document = serializers.FileField(required=False)

    profile_image = serializers.ImageField(required=False)

    employee_id = serializers.IntegerField(read_only=True)

    secret_key = serializers.CharField(write_only=True)

    name = serializers.CharField()

    full_name = serializers.SerializerMethodField()

    def get_full_name(self, obj):

        return obj["name"].upper()