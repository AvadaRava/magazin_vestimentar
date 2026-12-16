from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login, logout, update_session_auth_hash
from django.contrib.auth.forms import PasswordChangeForm
from django.http import HttpResponse, HttpResponseForbidden
from django.conf import settings
from datetime import datetime
from django.db import DatabaseError
import logging
from .models import Ambalaj, Profil, Produs, Categorie, Brand, Colectie, Magazin, Eveniment
from .forms import ProdusForm, MARIMI, InregistrareForm, LoginForm, EditareUtilizatorForm, ProfilForm
# Create your views here.

# Lab 7 - Task 4
logger = logging.getLogger('aplicatie_vestimentara')


# Lab 1 - cerinta 3
ZILE_SAPTAMANA = ["Luni", "Marți", "Miercuri", "Joi", "Vineri", "Sâmbătă", "Duminică"]
LUNI_AN = ["Ianuarie", "Februarie", "Martie", "Aprilie", "Mai", "Iunie",
           "Iulie", "August", "Septembrie", "Octombrie", "Noiembrie", "Decembrie"]

FORMAT_DATA_IMPLICIT = "%A, %-d %B %Y"
FORMAT_ORA = "%H:%M:%S"


# Lab 1 - cerinta 7
def formateaza_data_romana(d, format=FORMAT_DATA_IMPLICIT):
    format = format.replace("%A", ZILE_SAPTAMANA[d.weekday()])
    format = format.replace("%a", ZILE_SAPTAMANA[d.weekday()][:3])
    format = format.replace("%B", LUNI_AN[d.month - 1])
    format = format.replace("%b", LUNI_AN[d.month - 1][:3])
    format = format.replace("%-d", str(d.day))
    return d.strftime(format)


# Lab 1 - cerinta 4
class Accesare:
    contor=1
    def __init__(self,   ip_client, parametri={}, url=""):
        self.id= Accesare.contor
        Accesare.contor+=1
        self.ip_client=ip_client
        self.url=url
        self.parametri=parametri
        self.data=datetime.now()

    # Lab 1 - cerinta 5
    def lista_parametri(self):
        return [(nume, valoare if valoare != "" else None) for nume, valoare in self.parametri.items()]

    # Lab 1 - cerinta 6
    def string_url(self):
        return self.url

    def pagina(self):
        cale = self.url.split("?")[0]
        return "/" + cale.split("/aplicatie_vestimentara/")[1]

    # Lab 1 - cerinta 7
    def calculeaza_data(self, format=FORMAT_DATA_IMPLICIT, tip=""):
        if tip == "":
            return formateaza_data_romana(self.data, format)
        if tip == "zi":
            continut = formateaza_data_romana(self.data, FORMAT_DATA_IMPLICIT)
        elif tip == "timp":
            continut = formateaza_data_romana(self.data, FORMAT_ORA)
        else:
            continut = formateaza_data_romana(self.data, FORMAT_DATA_IMPLICIT + ", ora " + FORMAT_ORA)
        return f"""
        <section>
            <h2>Data și ora</h2>
            <p>{continut}</p>
        </section>"""

    def __str__(self):
        randuri = [f"id: {self.id}", f"ip_client: {self.ip_client}"]
        for metoda in ["string_url", "pagina", "calculeaza_data", "lista_parametri"]:
            randuri.append(f"{metoda}: {getattr(self, metoda)()}")
        return "\n".join(randuri)


# Lab 2 - Task 1.4
PROPRIETATI_ACCESARE = ["id", "ip_client", "url", "parametri", "data"]

# Lab 2 - Task 1.5
PAGINI_SITE = ["/", "/info", "/log", "/istoric", "/despre",
               "/produse", "/contact", "/cos_virtual", "/ghid_marimi", "/noutati", "/ambalaje", "/adauga_produs"]

# Lab 1 - cerinta 4
accesari = []


