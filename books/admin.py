from django.contrib import admin
from .models import Livre, Categorie, Tag , ProfileAuteur

admin.site.register(Livre)
admin.site.register(Categorie)
admin.site.register(Tag)
admin.site.register(ProfileAuteur)

# admin.site.register(Bibliotheque)
