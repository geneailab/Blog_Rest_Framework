from django.contrib.auth import get_user_model
from rest_framework import viewsets
from rest_framework.permissions import IsAdminUser
from .models import Post
# from rest_framework import generics
from .permissions import IsAuthorOrReadOnly 
from .serializers import PostSerializer, UserSerializer

# creating viewsets for posts and users
class PostViewSet(viewsets.ModelViewSet):
    permission_classes = (IsAuthorOrReadOnly,)
    queryset = Post.objects.all()
    serializer_class = PostSerializer

class UserViewSet(viewsets.ModelViewSet):
    permission_classes = (IsAdminUser,)
    queryset = get_user_model().objects.all()
    serializer_class = UserSerializer
    


# Create your views here.
# You can use the code below with generic views or you can use viewsets as shown in the commented code below.
#class PostList(generics.ListCreateAPIView):
#    permission_classes = (IsAuthorOrReadOnly,)
#   queryset = Post.objects.all()
#    serializer_class = PostSerializer

# PostDetail(generics.RetrieveUpdateDestroyAPIView):
#    permission_classes = (IsAuthorOrReadOnly,)
#    queryset = Post.objects.all()
#    serializer_class = PostSerializer
    
#class UserList(generics.ListAPIView):
#   queryset = get_user_model().objects.all()
#    serializer_class = UserSerializer

#class UserDetail(generics.RetrieveAPIView):
#    queryset = get_user_model().objects.all()
#    serializer_class = UserSerializer