# Lab 1 - cerinta 4
def inregistreaza_accesare(request):
    a = Accesare(request.ip, request.GET.dict(), request.build_absolute_uri())
    accesari.append(a)
    logger.debug(f"Accesare nouă: id {a.id}, pagina {a.pagina()}, ip {a.ip_client}")
    print(a)
    print()
    return a


# Lab 1 - cerinta 2
def index(request):
    inregistreaza_accesare(request)
    # Lab 5 - Task 1
    messages.info(request, "Bine ai venit! Vezi mai jos colecțiile și promoțiile din luna aceasta.")
    return render(request,"index.html")


# Lab 1 - cerintele 2, 3, 10
def info(request):
    accesare = inregistreaza_accesare(request)
    tip = request.GET.get("data") or "complet"
    return render(request,"info.html",
        {
            "sectiune_data":accesare.calculeaza_data(tip=tip)
        }
    )


# Lab 2 - Task 1
def log(request):
    inregistreaza_accesare(request)
    ultimele = request.GET.get("ultimele")
    iduri = request.GET.getlist("iduri")
    dubluri = request.GET.get("dubluri", "false") == "true"
    eroare = ""

    # Task 1.2
    if iduri:
        de_afisat = []
        ids_vazute = []
        for grup in iduri:
            for bucata in grup.split(","):
                bucata = bucata.strip()
                if not bucata.isdigit():
                    continue
                id_cerut = int(bucata)
                if id_cerut in ids_vazute and not dubluri:
                    continue
                ids_vazute.append(id_cerut)
                gasit = False
                for a in accesari:
                    if a.id == id_cerut:
                        de_afisat.append(a)
                        gasit = True
                if not gasit:
                    eroare += f"Nu există accesarea cu id-ul {id_cerut}. "
    # Task 1.1
    elif ultimele is None:
        de_afisat = accesari
    elif not ultimele.isdigit():
        de_afisat = []
        eroare = f"Parametrul ultimele trebuie să fie un număr întreg pozitiv, nu '{ultimele}'."
    else:
        n = int(ultimele)
        if n == 0:
            de_afisat = []
        else:
            de_afisat = accesari[-n:]
        if n > len(accesari):
            eroare = f"Exista doar {len(accesari)} accesari fata de {n} accesari cerute"

    # Task 1.4
    coloane = []
    randuri_tabel = []
    tabel = request.GET.get("tabel")
    if tabel:
        if tabel == "tot":
            coloane = PROPRIETATI_ACCESARE
        else:
            for nume in tabel.split(","):
                nume = nume.strip()
                if nume in PROPRIETATI_ACCESARE:
                    coloane.append(nume)
                else:
                    eroare += f"Accesarea nu are proprietatea '{nume}'. "
        for a in de_afisat:
            rand = []
            for nume in coloane:
                if nume == "data":
                    rand.append(a.calculeaza_data(FORMAT_DATA_IMPLICIT + ", ora " + FORMAT_ORA))
                else:
                    rand.append(getattr(a, nume))
            randuri_tabel.append(rand)

    accesari_afisate = []
    for a in de_afisat:
        accesari_afisate.append(str(a).split("\n"))

    # Task 1.5
    numar_pe_pagina = {}
    for pagina in PAGINI_SITE:
        numar_pe_pagina[pagina] = 0
    for a in accesari:
        pagina = a.pagina()
        if pagina.startswith("/accesare"):
            pagina = "/accesare[id]"
        if pagina in numar_pe_pagina:
            numar_pe_pagina[pagina] += 1
        else:
            numar_pe_pagina[pagina] = 1
    maxim = max(numar_pe_pagina.values())
    minim = min(numar_pe_pagina.values())
    cele_mai_accesate = [pagina for pagina in numar_pe_pagina if numar_pe_pagina[pagina] == maxim]
    cele_mai_putin_accesate = [pagina for pagina in numar_pe_pagina if numar_pe_pagina[pagina] == minim]

    # Task 1.2, 1.3
    detalii_accesari = []
    if request.GET.get("accesari") == "detalii":
        for a in accesari:
            detalii_accesari.append(f"Accesarea {a.id}: {a.calculeaza_data(FORMAT_DATA_IMPLICIT + ', ora ' + FORMAT_ORA)}")

    # Task 1.3
    nume_parametri = list(request.GET.keys())
    if len(nume_parametri) == 1:
        text_parametri = f"Pagina a primit 1 parametru: {nume_parametri[0]}."
    elif nume_parametri:
        text_parametri = f"Pagina a primit {len(nume_parametri)} parametri: {', '.join(nume_parametri)}."
    else:
        text_parametri = "Pagina nu a primit niciun parametru."

    # Lab 5 - Task 1
    messages.debug(request, f"Parametri primiți de /log: {request.GET.dict()}")
    if eroare:
        messages.error(request, "Cererea conține parametri greșiți. Vezi detaliile din pagină.")
        logger.error(f"Cerere /log cu parametri greșiți: {eroare}")

    return render(request,"log.html",
        {
            "coloane":coloane,
            "randuri_tabel":randuri_tabel,
            "accesari_afisate":accesari_afisate,
            "cele_mai_accesate":", ".join(cele_mai_accesate),
            "cele_mai_putin_accesate":", ".join(cele_mai_putin_accesate),
            "maxim":maxim,
            "minim":minim,
            "eroare":eroare,
            "sectiune_accesari":request.GET.get("accesari"),
            "nr_accesari":len(accesari),
            "detalii_accesari":detalii_accesari,
            "text_parametri":text_parametri
        }
    )


