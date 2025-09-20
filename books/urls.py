
from django.urls import path

from .views import  download_pdf, liste_livres, ajouter_livre,modifier_livre, livre_detail, livres_par_categorie, modifier_profil_auteur, profil_auteur, purchase_book, bibliotheque,lecture_livre, profil_auteur_autre

urlpatterns = [
    path('liste/', liste_livres, name='liste_livres'),
    path('ajouter/', ajouter_livre, name='ajouter_livre'),
     path('livres/categorie/<int:categorie_id>/', livres_par_categorie, name='livres_par_categorie'),
      path('purchase/<int:book_id>/', purchase_book, name='purchase'),
    path('download/<int:book_id>/', download_pdf,  name='download_pdf'),
    path('bibliotheque/', bibliotheque, name='bibliotheque'),
     path('lecture/<int:livre_id>/', lecture_livre, name='lecture_livre'),
  path('profil/', profil_auteur, name='profil_auteur'),
  path('profil/<int:user_id>/', profil_auteur_autre, name='profil_auteur_autre'),
  path('profil/modifier/', modifier_profil_auteur, name='modifier_profil_auteur'),
     path('livres/<int:livre_id>/', livre_detail, name='livre_detail'),
      path('livres/<int:livre_id>/modifier/', modifier_livre, name='modifier_livre'),





    # path('recharge/', views.recharge_wallet, name='recharge_wallet'),
    # path('payments/cinetpay/notify/', views.cinetpay_notify, name='cinetpay_notify'),
]