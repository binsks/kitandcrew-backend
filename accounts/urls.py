from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .import views

urlpatterns = [
    path('register/', views.register_user, name='register'),
    path('login/', views.login_user, name='login'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('users/',views.user_list,name='user-list'),
    path('users/<int:pk>/status/',views.update_user_status,name='update-user-status'),
]