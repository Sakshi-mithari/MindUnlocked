from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserChangeForm
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404, redirect, render
from .forms import RegisterForm, ProfileForm
from .models import Follow, Profile

def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = RegisterForm()
    return render(request, "accounts/register.html", {"form": form})

@login_required
def profile_edit(request):
    profile, _ = request.user.profile, None
    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated.")
            return redirect("profile", username=request.user.username)
    else:
        form = ProfileForm(instance=profile)
    return render(request, "accounts/profile_edit.html", {"form": form})

def profile(request, username):
    author = get_object_or_404(User, username=username)

    from articles.models import Article

    from accounts.models import Profile, Follow

    author_profile, created = Profile.objects.get_or_create(
        user=author
    )

    posts = Article.objects.filter(
        author=author,
        status="published"
    ).select_related(
        "category"
    ).order_by("-published_at")

    is_following = (
        request.user.is_authenticated
        and Follow.objects.filter(
            follower=request.user,
            following=author
        ).exists()
    )

    followers_count = Follow.objects.filter(
        following=author
    ).count()

    following_count = Follow.objects.filter(
        follower=author
    ).count()

    context = {
        "author": author,
        "profile": author_profile,
        "articles": posts,
        "is_following": is_following,
        "followers_count": followers_count,
        "following_count": following_count,
        "article_count": posts.count(),
    }

    return render(
        request,
        "accounts/profile.html",
        context
    )

@login_required
def request_author(request):

    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    if request.method == "POST":

        if profile.role == "reader":
            profile.role = "author"
            profile.author_approved = False
            profile.save()

            messages.success(
                request,
                "Your author request has been submitted successfully!"
            )

        elif profile.role == "author" and not profile.author_approved:
            messages.info(
                request,
                "Your author request is already pending."
            )

        else:
            messages.info(
                request,
                "You are already an approved author."
            )

    return redirect("dashboard")
