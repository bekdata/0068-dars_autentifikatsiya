from django.contrib import admin
from django.urls import path, include, re_path
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

# Swagger uchun SchemaView yaratish
schema_view = get_schema_view(
   openapi.Info(
      title="Labor System API",
      default_version='v1', # Loyiha versiyasi
      description="Product, Category, Filter va JWT integratsiyasi",
      contact=openapi.Contact(email="contact@bek.local"),
   ),
   public=True,
   permission_classes=[permissions.AllowAny],
)

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Versiyalangan API yo'llari
    re_path(r'^api/(?P<version>v1|v2)/', include('bloog.urls')),
    
    # Autentifikatsiya
    path('auth/', include('djoser.urls')),
    path('auth/', include('djoser.urls.jwt')),
    
    # Swagger va ReDoc manzillari
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
]