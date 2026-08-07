from rest_framework import permissions

class IsOwnerOrAdmin(permissions.BasePermission):
    """
    Разрешает редактирование/удаление только владельцу объекта или админу.
    """
    def has_object_permission(self, request, view, obj):
        # Проверяем безопасные методы (GET, HEAD, OPTIONS)
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Для небезопасных методов (PUT, PATCH, DELETE)
        return obj.author == request.user or request.user.is_staff