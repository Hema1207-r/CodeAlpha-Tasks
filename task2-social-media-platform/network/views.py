from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .models import Profile, Post, Follow, Like, Comment

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.get_or_create(user=user)
            login(request, user)
            return redirect("home")
    else: form = UserCreationForm()
    return render(request, "register.html", {"form": form})

@login_required
def home(request):
    Profile.objects.get_or_create(user=request.user)
    followed = Follow.objects.filter(follower=request.user).values_list("following_id", flat=True)
    posts = Post.objects.filter(author_id__in=list(followed)+[request.user.id]).select_related("author")
    return render(request, "feed.html", {"posts": posts})

@login_required
def create_post(request):
    if request.method == "POST":
        caption = request.POST.get("caption","").strip()
        image_url = request.POST.get("image_url","").strip()
        if caption:
            Post.objects.create(author=request.user, caption=caption, image_url=image_url)
            messages.success(request, "Your post was published.")
        else: messages.error(request, "Please write a caption.")
    return redirect("home")

@login_required
def profile(request, username):
    person = get_object_or_404(User, username=username)
    profile_obj, _ = Profile.objects.get_or_create(user=person)
    if request.method == "POST" and person == request.user:
        profile_obj.bio = request.POST.get("bio","")[:240]
        profile_obj.save()
        messages.success(request, "Profile updated.")
        return redirect("profile", username=username)
    posts = Post.objects.filter(author=person)
    is_following = Follow.objects.filter(follower=request.user, following=person).exists() if request.user != person else False
    return render(request, "profile.html", {"person":person,"profile_obj":profile_obj,"posts":posts,"is_following":is_following,
        "followers":Follow.objects.filter(following=person).count(),"following":Follow.objects.filter(follower=person).count()})

@login_required
@require_POST
def follow_toggle(request, username):
    person = get_object_or_404(User, username=username)
    if person != request.user:
        link, created = Follow.objects.get_or_create(follower=request.user, following=person)
        if not created: link.delete()
    return redirect("profile", username=username)

@login_required
@require_POST
def delete_post(request, post_id):
    post = get_object_or_404(Post, pk=post_id, author=request.user)
    post.delete()
    return redirect("home")

@login_required
@require_POST
def like_toggle(request, post_id):
    post = get_object_or_404(Post, pk=post_id)
    like, created = Like.objects.get_or_create(user=request.user, post=post)
    if not created: like.delete()
    return redirect(request.META.get("HTTP_REFERER","home"))

@login_required
@require_POST
def add_comment(request, post_id):
    post = get_object_or_404(Post, pk=post_id)
    body = request.POST.get("body","").strip()
    if body: Comment.objects.create(user=request.user, post=post, body=body[:500])
    return redirect(request.META.get("HTTP_REFERER","home"))

@login_required
def explore(request):
    people = User.objects.exclude(pk=request.user.pk).order_by("username")
    return render(request, "explore.html", {"people":people})
