from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import UserViewSet, BlogViewSet, CommentViewSet
from rest_framework_nested.routers import NestedDefaultRouter

urlpatterns = [
    
]

router = DefaultRouter()
router.register('users', UserViewSet)
router.register('blogs', BlogViewSet)

comments_router = NestedDefaultRouter(router, 'blogs', lookup= 'blog')
comments_router.register('comments', CommentViewSet)

urlpatterns += router.urls
urlpatterns += comments_router.urls