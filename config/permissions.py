from rest_framework import permissions
class IsChargeur(permissions.BasePermission):
    """Autorise uniquement les utilisateurs dont le rôle est « chargeur »."""
    message = "Réservé aux chargeurs."
    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.role == 'chargeur'
        )
class IsOwnerEntrepriseOrAdmin(permissions.BasePermission):
    """Accès à un objet réservé à l'entreprise propriétaire (ou à un admin)."""
    message = "Vous n'êtes pas propriétaire de cette ressource."

    def has_object_permission(self, request, view, obj):
        user = request.user

        # Admins can access every object
        if user.role == 'administrateur':
            return True

        # The view says which field holds the owner (Expedition -> 'entreprise',
        # Offre -> 'transporteur'), so this class works for both in Part B
        owner_field = getattr(view, 'owner_field', 'entreprise')
        owner = getattr(obj, owner_field, None)

        # getattr avoids an error if the user has no entreprise (e.g. an admin)
        user_entreprise = getattr(user, 'entreprise', None)

        return owner is not None and owner == user_entreprise