from django.urls import path
from . import views

urlpatterns = [
    path('', views.issue_list, name='issue_list'),
    path('browse/', views.all_issues, name='all_issues'),
    path('add/', views.issue_create, name='issue_create'),
    path('my/', views.my_issues, name='my_issues'),
    path('update/<int:issue_id>/', views.authority_update_issue, name='authority_update_issue'),
    path('approve/<int:issue_id>/', views.approve_issue, name='approve_issue'),
]