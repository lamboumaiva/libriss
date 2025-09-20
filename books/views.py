from django.http import JsonResponse
def autocomplete(request):
    term = request.GET.get('term', '').strip()
    suggestions = []
    if term:
        # Suggestions de titres de livres
        titres = Livre.objects.filter(titre__icontains=term).values_list('titre', flat=True)[:5]
        for titre in titres:
            suggestions.append({'type': 'livre', 'value': titre})
        # Suggestions d'auteurs (nom d'auteur ou username)
        auteurs = ProfileAuteur.objects.filter(nom_auteur__icontains=term).values_list('nom_auteur', flat=True)[:5]
        for nom in auteurs:
            suggestions.append({'type': 'auteur', 'value': nom})
        pseudos = CustomUser.objects.filter(username__icontains=term).values_list('username', flat=True)[:5]
        for pseudo in pseudos:
            if not any(s['value'] == pseudo for s in suggestions):
                suggestions.append({'type': 'auteur', 'value': pseudo})
    return JsonResponse({'results': suggestions})
from django.shortcuts import render, get_object_or_404, redirect
from django.db import models
from .models import  Livre, Categorie, Note, Tag, Purchase ,ProfileAuteur
from .forms import LivreForm, NoteForm , ProfileAuteurForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import FileResponse
import os

from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse

from accounts.models import CustomUser
from .forms import CommentaireForm
from .models import Commentaire, Purchase

def liste_livres(request):
    query = request.GET.get('q', '').strip()
    livres = Livre.objects.all()
    if query:
        # Recherche exacte sur le nom d'auteur (ProfileAuteur ou User)
        auteur_profile = ProfileAuteur.objects.filter(nom_auteur__iexact=query).first()
        if auteur_profile:
            return redirect('profil_auteur_autre', auteur_profile.user.id)
        auteur_user = CustomUser.objects.filter(username__iexact=query).first()
        if auteur_user:
            return redirect('profil_auteur_autre', auteur_user.id)
        # Sinon, filtrage classique
        livres = livres.filter(
            models.Q(titre__icontains=query) |
            models.Q(auteur__username__icontains=query) |
            models.Q(auteur__profileauteur__nom_auteur__icontains=query)
        ).distinct()
    categories = Categorie.objects.all()  # pour la navbar dynamique
    return render(request, 'books/liste_livres.html', {
        'livres': livres,
        'categories': categories,
        'query': query,
    })

def livres_par_categorie(request, categorie_id):
    categorie = get_object_or_404(Categorie, id=categorie_id)
    livres = Livre.objects.filter(categorie=categorie)
    categories = Categorie.objects.all()
    return render(request, 'books/liste_livres.html', {
        'livres': livres,
        'categories': categories,
        'categorie_selectionnee': categorie,
    })



@login_required
def ajouter_livre(request):
    if request.method == 'POST':
        form = LivreForm(request.POST, request.FILES)
        if form.is_valid():
            livre = form.save(commit=False)
            livre.auteur = request.user
            livre.save()
            form.save_m2m()  # pour les tags

            # ✅ Mettre à jour l'attribut is_author
            if not request.user.is_author:
                request.user.is_author = True
                request.user.save()

            return redirect('liste_livres')
    else:
        form = LivreForm()

    categories = Categorie.objects.all()
    tags = Tag.objects.all()
    
    return render(request, 'books/ajouter_livre.html', {
        'form': form,
        'categories': categories,
        'tags': tags,
    })



# vue achat
@login_required
def purchase_book(request, book_id):
    livre = get_object_or_404(Livre, pk=book_id)
    user = request.user

    # 1) déjà acheté ?
    if Purchase.objects.filter(user=user, livre=livre).exists():
        messages.info(request, "Vous avez déjà acheté ce livre.")
        return redirect('liste_livres')  # adapte si tu as une vue détail

    # 2) solde suffisant ?
    if user.wallet.balance < livre.prix:
        messages.error(request, "Solde insuffisant.")
        return redirect('liste_livres')

    # 3) débiter et enregistrer l’achat
    user.wallet.balance -= livre.prix
    user.wallet.save()
    Purchase.objects.create(user=user, livre=livre)

    messages.success(request, f"Vous avez acheté « {livre.titre} ».")
    return redirect('liste_livres')


