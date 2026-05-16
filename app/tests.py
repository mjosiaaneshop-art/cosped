from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import Produit, Client, Commande, LigneCommande, Paiement, Livraison, Personnel


User = get_user_model()


class ModelsSmokeTests(TestCase):
	def setUp(self):
		self.user = User.objects.create_user(username='testuser', password='pass')
		self.client_profile = Client.objects.create(user=self.user, adresse='123 rue Test', telephone='0102030405')
		self.prod1 = Produit.objects.create(nom='Produit A', description='Desc A', prix='10.00')
		self.prod2 = Produit.objects.create(nom='Produit B', description='Desc B', prix='5.50')

	def test_create_commande_with_lines_and_payment(self):
		livraison = Livraison.objects.create(adresse='Adresse livraison', statut='pending')
		commande = Commande.objects.create(client=self.client_profile, statut='pending', livraison=livraison)
		LigneCommande.objects.create(commande=commande, produit=self.prod1, quantite=2, prix_unitaire=self.prod1.prix)
		LigneCommande.objects.create(commande=commande, produit=self.prod2, quantite=1, prix_unitaire=self.prod2.prix)

		# calcul total attendu
		total = sum([lc.quantite * lc.prix_unitaire for lc in commande.lignes.all()])

		Paiement.objects.create(commande=commande, montant=total, mode='card')

		self.assertEqual(commande.lignes.count(), 2)
		self.assertEqual(commande.paiements.count(), 1)

	def test_personnel_profile(self):
		staff_user = User.objects.create_user(username='staff', password='pass')
		personnel = Personnel.objects.create(user=staff_user, role='livreur')
		self.assertEqual(str(personnel), f"Personnel: {staff_user.get_full_name() or staff_user.username} (livreur)")

