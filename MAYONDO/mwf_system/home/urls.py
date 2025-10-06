from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_user, name='login_user'),
    path('register/', views.register, name="register" ),
    path('logout/', views.logout_user, name='logout'),
    path('login_user', views.login_user, name='dashboard_view'),
    path("team/", views.team_list, name="team_list"),
    path("team/create/", views.team_create, name="team_create"),
    path("team/<int:pk>/edit/", views.team_edit, name="team_edit"),
    path("team/<int:pk>/delete/", views.team_delete, name="team_delete"),
]