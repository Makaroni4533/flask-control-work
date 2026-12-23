import unittest

from app import app


class FormTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_form(self):
        self.assertEqual(self.client.get("/").status_code, 200)
        response = self.client.post("/", data={"name": "Макар"}, follow_redirects=True)
        self.assertIn("Привет, Макар", response.get_data(as_text=True))

    def test_empty_name(self):
        self.assertEqual(self.client.post("/", data={"name": " "}).status_code, 400)


if __name__ == "__main__":
    unittest.main()
