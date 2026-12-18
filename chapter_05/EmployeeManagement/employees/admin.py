from django.contrib import admin

from .models import (
    Department,
    Skill,
    Employee,
    EmployeeProfile
)


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):

    list_display = [
        "id",
        "name",
        "created_at"
    ]

    search_fields = ["name"]


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):

    list_display = [
        "id",
        "name"
    ]

    search_fields = ["name"]


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):

    list_display = [
        "id",
        "name",
        "email",
        "department",
        "salary",
        "is_active"
    ]

    list_filter = [
        "department",
        "gender",
        "is_active"
    ]

    search_fields = [
        "name",
        "email"
    ]


@admin.register(EmployeeProfile)
class EmployeeProfileAdmin(admin.ModelAdmin):

    list_display = [
        "id",
        "employee",
        "city",
        "state"
    ]

    search_fields = [
        "employee__name",
        "city"
    ]