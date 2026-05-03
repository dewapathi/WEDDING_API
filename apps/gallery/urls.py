from rest_framework.routers import DefaultRouter
from .views import GalleryAlbumViewSet

router = DefaultRouter()
router.register('albums', GalleryAlbumViewSet, basename='album')

urlpatterns = router.urls
