from rest_framework import generics, mixins

from ..models import Employee

from ..serializers import (
    EmployeeSerializer,
    EmployeeNestedSerializer
)


# =========================================
# 1. EMPLOYEE LIST AND CREATE
# =========================================

class EmployeeListCreateMixinView(
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
    generics.GenericAPIView
):

    queryset = Employee.objects.select_related(
        "department"
    ).prefetch_related(
        "skills"
    )

    serializer_class = EmployeeSerializer

    def get(self, request, *args, **kwargs):

        return self.list(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):

        return self.create(request, *args, **kwargs)

    def create(self, request, *args, **kwargs):

        serializer = self.get_serializer(
            data=request.data
        )

        serializer.is_valid(raise_exception=True)

        employee = serializer.save()

        output_serializer = EmployeeNestedSerializer(
            employee
        )

        from rest_framework.response import Response
        from rest_framework import status

        return Response(
            output_serializer.data,
            status=status.HTTP_201_CREATED
        )


# =========================================
# 2. EMPLOYEE DETAIL
# =========================================

class EmployeeDetailMixinView(
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin,
    generics.GenericAPIView
):

    queryset = Employee.objects.select_related(
        "department"
    ).prefetch_related(
        "skills"
    )

    serializer_class = EmployeeSerializer

    def get(self, request, *args, **kwargs):

        return self.retrieve(request, *args, **kwargs)

    def put(self, request, *args, **kwargs):

        return self.update(request, *args, **kwargs)

    def patch(self, request, *args, **kwargs):

        return self.partial_update(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):

        return self.destroy(request, *args, **kwargs)

    def retrieve(self, request, *args, **kwargs):

        employee = self.get_object()

        serializer = EmployeeNestedSerializer(
            employee
        )

        from rest_framework.response import Response

        return Response(serializer.data)

    def update(self, request, *args, **kwargs):

        partial = kwargs.pop("partial", False)

        employee = self.get_object()

        serializer = self.get_serializer(
            employee,
            data=request.data,
            partial=partial
        )

        serializer.is_valid(raise_exception=True)

        employee = serializer.save()

        output_serializer = EmployeeNestedSerializer(
            employee
        )

        from rest_framework.response import Response

        return Response(output_serializer.data)