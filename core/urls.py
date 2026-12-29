from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("bookmarks/", views.bookmarks, name="bookmarks"),

    path("dashboard/", views.dashboard, name="dashboard"),
    path("dashboard/members/", views.admin_members, name="admin_members"),
    path("dashboard/approvals/", views.admin_approvals, name="admin_approvals"),
    path("dashboard/articles/", views.admin_articles, name="admin_articles"),
    path("dashboard/engagement/", views.admin_engagement, name="admin_engagement"),
]