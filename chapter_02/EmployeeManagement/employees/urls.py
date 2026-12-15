from django.urls import path

from . import views

urlpatterns = [

    # FBV
    path(
        "fbv/employees/",
        views.employee_list
    ),

    path(
        "fbv/employees/<int:pk>/",
        views.employee_detail
    ),

    # CBV
    path(
        "cbv/employees/",
        views.EmployeeListAPIView.as_view()
    ),

    path(
        "cbv/employees/<int:pk>/",
        views.EmployeeDetailAPIView.as_view()
    ),

    # Nested serializers
    path(
        "fbv/employees/nested/",
        views.employee_nested_list
    ),

    path(
        "cbv/employees/nested/",
        views.EmployeeNestedAPIView.as_view()
    ),

    # Serializer method field
    path(
        "employees/method-field/",
        views.employee_method_list
    ),

    # Serializer fields
    path(
        "serializer-fields/",
        views.serializer_fields_demo
    ),

    # Advanced fields
    path(
        "advanced-fields/",
        views.advanced_fields_demo
    ),

    # Departments
    path(
        "departments/",
        views.department_list
    ),

    # Skills
    path(
        "skills/",
        views.skill_list
    ),
]