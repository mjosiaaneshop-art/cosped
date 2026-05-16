# Détails des modèles de l'application

## Vue d'ensemble

Ce document décrit les modèles Django définis dans `app/models.py`. Il sert de référence pour les développeurs et contient :

- l'état actuel des modèles,
- la description des champs et relations,
- des exemples d'utilisation et de tests,
- des bonnes pratiques pour les migrations et l'administration.

> État actuel : `app/models.py` ne contient pour l'instant aucune classe de modèle.


## Template de documentation pour chaque modèle

Pour chaque modèle ajouté, documenter selon ce template :

- **Nom du modèle** : ExempleModel
- **Emplacement** : `app/models.py`
- **But / responsabilité** : Brève description du rôle du modèle.
- **Champs** :
  - `id` (AutoField) : clé primaire par défaut.
  - `nom` (CharField, max_length=255) : description succincte.
  - `created_at` (DateTimeField, auto_now_add=True) : date de création.
  - `updated_at` (DateTimeField, auto_now=True) : date de mise à jour.
  - Autres champs spécifiques.
- **Relations** : ForeignKey, OneToOneField, ManyToManyField (cibles et comportement on_delete).
- **Contraintes et validations** : unique_together, validators, clean().
- **Indexation / Meta** : ordering, indexes, db_table.
- **Méthodes de modèle** : méthodes utilitaires, propriétés, managers personnalisés.
- **Utilisation** : exemples d'utilisation dans les views, serializers, et tests.
- **Migrations** : notes importantes lors du changement de champs (valeurs par défaut, données existantes).
- **Admin** : recommandations pour l'enregistrement dans `admin.py` (list_display, search_fields).


## Exemple complet

### Modèle `Article` (exemple)

**But** : stocker les articles publiés.

**Champs** :

- `title` — `CharField(max_length=200)` : titre de l'article.
- `body` — `TextField()` : contenu.
- `author` — `ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)` : auteur.
- `published_at` — `DateTimeField(null=True, blank=True)` : date de publication.
- `is_active` — `BooleanField(default=True)` : publié / non publié.

**Exemple d'utilisation** :

```py
# Récupérer tous les articles publiés
Article.objects.filter(is_active=True, published_at__isnull=False).order_by('-published_at')
```

**Admin recommandé** :

- `list_display = ('title','author','published_at','is_active')`
- `search_fields = ('title','body')`


## Tests recommandés pour les modèles

- Créer des instances valides et vérifier la sauvegarde.
- Tester les contraintes `unique` et les validators.
- Tester les managers et méthodes personnalisées.
- Tester la sérialisation si le modèle est exposé via API.


## Bonnes pratiques

- Documenter chaque nouveau modèle directement dans `MODEL_DETAILS.md`.
- Ajouter des migrations atomiques et testables.
- Éviter les changements de schéma destructifs sans migration de données.
- Utiliser des managers/QuerySets personnalisés pour la logique de requête.


## Notes pour les migrations

- Avant d'ajouter un champ non-nullable sans valeur par défaut, prévoir une migration en deux étapes :
  1. Ajouter le champ nullable.
  2. Rétro-remplir les valeurs pour les enregistrements existants.
  3. Rendre le champ non-nullable si nécessaire.


## Où documenter

- Mettre à jour `app/models.py` pour ajouter les modèles.
- Compléter `MODEL_DETAILS.md` chaque fois qu'un modèle est ajouté ou modifié.

---

Fichier généré automatiquement — mettre à jour manuellement selon l'évolution des modèles.
