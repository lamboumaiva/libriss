

# Create your views here.
from django.shortcuts import render
from books.models import Livre, Categorie

def index(request):
    categories = Categorie.objects.all()
    livres_par_categorie = {}

    for categorie in categories:
        livres = Livre.objects.filter(categorie=categorie).order_by('-date_publication')[:4]  # 4 livres max par catégorie
        if livres.exists():
            livres_par_categorie[categorie] = livres

    return render(request, 'index.html', {
        'livres_par_categorie': livres_par_categorie
    })
