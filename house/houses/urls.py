from django.urls import path, include
from .views import *
from rest_framework import routers


router = routers.SimpleRouter()
router.register(r'profile', ProfileViewSet, basename='profile_list')
router.register(r'review', ReviewViewSet, basename='review_list')
router.register(r'property_ph', PropertyPhotosViewSet, basename='room_list')


urlpatterns = [
    path('', include(router.urls)),

    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),

    path('', PropertyListAPIView.as_view(), name='property_list'),
    path('<int:pk>/', PropertyDetailAPIView.as_view(), name='property_detail'),
    path('create/', PropertyCreteAPIView.as_view(), name='create')


]