# Lab 2 - Task 1.5
def istoric(request):
    inregistreaza_accesare(request)
    return render(request,"istoric.html")


def despre(request):
    inregistreaza_accesare(request)
    return render(request,"despre.html")


# Lab 2 - Task 1.5
def accesare(request, id):
    inregistreaza_accesare(request)
    id = int(id)
    gasita = None
    for a in accesari:
        if a.id == id:
            gasita = a
    linii = []
    if gasita is None:
        logger.error(f"S-a cerut accesarea cu id-ul {id}, care nu există.")
    if gasita is not None:
        linii = str(gasita).split("\n")
        linii.append(f"parametri: {gasita.parametri}")
        linii.append(f"data completă: {gasita.calculeaza_data(FORMAT_DATA_IMPLICIT + ', ora ' + FORMAT_ORA)}")
    return render(request,"accesare.html",
        {
            "id":id,
            "linii":linii
        }
    )


# Lab 2 - Task 2.10
def produse(request):
    inregistreaza_accesare(request)
    return render(request,"in_lucru.html",{"nume_pagina":"Produse"})


def contact(request):
    inregistreaza_accesare(request)
    return render(request,"in_lucru.html",{"nume_pagina":"Contact"})


def cos_virtual(request):
    inregistreaza_accesare(request)
    return render(request,"in_lucru.html",{"nume_pagina":"Coș virtual"})


def ghid_marimi(request):
    inregistreaza_accesare(request)
    return render(request,"in_lucru.html",{"nume_pagina":"Ghid mărimi"})


def noutati(request):
    inregistreaza_accesare(request)
    return render(request,"in_lucru.html",{"nume_pagina":"Noutăți"})


# CURS 8 #

PERMISIUNI_VERIFICATE = [
    ("vizualizeaza_ambalaje", "să vezi lista ambalajelor"),
    ("comanda_ambalaje", "să comanzi ambalaje noi de la furnizor"),
]


def sursa_permisiunii(user, codename):
    surse = []
    if user.user_permissions.filter(codename=codename).exists():
        surse.append("permisiune proprie (dată direct contului tău)")
    for grup in user.groups.filter(permissions__codename=codename):
        surse.append(f"grupul '{grup.name}'")
    if not surse:
        surse.append("contul de superuser (are automat toate permisiunile)")
    return ", ".join(surse)


