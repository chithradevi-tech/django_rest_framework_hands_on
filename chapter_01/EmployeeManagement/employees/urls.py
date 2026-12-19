from django.urls import path

from . import function_views
from . import class_views

from rest_framework.routers import DefaultRouter

from . import mixin_views
from . import generic_views

from .viewsets.viewset_views import EmployeeViewSet
from .viewsets.generic_viewset_views import EmployeeGenericViewSet
from .viewsets.model_viewset_views import EmployeeModelViewSet
from .viewsets.readonly_viewset_views import EmployeeReadOnlyViewSet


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

    # =====================================
    # MIXINS
    # =====================================

    path(
        'mixins/employees/',
        mixin_views.EmployeeListView.as_view(),
        name='mixin-employee-list'
    ),

    path(
        'mixins/employees/<int:employee_id>/',
        mixin_views.EmployeeDetailView.as_view(),
        name='mixin-employee-detail'
    ),

    path(
        'mixins/employees/create/',
        mixin_views.EmployeeCreateView.as_view(),
        name='mixin-employee-create'
    ),

    path(
        'mixins/employees/<int:employee_id>/update/',
        mixin_views.EmployeeUpdateView.as_view(),
        name='mixin-employee-update'
    ),

    path(
        'mixins/employees/<int:employee_id>/delete/',
        mixin_views.EmployeeDeleteView.as_view(),
        name='mixin-employee-delete'
    ),


    # =====================================
    # GENERIC VIEWS
    # =====================================

    path(
        'generic/employees/',
        generic_views.EmployeeListView.as_view(),
        name='generic-employee-list'
    ),

    path(
        'generic/employees/<int:employee_id>/',
        generic_views.EmployeeDetailView.as_view(),
        name='generic-employee-detail'
    ),

    path(
        'generic/employees/create/',
        generic_views.EmployeeCreateView.as_view(),
        name='generic-employee-create'
    ),

    path(
        'generic/employees/<int:employee_id>/update/',
        generic_views.EmployeeUpdateView.as_view(),
        name='generic-employee-update'
    ),

    path(
        'generic/employees/<int:employee_id>/delete/',
        generic_views.EmployeeDeleteView.as_view(),
        name='generic-employee-delete'
    ),

]

# =====================================
# VIEWSETS
# =====================================

router = DefaultRouter()

router.register(
    'viewset/employees',
    EmployeeViewSet,
    basename='viewset-employee'
)

router.register(
    'generic-viewset/employees',
    EmployeeGenericViewSet,
    basename='generic-viewset-employee'
)

router.register(
    'model-viewset/employees',
    EmployeeModelViewSet,
    basename='model-viewset-employee'
)

router.register(
    'readonly-viewset/employees',
    EmployeeReadOnlyViewSet,
    basename='readonly-viewset-employee'
)

urlpatterns += router.urls