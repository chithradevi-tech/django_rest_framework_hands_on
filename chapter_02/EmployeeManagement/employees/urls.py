from django.urls import path, include

from rest_framework.routers import DefaultRouter

from . import function_views
from . import class_views

from .mixin_views import (
    EmployeeListMixin,
    EmployeeDetailMixin
)

from .generic_views import (
    EmployeeListGenericView,
    EmployeeDetailGenericView
)

from .viewsets.viewset_views import EmployeeViewSet

from .viewsets.generic_viewset_views import (
    EmployeeGenericViewSet
)

from .viewsets.model_viewset_views import (
    EmployeeModelViewSet
)

from .viewsets.readonly_viewset_views import (
    EmployeeReadOnlyViewSet
)


# =========================================
# VIEWSET ROUTER
# =========================================

router = DefaultRouter()

router.register(
    "viewset/employees",
    EmployeeViewSet,
    basename="viewset-employee"
)

router.register(
    "generic-viewset/employees",
    EmployeeGenericViewSet,
    basename="generic-viewset-employee"
)

router.register(
    "model-viewset/employees",
    EmployeeModelViewSet,
    basename="model-viewset-employee"
)

router.register(
    "readonly-viewset/employees",
    EmployeeReadOnlyViewSet,
    basename="readonly-viewset-employee"
)


# =========================================
# URL PATTERNS
# =========================================

urlpatterns = [

    # -------------------------------------
    # FUNCTION BASED VIEWS
    # -------------------------------------

    path(
        "fbv/employees/",
        function_views.employee_list
    ),

    path(
        "fbv/employees/<int:pk>/",
        function_views.employee_detail
    ),

    path(
        "fbv/employees/nested/",
        function_views.employee_nested_list
    ),

    path(
        "fbv/employees/method/",
        function_views.employee_method_list
    ),

    path(
        "fbv/departments/",
        function_views.department_list
    ),

    path(
        "fbv/skills/",
        function_views.skill_list
    ),

    path(
        "fbv/serializer-fields/",
        function_views.serializer_fields_demo
    ),

    path(
        "fbv/advanced-fields/",
        function_views.advanced_fields_demo
    ),

    # -------------------------------------
    # CLASS BASED VIEWS
    # -------------------------------------

    path(
        "cbv/employees/",
        class_views.EmployeeListAPIView.as_view()
    ),

    path(
        "cbv/employees/<int:pk>/",
        class_views.EmployeeDetailAPIView.as_view()
    ),

    # -------------------------------------
    # MIXINS
    # -------------------------------------

    path(
        "mixins/employees/",
        EmployeeListMixin.as_view()
    ),

    path(
        "mixins/employees/<int:pk>/",
        EmployeeDetailMixin.as_view()
    ),

    # -------------------------------------
    # GENERIC VIEWS
    # -------------------------------------

    path(
        "generic/employees/",
        EmployeeListGenericView.as_view()
    ),

    path(
        "generic/employees/<int:pk>/",
        EmployeeDetailGenericView.as_view()
    ),

    # -------------------------------------
    # VIEWSETS
    # -------------------------------------

    path("", include(router.urls)),

]