def ambalaje(request):
    mesaje = []
    are_vreo_permisiune = False
    for codename, descriere in PERMISIUNI_VERIFICATE:
        if request.user.has_perm(f'aplicatie_vestimentara.{codename}'):
            are_vreo_permisiune = True
            mesaje.append(f"Ai permisiunea {descriere}. Sursa: {sursa_permisiunii(request.user, codename)}.")
        else:
            mesaje.append(f"Nu ai permisiunea {descriere}.")

    if not are_vreo_permisiune:
        # Lab 5 - Task 1
        messages.warning(request, "Nu ai nicio permisiune pentru ambalaje. Cere acces unui administrator.")
        logger.warning(f"Acces refuzat la /ambalaje pentru utilizatorul {request.user}")
        return render(request,"ambalaje.html",{"mesaje":mesaje},status=403)

    lista_ambalaje = []
    if request.user.has_perm('aplicatie_vestimentara.vizualizeaza_ambalaje'):
        lista_ambalaje = Ambalaj.objects.all()
        # Lab 5 - Task 1
        messages.success(request, f"Lista de ambalaje a fost încărcată ({len(lista_ambalaje)} ambalaje).")

    return render(request,"ambalaje.html",
        {
            "mesaje":mesaje,
            "ambalaje":lista_ambalaje
        }
    )


# Lab 5 - Task 4
def adauga_produs(request):
    inregistreaza_accesare(request)
    if request.method == 'POST':
        form = ProdusForm(request.POST)
        if form.is_valid():
            produs = form.save(commit=False)
            pret_achizitie = form.cleaned_data['pret_achizitie']
            adaos_procent = form.cleaned_data['adaos_procent']
            produs.pret = round(pret_achizitie * (1 + adaos_procent / 100), 2)
            inceput = MARIMI.index(form.cleaned_data['marime_minima'])
            sfarsit = MARIMI.index(form.cleaned_data['marime_maxima'])
            produs.marimi_disponibile = MARIMI[inceput:sfarsit + 1]
            logger.debug(f"Preț calculat pentru {produs.nume}: {produs.pret} lei")
            try:
                produs.save()
            except DatabaseError as e:
                logger.critical(f"Produsul {produs.nume} nu a putut fi salvat în baza de date: {e}")
                messages.error(request, "Produsul nu a putut fi salvat. Încearcă mai târziu.")
                return redirect('adauga_produs')
            messages.success(request, f"Produsul {produs.nume} a fost adăugat cu prețul de {produs.pret} lei.")
            messages.debug(request, f"Preț calculat: {pret_achizitie} lei + {adaos_procent}% = {produs.pret} lei; mărimi: {', '.join(produs.marimi_disponibile)}")
            if produs.stoc < 5:
                messages.warning(request, f"Produsul {produs.nume} are doar {produs.stoc} bucăți în stoc.")
            return redirect('adauga_produs')
        else:
            messages.error(request, "Produsul nu a fost adăugat. Corectează erorile din formular.")
    else:
        form = ProdusForm()
        messages.info(request, "Prețul de vânzare se calculează automat din prețul de achiziție și adaos.")
    return render(request,"adauga_produs.html",{"form":form})


# Lab 6 - Task
def inregistrare(request):
    if request.method == 'POST':
        form = InregistrareForm(request.POST)
        if form.is_valid():
            try:
                utilizator = form.save()
            except DatabaseError as e:
                logger.critical(f"Contul nu a putut fi salvat în baza de date: {e}")
                messages.error(request, "Contul nu a putut fi creat. Încearcă mai târziu.")
                return redirect('inregistrare')
            logger.info(f"Cont nou creat: {utilizator.username}")
            date = form.cleaned_data
            if date['gen'] or date['data_nasterii'] or date['poza_profil'] or date['newsletter'] or date['descriere']:
                Profil.objects.create(
                    utilizator=utilizator,
                    gen=date['gen'] or None,
                    data_nasterii=date['data_nasterii'],
                    poza_profil=date['poza_profil'] or None,
                    newsletter=date['newsletter'],
                    descriere=date['descriere'] or None
                )
            messages.success(request, f"Contul {utilizator.username} a fost creat. Acum te poți loga.")
            return redirect('login')
    else:
        form = InregistrareForm()
    return render(request,"inregistrare.html",{"form":form})


