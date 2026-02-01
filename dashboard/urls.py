from django.urls import path
from .views import (
    dashboard,
    role_dashboard,
    admin_dashboard,
    authority_dashboard,
    user_dashboard,
)

urlpatterns = [
    path('', dashboard, name='dashboard'),
    path('role/', role_dashboard, name='role_dashboard'),
    path('admin/', admin_dashboard, name='admin_dashboard'),
    path('authority/', authority_dashboard, name='authority_dashboard'),
    path('user/', user_dashboard, name='user_dashboard'),
]
