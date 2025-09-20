
# payments/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, JsonResponse



from .models import Wallet, Transaction
from .utils import init_cinetpay_payment, verify_cinetpay_notify
from decimal import Decimal, InvalidOperation
from django.contrib import messages
  # garde ton utilitaire
from payments.models import Wallet
from django.contrib.auth.decorators import login_required



@login_required
def wallet_view(request):
    wallet = request.user.wallet
    return render(request, 'payments/wallet.html', {
      'wallet': wallet,
      'transactions': wallet.transactions.order_by('-timestamp')
    })



@login_required
def deposit_init(request):
    """Formulaire + appel CinetPay pour recharger le portefeuille."""
    if request.method == "POST":
        # ▶︎ 1.  Récupère les données du formulaire
        raw_amount = request.POST.get("amount")
        phone      = request.POST.get("phone")

        # ▶︎ 2.  Vérifie la présence
        if not raw_amount or not phone:
            messages.error(request, "Montant et numéro sont obligatoires.")
            return redirect("payments:deposit_init")

        # ▶︎ 3.  Convertit le montant
        try:
            montant = Decimal(raw_amount)
            if montant <= 0:
                raise InvalidOperation
        except (InvalidOperation, ValueError):
            messages.error(request, "Montant invalide.")
            return redirect("payments:deposit_init")

        # ▶︎ 4.  Prépare les URLs
        host   = request.get_host()
        scheme = "https" if request.is_secure() else "http"
        external_id = f"CPAY-{request.user.id}-{int(montant)}"
        return_url  = f"{scheme}://{host}/payments/wallet/"
        notify_url  = f"{scheme}://{host}/payments/cinetpay/notify/"

        # ▶︎ 5.  Appel CinetPay
        res = init_cinetpay_payment(
            external_id=external_id,
            amount=montant,
            customer_phone=phone,
            return_url=return_url,
            notify_url=notify_url,
        )

        # ▶︎ 6.  Traite la réponse
        if res.get("code") == "201":
            request.session["cinetpay_trans"] = {
                "external_id": external_id,
                "amount": str(montant)
            }
            return redirect(res["data"]["payment_url"])
        else:
            msg = res.get("message", "Erreur inconnue CinetPay")
            return HttpResponse(f"Erreur CinetPay : {msg}", status=400)

    # GET → affiche le formulaire
    return render(request, "payments/deposit_init.html")

# fin depot
@login_required
def cinetpay_notify(request):
    """
    Callback CinetPay POST JSON.
    """
    data = request.POST or request.body and request.json() or {}
    signature = request.headers.get('x-pay-token','')
    # Vérification signature
    if not verify_cinetpay_notify(data, signature):
        return HttpResponse(status=403)
    # Récupérer le wallet
    wallet = Wallet.objects.get(user__id=data['customer_id'])
    montant = Decimal(data['amount'])
    txid = data['transaction_id']
    # Empêcher les duplicats
    if not Transaction.objects.filter(external_id=txid).exists():
        Transaction.objects.create(
          wallet=wallet, amount=montant,
          action="DEPOSIT", external_id=txid
        )
        wallet.balance += montant
        wallet.save()
    return HttpResponse(status=200)
# ajout une fois livre achter



# Ajouter le livre à la bibliothèque de l'utilisateur
