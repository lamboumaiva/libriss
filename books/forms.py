from django import forms
from .models import Livre, Note, Tag , ProfileAuteur, Commentaire



class CommentaireForm(forms.ModelForm):
    class Meta:
        model = Commentaire
        fields = ['contenu']
        widgets = {
            'contenu': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Écrivez votre commentaire ici...'})
        }

class LivreForm(forms.ModelForm):
    tags = forms.ModelMultipleChoiceField(
        queryset=Tag.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False
    )

    prix = forms.DecimalField(
        label="Prix",
        help_text="(en FCFA, multiples de 5)",
        min_value=0,
        decimal_places=2,
        max_digits=6,
        required=True
    )

    def clean_prix(self):
        prix = self.cleaned_data['prix']
        if prix % 5 != 0:
            raise forms.ValidationError("Le prix doit être un multiple de 5 FCFA.")
        return prix

    class Meta:
        model = Livre
        fields = ['titre', 'description', 'couverture', 'fichier_pdf', 'categorie', 'prix', 'tags']
        widgets = {
            'tags': forms.CheckboxSelectMultiple(),
        }


class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ['valeur']
        widgets = {
            'valeur': forms.RadioSelect(choices=[(i, f"{i} ★") for i in range(1, 6)])
        }



class ProfileAuteurForm(forms.ModelForm):
    class Meta:
        model = ProfileAuteur
        fields = ['nom_auteur', 'biographie', 'photo']
        widgets = {
            'biographie': forms.Textarea(attrs={'rows': 5}),
        }