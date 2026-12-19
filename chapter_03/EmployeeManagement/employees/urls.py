from django.urls import path, include

from rest_framework.routers import DefaultRouter

from . import function_views
from . import class_views

from .mixin_views import (
    EmployeeListCreateMixinView,
    EmployeeDetailMixinView
)

from .generic_views import (
    EmployeeListCreateGenericView,
    EmployeeRetrieveUpdateDestroyGenericView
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
# ROUTER
# =========================================

router = DefaultRouter()

router.register(
    "viewset/employees",
    EmployeeViewSet,
    basename="employee-viewset"
)

router.register(
    "generic-viewset/employees",
    EmployeeGenericViewSet,
    basename="employee-generic-viewset"
)

router.register(
    "model-viewset/employees",
    EmployeeModelViewSet,
    basename="employee-model-viewset"
)

router.register(
    "readonly-viewset/employees",
    EmployeeReadOnlyViewSet,
    basename="employee-readonly-viewset"
)


# =========================================
# URL PATTERNS
# =========================================

urlpatterns = [

    # FBV
    path(
        "fbv/employees/",
        function_views.employee_list_create
    ),

    path(
        "fbv/employees/<int:pk>/",
        function_views.employee_detail
    ),

    # CBV
    path(
        "cbv/employees/",
        class_views.EmployeeListCreateView.as_view()
    ),

    path(
        "cbv/employees/<int:pk>/",
        class_views.EmployeeDetailView.as_view()
    ),

    # MIXINS
    path(
        "mixins/employees/",
        EmployeeListCreateMixinView.as_view()
    ),

    path(
        "mixins/employees/<int:pk>/",
        EmployeeDetailMixinView.as_view()
    ),

    # GENERIC VIEWS
    path(
        "generic/employees/",
        EmployeeListCreateGenericView.as_view()
    ),

    path(
        "generic/employees/<int:pk>/",
        EmployeeRetrieveUpdateDestroyGenericView.as_view()
    ),

    # VIEWSETS
    path(
        "",
        include(router.urls)
    ),
]