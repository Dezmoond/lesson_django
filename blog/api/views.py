from rest_framework import viewsets, permissions, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from postapp.models import Event, News, Venue, Ensemble
from users.models import CustomUser
from .serializers import (
    EventSerializer, NewsSerializer, VenueSerializer, 
    EnsembleSerializer, CustomUserSerializer
)
from .permissions import (
    IsEventOwnerOrReadOnly, IsNewsAuthorOrReadOnly, 
    IsAuthenticatedOrReadOnlyForVenues, IsAuthenticatedOrReadOnlyForEnsembles,
    UserProfilePermission, CanPublishNews
)


class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    permission_classes = [IsEventOwnerOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'venue', 'date']
    search_fields = ['name', 'description']
    ordering_fields = ['date', 'time', 'name']
    ordering = ['date', 'time']

    @action(detail=False, methods=['get'])
    def upcoming(self, request):
        """Получить предстоящие события"""
        events = Event.objects.upcoming()
        serializer = self.get_serializer(events, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def past(self, request):
        """Получить прошедшие события"""
        events = Event.objects.past()
        serializer = self.get_serializer(events, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def today(self, request):
        """Получить события на сегодня"""
        events = Event.objects.today()
        serializer = self.get_serializer(events, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def this_week(self, request):
        """Получить события на текущую неделю"""
        events = Event.objects.this_week()
        serializer = self.get_serializer(events, many=True)
        return Response(serializer.data)

    def perform_create(self, serializer):
        """Автоматически устанавливаем создателя события"""
        serializer.save(created_by=self.request.user)


class NewsViewSet(viewsets.ModelViewSet):
    queryset = News.objects.all()
    serializer_class = NewsSerializer
    permission_classes = [CanPublishNews]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'is_published', 'author']
    search_fields = ['title', 'content', 'excerpt']
    ordering_fields = ['published_at', 'created_at', 'title']
    ordering = ['-published_at']

    @action(detail=False, methods=['get'])
    def published(self, request):
        """Получить только опубликованные новости"""
        news = News.objects.published()
        serializer = self.get_serializer(news, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def recent(self, request):
        """Получить последние новости"""
        limit = int(request.query_params.get('limit', 5))
        news = News.objects.recent(limit)
        serializer = self.get_serializer(news, many=True)
        return Response(serializer.data)

    def perform_create(self, serializer):
        """Автоматически устанавливаем автора новости"""
        serializer.save(author=self.request.user)


class VenueViewSet(viewsets.ModelViewSet):
    queryset = Venue.objects.all()
    serializer_class = VenueSerializer
    permission_classes = [IsAuthenticatedOrReadOnlyForVenues]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'description', 'address']
    ordering_fields = ['name']
    ordering = ['name']


class EnsembleViewSet(viewsets.ModelViewSet):
    queryset = Ensemble.objects.all()
    serializer_class = EnsembleSerializer
    permission_classes = [IsAuthenticatedOrReadOnlyForEnsembles]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'description']
    ordering_fields = ['name']
    ordering = ['name']


class CustomUserViewSet(viewsets.ModelViewSet):
    queryset = CustomUser.objects.all()
    serializer_class = CustomUserSerializer
    permission_classes = [UserProfilePermission]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['username', 'first_name', 'last_name', 'email']
    ordering_fields = ['username', 'date_joined']
    ordering = ['-date_joined']

    @action(detail=False, methods=['get'])
    def me(self, request):
        """Получить информацию о текущем пользователе"""
        serializer = self.get_serializer(request.user)
        return Response(serializer.data)
