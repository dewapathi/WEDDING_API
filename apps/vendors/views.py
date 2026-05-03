from rest_framework import viewsets, mixins
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from .models import Vendor, VendorCategory
from .serializers import VendorListSerializer, VendorDetailSerializer, VendorCategorySerializer
from .filters import VendorFilter
from . import selectors


class VendorCategoryViewSet(mixins.ListModelMixin, viewsets.GenericViewSet):
    serializer_class = VendorCategorySerializer

    def get_queryset(self):
        return selectors.get_active_categories()


class VendorViewSet(
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    viewsets.GenericViewSet,
):
    filterset_class = VendorFilter
    search_fields = ['name', 'tagline', 'description']
    ordering_fields = ['price_from', 'views_count', 'created_at']

    def get_queryset(self):
        return selectors.get_active_vendors()

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return VendorDetailSerializer
        return VendorListSerializer

    def get_object(self):
        queryset = self.get_queryset()
        obj = get_object_or_404(queryset, slug=self.kwargs['pk'])
        self.check_object_permissions(self.request, obj)
        return obj

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        from . import services
        services.increment_vendor_views(vendor=instance)
        serializer = self.get_serializer(instance)
        return Response(serializer.data)

    @action(detail=False, methods=['get'], url_path='featured')
    def featured(self, request):
        qs = self.get_queryset().filter(is_featured=True)
        serializer = VendorListSerializer(qs, many=True, context={'request': request})
        return Response(serializer.data)
