from rest_framework import viewsets

from ..models import Employee

from ..serializers import EmployeeNestedSerializer


# =========================================
# EMPLOYEE READ ONLY MODEL VIEWSET
# =========================================

class EmployeeReadOnlyViewSet(
    viewsets.ReadOnlyModelViewSet
):

    queryset = Employee.objects.select_related(
        "department"
    ).prefetch_related(
        "skills"
    )

    serializer_class = EmployeeNestedSerializer