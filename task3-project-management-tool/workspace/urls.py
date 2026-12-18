from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
urlpatterns = [
    path("", views.home, name="home"),
    path("register/", views.register, name="register"),
    path("login/", auth_views.LoginView.as_view(template_name="registration/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("project/new/", views.create_project, name="create_project"),
    path("project/<int:project_id>/", views.project_detail, name="project_detail"),
    path("project/<int:project_id>/member/add/", views.add_member, name="add_member"),
    path("project/<int:project_id>/task/new/", views.create_task, name="create_task"),
    path("task/<int:task_id>/status/", views.update_task, name="update_task"),
    path("task/<int:task_id>/comment/", views.add_comment, name="add_comment"),
]
