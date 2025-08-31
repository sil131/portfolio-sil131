from rest_framework import generics
from .models import CustomUser, Category, Ad
from .serializers import CustomUserSerializer, CategorySerializer, AdSerializer
from django.contrib.auth import get_user_model

User = get_user_model()

class AdListCreateView(generics.ListCreateAPIView):
    queryset = Ad.objects.all()
    serializer_class = AdSerializer

    def perform_create(self, serializer):
        # For now, we'll assign a default user.
        # In a real app, this would be `self.request.user`.
        default_user = User.objects.first()
        if not default_user:
            # Create a dummy user if none exist, for development purposes.
            default_user = User.objects.create_user(username='defaultuser', password='password')
        serializer.save(seller=default_user)

class AdDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Ad.objects.all()
    serializer_class = AdSerializer

class CategoryListView(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class UserListView(generics.ListAPIView):
    queryset = CustomUser.objects.all()
    serializer_class = CustomUserSerializer
