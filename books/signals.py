from django.db.models.signals import pre_save , post_save
from django.dispatch import receiver
from django.conf import settings
from .models import ProfileAuteur
from .models import Livre

@receiver(pre_save, sender=settings.AUTH_USER_MODEL)
def create_profile_auteur_on_author_status(sender, instance, **kwargs):
    if not instance.pk:
        return  # nouvel utilisateur, pas besoin

    old_instance = sender.objects.get(pk=instance.pk)

    # Si l'utilisateur vient de devenir auteur
    if not old_instance.is_author and instance.is_author:
        ProfileAuteur.objects.get_or_create(user=instance)

# Signal de creation du nouvel auteur

@receiver(post_save, sender=Livre)
def marquer_utilisateur_comme_auteur(sender, instance, created, **kwargs):
    if created:
        auteur = instance.auteur
        if hasattr(auteur, 'is_author') and not auteur.is_author:
            auteur.is_author = True
            auteur.save()
