from rest_framework import serializers
from .models import CustomUser, Category, Ad

class CustomUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ('id', 'username', 'first_name', 'last_name', 'email', 'user_type')

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ('id', 'name', 'slug')

class AdSerializer(serializers.ModelSerializer):
    seller = CustomUserSerializer(read_only=True)

    class Meta:
        model = Ad
        fields = ('id', 'title', 'description', 'price', 'category', 'seller', 'created_at', 'updated_at', 'is_featured')
        read_only_fields = ('seller',)
