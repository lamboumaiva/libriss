from django.db import models

# Create your models here.
from django.db import models
from django.conf import settings
from decimal import Decimal

class Wallet(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    balance = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('0.00'))
    def __str__(self):
        return f"{self.user.username}: {self.balance} FCFA"

class Transaction(models.Model):
    ACTIONS = [('DEPOSIT','Dépôt'), ('PURCHASE','Achat')]
    wallet = models.ForeignKey(Wallet, on_delete=models.CASCADE, related_name='transactions')
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    action = models.CharField(max_length=10, choices=ACTIONS)
    timestamp = models.DateTimeField(auto_now_add=True)
    external_id = models.CharField(max_length=100, blank=True, null=True)
    def __str__(self):
        return f"{self.get_action_display()} {self.amount} FCFA"
