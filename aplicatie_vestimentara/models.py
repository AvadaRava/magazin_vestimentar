from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings
from django.urls import reverse
from django.contrib.postgres.fields import ArrayField

class Ambalaj(models.Model):
    class Meta:
        verbose_name_plural = "Ambalaje"
        constraints = [
            models.CheckConstraint(
                condition=models.Q(nivel_rezistenta__lte=10) & models.Q(nivel_rezistenta__gte=1),
                name='limite_rezista_ambalaj',
                violation_error_message="Nivelul de rezistență trebuie să fie între 1 și 10 inclusiv!"
            )
        ]
        permissions = [
            ("vizualizeaza_ambalaje", "Poate vedea lista ambalajelor disponibile"),
            ("comanda_ambalaje", "Poate comanda ambalaje noi de la furnizor"),
        ]
    nume=models.CharField(max_length=200, unique=True)
    culoare=models.CharField(max_length=100, null=True)
    nivel_rezistenta=models.PositiveIntegerField(
        help_text="Valori între 1 și 10. Un număr mai mare indică rezistență mai mare",
        null=True
    )
    descriere = models.TextField(null=True)
   
    def __str__(self):
        return f"{self.nume}: {self.culoare}"


# Lab 3 - Task 1
class Categorie(models.Model):
    class Meta:
        verbose_name_plural = "Categorii"
        ordering = ['ordine_meniu']

    nume = models.CharField(
        max_length=50,
        unique=True,
        error_messages={
            'unique': "Există deja o categorie cu acest nume."
        }
    )
    descriere = models.TextField(null=True)
    culoare = models.CharField(max_length=30, default="negru", blank=True)
    sigla = models.CharField(
        max_length=100,
        help_text="Numele unei iconițe FontAwesome, de exemplu: fa-solid fa-shirt"
    )
    ordine_meniu = models.PositiveIntegerField(
        help_text="Poziția categoriei în meniul site-ului (1 = prima)"
    )

    def __str__(self):
        return f"{self.nume}"
    def get_absolute_url(self):
        return reverse('categorie', kwargs={'id': self.id})


class Brand(models.Model):
    class Meta:
        verbose_name_plural = "Branduri"
        constraints = [
            models.CheckConstraint(
                condition=models.Q(an_infiintare__gte=1800),
                name='an_infiintare_brand',
                violation_error_message="Anul înființării trebuie să fie cel puțin 1800."
            )
        ]

    nume = models.CharField(
        max_length=50,
        unique=True,
        error_messages={
            'unique': "Acest brand există deja."
        }
    )
    tara_origine = models.CharField(max_length=50)
    an_infiintare = models.PositiveIntegerField()
    site_web = models.URLField(null=True)

    def __str__(self):
        return f"{self.nume} ({self.tara_origine})"
    def get_absolute_url(self):
        return reverse('brand', kwargs={'id': self.id})

class Colectie(models.Model):
    class Meta:
        verbose_name = "Colecție"
        verbose_name_plural = "Colecții"

    class Sezon(models.TextChoices):
        PRIMAVARA = "primavara", "Primăvară"
        VARA = "vara", "Vară"
        TOAMNA = "toamna", "Toamnă"
        IARNA = "iarna", "Iarnă"

    nume = models.CharField(
        max_length=100,
        unique=True,
        error_messages={
            'unique': "Există deja o colecție cu acest nume."
        }
    )
    sezon = models.CharField(max_length=20, choices=Sezon.choices)
    data_lansare = models.DateField()
    editie_limitata = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.nume} ({self.sezon})"
    def get_absolute_url(self):
        return reverse('colectie', kwargs={'id': self.id})

class Magazin(models.Model):
    class Meta:
        verbose_name_plural = "Magazine"
        constraints = [
            models.CheckConstraint(
                condition=models.Q(suprafata_mp__gt=0),
                name='suprafata_pozitiva',
                violation_error_message="Suprafața magazinului trebuie să fie mai mare decât 0."
            )
        ]

    nume = models.CharField(
        max_length=100,
        unique=True,
        error_messages={
            'unique': "Există deja un magazin cu acest nume."
        }
    )
    adresa = models.CharField(max_length=200)
    oras = models.CharField(max_length=50)
    telefon = models.CharField(max_length=20, null=True)
    data_deschidere = models.DateField()
    suprafata_mp = models.FloatField()

    def __str__(self):
        return f"{self.nume}, {self.oras}"
    def get_absolute_url(self):
        return reverse('magazin', kwargs={'id': self.id})

