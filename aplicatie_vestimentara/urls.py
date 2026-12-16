from django.urls import path, re_path
from . import views
 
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
    path('exemplu_template', views.exemplu_template, name="exemplu_template"),
    path('exemplu_template2', views.exemplu_template2, name="exemplu_template2"),
]