from django.urls import path

from . import function_views
from . import class_views


urlpatterns = [

    # ==================================
    # Function-Based Views (FBV)
    # ==================================

    path(
        'fbv/employees/',
        function_views.employee_list,
        name='fbv-employee-list'
    ),

    path(
        'fbv/employees/<int:employee_id>/',
        function_views.employee_detail,
        name='fbv-employee-detail'
    ),

    path(
        'fbv/employees/create/',
        function_views.employee_create,
        name='fbv-employee-create'
    ),

    path(
        'fbv/employees/<int:employee_id>/update/',
        function_views.employee_update,
        name='fbv-employee-update'
    ),

    path(
        'fbv/employees/<int:employee_id>/delete/',
        function_views.employee_delete,
        name='fbv-employee-delete'
    ),


    # ==================================
    # Class-Based Views (CBV)
    # ==================================

    path(
        'cbv/employees/',
        class_views.EmployeeListView.as_view(),
        name='cbv-employee-list'
    ),

    path(
        'cbv/employees/<int:employee_id>/',
        class_views.EmployeeDetailView.as_view(),
        name='cbv-employee-detail'
    ),

    path(
        'cbv/employees/create/',
        class_views.EmployeeCreateView.as_view(),
        name='cbv-employee-create'
    ),

    path(
        'cbv/employees/<int:employee_id>/update/',
        class_views.EmployeeUpdateView.as_view(),
        name='cbv-employee-update'
    ),

    path(
        'cbv/employees/<int:employee_id>/delete/',
        class_views.EmployeeDeleteView.as_view(),
        name='cbv-employee-delete'
    ),

]