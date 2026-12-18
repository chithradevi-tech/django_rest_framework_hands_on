from django.urls import path

from . import views


urlpatterns = [

    # Department
    path(
        "departments/",
        views.department_list,
        name="department-list"
    ),

    # Skills
    path(
        "skills/",
        views.skill_list,
        name="skill-list"
    ),

    # Employee FBV
    path(
        "employees/",
        views.employee_list,
        name="employee-list"
    ),

    path(
        "employees/<int:pk>/",
        views.employee_detail,
        name="employee-detail"
    ),

    # Employee CBV
    path(
        "class-employees/",
        views.EmployeeListAPIView.as_view(),
        name="class-employee-list"
    ),

    path(
        "class-employees/<int:pk>/",
        views.EmployeeDetailAPIView.as_view(),
        name="class-employee-detail"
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