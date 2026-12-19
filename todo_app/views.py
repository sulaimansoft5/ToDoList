from django.shortcuts import render

# Create your views here.

from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)

from .models import ToDoList, ToDoItem


# Display all todo lists
class ToDoListListView(ListView):
    model = ToDoList
    template_name = "todo_app/list.html"
    context_object_name = "todo_lists"


# Display one todo list and its items
class ToDoListDetailView(DetailView):
    model = ToDoList
    template_name = "todo_app/item_list.html"
    context_object_name = "todo_list"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["items"] = self.object.todoitem_set.all()
        return context


# Create a new todo list
class ToDoListCreateView(CreateView):
    model = ToDoList
    fields = ["title"]
    template_name = "todo_app/list_form.html"
    success_url = reverse_lazy("lists")


# Create a new todo item
class ToDoItemCreateView(CreateView):
    model = ToDoItem
    fields = ["title", "description", "due_date"]
    template_name = "todo_app/item_form.html"

    def form_valid(self, form):
        form.instance.todo_list = ToDoList.objects.get(
            pk=self.kwargs["list_id"]
        )
        return super().form_valid(form)


# Update an existing todo item
class ToDoItemUpdateView(UpdateView):
    model = ToDoItem
    fields = ["title", "description", "due_date"]
    template_name = "todo_app/item_form.html"
    pk_url_kwarg = "item_id"


# Delete a todo item
class ToDoItemDeleteView(DeleteView):
    model = ToDoItem
    template_name = "todo_app/item_confirm_delete.html"
    pk_url_kwarg = "item_id"

    def get_success_url(self):
        return reverse_lazy(
            "list",
            kwargs={"pk": self.object.todo_list_id},
        )
