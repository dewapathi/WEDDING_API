from rest_framework import mixins, viewsets, status
from rest_framework.response import Response

from .models import Inquiry
from .serializers import InquiryCreateSerializer
from . import services


class InquiryViewSet(mixins.CreateModelMixin, viewsets.GenericViewSet):
    serializer_class = InquiryCreateSerializer
    queryset = Inquiry.objects.none()

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        inquiry = services.create_inquiry(data=serializer.validated_data)
        return Response(
            InquiryCreateSerializer(inquiry).data,
            status=status.HTTP_201_CREATED,
        )
