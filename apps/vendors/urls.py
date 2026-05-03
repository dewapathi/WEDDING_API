from rest_framework.routers import DefaultRouter
from .views import VendorViewSet, VendorCategoryViewSet

router = DefaultRouter()
router.register('vendor-categories', VendorCategoryViewSet, basename='vendor-category')
router.register('vendors', VendorViewSet, basename='vendor')

urlpatterns = router.urls
