from rest_framework import viewsets, mixins
from django.shortcuts import get_object_or_404

from .models import GalleryAlbum
from .serializers import GalleryAlbumListSerializer, GalleryAlbumDetailSerializer


class GalleryAlbumViewSet(mixins.ListModelMixin, mixins.RetrieveModelMixin, viewsets.GenericViewSet):
    def get_queryset(self):
        return GalleryAlbum.objects.filter(is_public=True).prefetch_related('images')

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return GalleryAlbumDetailSerializer
        return GalleryAlbumListSerializer

    def get_object(self):
        return get_object_or_404(self.get_queryset(), slug=self.kwargs['pk'])