class Raion(models.Model):
    class Meta:
        verbose_name_plural = "Raioane"
        constraints = [
            models.UniqueConstraint(fields=['magazin', 'nr_raion'], name='unicitate_raion_magazin'),
            models.CheckConstraint(
                condition=models.Q(etaj__gte=-2) & models.Q(etaj__lte=5),
                name='limite_etaj_raion',
                violation_error_message="Etajul trebuie să fie între -2 și 5."
            )
        ]

    magazin = models.ForeignKey(Magazin, on_delete=models.CASCADE)
    nr_raion = models.PositiveIntegerField()
    denumire = models.CharField(max_length=100)
    etaj = models.IntegerField()

    def __str__(self):
        return f"Raionul {self.nr_raion} - {self.denumire} ({self.magazin.nume})"

class Produs(models.Model):
    class Meta:
        verbose_name_plural = "Produse"
        ordering = ['nume']
        constraints = [
            models.CheckConstraint(
                condition=models.Q(pret__gt=0),
                name='pret_pozitiv',
                violation_error_message="Prețul trebuie să fie mai mare decât 0."
            )
        ]
        indexes = [
            models.Index(fields=['nume'], name='produs_nume_idx'),
            models.Index(fields=['pret'], name='produs_pret_idx'),
            models.Index(fields=['gen'], name='produs_gen_idx'),
        ]

    class Gen(models.TextChoices):
        FEMEI = "femei", "Femei"
        BARBATI = "barbati", "Bărbați"
        UNISEX = "unisex", "Unisex"
        COPII = "copii", "Copii"

    class Marime(models.TextChoices):
        XS = "XS", "XS"
        S = "S", "S"
        M = "M", "M"
        L = "L", "L"
        XL = "XL", "XL"
        XXL = "XXL", "XXL"

    nume = models.CharField(max_length=100)
    descriere = models.TextField(null=True)
    pret = models.FloatField()
    gen = models.CharField(max_length=20, choices=Gen.choices)
    material = models.CharField(max_length=50)
    culoare = models.CharField(max_length=30)
    data_adaugare = models.DateTimeField(auto_now_add=True)
    marimi_disponibile = ArrayField(
        models.CharField(max_length=5, choices=Marime.choices),
        help_text="Mărimile separate prin virgulă, fără spații, de exemplu: S,M,L"
    )
    stoc = models.PositiveIntegerField(default=0)
    produs_eco = models.BooleanField(
        default=False,
        help_text="Bifați dacă produsul este făcut din materiale sustenabile"
    )
    categorie = models.ForeignKey(Categorie, on_delete=models.PROTECT)
    brand = models.ForeignKey(Brand, on_delete=models.PROTECT)
    colectii = models.ManyToManyField(Colectie, blank=True)
    imagine = models.ImageField(upload_to='produse/', null=True, blank=True)

    def __str__(self):
        return f"{self.nume} - {self.pret} lei"
    def get_absolute_url(self):
        return reverse('produs', kwargs={'id': self.id})

class Eveniment(models.Model):
    class Meta:
        verbose_name_plural = "Evenimente"
        constraints = [
            models.CheckConstraint(
                condition=models.Q(reducere_procent__gte=0) & models.Q(reducere_procent__lte=90),
                name='limite_reducere',
                violation_error_message="Reducerea trebuie să fie între 0 și 90."
            )
        ]
        indexes = [
            models.Index(fields=['-data_inceput'], name='eveniment_data_idx'),
        ]
        
    class Tip(models.TextChoices):
        REDUCERE = "reducere", "Reducere"
        LANSARE = "lansare", "Lansare colecție"
        PREZENTARE = "prezentare", "Prezentare de modă"

    nume = models.CharField(
        max_length=100,
        unique=True,
        error_messages={
            'unique': "Există deja un eveniment cu acest nume."
        }
    )
    tip = models.CharField(max_length=20, choices=Tip.choices)
    data_inceput = models.DateField()
    data_sfarsit = models.DateField()
    reducere_procent = models.FloatField(
        help_text="Procentul de reducere, între 0 și 90 (0 dacă evenimentul nu are reducere)"
    )
    online = models.BooleanField(default=False)
    magazin = models.ForeignKey(Magazin, on_delete=models.SET_NULL, null=True, blank=True)
    produse = models.ManyToManyField(Produs, blank=True)

    def __str__(self):
        return f"{self.nume} ({self.data_inceput} - {self.data_sfarsit})"
    def get_absolute_url(self):
        return reverse('eveniment', kwargs={'id': self.id})
        
# Lab 6 - Task
class Utilizator(AbstractUser):
    class Meta:
        verbose_name_plural = "Utilizatori"

    telefon = models.CharField(max_length=20)
    tara = models.CharField(max_length=50)
    judet = models.CharField(max_length=50)
    oras = models.CharField(max_length=50)
    strada = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.username}"


