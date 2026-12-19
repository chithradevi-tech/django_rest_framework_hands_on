
from rest_framework import (
    viewsets,
    mixins
)

from ..models import Employee
from ..serializers import EmployeeSerializer


class EmployeeGenericViewSet(
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin,
    viewsets.GenericViewSet
):

    queryset = Employee.objects.select_related(
        "department"
    ).prefetch_related("skills")

    serializer_class = EmployeeSerializer
