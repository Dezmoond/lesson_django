from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    EventViewSet, NewsViewSet, VenueViewSet, 
    EnsembleViewSet, CustomUserViewSet
)

router = DefaultRouter()
router.register(r'events', EventViewSet)
router.register(r'news', NewsViewSet)
router.register(r'venues', VenueViewSet)
router.register(r'ensembles', EnsembleViewSet)
router.register(r'users', CustomUserViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('api-auth/', include('rest_framework.urls')),
]
