# from django.contrib import admin
# from django.urls import path, include

# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('', include('test_app.urls')),   
# ]
# test_django/urls.py
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/v1/", include("test_app.urls")),            # posts API
    path("api/v1/auth/", include("test_app.auth_urls")),  # your register/login/me (JWT)
    path("api-auth/", include("rest_framework.urls")),    # <-- book’s login/logout
]
