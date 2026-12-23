import unittest

from app import Category, Task, create_app, db


class TodoTests(unittest.TestCase):
    def setUp(self):
        self.app = create_app("sqlite:///:memory:")
        self.client = self.app.test_client()
        with self.app.app_context():
            self.category_id = db.session.execute(db.select(Category.id)).scalars().first()

    def test_create_toggle_delete(self):
        response = self.client.post("/tasks/add", data={
            "title": "Сдать работу", "description": "Проверить проект",
            "category_id": self.category_id,
        }, follow_redirects=True)
        self.assertIn("Сдать работу", response.get_data(as_text=True))
        with self.app.app_context():
            task_id = db.session.execute(db.select(Task.id)).scalars().one()
        response = self.client.post(f"/tasks/{task_id}/toggle", follow_redirects=True)
        self.assertIn("Выполнена", response.get_data(as_text=True))
        self.assertEqual(self.client.post(f"/tasks/{task_id}/delete").status_code, 302)
        with self.app.app_context():
            self.assertIsNone(db.session.get(Task, task_id))

    def test_category_and_validation(self):
        self.assertEqual(self.client.get(f"/categories/{self.category_id}").status_code, 200)
        self.assertEqual(self.client.get("/categories/9999").status_code, 404)
        self.assertEqual(self.client.post("/tasks/add", data={"title": ""}).status_code, 400)


if __name__ == "__main__":
    unittest.main()
