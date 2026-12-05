"""
URL configuration for settings project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include

from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from usuarios.serializers import MyTokenObtainPairSerializer
from usuarios.routers import router as usuarios_routers
from catalogo.routers import router as catalogo_routers
from ventas.routers import router as ventas_routers

from drf_spectacular.views import (SpectacularAPIView,SpectacularSwaggerView)
urlpatterns = [
    path('admin/', admin.site.urls),

    path('api/token/', TokenObtainPairView.as_view(serializer_class=MyTokenObtainPairSerializer), name='token_obtain'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Documentación interactiva
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/schema/swagger/',SpectacularSwaggerView.as_view(url_name='schema'),name='swagger-ui'),


    path('api/usuarios/', include(usuarios_routers.urls)),
    path('api/catalogo/', include(catalogo_routers.urls)),
    path('api/ventas/', include(ventas_routers.urls)),
]
