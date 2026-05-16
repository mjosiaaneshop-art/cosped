from django.contrib import admin
from . import models


@admin.register(models.Produit)
class ProduitAdmin(admin.ModelAdmin):
    list_display = ('id', 'nom', 'prix', 'created_at')
    search_fields = ('nom', 'description')


@admin.register(models.Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'telephone')
    search_fields = ('user__username', 'user__email')


@admin.register(models.Personnel)
class PersonnelAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'role')
    search_fields = ('user__username', 'role')


@admin.register(models.Livraison)
class LivraisonAdmin(admin.ModelAdmin):
    list_display = ('id', 'adresse', 'date_livraison', 'statut')
    search_fields = ('adresse', 'statut')


class LigneCommandeInline(admin.TabularInline):
    model = models.LigneCommande
    extra = 0


@admin.register(models.Commande)
class CommandeAdmin(admin.ModelAdmin):
    list_display = ('id', 'client', 'date', 'statut', 'livraison')
    list_filter = ('statut',)
    inlines = (LigneCommandeInline,)
    search_fields = ('client__user__username',)


@admin.register(models.Paiement)
class PaiementAdmin(admin.ModelAdmin):
    list_display = ('id', 'commande', 'montant', 'mode', 'date')
    search_fields = ('commande__id',)
from django.contrib import admin

# Register your models here.
