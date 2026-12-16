from django.contrib.sitemaps import Sitemap
from django.urls import reverse


class VederiStaticeSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.5

    def items(self):
        return ['index', 'despre', 'istoric', 'produse', 'contact', 'ghid_marimi', 'noutati']

    def location(self, item):
        return reverse(item)
