from rest_framework import (
    mixins,
    viewsets
)

from rest_framework.response import Response

from ..models import Employee

from ..serializers import (
    EmployeeSerializer,
    EmployeeNestedSerializer
)


# =========================================
# EMPLOYEE GENERIC VIEWSET
# =========================================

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
    ).prefetch_related(
        "skills"
    )

    serializer_class = EmployeeSerializer

    def get_serializer_class(self):

        if self.action in ["list", "retrieve"]:
            return EmployeeNestedSerializer

        return EmployeeSerializer

    def create(self, request, *args, **kwargs):

        serializer = self.get_serializer(
            data=request.data
        )

        serializer.is_valid(raise_exception=True)

        employee = serializer.save()

        output_serializer = EmployeeNestedSerializer(
            employee
        )

        return Response(
            output_serializer.data,
            status=201
        )

    def update(self, request, *args, **kwargs):

        partial = kwargs.pop("partial", False)

        employee = self.get_object()

        serializer = EmployeeSerializer(
            employee,
            data=request.data,
            partial=partial
        )

        serializer.is_valid(raise_exception=True)

        employee = serializer.save()

        output_serializer = EmployeeNestedSerializer(
            employee
        )

        return Response(output_serializer.data)