from django.urls import path
from .views import PostListView, PostDetailView, home, about, PostCreateView

urlpatterns = [
    path("", home, name="home"),
    path("about/", about, name="about"),
    path("pages/", PostListView.as_view(), name="pages"),
    path("post/<int:pk>/", PostDetailView.as_view(), name="detalle_post"),
    path("crear/", PostCreateView.as_view(), name="crear_post"),
]

from .views import PostUpdateView, PostDeleteView

urlpatterns = [
    path("", home, name="home"),
    path("about/", about, name="about"),
    path("pages/", PostListView.as_view(), name="pages"),
    path("post/<int:pk>/", PostDetailView.as_view(), name="detalle_post"),
    path("crear/", PostCreateView.as_view(), name="crear_post"),
    path("editar/<int:pk>/", PostUpdateView.as_view(), name="editar_post"),
    path("borrar/<int:pk>/", PostDeleteView.as_view(), name="borrar_post"),
]
