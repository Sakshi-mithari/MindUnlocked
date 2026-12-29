from django.urls import path
from . import views
urlpatterns = [
    path("article/<slug:slug>/like/", views.like_toggle, name="like_toggle"),
    path("article/<slug:slug>/bookmark/", views.bookmark_toggle, name="bookmark_toggle"),
    path("article/<slug:slug>/comment/", views.comment_add, name="comment_add"),
    path("u/<str:username>/follow/", views.follow_toggle, name="follow_toggle"),
]
