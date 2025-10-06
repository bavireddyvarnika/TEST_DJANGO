# from django.contrib.auth import get_user_model
# from rest_framework import serializers

# User = get_user_model()

# class UserSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = User
#         fields = ("id", "username", "email", "first_name", "last_name", "bio")

# class RegisterSerializer(serializers.ModelSerializer):
#     password = serializers.CharField(write_only=True, min_length=8)
#     class Meta:
#         model = User
#         fields = ("username", "email", "password", "first_name", "last_name", "bio")
#     def create(self, validated_data):
#         pwd = validated_data.pop("password")
#         user = User(**validated_data)
#         user.set_password(pwd)
#         user.save()
#         return user
from django.contrib.auth import get_user_model
from rest_framework import serializers
from .models import Post   # ✅ make sure Post is imported

User = get_user_model()

# 🔹 For Users
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email", "first_name", "last_name"]

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ["username", "email", "password", "first_name", "last_name"]

    def validate_email(self, value):
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError("Email already in use.")
        return value

    def create(self, validated_data):
        password = validated_data.pop("password")
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user

# 🔹 For Posts
class PostSerializer(serializers.ModelSerializer):
    author_username = serializers.ReadOnlyField(source="author.username")

    class Meta:
        model = Post
        fields = ["id", "title", "body", "author", "author_username", "created_at"]
        read_only_fields = ["author", "author_username", "created_at"]

