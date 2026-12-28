from django.test import TestCase


class PagesTests(TestCase):
    def test_home_opens(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_help_opens(self):
        response = self.client.get("/help/")
        self.assertEqual(response.status_code, 200)

    def test_about_opens(self):
        response = self.client.get("/about/")
        self.assertEqual(response.status_code, 200)

    def test_about_opens(self):
        response = self.client.get("/partners/")
        self.assertEqual(response.status_code, 200)

