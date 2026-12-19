
from rest_framework import generics

from .models import Employee
from .serializers import EmployeeSerializer


class EmployeeListCreateGenericView(
    generics.ListCreateAPIView
):

    queryset = Employee.objects.select_related(
        "department"
    ).prefetch_related("skills")

    serializer_class = EmployeeSerializer


class EmployeeRetrieveUpdateDestroyGenericView(
    generics.RetrieveUpdateDestroyAPIView
):

    queryset = Employee.objects.select_related(
        "department"
    ).prefetch_related("skills")

    serializer_class = EmployeeSerializer
