
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse
from articles.models import Article
from accounts.models import Follow
from .models import Like, Bookmark, Comment
from .forms import CommentForm


@login_required
def like_toggle(request, slug):
    article = get_object_or_404(Article, slug=slug, status="published")
    obj, created = Like.objects.get_or_create(user=request.user, article=article)

    if not created:
        obj.delete()

    url = reverse("article_detail", kwargs={"slug": slug})
    return redirect(f"{url}#article-actions")


@login_required
def bookmark_toggle(request, slug):
    article = get_object_or_404(Article, slug=slug, status="published")
    obj, created = Bookmark.objects.get_or_create(user=request.user, article=article)

    if not created:
        obj.delete()

    url = reverse("article_detail", kwargs={"slug": slug})
    return redirect(f"{url}#article-actions")


@login_required
def comment_add(request, slug):
    article = get_object_or_404(Article, slug=slug, status="published")

    if request.method == "POST":
        form = CommentForm(request.POST)

        if form.is_valid():
            comment = form.save(commit=False)
            comment.user = request.user
            comment.article = article
            comment.save()

    url = reverse("article_detail", kwargs={"slug": slug})
    return redirect(f"{url}#discussion")


@login_required
def follow_toggle(request, username):
    from django.contrib.auth import get_user_model

    User = get_user_model()
    target = get_object_or_404(User, username=username)

    if target != request.user:
        obj, created = Follow.objects.get_or_create(
            follower=request.user,
            following=target
        )

        if not created:
            obj.delete()

    return redirect("profile", username=username)
