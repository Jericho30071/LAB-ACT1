from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken import views as drf_authtoken_views
from .views import (
    register, login, profile, ProjectViewSet, TaskViewSet
)

router = DefaultRouter()
router.register(r'projects', ProjectViewSet, basename='project')
router.register(r'tasks', TaskViewSet, basename='task')

urlpatterns = [
    # Authentication endpoints
    path('register/', register, name='register'),
    path('login/', login, name='login'),
    path('profile/', profile, name='profile'),
    path('token/', drf_authtoken_views.obtain_auth_token, name='token'),
    
    # API ViewSet routes
    path('', include(router.urls)),
]
