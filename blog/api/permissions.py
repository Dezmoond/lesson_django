from rest_framework import permissions


class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Кастомное право: разрешает редактирование только владельцу объекта.
    """
    
    def has_object_permission(self, request, view, obj):
        # Чтение разрешено всем
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Запись разрешена только владельцу
        return obj.created_by == request.user


class IsEventOwnerOrReadOnly(permissions.BasePermission):
    """
    Право для событий: разрешает редактирование только создателю события.
    """
    
    def has_object_permission(self, request, view, obj):
        # Чтение разрешено всем
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Запись разрешена только создателю события
        return obj.created_by == request.user


class IsNewsAuthorOrReadOnly(permissions.BasePermission):
    """
    Право для новостей: разрешает редактирование только автору новости.
    """
    
    def has_object_permission(self, request, view, obj):
        # Чтение разрешено всем
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Запись разрешена только автору новости
        return obj.author == request.user


class IsAdminOrReadOnly(permissions.BasePermission):
    """
    Право для администраторов: разрешает редактирование только администраторам.
    """
    
    def has_permission(self, request, view):
        # Чтение разрешено всем
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Запись разрешена только администраторам
        return request.user and request.user.is_staff


class IsAuthenticatedOrReadOnlyForVenues(permissions.BasePermission):
    """
    Право для площадок: чтение всем, создание/редактирование только авторизованным.
    """
    
    def has_permission(self, request, view):
        # Чтение разрешено всем
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Запись разрешена только авторизованным пользователям
        return request.user and request.user.is_authenticated


class IsAuthenticatedOrReadOnlyForEnsembles(permissions.BasePermission):
    """
    Право для коллективов: чтение всем, создание/редактирование только авторизованным.
    """
    
    def has_permission(self, request, view):
        # Чтение разрешено всем
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Запись разрешена только авторизованным пользователям
        return request.user and request.user.is_authenticated


class UserProfilePermission(permissions.BasePermission):
    """
    Право для профилей пользователей: пользователи могут редактировать только свой профиль.
    """
    
    def has_object_permission(self, request, view, obj):
        # Чтение разрешено всем
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Запись разрешена только владельцу профиля или администраторам
        return obj == request.user or request.user.is_staff


class CanPublishNews(permissions.BasePermission):
    """
    Право для публикации новостей: только авторизованные пользователи могут публиковать.
    """
    
    def has_permission(self, request, view):
        # Чтение разрешено всем
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Создание разрешено только авторизованным пользователям
        return request.user and request.user.is_authenticated
    
    def has_object_permission(self, request, view, obj):
        # Чтение разрешено всем
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Редактирование разрешено только автору или администраторам
        return obj.author == request.user or request.user.is_staff
