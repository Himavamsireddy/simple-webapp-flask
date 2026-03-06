import unittest
from app import app

class FlaskAppTestCase(unittest.TestCase):

    # setup test client
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    # test home route
    def test_home_route(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Hello! Welcome to my Flask Web Application.', response.data)

    # test about route
    def test_about_route(self):
        response = self.app.get('/about')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'This is the About page of the Flask App.', response.data)

    # test invalid route
    def test_invalid_route(self):
        response = self.app.get('/contact')
        self.assertEqual(response.status_code, 404)

if __name__ == '__main__':
    unittest.main()