from django.urls import path

from . import views

urlpatterns = [
    path("", views.BlogListView.as_view(), name="blog_list"),
    path("<int:pk>/", views.BlogDetailView.as_view(), name="blog_detail"),
    path("nouveau/", views.BlogCreateView.as_view(), name="blog_create"),
    path("<int:pk>/modifier/", views.BlogUpdateView.as_view(), name="blog_update"),
    path("<int:pk>/supprimer/", views.BlogDeleteView.as_view(), name="blog_delete"),
]
