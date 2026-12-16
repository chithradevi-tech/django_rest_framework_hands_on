from django.urls import path
from . import views

urlpatterns = [

    # Department API
    path(
        "departments/",
        views.department_list,
        name="department-list"
    ),

    # Skills API
    path(
        "skills/",
        views.skill_list,
        name="skill-list"
    ),

    # Employee CRUD - Function Based Views
    path(
        "fbv/employees/",
        views.employee_list,
        name="fbv-employee-list"
    ),

    path(
        "fbv/employees/<int:pk>/",
        views.employee_detail,
        name="fbv-employee-detail"
    ),

    # Employee CRUD - Class Based Views
    path(
        "cbv/employees/",
        views.EmployeeListAPIView.as_view(),
        name="cbv-employee-list"
    ),

    path(
        "cbv/employees/<int:pk>/",
        views.EmployeeDetailAPIView.as_view(),
        name="cbv-employee-detail"
    ),

    # Search
    path(
        "employees/search/",
        views.employee_search,
        name="employee-search"
    ),

    # Sorting
    path(
        "employees/sort/",
        views.employee_sort,
        name="employee-sort"
    ),

    # Pagination
    path(
        "employees/pagination/",
        views.employee_pagination,
        name="employee-pagination"
    ),

    # Employee Profile
    path(
        "employees/<int:employee_id>/profile/",
        views.employee_profile,
        name="employee-profile"
    ),
]