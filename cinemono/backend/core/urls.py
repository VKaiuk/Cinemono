from django.urls import path
from .views import RegistrationView, LoginView, UserView
from rest_framework_simplejwt.views import TokenRefreshView
urlpatterns = [
    path("register/", RegistrationView.as_view(), name='register'),
    path("login/", LoginView.as_view(), name='login'),
    path("refresh/", TokenRefreshView.as_view(), name='token-refresh'),
    path("user-info/", UserView.as_view(), name='user-info')
]