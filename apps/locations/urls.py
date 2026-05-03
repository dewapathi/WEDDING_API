from rest_framework.routers import DefaultRouter
from .views import ProvinceViewSet, CityViewSet

router = DefaultRouter()
router.register('provinces', ProvinceViewSet, basename='province')
router.register('cities', CityViewSet, basename='city')

urlpatterns = router.urls
