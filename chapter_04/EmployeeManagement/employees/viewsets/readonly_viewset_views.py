
from rest_framework import viewsets

from ..models import Employee
from ..serializers import EmployeeSerializer


class EmployeeReadOnlyViewSet(
    viewsets.ReadOnlyModelViewSet
):

    queryset = Employee.objects.select_related(
        "department"
    ).prefetch_related("skills")

    serializer_class = EmployeeSerializer
