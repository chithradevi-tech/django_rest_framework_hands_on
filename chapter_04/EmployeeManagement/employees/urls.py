
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from . import function_views
from .class_views import (
    EmployeeListCreateView,
    EmployeeDetailView
)

from .mixin_views import (
    EmployeeListCreateMixinView,
    EmployeeDetailMixinView
)

from .generic_views import (
    EmployeeListCreateGenericView,
    EmployeeRetrieveUpdateDestroyGenericView
)

from .viewsets.viewset_views import EmployeeViewSet
from .viewsets.generic_viewset_views import EmployeeGenericViewSet
from .viewsets.model_viewset_views import EmployeeModelViewSet
from .viewsets.readonly_viewset_views import EmployeeReadOnlyViewSet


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


urlpatterns = [

    # Function-Based Views
    path(
        "fbv/employees/",
        function_views.employee_list_create
    ),

    path(
        "fbv/employees/<int:pk>/",
        function_views.employee_detail
    ),

    # Class-Based Views
    path(
        "cbv/employees/",
        EmployeeListCreateView.as_view()
    ),

    path(
        "cbv/employees/<int:pk>/",
        EmployeeDetailView.as_view()
    ),

    # Mixins
    path(
        "mixins/employees/",
        EmployeeListCreateMixinView.as_view()
    ),

    path(
        "mixins/employees/<int:pk>/",
        EmployeeDetailMixinView.as_view()
    ),

    # Generic Views
    path(
        "generic/employees/",
        EmployeeListCreateGenericView.as_view()
    ),

    path(
        "generic/employees/<int:pk>/",
        EmployeeRetrieveUpdateDestroyGenericView.as_view()
    ),

    # ViewSets
    path("", include(router.urls)),
]
