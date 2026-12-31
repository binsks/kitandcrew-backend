from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view,permission_classes
from rest_framework.response import Response
from rest_framework import status
from .serializers import RegisterSerializer
from django.contrib.auth.models import User
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from rest_framework.permissions import IsAdminUser
# Create your views here.
@api_view(['POST'])
def register_user(request):
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        return Response({"message": f"User created successfully with username: {user.username}"}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def login_user(request):
    username = request.data.get('username')
    password = request.data.get('password')

    user = authenticate(username=username, password=password)
    if user is not None:
        refresh = RefreshToken.for_user(user)
        return Response({
            "message": "Login successful",
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        })
    else:
        return Response({"error": "Invalid username or password"}, status=status.HTTP_401_UNAUTHORIZED)
    
    

@api_view(['GET'])
@permission_classes([IsAdminUser])
def user_list(request):
    users = User.objects.all().order_by('-date_joined')

    user_data = users.values(
        'id',
        'username',
        'email',
        'first_name',
        'last_name',
        'is_active',
        'date_joined'
    )

    return Response(list(user_data))

@api_view(['PATCH'])
@permission_classes([IsAdminUser])
def update_user_status(request, pk):
    user = get_object_or_404(User, pk=pk)

    # Protect admin and staff accounts
    if user.is_staff or user.is_superuser:
        return Response(
            {"error": "Cannot change admin account status."},
            status=status.HTTP_403_FORBIDDEN
        )

    is_active = request.data.get("is_active")

    if not isinstance(is_active, bool):
        return Response(
            {"error": "is_active must be true or false."},
            status=status.HTTP_400_BAD_REQUEST
        )

    user.is_active = is_active
    user.save(update_fields=["is_active"])

    return Response({
        "message": "User status updated successfully.",
        "id": user.id,
        "is_active": user.is_active
    })