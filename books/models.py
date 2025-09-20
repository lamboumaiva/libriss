from django.conf import settings
# Classe Livre restaurée
from django.db import models

# Classe Livre restaurée
class Livre(models.Model):
    titre = models.CharField(max_length=200)
    description = models.TextField()
    couverture = models.ImageField(upload_to='couvertures/')
    fichier_pdf = models.FileField(upload_to='livres_pdfs/')
    auteur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='livres')
    categorie = models.ForeignKey('Categorie', on_delete=models.SET_NULL, null=True, related_name='livres')
    date_publication = models.DateTimeField(auto_now_add=True)
    prix = models.DecimalField(max_digits=6, decimal_places=2, default=0.0)
    tags = models.ManyToManyField('Tag', blank=True, related_name='livres')

    def __str__(self):
        return self.titre

    def moyenne_notes(self):
        notes = self.notes.all()
        if notes.exists():
            return round(sum(note.valeur for note in notes) / notes.count(), 1)
        return 0

    @property
    def total_ventes(self):
        return sum(p.livre.prix for p in self.purchase_set.all())
from django import forms
from django.conf import settings
from django.db import models


class Categorie(models.Model):
    nom = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.nom



class Tag(models.Model):
    nom = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.nom




class Purchase(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    livre = models.ForeignKey('Livre', on_delete=models.CASCADE)
    date_achat = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'livre')

    def __str__(self):
        return f"{self.user.username} a acheté {self.livre.titre}"
    
# profil de l'auteur
class ProfileAuteur(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    nom_auteur = models.CharField(max_length=150, blank=True)
    biographie = models.TextField(blank=True)
    photo = models.ImageField(upload_to='auteurs/photos/', blank=True, null=True)

    def __str__(self):
        return self.nom_auteur or self.user.username

class Commentaire(models.Model):
    livre = models.ForeignKey('Livre', on_delete=models.CASCADE, related_name='commentaires')
    auteur_commentaire = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    contenu = models.TextField()
    date_publication = models.DateTimeField(auto_now_add=True)

    def est_auteur_du_livre(self):
        return self.livre.auteur == self.auteur_commentaire

    def __str__(self):
        return f"Commentaire de {self.auteur_commentaire.username} sur {self.livre.titre}"
class Note(models.Model):
    livre = models.ForeignKey('Livre', on_delete=models.CASCADE, related_name='notes')
    utilisateur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    valeur = models.PositiveSmallIntegerField(choices=[(i, f"{i} étoile(s)") for i in range(1, 6)])

    class Meta:
        unique_together = ('livre', 'utilisateur')  # un utilisateur ne peut noter qu'une fois

    def __str__(self):
        return f"{self.utilisateur.username} → {self.livre.titre} : {self.valeur}★"


