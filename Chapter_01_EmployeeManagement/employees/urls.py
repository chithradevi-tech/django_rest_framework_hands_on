from django.urls import path

from . import function_views as views


urlpatterns = [

    # CRUD

    path('employees/', views.get_employees),

    path('employees/<int:pk>/', views.get_employee_by_id),

    path('employees/create/', views.create_employee),

    path('employees/update/<int:pk>/', views.update_employee),

    path('employees/patch/<int:pk>/', views.partial_update_employee),

    path('employees/delete/<int:pk>/', views.delete_employee),

    path('employees/delete-no-content/<int:pk>/', views.delete_employee_no_content),

    # Path parameters

    path('employees/department/<str:department>/city/<str:city>/', views.get_employee_by_multiple_path),

    path('employees/details/<str:department>/<str:city>/<int:min_salary>/', views.employee_path_details),

    # Query parameters

    path('employees/search/', views.employee_search),

    path('employees/filter/', views.employee_multiple_filters),

    path('employees/advanced-filter/', views.advanced_employee_filter),

    path('employees/sort/', views.employee_sort),

    path('employees/pagination/', views.employee_pagination),

    path('employees/complete-search/', views.employee_complete_search),

    # Other scenarios

    path('employees/statistics/', views.employee_statistics),

    path('employees/bulk-create/', views.bulk_create_employees),

    path('employees/bulk-delete/', views.bulk_delete_employees),

    path('employees/exists/<int:pk>/', views.employee_exists),

    # HTTP methods

    path('employees/head/', views.employee_head),

    path('employees/options/', views.employee_options),

    path('employees/trace/', views.employee_trace),

    # Exceptions

    path('exceptions/', views.exception_examples),

    path('custom-exception/', views.custom_exception_example),

    path('server-error/', views.server_error_example),

    # Redirect and status

    path('redirect/', views.redirect_examples),

    path('status-code/', views.status_code_examples),

]