from rest_framework.routers import DefaultRouter
from .views import MangalaAdViewSet

router = DefaultRouter()
router.register('mangala-ads', MangalaAdViewSet, basename='mangala-ad')

urlpatterns = router.urls
