import unittest

from app import create_app


class MusicTests(unittest.TestCase):
    def setUp(self):
        self.client = create_app().test_client()

    def test_playlist_and_greeting(self):
        self.assertIn("Плейлист", self.client.get("/").get_data(as_text=True))
        self.assertIn("Привет, Макар", self.client.get("/user/Макар").get_data(as_text=True))

    def test_search_and_genre(self):
        self.assertIn("Свет утра", self.client.get("/search?q=Линии").get_data(as_text=True))
        self.assertIn("Тихий берег", self.client.get("/genre/Джаз").get_data(as_text=True))

    def test_play(self):
        response = self.client.post("/track/1/play", follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn("Прослушиваний: 1", response.get_data(as_text=True))
        self.assertEqual(self.client.get("/track/999").status_code, 404)

    def test_add(self):
        data = {"title": "Ночь", "artist": "Группа", "genre": "Рок", "seconds": "180"}
        response = self.client.post("/add", data=data, follow_redirects=True)
        self.assertIn("Ночь", response.get_data(as_text=True))
        self.assertEqual(self.client.post("/add", data={}).status_code, 400)


if __name__ == "__main__":
    unittest.main()
