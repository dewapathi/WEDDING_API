from rest_framework.routers import DefaultRouter
from .views import WeddingViewSet

router = DefaultRouter()
router.register('weddings', WeddingViewSet, basename='wedding')

urlpatterns = router.urls
