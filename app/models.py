from django.db import models
from django.conf import settings


class Produit(models.Model):
	nom = models.CharField(max_length=200)
	description = models.TextField(blank=True)
	prix = models.DecimalField(max_digits=10, decimal_places=2)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	def __str__(self):
		return self.nom


class Client(models.Model):
	user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='client_profile')
	adresse = models.TextField(blank=True)
	telephone = models.CharField(max_length=30, blank=True)

	def __str__(self):
		return f"Client: {self.user.get_full_name() or self.user.username}"


class Personnel(models.Model):
	user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='personnel_profile')
	role = models.CharField(max_length=100)

	def __str__(self):
		return f"Personnel: {self.user.get_full_name() or self.user.username} ({self.role})"


class Livraison(models.Model):
	adresse = models.TextField()
	date_livraison = models.DateTimeField(null=True, blank=True)
	statut = models.CharField(max_length=50, default='pending')

	def __str__(self):
		return f"Livraison {self.id} - {self.statut}"


class Commande(models.Model):
	STATUT_CHOICES = [
		('pending', 'En attente'),
		('processing', 'En traitement'),
		('shipped', 'Expédiée'),
		('delivered', 'Livrée'),
		('cancelled', 'Annulée'),
	]

	client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='commandes')
	date = models.DateTimeField(auto_now_add=True)
	statut = models.CharField(max_length=30, choices=STATUT_CHOICES, default='pending')
	livraison = models.OneToOneField(Livraison, on_delete=models.SET_NULL, null=True, blank=True, related_name='commande')

	def __str__(self):
		return f"Commande {self.id} - {self.statut}"


class Paiement(models.Model):
	MODE_CHOICES = [
		('card', 'Carte'),
		('cash', 'Espèces'),
		('transfer', 'Virement'),
	]

	commande = models.ForeignKey(Commande, on_delete=models.CASCADE, related_name='paiements')
	montant = models.DecimalField(max_digits=10, decimal_places=2)
	mode = models.CharField(max_length=20, choices=MODE_CHOICES)
	date = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return f"Paiement {self.id} - {self.montant} ({self.mode})"


class LigneCommande(models.Model):
	commande = models.ForeignKey(Commande, on_delete=models.CASCADE, related_name='lignes')
	produit = models.ForeignKey(Produit, on_delete=models.CASCADE)
	quantite = models.PositiveIntegerField(default=1)
	prix_unitaire = models.DecimalField(max_digits=10, decimal_places=2)

	class Meta:
		unique_together = (('commande', 'produit'),)

	def __str__(self):
		return f"Ligne {self.produit.nom} x{self.quantite} (Cmd {self.commande.id})"


