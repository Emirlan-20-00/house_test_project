from rest_framework import serializers
from .models import *
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ('username', 'email', 'password', 'last_name', 'first_name')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = Profile.objects.create_user(**validated_data)
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError('Неверные учетные данные')

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ['username']


class PropertyPhotosSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyPhotos
        fields = ['image']


class PropertyListSerializer(serializers.ModelSerializer):
    images = PropertyPhotosSerializer(many=True, read_only=True)

    class Meta:
        model = Property
        fields = ['id', 'title', 'price', 'images']


class PropertyCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Property
        fields = ['id', 'title', 'types', 'description', 'region', 'city', 'address', 'area', 'price', 'rooms',
                  'floor', 'total_floor', 'images', 'documents', 'seller', 'created_date']


class PropertyDeleteUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Property
        fields = '__all__'


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'


class PropertyDetailSerializer(serializers.ModelSerializer):
    seller = ProfileSerializer(read_only=True)
    images = PropertyPhotosSerializer(many=True, read_only=True)

    class Meta:
        model = Property
        fields = ['id', 'title',  'images', 'types', 'description', 'region', 'city', 'address', 'area', 'price',
                  'rooms', 'floor', 'total_floor', 'documents', 'seller']
