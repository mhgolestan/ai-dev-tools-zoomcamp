from django.test import TestCase
from django.urls import reverse
from datetime import date
from .models import Todo


class TodoModelTests(TestCase):
	def test_str_returns_title(self):
		todo = Todo.objects.create(title="Test title")
		self.assertEqual(str(todo), "Test title")

	def test_optional_fields(self):
		todo = Todo.objects.create(title="No due date", description="Desc")
		self.assertIsNone(todo.due_date)
		self.assertFalse(todo.resolved)


class TodoViewTests(TestCase):
	def setUp(self):
		self.todo = Todo.objects.create(title="Sample", due_date=date(2025, 12, 31))

	def test_list_view(self):
		url = reverse("todo_list")
		resp = self.client.get(url)
		self.assertEqual(resp.status_code, 200)
		self.assertContains(resp, "Sample")

	def test_create_view(self):
		url = reverse("todo_create")
		data = {
			"title": "Created",
			"description": "Created desc",
			"due_date": "2025-11-30",
			"resolved": False,
		}
		resp = self.client.post(url, data, follow=True)
		self.assertEqual(resp.status_code, 200)
		self.assertTrue(Todo.objects.filter(title="Created").exists())

	def test_update_view(self):
		url = reverse("todo_edit", args=[self.todo.pk])
		data = {
			"title": "Sample Updated",
			"description": "Changed",
			"due_date": "2025-12-25",
			"resolved": False,
		}
		resp = self.client.post(url, data, follow=True)
		self.assertEqual(resp.status_code, 200)
		self.todo.refresh_from_db()
		self.assertEqual(self.todo.title, "Sample Updated")

	def test_toggle_resolved(self):
		self.assertFalse(self.todo.resolved)
		url = reverse("todo_toggle", args=[self.todo.pk])
		resp = self.client.get(url, follow=True)
		self.assertEqual(resp.status_code, 200)
		self.todo.refresh_from_db()
		self.assertTrue(self.todo.resolved)

	def test_delete_view(self):
		url = reverse("todo_delete", args=[self.todo.pk])
		resp = self.client.post(url, follow=True)
		self.assertEqual(resp.status_code, 200)
		self.assertFalse(Todo.objects.filter(pk=self.todo.pk).exists())
