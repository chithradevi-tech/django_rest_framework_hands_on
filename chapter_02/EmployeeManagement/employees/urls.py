
from django.urls import path

from . import views


urlpatterns = [

    # =====================================
    # FBV - NORMAL SERIALIZER
    # =====================================

    path(
        "fbv/employees/",
        views.employee_list
    ),

    path(
        "fbv/employees/<int:pk>/",
        views.employee_detail
    ),

    # =====================================
    # CBV - MODEL SERIALIZER
    # =====================================

    path(
        "cbv/employees/",
        views.EmployeeListAPIView.as_view()
    ),

    path(
        "cbv/employees/<int:pk>/",
        views.EmployeeDetailAPIView.as_view()
    ),

    # =====================================
    # NESTED SERIALIZERS
    # =====================================

    path(
        "fbv/employees/nested/",
        views.employee_nested_list
    ),

    path(
        "cbv/employees/nested/",
        views.EmployeeNestedAPIView.as_view()
    ),

    # =====================================
    # SERIALIZER FIELD EXAMPLES
    # =====================================

    path(
        "serializer-fields/",
        views.serializer_fields_demo
    ),

    path(
        "advanced-fields/",
        views.advanced_fields_demo
    ),

    # =====================================
    # RELATIONSHIP SERIALIZER
    # =====================================

    path(
        "employees/relationships/",
        views.employee_relationship_list
    ),

    path(
        "employees/relationships/create/",
        views.employee_relationship_create
    ),

    # =====================================
    # DEPARTMENT
    # =====================================

    path(
        "departments/",
        views.department_list
    ),

    # =====================================
    # SKILLS
    # =====================================

    path(
        "skills/",
        views.skill_list
    ),

]
