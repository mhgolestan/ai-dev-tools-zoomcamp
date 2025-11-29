from django.shortcuts import redirect
from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Todo
from .forms import TodoForm


class TodoListView(ListView):
	model = Todo
	template_name = "todos/todo_list.html"
	context_object_name = "todos"
	ordering = ["resolved", "due_date", "title"]


class TodoCreateView(CreateView):
	model = Todo
	form_class = TodoForm
	template_name = "todos/todo_form.html"
	success_url = reverse_lazy("todo_list")


class TodoUpdateView(UpdateView):
	model = Todo
	form_class = TodoForm
	template_name = "todos/todo_form.html"
	success_url = reverse_lazy("todo_list")


class TodoDeleteView(DeleteView):
	model = Todo
	template_name = "todos/todo_confirm_delete.html"
	success_url = reverse_lazy("todo_list")


def toggle_resolved(request, pk):
	todo = Todo.objects.get(pk=pk)
	todo.resolved = not todo.resolved
	todo.save()
	messages.success(request, f"Marked '{todo.title}' as {'resolved' if todo.resolved else 'unresolved'}.")
	return redirect("todo_list")
