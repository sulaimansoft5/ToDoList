
from django.urls import path

from .views import (
    ToDoListListView,
    ToDoListDetailView,
    ToDoListCreateView,
    ToDoItemCreateView,
    ToDoItemUpdateView,
    ToDoItemDeleteView,
)

urlpatterns = [
    path("", ToDoListListView.as_view(), name="lists"),

    path("list/add/", ToDoListCreateView.as_view(), name="list-create"),

    path("list/<int:pk>/", ToDoListDetailView.as_view(), name="list"),

    path(
        "list/<int:list_id>/item/add/",
        ToDoItemCreateView.as_view(),
        name="item-create",
    ),

    path(
        "list/<int:list_id>/item/<int:item_id>/update/",
        ToDoItemUpdateView.as_view(),
        name="item-update",
    ),

    path(
        "list/<int:list_id>/item/<int:item_id>/delete/",
        ToDoItemDeleteView.as_view(),
        name="item-delete",
    ),
]
