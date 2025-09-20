# from django.conf import settings
# from django.db import models


# class Categorie(models.Model):
#     nom = models.CharField(max_length=100, unique=True)

#     def __str__(self):
#         return self.nom

# class Livre(models.Model):
#     titre = models.CharField(max_length=200)
#     description = models.TextField()
#     couverture = models.ImageField(upload_to='couvertures/')
#     fichier_pdf = models.FileField(upload_to='livres_pdfs/')
#     auteur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='livres')

#     categorie = models.ForeignKey(Categorie, on_delete=models.SET_NULL, null=True, related_name='livres')
#     date_publication = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return self.titre
