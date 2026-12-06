from django.test import TestCase
from django.urls import reverse

PAGES = ['home', 'about', 'events', 'contact']


class SharedLayoutTests(TestCase):
    """Every page must inherit the shared base.html layout and static CSS."""

    def test_every_page_loads(self):
        for name in PAGES:
            with self.subTest(page=name):
                self.assertEqual(self.client.get(reverse(name)).status_code, 200)

    def test_every_page_extends_base_template(self):
        for name in PAGES:
            with self.subTest(page=name):
                response = self.client.get(reverse(name))
                self.assertTemplateUsed(response, 'base.html')

    def test_every_page_links_static_css(self):
        for name in PAGES:
            with self.subTest(page=name):
                self.assertContains(self.client.get(reverse(name)),
                                    'href="/static/css/style.css"')

    def test_every_page_has_shared_header_and_footer(self):
        for name in PAGES:
            with self.subTest(page=name):
                response = self.client.get(reverse(name))
                self.assertContains(response, 'class="site-header"')
                self.assertContains(response, 'class="site-footer"')

    def test_current_page_is_marked_in_nav(self):
        for name in PAGES:
            with self.subTest(page=name):
                html = self.client.get(reverse(name)).content.decode()
                self.assertEqual(html.count('aria-current="page"'), 1)

    def test_css_file_is_served(self):
        # staticfiles app serves it in DEBUG through the test client's finders
        from django.contrib.staticfiles import finders
        self.assertIsNotNone(finders.find('css/style.css'))

    def test_contact_form_post_shows_thanks(self):
        response = self.client.post(reverse('contact'), {'name': 'Ana'})
        self.assertContains(response, 'Thank you, Ana')
