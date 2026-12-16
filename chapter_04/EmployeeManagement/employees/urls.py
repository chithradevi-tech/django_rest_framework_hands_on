from django.urls import path
from . import views


urlpatterns = [

    # Department
    path(
        "departments/",
        views.department_list
    ),

    # Skills
    path(
        "skills/",
        views.skill_list
    ),

    # Function Based Views
    path(
        "fbv/employees/",
        views.employee_list
    ),

    path(
        "fbv/employees/<int:pk>/",
        views.employee_detail
    ),

    # Class Based Views
    path(
        "cbv/employees/",
        views.EmployeeListAPIView.as_view()
    ),

    path(
        "cbv/employees/<int:pk>/",
        views.EmployeeDetailAPIView.as_view()
    ),

    # Search
    path(
        "employees/search/",
        views.employee_search
    ),

    # Sorting
    path(
        "employees/sort/",
        views.employee_sort
    ),

    # Pagination
    path(
        "employees/pagination/",
        views.employee_pagination
    ),

    # Employee Profile
    path(
        "employees/<int:employee_id>/profile/",
        views.employee_profile
    ),

]