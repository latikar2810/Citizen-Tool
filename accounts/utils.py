"""Role detection utilities for Admin, Authority, and Citizen users."""

AUTHORITY_GROUPS = [
    "RoadAuthority",
    "DevelopmentAuthority",
    "EnvironmentAuthority",
]


def is_admin(user):
    """User is superuser or staff (full admin access)."""
    return user.is_authenticated and (user.is_superuser or user.is_staff)


def is_authority(user):
    """User belongs to an authority group (can update issue status)."""
    if not user.is_authenticated:
        return False
    if user.is_superuser:
        return True
    return user.groups.filter(name__in=AUTHORITY_GROUPS).exists()


def is_citizen(user):
    """Regular citizen (reports issues, approves resolutions)."""
    return user.is_authenticated and not is_admin(user) and not is_authority(user)


def get_user_role(user):
    """Returns 'admin', 'authority', or 'citizen'."""
    if not user.is_authenticated:
        return None
    if is_admin(user):
        return "admin"
    if is_authority(user):
        return "authority"
    return "citizen"


def get_login_redirect(user):
    """URL name to redirect after login based on role."""
    role = get_user_role(user)
    if role == "admin":
        return "admin_dashboard"
    if role == "authority":
        return "authority_dashboard"
    return "user_dashboard"


def get_authority_category_types(user):
    """
    For authority users, return category types they can view, or None for all.
    - Admin (superuser/staff): None → can view all issues.
    - DevelopmentAuthority: ['Development'] only.
    - EnvironmentAuthority: ['Environment'] only.
    - RoadAuthority (or other): None → all (no Road category type in model).
    """
    if not user.is_authenticated:
        return None
    if user.is_superuser or user.is_staff:
        return None
    if user.groups.filter(name="DevelopmentAuthority").exists():
        return ["Development"]
    if user.groups.filter(name="EnvironmentAuthority").exists():
        return ["Environment"]
    return None


def get_issues_for_authority(queryset, user):
    """Filter an Issue queryset to only issues the authority is allowed to view."""
    category_types = get_authority_category_types(user)
    if category_types is None:
        return queryset
    return queryset.filter(category__type__in=category_types)
