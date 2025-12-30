from rest_framework import permissions


class IsOwner(permissions.BasePermission):
    """
    Permission personnalisée pour vérifier que l'utilisateur est propriétaire de l'objet.
    """
    
    def has_object_permission(self, request, view, obj):
        # L'utilisateur doit être propriétaire de l'objet
        return obj.user == request.user


class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Permission qui permet la lecture à tous mais l'écriture uniquement au propriétaire.
    """
    
    def has_object_permission(self, request, view, obj):
        # Lecture autorisée pour tous
        if request.method in permissions.SAFE_METHODS:
            return True
        # Écriture uniquement pour le propriétaire
        return obj.user == request.user

