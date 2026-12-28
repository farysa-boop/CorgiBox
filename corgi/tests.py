from django.test import TestCase
from .models import Application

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

    def test_partners_opens(self):
        response = self.client.get("/partners/")
        self.assertEqual(response.status_code, 200)


class ApplicationFormTests(TestCase):
    def test_valid_application_is_saved(self):
        venue = Application._meta.get_field("company").choices[0][0]

        data = {
            "name": "Mega Planet",
            "address": "Ташкент, ул. Примерная, 1",
            "company": "Mall",
            "phone": "+998 901234567",
        }

        response = self.client.post("/partners/", data)  
        if response.context:print(response.context["form"].errors)

        self.assertEqual(response.status_code, 302)
        self.assertEqual(Application.objects.count(), 1)


    def test_application_without_phone_is_not_saved(self):
        data = {
            "name": "Mega Planet",
            "address": "Ташкент, ул. Примерная, 1",
            "company": "Mall",    
            "phone": "",         
        }

        response = self.client.post("/partners/", data)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Application.objects.count(), 0)
        self.assertIn("phone", response.context["form"].errors)