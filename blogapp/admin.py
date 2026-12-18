from django.contrib import admin
from django.utils.html import format_html

from .models import Author, BlogPost


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "user")
    search_fields = ("name", "email")


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "is_featured", "created_at", "image_preview")
    list_display_links = ("title",)
    list_editable = ("is_featured",)
    list_filter = ("author", "is_featured", "created_at")
    search_fields = ("title", "content")
    list_per_page = 10
    readonly_fields = ("image_preview",)

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="height:60px;border-radius:4px;" />', obj.image.url)
        return "—"

    image_preview.short_description = "Aperçu"
