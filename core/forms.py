# from django import forms
# from .models import Livre

# class LivreForm(forms.ModelForm):
#     class Meta:
#         model = Livre
#         fields = ['titre', 'description', 'couverture', 'fichier_pdf', 'categorie']
#         widgets = {
#             'titre': forms.TextInput(attrs={'class': 'w-full p-2 border rounded', 'placeholder': 'Titre du livre'}),
#             'description': forms.Textarea(attrs={'class': 'w-full p-2 border rounded', 'placeholder': 'Description...', 'rows': 5}),
#             'categorie': forms.Select(attrs={'class': 'w-full p-2 border rounded'}),
#         }
