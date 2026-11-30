"""
URL configuration for config project.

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
from django.urls import path , include
from django.urls import path
import ExpeditionsApp 
import VehiculesApp
import OffresApp
import EntreprisesApp
from ExpeditionsApp.api_views import ExpeditionViewSet
from EntreprisesApp.api_views import EntrepriseViewSet
from OffresApp.api_views import OffresViewSet
from VehiculesApp.api_views import VehiculeViewSet
from rest_framework.authtoken.views import obtain_auth_token


from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('expeditions',ExpeditionViewSet)
router.register('Entreprise',EntrepriseViewSet)
router.register('Offre',OffresViewSet)
router.register('Vehicule',VehiculeViewSet)


urlpatterns = [
    path('api/',include(router.urls)),
    path('api/auth/token/', obtain_auth_token),
    path('api-auth/', include('rest_framework.urls')),
    path('admin/', admin.site.urls),
    path('expedition/',include('ExpeditionsApp.urls') ),
    path('vehicule/',include('VehiculesApp.urls') ),
    path('offre/',include('OffresApp.urls') ),
    path('entreprise/',include('EntreprisesApp.urls') ),
]
