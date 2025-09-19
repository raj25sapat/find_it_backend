from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import UserInfoModel
from .serializers import RegisterSerializer, LoginSerializer
from django.contrib.auth.hashers import make_password, check_password

# REGISTER API
class RegisterView(APIView):
    def post(self, request):
        data = request.data.copy()
        data['password'] = make_password(data.get('password'))  

        serializer = RegisterSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "User registered successfully"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Login API
class LoginView(APIView):
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            try:
                user = UserInfoModel.objects.get(email=serializer.validated_data['email'])
                if check_password(serializer.validated_data['password'], user.password):
                    return Response({"message": "Login successful", "username": user.username}, status=status.HTTP_200_OK)
                else:
                    return Response({"error": "Invalid password"}, status=status.HTTP_401_UNAUTHORIZED)
            except UserInfoModel.DoesNotExist:
                return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
