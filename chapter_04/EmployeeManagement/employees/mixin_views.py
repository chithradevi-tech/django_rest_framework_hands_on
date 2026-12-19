
from rest_framework import generics, mixins, status
from rest_framework.response import Response

from .models import Employee
from .serializers import EmployeeSerializer


class EmployeeListCreateMixinView(
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
    generics.GenericAPIView
):

    queryset = Employee.objects.select_related(
        "department"
    ).prefetch_related("skills")

    serializer_class = EmployeeSerializer

    def get(self, request):

        return self.list(request)

    def post(self, request):

        return self.create(request)


class EmployeeDetailMixinView(
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin,
    generics.GenericAPIView
):

    queryset = Employee.objects.select_related(
        "department"
    ).prefetch_related("skills")

    serializer_class = EmployeeSerializer

    def get(self, request, pk):

        return self.retrieve(request, pk=pk)

    def put(self, request, pk):

        return self.update(request, pk=pk)

    def patch(self, request, pk):

        return self.partial_update(request, pk=pk)

    def delete(self, request, pk):

        return self.destroy(request, pk=pk)
