from django.shortcuts import render
from .serializers import LoginSerializer, RegistrationSerializer, UserSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
# Create your views here.

class UserView(APIView):
    permission_classes = (IsAuthenticated,)
    def get(self, request):
        user=request.user
        return Response(
            {
                "id": user.id,
                "username": user.username,
                "email": user.email
            }
        )

class RegistrationView(APIView):
    permission_classes = (AllowAny,)
    def post(self, request):
        serializer = RegistrationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(
            serializer.validated_data,
            status=status.HTTP_201_CREATED
        )

class LoginView(APIView):
    permission_classes=(AllowAny,)

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        return Response(
            serializer.validated_data,
            status=status.HTTP_200_OK
        )