def login_view(request):
    if request.method == 'POST':
        form = LoginForm(data=request.POST, request=request)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            if not form.cleaned_data.get('ramane_logat'):
                request.session.set_expiry(0)
            else:
                request.session.set_expiry(24*60*60)
            salveaza_date_in_sesiune(request)
            messages.success(request, f"Bine ai venit, {user.username}!")
            logger.info(f"Utilizatorul {user.username} s-a logat.")
            return redirect('profil')
        else:
            logger.warning(f"Logare eșuată pentru username-ul {request.POST.get('username')}")
    else:
        form = LoginForm()
    return render(request,"login.html",{"form":form})


def logout_view(request):
    logout(request)
    messages.info(request, "Te-ai delogat.")
    return redirect('index')


def salveaza_date_in_sesiune(request):
    u = request.user
    request.session['date_utilizator'] = {
        "Username": u.username,
        "Prenume": u.first_name,
        "Nume": u.last_name,
        "E-mail": u.email,
        "Telefon": u.telefon,
        "Țara": u.tara,
        "Județ": u.judet,
        "Oraș": u.oras,
        "Stradă": u.strada,
    }
    profil = Profil.objects.filter(utilizator=u).first()
    if profil:
        request.session['date_profil'] = {
            "Gen": profil.gen or "",
            "Data nașterii": str(profil.data_nasterii or ""),
            "Poză de profil": profil.poza_profil or "",
            "Newsletter": "Da" if profil.newsletter else "Nu",
            "Despre mine": profil.descriere or "",
        }
    else:
        request.session['date_profil'] = None


def profil(request):
    if not request.user.is_authenticated:
        messages.warning(request, "Trebuie să fii logat ca să îți vezi profilul.")
        return redirect('login')
    if 'date_utilizator' not in request.session:
        salveaza_date_in_sesiune(request)
    return render(request,"profil.html",
        {
            "date_utilizator":request.session['date_utilizator'],
            "date_profil":request.session['date_profil']
        }
    )


def schimba_parola(request):
    if not request.user.is_authenticated:
        return redirect('login')
    if request.method == 'POST':
        form = PasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            form.save()
            update_session_auth_hash(request, request.user)
            messages.success(request, 'Parola a fost actualizată.')
            return redirect('profil')
        else:
            messages.error(request, 'Există erori în formular.')
    else:
        form = PasswordChangeForm(user=request.user)
    return render(request,"schimba_parola.html",{"form":form})


def editeaza_profil(request):
    if not request.user.is_authenticated:
        return redirect('login')
    profil = Profil.objects.filter(utilizator=request.user).first()
    if request.method == 'POST':
        form_utilizator = EditareUtilizatorForm(request.POST, instance=request.user)
        form_profil = ProfilForm(request.POST, instance=profil)
        if form_utilizator.is_valid() and form_profil.is_valid():
            form_utilizator.save()
            date = form_profil.cleaned_data
            if profil or date['gen'] or date['data_nasterii'] or date['poza_profil'] or date['newsletter'] or date['descriere']:
                profil_nou = form_profil.save(commit=False)
                profil_nou.utilizator = request.user
                profil_nou.save()
            salveaza_date_in_sesiune(request)
            messages.success(request, "Datele au fost actualizate.")
            return redirect('profil')
    else:
        form_utilizator = EditareUtilizatorForm(instance=request.user)
        form_profil = ProfilForm(instance=profil)
    return render(request,"editeaza_profil.html",
        {
            "form_utilizator":form_utilizator,
            "form_profil":form_profil
        }
    )


# Lab 8 - Task 1
def raspuns_403(request, titlu="", mesaj_personalizat=""):
    request.session['nr_403'] = request.session.get('nr_403', 0) + 1
    return HttpResponseForbidden(render(request,"403.html",
        {
            "titlu":titlu,
            "mesaj_personalizat":mesaj_personalizat,
            "nr_403":request.session['nr_403'],
            "n_max_403":settings.N_MAX_403
        }
    ))


