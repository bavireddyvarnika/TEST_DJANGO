# from django.urls import path
# # from .views import hello_world

# urlpatterns = [
#     path('', hello_world, name='home'),
# ]
# from django.urls import path
# from .views import BookListView  

# urlpatterns = [
#     path("", BookListView.as_view(), name="home"),  
# ]
from django.urls import path
from .views import PostList, PostDetail

urlpatterns = [
    path("posts/", PostList.as_view(), name="post-list"),
    path("posts/<int:pk>/", PostDetail.as_view(), name="post-detail"),
]
