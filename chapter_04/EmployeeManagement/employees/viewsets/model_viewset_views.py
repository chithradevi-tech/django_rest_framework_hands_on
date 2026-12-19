
from rest_framework import viewsets

from ..models import Employee
from ..serializers import EmployeeSerializer


class EmployeeModelViewSet(viewsets.ModelViewSet):

    queryset = Employee.objects.select_related(
        "department"
    ).prefetch_related("skills")

    serializer_class = EmployeeSerializer
