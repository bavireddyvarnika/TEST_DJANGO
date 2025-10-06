from django.db import models

# class Post(models.Model):
#     title = models.CharField(max_length=200)
#     author = models.ForeignKey(
#         'auth.User',
#         on_delete=models.CASCADE,
#     )
#     body = models.TextField()

#     def __str__(self):
#         return self.title
# from django.db import models

# class Book(models.Model):
#     title    = models.CharField(max_length=250)
#     subtitle = models.CharField(max_length=250)
#     author   = models.CharField(max_length=100)
#     isbn     = models.CharField(max_length=13)

#     def __str__(self):
#         return self.title

# from django.db import models
# from django.contrib.auth.models import AbstractUser
# from django.conf import settings

# class User(AbstractUser):
#     bio = models.TextField(blank=True, default="")

#     def __str__(self):
#         return self.username
# test_app/models.py
# test_app/models.pyf]
# from django.contrib.auth.models import AbstractUser
# from django.db import models

# class User(AbstractUser):
#     email = models.EmailField(unique=True, blank=False)

#     def __str__(self):
#         return self.username
from django.conf import settings
from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    email = models.EmailField(unique=True, blank=False)

    def __str__(self):
        return self.username

class Post(models.Model):
    title = models.CharField(max_length=200)
    body = models.TextField(blank=True)
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="posts"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
