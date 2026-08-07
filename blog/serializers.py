from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Post, Tag

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ['name']

class PostSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source='author.username', help_text="Имя автора статьи")
    tags = serializers.SlugRelatedField(
        slug_field = 'name',
        queryset = Tag.objects.all(),
        many = True,
        required=False,
        help_text="Список тегов (например: ['python', 'django'])"
    )

    class Meta:
        model = Post
        fields = ['title', 'content', 'is_published', 'created_at', 'author', 'tags']
        read_only_fields = ['author', 'created_at'] # автор и дата — только для чтения
        extra_kwargs = {
            'title': {'help_text': 'Заголовок статьи (минимум 5 символов)'},
            'content': {'help_text': 'Основной текст статьи (минимум 50 символов)'},
        }

    def validate_title(self, title):
        if not title or len(title) < 5:
            raise serializers.ValidationError("Поле 'title' должно содержать минимум 5 символов.")
        return title.split()
    
    def validate_content(self, content):
        if not content or len(content) < 50:
            raise serializers.ValidationError("Поля 'content' должно содержать минимум 50 символов.")
        return content.split()

    def create(self, validated_data):
        # получаем текущего пользователя из контекста запроса
        user = self.context['request'].user
        tags = validated_data.pop('tags', [])

        post = Post.objects.create(author=user, **validated_data)
        post.tags.set(tags)
        return post
    
    def update(self, instance, validated_data):
        tags = validated_data.pop('tags', None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        if tags is not None:
            instance.tags.set(tags)
        return instance
