from django.urls import path, re_path
from django.contrib.sitemaps import GenericSitemap
from django.contrib.sitemaps.views import sitemap
from . import views
from .models import Produs, Categorie, Brand, Colectie, Magazin, Eveniment
from .sitemaps import VederiStaticeSitemap

# Lab 9 - Task 1
sitemaps = {
    'static': VederiStaticeSitemap,
    'produse': GenericSitemap({'queryset': Produs.objects.all(), 'date_field': 'data_adaugare'}, priority=0.8, changefreq='weekly'),
    'categorii': GenericSitemap({'queryset': Categorie.objects.all()}, priority=0.6, changefreq='monthly'),
    'branduri': GenericSitemap({'queryset': Brand.objects.order_by('id')}, priority=0.4, changefreq='yearly'),
    'colectii': GenericSitemap({'queryset': Colectie.objects.order_by('id')}, priority=0.6, changefreq='monthly'),
    'magazine': GenericSitemap({'queryset': Magazin.objects.order_by('id')}, priority=0.5, changefreq='yearly'),
    'evenimente': GenericSitemap({'queryset': Eveniment.objects.order_by('id')}, priority=0.7, changefreq='weekly'),
}
 
urlpatterns = [
    path('', views.index, name="index"),
    path('info', views.info, name="info"),
    path('log', views.log, name="log"),
    path('istoric', views.istoric, name="istoric"),
    path('despre', views.despre, name="despre"),
    re_path(r'^accesare(?P<id>[0-9]+)$', views.accesare, name="accesare"),
    path('produse', views.produse, name="produse"),
    path('contact', views.contact, name="contact"),
    path('cos_virtual', views.cos_virtual, name="cos_virtual"),
    path('ghid_marimi', views.ghid_marimi, name="ghid_marimi"),
    path('noutati', views.noutati, name="noutati"),
    path('ambalaje', views.ambalaje, name="ambalaje"),
    path('adauga_produs', views.adauga_produs, name="adauga_produs"),
    path('inregistrare', views.inregistrare, name="inregistrare"),
    path('login', views.login_view, name="login"),
    path('logout', views.logout_view, name="logout"),
    path('profil', views.profil, name="profil"),
    path('schimba_parola', views.schimba_parola, name="schimba_parola"),
    path('editeaza_profil', views.editeaza_profil, name="editeaza_profil"),
    path('interzis', views.interzis, name="interzis"),
    path('produs/<int:id>', views.produs, name="produs"),
    path('categorie/<int:id>', views.categorie, name="categorie"),
    path('brand/<int:id>', views.brand, name="brand"),
    path('colectie/<int:id>', views.colectie, name="colectie"),
    path('magazin/<int:id>', views.magazin, name="magazin"),
    path('eveniment/<int:id>', views.eveniment, name="eveniment"),
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='django.contrib.sitemaps.views.sitemap'),
    path('exemplu_template', views.exemplu_template, name="exemplu_template"),
    path('exemplu_template2', views.exemplu_template2, name="exemplu_template2"),
]