from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from django.views.generic import ListView, DetailView
from .serializers import PostSerializer, TagSerializer
from .models import Post, Tag
from django.http import JsonResponse
from django.db import models
from .permissions import IsOwnerOrAdmin

class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_permissions(self):
        # Для действий с конкретным объектом (retrieve, update, destroy)
        if self.action in ['retrieve', 'update', 'partial_update', 'destroy']:
            return [IsOwnerOrAdmin()]
        # Для list и create — оставляем IsAuthenticatedOrReadOnly
        return super().get_permissions()
    
    def get_queryset(self):
        user = self.request.user
        if user.is_authenticated:
            # Авторизованный видит свои черновики + все опубликованные
            return Post.objects.filter(models.Q(is_published=True) | models.Q(author=user))
        else:
            # Аноним видит только опубликованные
            return Post.objects.filter(is_published=True)

class TagViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer

def search_post(request):
    tag = request.GET.get('tag', '')
    if tag:
        posts = Post.objects.filter(is_published = True, tags__icontains = tag).values('title', 'content', 'created_at', 'is_published', 'author', 'tags')
    else:
        posts = Post.objects.none()
    return JsonResponse(list(posts), safe=False)
    
