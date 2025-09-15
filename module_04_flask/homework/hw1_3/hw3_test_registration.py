"""
Для каждого поля и валидатора в эндпоинте /registration напишите юнит-тест,
который проверит корректность работы валидатора. Таким образом, нужно проверить, что существуют наборы данных,
которые проходят валидацию, и такие, которые валидацию не проходят.
"""

import unittest
from module_04_flask.homework.hw1_3.hw1_registration import app, RegistrationForm

class TestHelloWorldWithDay(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        app.config['WTF_CSRF_ENABLED'] = False
        self.client = app.test_client()
        self.url = '/registration'

    def post_form(self, data):
        return self.client.post(self.url, data=data)

    def test_valid_form(self):
        form_data = {
            'email': 'test@example.com',
            'phone': 1234567890,
            'name': 'Ivan',
            'address': 'Moscow',
            'index': 123456,
            'comment': 'Hello'
        }
        response = self.post_form(form_data)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Successfully registered user", response.data)

    def test_missing_email(self):
        form_data = {
            'email': '',
            'phone': 1234567890,
            'name': 'Ivan',
            'address': 'Moscow',
            'index': 123456,
            'comment': 'Hello'
        }
        response = self.post_form(form_data)
        self.assertEqual(response.status_code, 400)
        self.assertIn(b'email', response.data)

    def test_invalid_email(self):
        form_data = {
            'email': 'invalid-email',
            'phone': 1234567890,
            'name': 'Ivan',
            'address': 'Moscow',
            'index': 123456,
            'comment': 'Hello'
        }
        response = self.post_form(form_data)
        self.assertEqual(response.status_code, 400)
        self.assertIn(b'email', response.data)

    def test_phone_wrong_length(self):
        form_data = {
            'email': 'test@example.com',
            'phone': 12345,
            'name': 'Ivan',
            'address': 'Moscow',
            'index': 123456,
            'comment': ''
        }
        response = self.post_form(form_data)
        self.assertEqual(response.status_code, 400)
        self.assertIn(b'phone', response.data)

    def test_missing_required_fields(self):
        form_data = {
            'email': '',
            'phone': '',
            'name': '',
            'address': '',
            'index': '',
            'comment': ''
        }
        response = self.post_form(form_data)
        self.assertEqual(response.status_code, 400)
        self.assertIn(b'email', response.data)
        self.assertIn(b'phone', response.data)
        self.assertIn(b'name', response.data)
        self.assertIn(b'address', response.data)
        self.assertIn(b'index', response.data)

if __name__ == '__main__':
    unittest.main()