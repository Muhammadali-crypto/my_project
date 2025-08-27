from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
import requests

from .models import Product, UserProfile
from .serializers import ProductSerializer, RegisterSerializer, LoginSerializer, UserSerializer

class ProductListAPIView(APIView):
    def get(self, request):
        products = Product.objects.all()
        serializer = ProductSerializer(products, many=True, context={'request': request})
        return Response(serializer.data)
    
    def post(self, request):
        try:
            serializer = ProductSerializer(data=request.data, context={'request': request})
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class RegisterAPIView(APIView):
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            login(request, user)
            user_serializer = UserSerializer(user, context={'request': request})
            return Response({
                'message': 'Пользователь успешно зарегистрирован',
                'user': user_serializer.data
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class LoginAPIView(APIView):
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.validated_data['user']
            login(request, user)
            user_serializer = UserSerializer(user, context={'request': request})
            return Response({
                'message': 'Успешный вход',
                'user': user_serializer.data
            })
        return Response({
            'error': 'Неверный логин или пароль. Попробуйте войти заново.'
        }, status=status.HTTP_400_BAD_REQUEST)

class LogoutAPIView(APIView):
    def post(self, request):
        logout(request)
        return Response({'message': 'Успешный выход'})

class UserProfileAPIView(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        user_serializer = UserSerializer(request.user, context={'request': request})
        return Response(user_serializer.data)

@api_view(['POST'])
def send_product_data(request):
    try:
        product = Product.objects.latest('id')
        serializer = ProductSerializer(product, context={'request': request})
        response = requests.post("http://localhost:3000/products", json=serializer.data, timeout=5)
        return Response({"message": "Отправлено", "status": response.status_code})
    except Product.DoesNotExist:
        return Response({"error": "Нет продуктов"}, status=404)
    except requests.RequestException as e:
        return Response({"error": str(e)}, status=500)

@api_view(['POST'])
def register_user(request):
    username = request.data.get('username')
    email = request.data.get('email')
    password = request.data.get('password')

    if not username or not email or not password:
        return Response({'error': 'Все поля обязательны'}, status=status.HTTP_400_BAD_REQUEST)

    if User.objects.filter(username=username).exists():
        return Response({'error': 'Имя уже занято'}, status=status.HTTP_400_BAD_REQUEST)

    User.objects.create_user(username=username, email=email, password=password)
    return Response({'message': 'Пользователь создан'}, status=status.HTTP_201_CREATED)
