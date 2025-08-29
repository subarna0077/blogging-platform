from django.shortcuts import render, get_object_or_404
from rest_framework import viewsets
from .models import User, Comment, Blog
from .serializers import UserSerializer, BlogSerializer, CommentSerializer
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.permissions import IsAuthenticatedOrReadOnly, AllowAny, IsAuthenticated, BasePermission, SAFE_METHODS


#custom permission

class isCommentOwnerOrAuthorOrReadOnly(BasePermission):
    def has_object_permission(self, request, view, obj):
        
        if request.method in SAFE_METHODS:
            return True
        
        user = request.user

        if not user or not user.is_authenticated:
            return False
        
        return(
            obj.blog.author == request.user or
            obj.user == request.user or
            obj.user.is_staff       
        )


# Create your views here.
class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    authentication_classes = [JWTAuthentication]

class BlogViewSet(viewsets.ModelViewSet):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    authentication_classes = [JWTAuthentication]

    def get_permissions(self):
        if self.action == 'list':
            return [AllowAny()]
        
        if self.action == 'create':
            return [IsAuthenticated()]
        
        return [isCommentOwnerOrAuthorOrReadOnly()]
    
    def perform_create(self, serializer):
        blog_id = self.kwargs['blog_pk']
        blog = get_object_or_404(Blog, pk=blog_id)
        print(blog)
        serializer.save(blog= blog, user = self.request.user)
    ## what type of permission should we create ? 
    # anyone can see comments(read-only)
    #authenticated users can post the comments
    # who can access the object instance (retrive, update, delete ?)
    #those who are authenticated and also they are the owner of the comment or the author of the novel or the admin

