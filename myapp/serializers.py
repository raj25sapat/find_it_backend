from rest_framework import serializers
from .models import UserInfoModel

class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserInfoModel
        fields = ['id', 'username', 'email', 'password', 'date_of_joined']
        extra_kwargs = {
            'password': {'write_only': True}
        }

class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField()
