from django.contrib import admin

from .models import (
    Department,
    Skill,
    Employee,
    EmployeeProfile
)


# ==========================================
# 1. DEPARTMENT ADMIN
# ==========================================

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "name",
        "created_at"
    )

    search_fields = (
        "name",
    )


# ==========================================
# 2. SKILL ADMIN
# ==========================================

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "name"
    )

    search_fields = (
        "name",
    )


# ==========================================
# 3. EMPLOYEE ADMIN
# ==========================================

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "name",
        "email",
        "phone",
        "age",
        "salary",
        "gender",
        "department",
        "is_active",
        "joining_date"
    )

    list_filter = (
        "department",
        "gender",
        "is_active",
        "joining_date"
    )

    search_fields = (
        "name",
        "email",
        "phone"
    )


# ==========================================
# 4. EMPLOYEE PROFILE ADMIN
# ==========================================

@admin.register(EmployeeProfile)
class EmployeeProfileAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "employee",
        "city",
        "state",
        "pincode"
    )

    search_fields = (
        "employee__name",
        "employee__email",
        "city",
        "state"
    )