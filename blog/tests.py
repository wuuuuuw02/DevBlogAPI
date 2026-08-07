from django.test import TestCase
from rest_framework.test import APITestCase
from django.urls import reverse
from rest_framework import status
from django.contrib.auth.models import User
from .models import Post, Tag

class PostAPITestCase(APITestCase):
    def setUp(self):
        self.other_author = User.objects.create(username = 'other_author', password = 'pass')
        self.test_user = User.objects.create(username = 'testuser', password = 'xMhh7FPe')
        self.tag = Tag.objects.create(name='Python')
        self.post1 = Post.objects.create(
            title = 'Новый пост',
            content = 'Этот текст содержит ровно пятьдесят один символ.',
            is_published = True,
            author = self.other_author,
        )
        self.post2 = Post.objects.create(
            title = 'Новый пост',
            content = 'Этот текст содержит ровно пятьдесят один символ.',
            is_published = False,
            author = self.other_author,
        )

    def test_anon_user_get_posts(self):
        url = reverse('post-list')
        response = self.client.get(url)
        self.assertEqual(len(response.data), 1)

    def test_user_create_template(self):
        self.client.force_authenticate(user = self.test_user)
        response = self.client.post(
            reverse('post-list'),
            {'title': 'Новый пост от пользователя', 'content': 'x' * 100, 'is_published': False, 'tags': ['Python']},
            format = 'json'
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_user_try_change_other_user_post(self):
        self.client.force_authenticate(user = self.test_user)
        response = self.client.put(
            reverse('post-detail', args=[self.post1.id]),
            {'title': 'Новый пост от пользователя', 'content': 'x' * 100, 'is_published': True, 'tags': ['Python']},
            format = 'json'
        )
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)



