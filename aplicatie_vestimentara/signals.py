from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Produs

@receiver(post_save, sender=Produs)
def anunta_produs_nou(sender, instance, created, **kwargs):
    if created:
        print(f"Produs nou adaugat: {instance.nume} {instance.pret} RON")