class Profil(models.Model):
    class Meta:
        verbose_name_plural = "Profiluri"

    class Gen(models.TextChoices):
        FEMININ = "feminin", "Feminin"
        MASCULIN = "masculin", "Masculin"
        ALTUL = "altul", "Altul"

    utilizator = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    gen = models.CharField(max_length=20, choices=Gen.choices, null=True, blank=True)
    data_nasterii = models.DateField(null=True, blank=True)
    poza_profil = models.CharField(max_length=200, null=True, blank=True)
    newsletter = models.BooleanField(default=False)
    descriere = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"Profilul lui {self.utilizator.username}"


class Voucher(models.Model):
    class Meta:
        verbose_name_plural = "Vouchere"

    utilizator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    cod = models.CharField(max_length=20, unique=True)
    procent_reducere = models.FloatField()
    valoare_minima = models.FloatField()
    data_expirare = models.DateField()

    def __str__(self):
        return f"{self.cod} ({self.procent_reducere}%)"


class Comanda(models.Model):
    class Meta:
        verbose_name_plural = "Comenzi"

    class Status(models.TextChoices):
        IN_ASTEPTARE = "in_asteptare", "În așteptare"
        EXPEDIATA = "expediata", "Expediată"
        LIVRATA = "livrata", "Livrată"
        ANULATA = "anulata", "Anulată"

    class MetodaPlata(models.TextChoices):
        CARD = "card", "Card"
        RAMBURS = "ramburs", "Ramburs"
        TRANSFER = "transfer", "Transfer bancar"

    utilizator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    voucher = models.ForeignKey(Voucher, on_delete=models.SET_NULL, null=True, blank=True)
    produse = models.ManyToManyField(Produs, through='ComandaProdus')
    data_comanda = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.IN_ASTEPTARE)
    livrare_curier = models.BooleanField(default=True)
    adresa_livrare = models.CharField(max_length=200)
    metoda_plata = models.CharField(max_length=20, choices=MetodaPlata.choices)
    observatii = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"Comanda {self.id} - {self.utilizator.username}"


class ComandaProdus(models.Model):
    class Meta:
        verbose_name_plural = "Produse din comenzi"

    comanda = models.ForeignKey(Comanda, on_delete=models.CASCADE)
    produs = models.ForeignKey(Produs, on_delete=models.PROTECT)
    cantitate = models.PositiveIntegerField(default=1)
    pret_unitar = models.FloatField()

    def __str__(self):
        return f"{self.cantitate} x {self.produs.nume} (comanda {self.comanda.id})"


class Departament(models.Model):
    class Meta:
        verbose_name_plural = "Departamente"

    nume = models.CharField(max_length=100)
    email = models.EmailField()
    descriere = models.TextField(null=True, blank=True)
    sef = models.ForeignKey('Angajat', on_delete=models.SET_NULL, null=True, blank=True, related_name='departamente_conduse')

    def __str__(self):
        return f"{self.nume}"


class Angajat(models.Model):
    class Meta:
        verbose_name_plural = "Angajați"

    class TipContract(models.TextChoices):
        NEDETERMINAT = "nedeterminat", "Perioadă nedeterminată"
        DETERMINAT = "determinat", "Perioadă determinată"
        PART_TIME = "part_time", "Part-time"

    utilizator = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    departament = models.ForeignKey(Departament, on_delete=models.PROTECT)
    functie = models.CharField(max_length=100)
    salariu = models.FloatField()
    data_angajarii = models.DateField()
    tip_contract = models.CharField(max_length=20, choices=TipContract.choices)

    def __str__(self):
        return f"{self.utilizator.username} - {self.functie}"


class Intrebare(models.Model):
    class Meta:
        verbose_name_plural = "Întrebări"

    utilizator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    produs = models.ForeignKey(Produs, on_delete=models.CASCADE)
    text = models.TextField()
    data_intrebare = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"Întrebare despre {self.produs.nume}"


class Raspuns(models.Model):
    class Meta:
        verbose_name_plural = "Răspunsuri"

    intrebare = models.ForeignKey(Intrebare, on_delete=models.CASCADE)
    utilizator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    text = models.TextField()
    data_raspuns = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"Răspuns de la {self.utilizator.username}"


class Review(models.Model):
    class Meta:
        verbose_name_plural = "Review-uri"

    utilizator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    produs = models.ForeignKey(Produs, on_delete=models.CASCADE)
    rating = models.PositiveIntegerField()
    comentariu = models.TextField()
    data_review = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.produs.nume} - {self.rating} stele"