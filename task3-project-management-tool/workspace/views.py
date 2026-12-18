from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .models import Project, Membership, Task, TaskComment

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else: form = UserCreationForm()
    return render(request, "register.html", {"form":form})

@login_required
def home(request):
    projects = Project.objects.filter(Q(owner=request.user)|Q(members=request.user)).distinct()
    return render(request, "home.html", {"projects":projects})

@login_required
def create_project(request):
    if request.method == "POST":
        name = request.POST.get("name","").strip()
        if name:
            project = Project.objects.create(name=name[:120], description=request.POST.get("description",""), owner=request.user)
            Membership.objects.get_or_create(project=project, user=request.user)
            messages.success(request, "Project created.")
            return redirect("project_detail", project_id=project.id)
    return render(request, "project_form.html")

def accessible_project(user, project_id):
    return get_object_or_404(Project.objects.filter(Q(owner=user)|Q(members=user)).distinct(), pk=project_id)

@login_required
def project_detail(request, project_id):
    project = accessible_project(request.user, project_id)
    tasks = project.tasks.select_related("assigned_to","created_by")
    members = project.members.all()
    return render(request, "project_detail.html", {"project":project,"tasks":tasks,"members":members,"status_choices":Task.STATUS_CHOICES})

@login_required
@require_POST
def add_member(request, project_id):
    project = accessible_project(request.user, project_id)
    if project.owner != request.user:
        messages.error(request, "Only the project owner can add members.")
        return redirect("project_detail", project_id=project.id)
    username = request.POST.get("username","").strip()
    person = User.objects.filter(username=username).first()
    if person:
        Membership.objects.get_or_create(project=project,user=person)
        messages.success(request, f"Added {username} to the project.")
    else: messages.error(request, "No user found with that username.")
    return redirect("project_detail", project_id=project.id)

@login_required
def create_task(request, project_id):
    project = accessible_project(request.user, project_id)
    if request.method == "POST":
        title = request.POST.get("title","").strip()
        if title:
            assigned = User.objects.filter(username=request.POST.get("assigned_to","").strip()).filter(
                Q(team_projects=project)|Q(owned_projects=project)).first()
            Task.objects.create(project=project,title=title[:160],description=request.POST.get("description",""),
                created_by=request.user,assigned_to=assigned,
                priority=request.POST.get("priority","medium"),
                due_date=request.POST.get("due_date") or None)
            messages.success(request, "Task created.")
            return redirect("project_detail", project_id=project.id)
    return render(request, "task_form.html", {"project":project})

@login_required
@require_POST
def update_task(request, task_id):
    task = get_object_or_404(Task, pk=task_id)
    accessible_project(request.user, task.project_id)
    status = request.POST.get("status")
    if status in dict(Task.STATUS_CHOICES):
        task.status = status
        task.save(update_fields=["status"])
    return redirect("project_detail", project_id=task.project_id)

@login_required
@require_POST
def add_comment(request, task_id):
    task = get_object_or_404(Task, pk=task_id)
    accessible_project(request.user, task.project_id)
    body = request.POST.get("body","").strip()
    if body: TaskComment.objects.create(task=task,user=request.user,body=body[:700])
    return redirect("project_detail", project_id=task.project_id)
