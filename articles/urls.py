from django.urls import path
from . import views
urlpatterns = [
    path("write/", views.create, name="article_create"),
    path("dashboard/", views.dashboard, name="author_dashboard"),
    path("<slug:slug>/", views.detail, name="article_detail"),
    path("<slug:slug>/edit/", views.edit, name="article_edit"),
    path("<slug:slug>/delete/", views.delete, name="article_delete"),
]
