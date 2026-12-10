from django.db import models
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

    nume = models.CharField(max_length=50)
    descriere = models.TextField()
    culoare = models.CharField(max_length=30)
    sigla = models.CharField(max_length=100)
    ordine_meniu = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.nume}"


class Brand(models.Model):
    class Meta:
        verbose_name_plural = "Branduri"

    nume = models.CharField(max_length=50)
    tara_origine = models.CharField(max_length=50)
    an_infiintare = models.PositiveIntegerField()
    site_web = models.URLField()

    def __str__(self):
        return f"{self.nume} ({self.tara_origine})"


class Colectie(models.Model):
    class Meta:
        verbose_name = "Colecție"
        verbose_name_plural = "Colecții"

    class Sezon(models.TextChoices):
        PRIMAVARA = "primavara", "Primăvară"
        VARA = "vara", "Vară"
        TOAMNA = "toamna", "Toamnă"
        IARNA = "iarna", "Iarnă"

    nume = models.CharField(max_length=100)
    sezon = models.CharField(max_length=20, choices=Sezon.choices)
    data_lansare = models.DateField()
    editie_limitata = models.BooleanField()

    def __str__(self):
        return f"{self.nume} ({self.sezon})"


class Magazin(models.Model):
    class Meta:
        verbose_name_plural = "Magazine"

    nume = models.CharField(max_length=100)
    adresa = models.CharField(max_length=200)
    oras = models.CharField(max_length=50)
    telefon = models.CharField(max_length=20)
    data_deschidere = models.DateField()
    suprafata_mp = models.FloatField()

    def __str__(self):
        return f"{self.nume}, {self.oras}"


class Raion(models.Model):
    class Meta:
        verbose_name_plural = "Raioane"
        constraints = [
            models.UniqueConstraint(fields=['magazin', 'nr_raion'], name='unicitate_raion_magazin')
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
    descriere = models.TextField()
    pret = models.FloatField()
    gen = models.CharField(max_length=20, choices=Gen.choices)
    material = models.CharField(max_length=50)
    culoare = models.CharField(max_length=30)
    data_adaugare = models.DateTimeField(auto_now_add=True)
    marimi_disponibile = ArrayField(
        models.CharField(max_length=5, choices=Marime.choices)
    )
    stoc = models.PositiveIntegerField()
    produs_eco = models.BooleanField()
    categorie = models.ForeignKey(Categorie, on_delete=models.PROTECT)
    brand = models.ForeignKey(Brand, on_delete=models.PROTECT)
    colectii = models.ManyToManyField(Colectie, blank=True)

    def __str__(self):
        return f"{self.nume} - {self.pret} lei"


class Eveniment(models.Model):
    class Meta:
        verbose_name_plural = "Evenimente"

    class Tip(models.TextChoices):
        REDUCERE = "reducere", "Reducere"
        LANSARE = "lansare", "Lansare colecție"
        PREZENTARE = "prezentare", "Prezentare de modă"

    nume = models.CharField(max_length=100)
    tip = models.CharField(max_length=20, choices=Tip.choices)
    data_inceput = models.DateField()
    data_sfarsit = models.DateField()
    reducere_procent = models.FloatField()
    online = models.BooleanField()
    magazin = models.ForeignKey(Magazin, on_delete=models.SET_NULL, null=True, blank=True)
    produse = models.ManyToManyField(Produs, blank=True)

    def __str__(self):
        return f"{self.nume} ({self.data_inceput} - {self.data_sfarsit})"
