from django.urls import path
from . import views

urlpatterns = [
    path("", views.entry_list, name="entry_list"),
    path("add/", views.entry_add, name="entry_add"),
    path("delete/<int:pk>/", views.entry_delete, name="entry_delete"),
]
