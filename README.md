# DevBlog API

REST API для технического блога на Django REST Framework.

## Функции
- Публикация статей с тегами
- Фильтрация по тегам
- Разграничение прав: только автор может редактировать свою статью
- Анонимы видят только опубликованные статьи

## Установка
1. `git clone ...`
2. `pip install -r requirements.txt`
3. `python manage.py migrate`
4. `python manage.py runserver`

## Технологии
- Python 3.10+
- Django 4.2+
- Django REST Framework