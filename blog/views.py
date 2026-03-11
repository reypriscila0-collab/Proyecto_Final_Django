from django.views.generic import ListView, DetailView
from .models import Post

class PostListView(ListView):
    model = Post
    template_name = "blog/pages.html"
    context_object_name = "posts"

class PostDetailView(DetailView):
    model = Post
    template_name = "blog/detalle_post.html"

from django.shortcuts import render

def home(request):
    return render(request, "blog/home.html")
def about(request):
    return render(request, "blog/about.html")
from django.views.generic import CreateView
from django.urls import reverse_lazy

class PostCreateView(CreateView):
    model = Post
    fields = ['titulo', 'subtitulo', 'contenido', 'imagen', 'fecha']
    template_name = 'blog/crear_post.html'
    success_url = reverse_lazy('pages')
    
from django.views.generic import UpdateView, DeleteView

class PostUpdateView(UpdateView):
    model = Post
    fields = ['titulo', 'subtitulo', 'contenido', 'imagen', 'fecha']
    template_name = 'blog/editar_post.html'
    success_url = reverse_lazy('pages')


class PostDeleteView(DeleteView):
    model = Post
    template_name = 'blog/borrar_post.html'
    success_url = reverse_lazy('pages')
    