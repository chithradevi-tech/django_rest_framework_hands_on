from django.contrib import admin

from .models import (
    Department,
    Skill,
    Employee,
    EmployeeProfile
)


admin.site.register(Department)

admin.site.register(Skill)

admin.site.register(Employee)

admin.site.register(EmployeeProfile)