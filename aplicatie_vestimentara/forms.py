from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.core.exceptions import ValidationError
from .models import Produs, Utilizator, Profil

MARIMI = ["XS", "S", "M", "L", "XL", "XXL"]


def validare_doar_litere(value):
    if not value.replace(" ", "").isalpha():
        raise ValidationError("Câmpul poate conține doar litere și spații.")


def validare_lungime_minima(value):
    if len(value) < 3:
        raise ValidationError("Câmpul trebuie să aibă cel puțin 3 caractere.")


class ProdusForm(forms.ModelForm):
    pret_achizitie = forms.FloatField(
        label="Preț de achiziție (lei)",
        help_text="Prețul cu care magazinul a cumpărat produsul de la furnizor",
        error_messages={
            'required': "Prețul de achiziție este obligatoriu.",
            'invalid': "Introduceți un număr valid pentru prețul de achiziție."
        }
    )
    adaos_procent = forms.IntegerField(
        label="Adaos comercial (%)",
        help_text="Procentul adăugat la prețul de achiziție pentru a obține prețul de vânzare",
        error_messages={
            'required': "Adaosul comercial este obligatoriu.",
            'invalid': "Adaosul trebuie să fie un număr întreg."
        }
    )
    marime_minima = forms.ChoiceField(
        label="Cea mai mică mărime",
        choices=[(m, m) for m in MARIMI],
        error_messages={
            'required': "Alegeți cea mai mică mărime.",
            'invalid_choice': "Mărimea minimă aleasă nu există."
        }
    )
    marime_maxima = forms.ChoiceField(
        label="Cea mai mare mărime",
        choices=[(m, m) for m in MARIMI],
        error_messages={
            'required': "Alegeți cea mai mare mărime.",
            'invalid_choice': "Mărimea maximă aleasă nu există."
        }
    )
    material = forms.CharField(
        max_length=50,
        validators=[validare_lungime_minima, validare_doar_litere],
        error_messages={
            'required': "Materialul este obligatoriu.",
            'max_length': "Materialul poate avea cel mult 50 de caractere."
        }
    )
    culoare = forms.CharField(
        max_length=30,
        validators=[validare_doar_litere],
        error_messages={
            'required': "Culoarea este obligatorie.",
            'max_length': "Culoarea poate avea cel mult 30 de caractere."
        }
    )

    class Meta:
        model = Produs
        fields = ['nume', 'descriere', 'categorie', 'brand', 'gen', 'material', 'culoare', 'stoc']
        labels = {
            'nume': 'Numele produsului',
            'stoc': 'Bucăți în stoc'
        }
        error_messages = {
            'nume': {
                'required': "Numele produsului este obligatoriu.",
                'max_length': "Numele poate avea cel mult 100 de caractere."
            },
            'descriere': {
                'required': "Descrierea este obligatorie."
            },
            'categorie': {
                'required': "Alegeți o categorie.",
                'invalid_choice': "Categoria aleasă nu există."
            },
            'brand': {
                'required': "Alegeți un brand.",
                'invalid_choice': "Brandul ales nu există."
            },
            'gen': {
                'required': "Alegeți genul.",
                'invalid_choice': "Genul ales nu există."
            },
            'stoc': {
                'required': "Stocul este obligatoriu.",
                'invalid': "Stocul trebuie să fie un număr întreg.",
                'min_value': "Stocul nu poate fi negativ."
            }
        }

    def clean_nume(self):
        nume = self.cleaned_data.get('nume')
        if not nume[0].isupper():
            raise forms.ValidationError("Numele produsului trebuie să înceapă cu literă mare.")
        return nume

    def clean_pret_achizitie(self):
        pret_achizitie = self.cleaned_data.get('pret_achizitie')
        if pret_achizitie <= 0:
            raise forms.ValidationError("Prețul de achiziție trebuie să fie mai mare decât 0.")
        return pret_achizitie

    def clean_adaos_procent(self):
        adaos_procent = self.cleaned_data.get('adaos_procent')
        if adaos_procent < 0 or adaos_procent > 300:
            raise forms.ValidationError("Adaosul trebuie să fie între 0 și 300%.")
        return adaos_procent

    def clean(self):
        cleaned_data = super().clean()
        marime_minima = cleaned_data.get("marime_minima")
        marime_maxima = cleaned_data.get("marime_maxima")
        if marime_minima and marime_maxima and MARIMI.index(marime_minima) > MARIMI.index(marime_maxima):
            raise forms.ValidationError("Cea mai mică mărime nu poate fi mai mare decât cea mai mare mărime.")
        return cleaned_data


# Lab 6 - Task
class InregistrareForm(UserCreationForm):
    email = forms.EmailField(required=True, label="E-mail")
    gen = forms.ChoiceField(choices=[('', '---------')] + Profil.Gen.choices, required=False, label="Gen")
    data_nasterii = forms.DateField(required=False, label="Data nașterii", widget=forms.DateInput(attrs={'type': 'date'}))
    poza_profil = forms.CharField(max_length=200, required=False, label="Poză de profil (link)")
    newsletter = forms.BooleanField(required=False, label="Vreau să primesc newsletter")
    descriere = forms.CharField(widget=forms.Textarea, required=False, label="Despre mine")

    class Meta:
        model = Utilizator
        fields = ("username", "first_name", "last_name", "email", "telefon", "tara", "judet", "oras", "strada", "password1", "password2")

    def clean_telefon(self):
        telefon = self.cleaned_data.get('telefon')
        if not telefon.isdigit() or len(telefon) != 10 or not telefon.startswith('07'):
            raise forms.ValidationError("Telefonul trebuie să aibă 10 cifre și să înceapă cu 07.")
        return telefon

    def clean_tara(self):
        tara = self.cleaned_data.get('tara')
        if not tara.replace(" ", "").isalpha():
            raise forms.ValidationError("Țara poate conține doar litere și spații.")
        if not tara[0].isupper():
            raise forms.ValidationError("Numele țării trebuie să înceapă cu literă mare.")
        return tara

    def clean_judet(self):
        judet = self.cleaned_data.get('judet')
        if not judet.replace(" ", "").replace("-", "").isalpha():
            raise forms.ValidationError("Județul poate conține doar litere, spații și cratimă.")
        return judet


class LoginForm(AuthenticationForm):
    ramane_logat = forms.BooleanField(
        required=False,
        initial=False,
        label='Ține-mă minte o zi'
    )

    error_messages = {
        'invalid_login': "Username sau parolă greșită.",
        'inactive': "Acest cont este inactiv.",
    }


class EditareUtilizatorForm(forms.ModelForm):
    class Meta:
        model = Utilizator
        fields = ["first_name", "last_name", "email", "telefon", "tara", "judet", "oras", "strada"]


class ProfilForm(forms.ModelForm):
    class Meta:
        model = Profil
        fields = ["gen", "data_nasterii", "poza_profil", "newsletter", "descriere"]
        widgets = {
            'data_nasterii': forms.DateInput(attrs={'type': 'date'})
        }