def interzis(request):
    return raspuns_403(request, mesaj_personalizat="Aceasta este o pagină de test, la care accesul este mereu interzis.")


# Lab 9 - Task 1
def produs(request, id):
    inregistreaza_accesare(request)
    try:
        p = Produs.objects.get(id=id)
    except Produs.DoesNotExist:
        return render(request,"detalii.html",{"titlu":"Produsul nu există"},status=404)
    return render(request,"detalii.html",
        {
            "titlu":p.nume,
            "detalii":{
                "Descriere":p.descriere,
                "Preț":f"{p.pret} lei",
                "Categorie":p.categorie.nume,
                "Brand":p.brand.nume,
                "Gen":p.gen,
                "Material":p.material,
                "Culoare":p.culoare,
                "Mărimi":", ".join(p.marimi_disponibile),
                "Stoc":p.stoc
            }
        }
    )


def categorie(request, id):
    inregistreaza_accesare(request)
    try:
        c = Categorie.objects.get(id=id)
    except Categorie.DoesNotExist:
        return render(request,"detalii.html",{"titlu":"Categoria nu există"},status=404)
    return render(request,"detalii.html",
        {
            "titlu":c.nume,
            "detalii":{
                "Descriere":c.descriere,
                "Număr de produse":c.produs_set.count()
            }
        }
    )


def brand(request, id):
    inregistreaza_accesare(request)
    try:
        b = Brand.objects.get(id=id)
    except Brand.DoesNotExist:
        return render(request,"detalii.html",{"titlu":"Brandul nu există"},status=404)
    return render(request,"detalii.html",
        {
            "titlu":b.nume,
            "detalii":{
                "Țara de origine":b.tara_origine,
                "Anul înființării":b.an_infiintare,
                "Site web":b.site_web
            }
        }
    )


def colectie(request, id):
    inregistreaza_accesare(request)
    try:
        c = Colectie.objects.get(id=id)
    except Colectie.DoesNotExist:
        return render(request,"detalii.html",{"titlu":"Colecția nu există"},status=404)
    return render(request,"detalii.html",
        {
            "titlu":c.nume,
            "detalii":{
                "Sezon":c.sezon,
                "Data lansării":c.data_lansare,
                "Ediție limitată":"Da" if c.editie_limitata else "Nu"
            }
        }
    )


def magazin(request, id):
    inregistreaza_accesare(request)
    try:
        m = Magazin.objects.get(id=id)
    except Magazin.DoesNotExist:
        return render(request,"detalii.html",{"titlu":"Magazinul nu există"},status=404)
    return render(request,"detalii.html",
        {
            "titlu":m.nume,
            "detalii":{
                "Adresa":m.adresa,
                "Oraș":m.oras,
                "Telefon":m.telefon,
                "Data deschiderii":m.data_deschidere,
                "Suprafața":f"{m.suprafata_mp} mp"
            }
        }
    )


def eveniment(request, id):
    inregistreaza_accesare(request)
    try:
        e = Eveniment.objects.get(id=id)
    except Eveniment.DoesNotExist:
        return render(request,"detalii.html",{"titlu":"Evenimentul nu există"},status=404)
    return render(request,"detalii.html",
        {
            "titlu":e.nume,
            "detalii":{
                "Tip":e.tip,
                "Perioada":f"{e.data_inceput} - {e.data_sfarsit}",
                "Reducere":f"{e.reducere_procent}%",
                "Online":"Da" if e.online else "Nu",
                "Magazin":e.magazin.nume if e.magazin else "-"
            }
        }
    )


def exemplu_template(request):
    return render(request,"template.html",
        {
            "titlu_tab":"Titlu fereastra",
            "titlu_articol":"Titlu afisat pe pagina",
            "continut_articol":"Continut text"
        }
    )

def exemplu_template2(request):
    return render(request,"template2.html")



# def index(request):
#     a=Accesare("")
#     return HttpResponse(f"""<html><body><h1>Titlu</h1>
#                         <p>{a.id}</p></body></html>""")