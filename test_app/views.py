# from rest_framework.decorators import api_view
# from rest_framework.response import Response

# # @api_view(["GET"])
# def hello_world(request):
#     return Response({"Hello World"})
# from django.http import HttpResponse

# def hello_world(request):
#     return HttpResponse("Hello World")

# from django.views.generic import ListView
# from .models import Book

# class BookListView(ListView):
#     model = Book
#     template_name = "add.html"
# views.py
# test_app/views.py
# test_app/views.py

from django.contrib.auth import get_user_model
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenObtainPairView

from .models import Post
from .serializers import (
    PostSerializer,
    UserSerializer,
    RegisterSerializer,
)
from .permissions import IsAuthorOrReadOnly

User = get_user_model()


# =========================
# AUTH VIEWS (JWT)
# =========================
class RegisterView(APIView):
    """
    POST /api/v1/auth/register/
    Body: {username, email, password, first_name?, last_name?}
    Returns: user + {refresh, access} tokens
    """
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            refresh = RefreshToken.for_user(user)
            return Response(
                {
                    "user": UserSerializer(user).data,
                    "tokens": {
                        "refresh": str(refresh),
                        "access": str(refresh.access_token),
                    },
                },
                status=status.HTTP_201_CREATED,
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LoginView(TokenObtainPairView):
    """
    POST /api/v1/auth/login/
    Body: {username, password}
    Returns: {refresh, access}
    """
    permission_classes = [permissions.AllowAny]


class MeView(APIView):
    """
    GET /api/v1/auth/me/
    Header: Authorization: Bearer <access>
    Returns: current user details
    """
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        return Response(UserSerializer(request.user).data, status=status.HTTP_200_OK)


# =========================
# BLOG POST VIEWS
# =========================
class PostList(generics.ListCreateAPIView):
    """
    GET  /api/v1/posts/        -> list posts (auth required)
    POST /api/v1/posts/        -> create post as current user
    """
    queryset = Post.objects.all().order_by("-id")
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticated]  # project default is strict, but explicit

    def perform_create(self, serializer):
        # ensure the logged-in user is saved as the author
        serializer.save(author=self.request.user)


class PostDetail(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /api/v1/posts/<id>/ -> view one post
    PUT    /api/v1/posts/<id>/ -> update (author only)
    PATCH  /api/v1/posts/<id>/ -> partial update (author only)
    DELETE /api/v1/posts/<id>/ -> delete (author only)
    """
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [IsAuthorOrReadOnly]  # read for all authed users; writes for author only

