from rest_framework import viewsets, mixins, status
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import MangalaAd
from .serializers import (
    MangalaAdListSerializer,
    MangalaAdDetailSerializer,
    MangalaAdCreateSerializer,
)
from .filters import MangalaAdFilter
from . import selectors, services


class MangalaAdViewSet(
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    mixins.CreateModelMixin,
    viewsets.GenericViewSet,
):
    filterset_class = MangalaAdFilter
    search_fields = ['first_name', 'profession', 'education']
    ordering_fields = ['age', 'created_at', 'is_premium']

    def get_queryset(self):
        return selectors.get_active_ads()

    def get_serializer_class(self):
        if self.action == 'create':
            return MangalaAdCreateSerializer
        if self.action == 'retrieve':
            return MangalaAdDetailSerializer
        return MangalaAdListSerializer

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        services.increment_ad_views(ad=instance)
        serializer = self.get_serializer(instance)
        return Response(serializer.data)

    def create(self, request, *args, **kwargs):
        serializer = MangalaAdCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        ad = services.create_mangala_ad(data=serializer.validated_data)
        return Response(
            MangalaAdDetailSerializer(ad, context={'request': request}).data,
            status=status.HTTP_201_CREATED,
        )

    @action(detail=False, methods=['get'], url_path='premium')
    def premium(self, request):
        qs = selectors.get_premium_ads()
        serializer = MangalaAdListSerializer(qs, many=True, context={'request': request})
        return Response(serializer.data)
