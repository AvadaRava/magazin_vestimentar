from django.contrib import admin
from django.http import HttpResponse
from django.utils.html import format_html
import csv
from .models import Ambalaj, Categorie, Brand, Colectie, Magazin, Raion, Produs, Eveniment

admin.site.site_header = "Administrare Magazin Vestimentar"
admin.site.site_title = "Admin Magazin Vestimentar"
admin.site.index_title = "Bine ai venit în panoul de administrare al magazinului"
admin.site.site_url = "/aplicatie_vestimentara/"

# Register your models here.
class ProdusAdmin(admin.ModelAdmin):

    @admin.display(
        description="Preț",
        ordering='pret'
    )
    def pret_formatat(self, obj):
        return format_html("<b style='color: green;'>{} lei</b>", obj.pret)

    list_display = ('nume', 'pret_formatat', 'categorie', 'brand__nume', 'brand__tara_origine', 'stoc')
    search_fields = ('nume', 'descriere')
    search_help_text = "Caută produse după nume sau descriere"
    list_filter = ('categorie', 'brand', 'gen', 'produs_eco')
    list_per_page = 5

    fieldsets = (
        ('Date generale', {
            'fields': ('nume', 'descriere', 'pret', 'categorie', 'brand', 'gen')
        }),
        ('Detalii produs', {
            'fields': ('material', 'culoare', 'marimi_disponibile', 'stoc')
        }),
        ('Informații opționale', {
            'fields': ('produs_eco', 'colectii', 'imagine'),
            'classes': ('collapse',),
        }),
    )

    actions = ['export_csv_produse', 'marcheaza_eco']

    @admin.action(description="Exportă produsele selectate în format CSV")
    def export_csv_produse(self, request, queryset):
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="produse.csv"'

        writer = csv.writer(response)
        writer.writerow(['Nume', 'Preț', 'Categorie', 'Brand', 'Stoc'])

        for produs in queryset:
            writer.writerow([
                produs.nume,
                produs.pret,
                produs.categorie.nume,
                produs.brand.nume,
                produs.stoc
            ])
        return response

    @admin.action(description="Marchează produsele selectate ca produse eco")
    def marcheaza_eco(self, request, queryset):
        queryset.update(produs_eco=True)

class AmbalajAdmin(admin.ModelAdmin):
    search_fields = ('nume', 'descriere')
    search_help_text = "Caută ambalaje după nume sau descriere"

class CategorieAdmin(admin.ModelAdmin):
    search_fields = ('nume', 'descriere')
    search_help_text = "Caută categorii după nume sau descriere"

class BrandAdmin(admin.ModelAdmin):
    search_fields = ('nume', 'tara_origine')
    search_help_text = "Caută branduri după nume sau țara de origine"

class ColectieAdmin(admin.ModelAdmin):
    search_fields = ('nume', 'sezon')
    search_help_text = "Caută colecții după nume sau sezon (primavara, vara, toamna, iarna)"

class MagazinAdmin(admin.ModelAdmin):
    search_fields = ('nume', 'oras')
    search_help_text = "Caută magazine după nume sau oraș"

class RaionAdmin(admin.ModelAdmin):
    search_fields = ('denumire', 'magazin__nume')
    search_help_text = "Caută raioane după denumire sau după numele magazinului"

class EvenimentAdmin(admin.ModelAdmin):
    search_fields = ('nume', 'tip')
    search_help_text = "Caută evenimente după nume sau tip (reducere, lansare, prezentare)"
    ordering = ('-data_inceput',)

admin.site.register(Ambalaj, AmbalajAdmin)
admin.site.register(Categorie, CategorieAdmin)
admin.site.register(Brand, BrandAdmin)
admin.site.register(Colectie, ColectieAdmin)
admin.site.register(Magazin, MagazinAdmin)
admin.site.register(Raion, RaionAdmin)
admin.site.register(Produs, ProdusAdmin)
admin.site.register(Eveniment, EvenimentAdmin)