@login_required
def download_pdf(request, book_id):
    """Autorise la lecture du PDF uniquement si livre gratuit OU acheté."""
    livre = get_object_or_404(Livre, pk=book_id)

    # Gratuit ou déjà acheté ?
    if livre.prix == 0 or Purchase.objects.filter(user=request.user, livre=livre).exists():
        pdf_path = livre.fichier_pdf.path
        return FileResponse(open(pdf_path, 'rb'),
                            content_type='application/pdf',
                            filename=os.path.basename(pdf_path))
    messages.error(request, "Vous devez d'abord acheter ce livre.")
    return redirect('liste_livres')

# bibliotheque de l'utilisateur
from .models import Purchase

@login_required
def bibliotheque(request):
    achats = Purchase.objects.filter(user=request.user).select_related('livre')
    return render(request, 'books/bibliotheque.html', {'achats': achats})


@login_required
def lecture_livre(request, livre_id):
    livre = get_object_or_404(Livre, id=livre_id)
    return render(request, 'books/lecture_livre.html', {'livre': livre})


# profil de l'auteur


@login_required
def profil_auteur(request):
    user = request.user
    livres = Livre.objects.filter(auteur=user)

    profile, created = ProfileAuteur.objects.get_or_create(user=user)

    return render(request, 'books/profil_auteur.html', {
        'profile': profile,
        'livres': livres,
        'est_proprietaire': True
    })



@login_required
def modifier_profil_auteur(request):
    profile, created = ProfileAuteur.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        form = ProfileAuteurForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profil_auteur')
    else:
        form = ProfileAuteurForm(instance=profile)

    return render(request, 'books/modifier_profil.html', {'form': form})



def profil_auteur_autre(request, user_id):
    from accounts.models import CustomUser
    user = get_object_or_404(CustomUser, id=user_id)
    livres = Livre.objects.filter(auteur=user)
    profile, created = ProfileAuteur.objects.get_or_create(user=user)
    est_proprietaire = request.user.is_authenticated and request.user.id == user.id
    return render(request, 'books/profil_auteur.html', {
        'profile': profile,
        'livres': livres,
        'est_proprietaire': est_proprietaire
    })




def livre_detail(request, livre_id):
    livre = get_object_or_404(Livre, pk=livre_id)
    commentaires = livre.commentaires.all().order_by('-date_publication')
    note_utilisateur = None


    if request.user.is_authenticated:
            return redirect('livre_detail', livre_id=livre.id)
    else:
        form_note = NoteForm(instance=note_utilisateur)
    peut_commenter = False
    if request.user.is_authenticated:
        if livre.auteur == request.user:
            peut_commenter = True
        elif livre.prix == 0:
            peut_commenter = True
        elif Purchase.objects.filter(user=request.user, livre=livre).exists():
            peut_commenter = True

    if request.method == 'POST':
        if not peut_commenter:
            messages.error(request, "Vous n'avez pas le droit de commenter ce livre.")
            return redirect('livre_detail', livre_id=livre.id)

        form = CommentaireForm(request.POST)
        if form.is_valid():
            commentaire = form.save(commit=False)
            commentaire.auteur_commentaire = request.user
            commentaire.livre = livre
            commentaire.save()
            return redirect('livre_detail', livre_id=livre.id)
    else:
        form = CommentaireForm()

    return render(request, 'books/livre_detail.html', {
        'livre': livre,
        'commentaires': commentaires,
        'form': form,
        'peut_commenter': peut_commenter,
        'form_note': form_note,
        'moyenne': livre.moyenne_notes(),
        'note_utilisateur': note_utilisateur,
    })


@login_required
def modifier_livre(request, livre_id):
    livre = get_object_or_404(Livre, id=livre_id)

    if livre.auteur != request.user:
        return redirect('profil_auteur')  # sécurité : seul l’auteur peut modifier son livre

    if request.method == 'POST':
        form = LivreForm(request.POST, request.FILES, instance=livre)
        if form.is_valid():
            form.save()
            return redirect('profil_auteur')
    else:
        form = LivreForm(instance=livre)

    return render(request, 'books/modifier_livre.html', {'form': form, 'livre': livre})


