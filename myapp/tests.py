from django.test import TestCase


class PageTests(TestCase):
    def test_about_page_renders_styled_page(self):
        response = self.client.get('/about/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '<!doctype html>')
        self.assertContains(response, '<title>About this project</title>')
        self.assertContains(response, 'A simple website built with Django.')

    def test_navigation_pages_are_available(self):
        for path in ('/', '/contact/'):
            with self.subTest(path=path):
                self.assertEqual(self.client.get(path).status_code, 200)
