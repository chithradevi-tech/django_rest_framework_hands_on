from django.urls import path

from .class_views import (
    EmployeeListAPIView,
    EmployeeDetailAPIView,
    EmployeePathFilterAPIView,
    EmployeeQueryFilterAPIView,
    EmployeeAdvancedFilterAPIView,
    EmployeeSortAPIView,
    EmployeePaginationAPIView,
    EmployeeCompleteSearchAPIView,
    EmployeeStatisticsAPIView,
    EmployeeBulkCreateAPIView,
    EmployeeBulkDeleteAPIView,
    EmployeeExceptionAPIView,
    EmployeeCustomExceptionAPIView,
    EmployeeHeadAPIView,
    EmployeeTraceAPIView
)


urlpatterns = [

    # CRUD

    path('employees/', EmployeeListAPIView.as_view()),

    path('employees/<int:pk>/', EmployeeDetailAPIView.as_view()),

    # Path parameters

    path(
        'employees/department/<str:department>/city/<str:city>/',
        EmployeePathFilterAPIView.as_view()
    ),

    # Query parameters

    path(
        'employees/filter/',
        EmployeeQueryFilterAPIView.as_view()
    ),

    path(
        'employees/advanced-filter/',
        EmployeeAdvancedFilterAPIView.as_view()
    ),

    path(
        'employees/sort/',
        EmployeeSortAPIView.as_view()
    ),

    path(
        'employees/pagination/',
        EmployeePaginationAPIView.as_view()
    ),

    path(
        'employees/complete-search/',
        EmployeeCompleteSearchAPIView.as_view()
    ),

    # Other operations

    path(
        'employees/statistics/',
        EmployeeStatisticsAPIView.as_view()
    ),

    path(
        'employees/bulk-create/',
        EmployeeBulkCreateAPIView.as_view()
    ),

    path(
        'employees/bulk-delete/',
        EmployeeBulkDeleteAPIView.as_view()
    ),

    # Exceptions

    path(
        'exceptions/',
        EmployeeExceptionAPIView.as_view()
    ),

    path(
        'custom-exception/',
        EmployeeCustomExceptionAPIView.as_view()
    ),

    # HTTP methods

    path(
        'employees/head/',
        EmployeeHeadAPIView.as_view()
    ),

    path(
        'employees/trace/',
        EmployeeTraceAPIView.as_view()
    ),

]