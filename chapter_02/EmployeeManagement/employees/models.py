from django.db import models


class Department(models.Model):

    name = models.CharField(max_length=100)

    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Skill(models.Model):

    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Employee(models.Model):

    GENDER_CHOICES = [
        ("Male", "Male"),
        ("Female", "Female"),
        ("Other", "Other"),
    ]

    name = models.CharField(max_length=100)

    age = models.IntegerField()

    email = models.EmailField(unique=True)

    phone = models.CharField(max_length=15, blank=True)

    salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES
    )

    joining_date = models.DateField()

    is_active = models.BooleanField(default=True)

    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name="employees"
    )

    skills = models.ManyToManyField(
        Skill,
        blank=True,
        related_name="employees"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class EmployeeProfile(models.Model):

    employee = models.OneToOneField(
        Employee,
        on_delete=models.CASCADE,
        related_name="profile"
    )

    address = models.TextField()

    city = models.CharField(max_length=100)

    state = models.CharField(max_length=100)

    pincode = models.CharField(max_length=10)

    def __str__(self):
        return self.employee.name