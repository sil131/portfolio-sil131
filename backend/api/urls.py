from django.urls import path
from .views import AdListCreateView, AdDetailView, CategoryListView, UserListView

urlpatterns = [
    path('ads/', AdListCreateView.as_view(), name='ad-list-create'),
    path('ads/<int:pk>/', AdDetailView.as_view(), name='ad-detail'),
    path('categories/', CategoryListView.as_view(), name='category-list'),
    path('users/', UserListView.as_view(), name='user-list'),
]
