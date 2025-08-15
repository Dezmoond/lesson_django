from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.authtoken.models import Token
from rest_framework.authtoken.serializers import AuthTokenSerializer
from django.contrib.auth import authenticate
from django.utils import timezone
from datetime import timedelta


class TokenViewSet(viewsets.ViewSet):
    """
    ViewSet для управления токенами авторизации.
    """
    
    @action(detail=False, methods=['post'], permission_classes=[AllowAny])
    def obtain_token(self, request):
        """
        Получить токен авторизации по логину и паролю.
        """
        serializer = AuthTokenSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.validated_data['user']
            token, created = Token.objects.get_or_create(user=user)
            
            return Response({
                'token': token.key,
                'user_id': user.pk,
                'username': user.username,
                'created': created
            })
        else:
            return Response(
                serializer.errors, 
                status=status.HTTP_400_BAD_REQUEST
            )
    
    @action(detail=False, methods=['post'], permission_classes=[IsAuthenticated])
    def refresh_token(self, request):
        """
        Обновить токен авторизации.
        """
        # Удаляем старый токен
        Token.objects.filter(user=request.user).delete()
        
        # Создаем новый токен
        token = Token.objects.create(user=request.user)
        
        return Response({
            'token': token.key,
            'user_id': request.user.pk,
            'username': request.user.username,
            'refreshed': True
        })
    
    @action(detail=False, methods=['delete'], permission_classes=[IsAuthenticated])
    def revoke_token(self, request):
        """
        Отозвать токен авторизации.
        """
        Token.objects.filter(user=request.user).delete()
        return Response({'message': 'Token revoked successfully'})
    
    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated])
    def token_info(self, request):
        """
        Получить информацию о текущем токене.
        """
        try:
            token = Token.objects.get(user=request.user)
            return Response({
                'token': token.key,
                'user_id': request.user.pk,
                'username': request.user.username,
                'created': token.created,
                'is_active': True
            })
        except Token.DoesNotExist:
            return Response(
                {'error': 'No token found for this user'}, 
                status=status.HTTP_404_NOT_FOUND
            )
    
    @action(detail=False, methods=['post'], permission_classes=[AllowAny])
    def login(self, request):
        """
        Альтернативный метод входа с получением токена.
        """
        username = request.data.get('username')
        password = request.data.get('password')
        
        if not username or not password:
            return Response(
                {'error': 'Username and password are required'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        user = authenticate(username=username, password=password)
        
        if user:
            token, created = Token.objects.get_or_create(user=user)
            return Response({
                'token': token.key,
                'user_id': user.pk,
                'username': user.username,
                'first_name': user.first_name,
                'last_name': user.last_name,
                'email': user.email,
                'is_staff': user.is_staff,
                'created': created
            })
        else:
            return Response(
                {'error': 'Invalid credentials'}, 
                status=status.HTTP_401_UNAUTHORIZED
            )
