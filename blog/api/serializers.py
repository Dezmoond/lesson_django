from rest_framework import serializers
from postapp.models import Event, News, Venue, Ensemble
from users.models import CustomUser


class VenueSerializer(serializers.ModelSerializer):
    class Meta:
        model = Venue
        fields = '__all__'


class EnsembleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ensemble
        fields = '__all__'


class EventSerializer(serializers.ModelSerializer):
    venue = VenueSerializer(read_only=True)
    ensembles = EnsembleSerializer(many=True, read_only=True)
    created_by = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = Event
        fields = '__all__'
        read_only_fields = ('slug', 'created_by')


class NewsSerializer(serializers.ModelSerializer):
    author = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = News
        fields = '__all__'
        read_only_fields = ('slug', 'author', 'created_at', 'updated_at', 'published_at')


class CustomUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 
                 'phone', 'birth_date', 'avatar', 'bio', 'is_verified', 
                 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
