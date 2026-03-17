from django.urls import path
from . import views

urlpatterns = [
    path("", views.author_list, name="author-list"),
    path("author/<int:pk>/", views.author_detail, name="author-detail"),
    path("author/create/", views.author_create, name="author-create"),
    path("author/<int:pk>/update/", views.author_update, name="author-update"),
    path("author/<int:pk>/delete/", views.delete_author, name="author-delete"),
]
