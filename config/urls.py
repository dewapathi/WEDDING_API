from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

API_V1 = 'api/v1/'

urlpatterns = [
    path('admin/', admin.site.urls),
    path(API_V1, include('apps.locations.urls')),
    path(API_V1, include('apps.weddings.urls')),
    path(API_V1, include('apps.ads.urls')),
    path(API_V1, include('apps.vendors.urls')),
    path(API_V1, include('apps.gallery.urls')),
    path(API_V1, include('apps.inquiries.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
