from django.urls import path
from . import views

urlpatterns = [
    path('', views.issue_list, name='issue_list'),
    path('browse/', views.all_issues, name='all_issues'),
    path('add/', views.issue_create, name='issue_create'),
    path('my/', views.my_issues, name='my_issues'),
    # Volunteer dashboard & login (separate Volunteer tab)
    path('volunteer/login/', views.volunteer_login, name='volunteer_login'),
    path('volunteer/', views.volunteer_dashboard, name='volunteer_dashboard'),
    path('volunteer/logout/', views.volunteer_logout, name='volunteer_logout'),
    path('update/<int:issue_id>/', views.authority_update_issue, name='authority_update_issue'),
    path('send-to-volunteer/<int:issue_id>/', views.send_to_volunteer, name='send_to_volunteer'),
    path('volunteer/<int:issue_id>/', views.volunteer, name='volunteer'),
    path('approve/<int:issue_id>/', views.approve_issue, name='approve_issue'),
]