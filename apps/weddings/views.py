from rest_framework import viewsets, mixins
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from .models import Wedding
from .serializers import WeddingListSerializer, WeddingDetailSerializer
from .filters import WeddingFilter
from . import selectors


class WeddingViewSet(
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    viewsets.GenericViewSet,
):
    filterset_class = WeddingFilter
    search_fields = ['bride_name', 'groom_name', 'venue_name', 'title']
    ordering_fields = ['wedding_date', 'created_at']

    def get_queryset(self):
        return selectors.get_published_weddings()

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return WeddingDetailSerializer
        return WeddingListSerializer

    def get_object(self):
        queryset = self.get_queryset()
        lookup = self.kwargs.get('pk')
        obj = get_object_or_404(queryset, slug=lookup)
        self.check_object_permissions(self.request, obj)
        return obj

    @action(detail=False, methods=['get'], url_path='featured')
    def featured(self, request):
        qs = selectors.get_featured_weddings()
        serializer = WeddingListSerializer(qs, many=True, context={'request': request})
        return Response(serializer.data)
