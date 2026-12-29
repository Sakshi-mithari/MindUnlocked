
from django.contrib import admin
from .models import Profile, Follow


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):

    list_display = (
        "user",
        "role",
        "author_approved",
    )

    list_filter = (
        "role",
        "author_approved",
    )

    search_fields = (
        "user__username",
        "user__email",
    )

    list_editable = (
        "author_approved",
    )

    actions = ["approve_authors"]

    @admin.action(description="Approve selected authors")
    def approve_authors(self, request, queryset):
        queryset.filter(role="author").update(
            author_approved=True
        )


@admin.register(Follow)
class FollowAdmin(admin.ModelAdmin):

    list_display = (
        "follower",
        "following",
        "created_at",
    )

    search_fields = (
        "follower__username",
        "following__username",
    )
