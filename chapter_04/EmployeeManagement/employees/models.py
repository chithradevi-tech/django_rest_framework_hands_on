from django.db import models


# ==========================================
# 1. DEPARTMENT MODEL
# ==========================================

class Department(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True
    )

    description = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.name


# ==========================================
# 2. SKILL MODEL
# ==========================================

class Skill(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True
    )

    def __str__(self):
        return self.name


# ==========================================
# 3. EMPLOYEE MODEL
# ==========================================

class Employee(models.Model):

    GENDER_CHOICES = [
        ("Male", "Male"),
        ("Female", "Female"),
        ("Other", "Other"),
    ]

    name = models.CharField(
        max_length=100
    )

    email = models.EmailField(
        unique=True
    )

    phone = models.CharField(
        max_length=15,
        blank=True
    )

    age = models.PositiveIntegerField()

    salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES
    )

    joining_date = models.DateField()

    is_active = models.BooleanField(
        default=True
    )

    department = models.ForeignKey(
        Department,
        on_delete=models.PROTECT,
        related_name="employees"
    )

    skills = models.ManyToManyField(
        Skill,
        related_name="employees",
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.name


# ==========================================
# 4. EMPLOYEE PROFILE MODEL
# ==========================================

class EmployeeProfile(models.Model):

    employee = models.OneToOneField(
        Employee,
        on_delete=models.CASCADE,
        related_name="profile"
    )

    address = models.TextField()

    city = models.CharField(
        max_length=100
    )

    state = models.CharField(
        max_length=100
    )

    pincode = models.CharField(
        max_length=10
    )

    def __str__(self):
        return f"{self.employee.name} Profile"