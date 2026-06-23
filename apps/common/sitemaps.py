from django.contrib.sitemaps import Sitemap
from django.urls import reverse

class StaticViewSitemap(Sitemap):
    priority = 0.8
    changefreq = 'weekly'

    def items(self):
        return ['public:home', 'public:about', 'public:academics', 'public:admissions', 
                'public:news_list', 'public:gallery', 'public:events', 'public:staff',
                'public:contact', 'public:downloads']

    def location(self, item):
        return reverse(item)
