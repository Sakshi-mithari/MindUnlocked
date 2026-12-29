
from django.db.models import Count, Q
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model

from accounts.models import Profile
from articles.models import Article, Category
from interactions.models import Bookmark, Like, Comment


# HOME PAGE
def home(request):
    articles = Article.objects.filter(
        status="published"
    ).select_related(
        "author", "category"
    ).annotate(
        like_count=Count("likes", distinct=True)
    ).order_by("-published_at")

    query = request.GET.get("q", "").strip()
    category = request.GET.get("category", "").strip()

    if query:
        articles = articles.filter(
            Q(title__icontains=query) |
            Q(subtitle__icontains=query) |
            Q(content__icontains=query) |
            Q(author__username__icontains=query)
        )

    if category:
        articles = articles.filter(category__slug=category)

    return render(request, "core/home.html", {
        "articles": articles,
        "categories": Category.objects.all(),
        "query": query,
        "selected_category": category,
    })


# BOOKMARKS PAGE
@login_required
def bookmarks(request):
    saved = Bookmark.objects.filter(
        user=request.user
    ).select_related(
        "article", "article__author"
    )

    return render(request, "core/bookmarks.html", {
        "bookmarks": saved,
    })


# MAIN DASHBOARD / ADMIN OVERVIEW
@login_required
def dashboard(request):

    User = get_user_model()

    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    if request.user.is_staff or request.user.is_superuser:
        dashboard_role = "admin"

    elif profile.role == "author":
        dashboard_role = (
            "author" if profile.author_approved
            else "pending_author"
        )

    else:
        dashboard_role = "reader"

    context = {
        "dashboard_role": dashboard_role,
        "profile": profile,
        "admin_page": "overview",
    }

    if dashboard_role == "admin":

        # USER INFORMATION
        context.update({
            "total_users": User.objects.count(),

            "total_readers": Profile.objects.filter(
                role="reader"
            ).count(),

            "total_authors": Profile.objects.filter(
                role="author"
            ).count(),

            "approved_authors": Profile.objects.filter(
                role="author",
                author_approved=True
            ).count(),

            "pending_authors": Profile.objects.filter(
                role="author",
                author_approved=False
            ).count(),

            "members": Profile.objects.select_related(
                "user"
            ).order_by("-user__date_joined"),

            "recent_users": User.objects.order_by(
                "-date_joined"
            )[:10],
        })

        # ARTICLE INFORMATION
        all_articles = Article.objects.select_related(
            "author", "category"
        ).annotate(
            like_count=Count("likes", distinct=True),
            comment_count=Count("comments", distinct=True),
        ).order_by("-created_at")

        context.update({
            "articles": all_articles,
            "total_articles": Article.objects.count(),

            "published_articles": Article.objects.filter(
                status="published"
            ).count(),

            "draft_articles": Article.objects.filter(
                status="draft"
            ).count(),

            "total_categories": Category.objects.count(),
        })

        # ENGAGEMENT INFORMATION
        context.update({
            "total_likes": Like.objects.count(),
            "total_comments": Comment.objects.count(),

            "recent_likes": Like.objects.select_related(
                "user", "article"
            ).order_by("-created_at")[:10],

            "recent_comments": Comment.objects.select_related(
                "user", "article"
            ).order_by("-created_at")[:10],
        })

    return render(request, "core/dashboard.html", context)


# ADMIN PERMISSION CHECK
def is_admin(user):
    return user.is_staff or user.is_superuser


# MEMBERS PAGE
@login_required
def admin_members(request):

    if not is_admin(request.user):
        return redirect("dashboard")

    members = Profile.objects.select_related("user").order_by(
        "-user__date_joined"
    )

    # Search by username, email or full name
    search = request.GET.get("q", "").strip()

    if search:
        members = members.filter(
            Q(user__username__icontains=search) |
            Q(user__email__icontains=search) |
            Q(user__first_name__icontains=search) |
            Q(user__last_name__icontains=search)
        )

    # Filter by account type
    role = request.GET.get("role", "").strip()

    if role == "reader":
      members = members.filter(
        role="reader",
        user__is_staff=False,
        user__is_superuser=False
    )

    elif role == "author":
      members = members.filter(role="author")

    context = {
        "dashboard_role": "admin",
        "admin_page": "members",
        "members": members,
        "total_users": Profile.objects.count(),
        "search": search,
        "selected_role": role,
    }

    return render(request, "core/dashboard.html", context)


# AUTHOR APPROVALS PAGE

@login_required
def admin_approvals(request):

    if not is_admin(request.user):
        return redirect("dashboard")

    if request.method == "POST":
        author_id = request.POST.get("author_id")
        action = request.POST.get("action")

        author = Profile.objects.filter(
            pk=author_id,
            role="author"
        ).first()

        if author:
            if action == "approve":
                author.author_approved = True
                author.save()

            elif action == "reject":
                author.author_approved = False
                author.role = "reader"
                author.save()

        return redirect("admin_approvals")

    authors = Profile.objects.select_related(
        "user"
    ).filter(
        role="author"
    ).order_by("-user__date_joined")

    context = {
        "dashboard_role": "admin",
        "admin_page": "approvals",
        "members": authors,
        "pending_authors": authors.filter(
            author_approved=False
        ).count(),
    }

    return render(request, "core/dashboard.html", context)



# ARTICLE LIBRARY PAGE
@login_required
def admin_articles(request):

    if not is_admin(request.user):
        return redirect("dashboard")

    articles = Article.objects.select_related(
        "author", "category"
    ).annotate(
        like_count=Count("likes", distinct=True),
        comment_count=Count("comments", distinct=True),
    ).order_by("-created_at")

    context = {
        "dashboard_role": "admin",
        "admin_page": "articles",
        "articles": articles,
        "total_articles": articles.count(),
    }

    return render(request, "core/dashboard.html", context)


# ENGAGEMENT PAGE
@login_required
def admin_engagement(request):

    if not is_admin(request.user):
        return redirect("dashboard")

    context = {
        "dashboard_role": "admin",
        "admin_page": "engagement",

        "recent_likes": Like.objects.select_related(
            "user", "article"
        ).order_by("-created_at"),

        "recent_comments": Comment.objects.select_related(
            "user", "article"
        ).order_by("-created_at"),
    }

    return render(request, "core/dashboard.html", context)
