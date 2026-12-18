from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, TemplateView, UpdateView

from .forms import BlogPostForm
from .models import Author, BlogPost


class HomeView(TemplateView):
    template_name = "home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["posts"] = BlogPost.objects.select_related("author")[:6]
        return context


class BlogListView(ListView):
    model = BlogPost
    template_name = "blog/blog_list.html"
    context_object_name = "posts"

    def get_queryset(self):
        return super().get_queryset().select_related("author")


class BlogDetailView(DetailView):
    model = BlogPost
    template_name = "blog/blog_detail.html"
    context_object_name = "post"


class OwnPostMixin(LoginRequiredMixin):
    def get_queryset(self):
        return BlogPost.objects.filter(author__user=self.request.user)


class BlogCreateView(LoginRequiredMixin, CreateView):
    model = BlogPost
    form_class = BlogPostForm
    template_name = "blog/post_form.html"

    def form_valid(self, form):
        user = self.request.user
        form.instance.author, _ = Author.objects.get_or_create(
            user=user,
            defaults={"name": user.get_username(), "email": user.email},
        )
        messages.success(self.request, "Article publié.")
        return super().form_valid(form)


class BlogUpdateView(OwnPostMixin, UpdateView):
    model = BlogPost
    form_class = BlogPostForm
    template_name = "blog/post_form.html"

    def form_valid(self, form):
        messages.success(self.request, "Article mis à jour.")
        return super().form_valid(form)


class BlogDeleteView(OwnPostMixin, DeleteView):
    model = BlogPost
    template_name = "blog/post_confirm_delete.html"
    success_url = reverse_lazy("blog_list")
