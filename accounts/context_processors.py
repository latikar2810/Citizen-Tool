"""Context processors for template variables."""
from .utils import is_admin, is_authority, is_citizen, get_user_role


def user_role(request):
    """Add user role flags and role name to all templates."""
    if request.user.is_authenticated:
        return {
            'is_admin': is_admin(request.user),
            'is_authority': is_authority(request.user),
            'is_citizen': is_citizen(request.user),
            'user_role': get_user_role(request.user),
        }
    return {
        'is_admin': False,
        'is_authority': False,
        'is_citizen': False,
        'user_role': None,
    }
