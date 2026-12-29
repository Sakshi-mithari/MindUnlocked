from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from .forms import ArticleForm
from .models import Article, Category

def detail(request, slug):
    article = get_object_or_404(Article, slug=slug)
    if article.status != "published" and article.author != request.user and not request.user.is_staff:
        from django.http import Http404
        raise Http404
    return render(request, "articles/detail.html", {"article": article})

@login_required
def create(request):

    profile = getattr(request.user, "profile", None)

    if not (
        request.user.is_staff or
        (
            profile and
            profile.role == "author" and
            profile.author_approved
        )
    ):
        messages.error(request, "You need an approved author account to write articles.")
        return redirect("dashboard")

    if request.method == "POST":
        form = ArticleForm(request.POST, request.FILES)
        if form.is_valid():
            article = form.save(commit=False)
            article.author = request.user
            article.save()
            messages.success(request, "Article saved.")
            return redirect("article_detail", slug=article.slug)
    else:
        form = ArticleForm()
    return render(request, "articles/form.html", {"form": form, "heading": "Write a story"})


@login_required
def edit(request, slug):

    profile = getattr(request.user, "profile", None)

    is_admin = request.user.is_staff or request.user.is_superuser

    is_approved_author = (
        profile and
        profile.role == "author" and
        profile.author_approved
    )

    if not (is_admin or is_approved_author):
        messages.error(request, "Only approved authors and admins can edit stories.")
        return redirect("dashboard")

    if is_admin:
        article = get_object_or_404(Article, slug=slug)
    else:
        article = get_object_or_404(
            Article,
            slug=slug,
            author=request.user
        )

    if request.method == "POST":
        form = ArticleForm(request.POST, request.FILES, instance=article)

        if form.is_valid():
            form.save()
            messages.success(request, "Article updated.")
            return redirect("article_detail", slug=article.slug)
    else:
        form = ArticleForm(instance=article)

    return render(request, "articles/form.html", {
        "form": form,
        "heading": "Edit story"
    })




@login_required
def delete(request, slug):

    profile = getattr(request.user, "profile", None)

    if not (
        request.user.is_staff or
        (
            profile and
            profile.role == "author" and
            profile.author_approved
        )
    ):
        messages.error(request, "Only approved authors can delete articles.")
        return redirect("dashboard")

    if request.user.is_staff:
        article = get_object_or_404(Article, slug=slug)
    else:
        article = get_object_or_404(
            Article,
            slug=slug,
            author=request.user
        )

    if request.method == "POST":
        article.delete()
        messages.success(request, "Article deleted.")
        return redirect("author_dashboard")

    return render(request, "articles/delete.html", {
        "article": article
    })



@login_required
def dashboard(request):
    from interactions.models import Like, Comment

    articles = Article.objects.filter(
        author=request.user
    ).order_by("-updated_at")

    published_count = articles.filter(status="published").count()
    draft_count = articles.filter(status="draft").count()

    total_likes = Like.objects.filter(
        article__author=request.user
    ).count()

    total_comments = Comment.objects.filter(
        article__author=request.user
    ).count()

    return render(request, "articles/dashboard.html", {
        "articles": articles,
        "published_count": published_count,
        "draft_count": draft_count,
        "total_likes": total_likes,
        "total_comments": total_comments,
    })
