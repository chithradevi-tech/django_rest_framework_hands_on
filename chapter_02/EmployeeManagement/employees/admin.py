from django.contrib import admin

from .models import (
    Employee,
    Department,
    Skill,
    EmployeeProfile
)


admin.site.register(Employee)

admin.site.register(Department)

admin.site.register(Skill)

admin.site.register(EmployeeProfile)