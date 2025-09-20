import requests, hmac, hashlib
from django.conf import settings

import requests, json


def init_cinetpay_payment(external_id, amount, customer_phone, return_url, notify_url):
    url = f"{settings.CINETPAY_BASE_URL}/v2/payment"   # ← /v2/payment ajouté ici
    payload = {
        "site_id": settings.CINETPAY_SITE_ID,
        "apikey": settings.CINETPAY_API_KEY,
        "transaction_id": external_id,
        "amount": str(amount),
        "currency": "XAF",
        "description": "Rechargement portefeuille",
        "customer_phone_number": customer_phone,
        "notify_url": notify_url,
        "return_url": return_url,
    }
    headers = {"Content-Type": "application/json"}
    response = requests.post(url, data=json.dumps(payload), headers=headers, timeout=15)
    return response.json()


def verify_cinetpay_notify(data, signature):
    """
    Vérifie que HMAC_SHA256(data_string, CINETPAY_NOTIFY_TOKEN) == signature.
    data_string = montant + currency + transaction_id
    """
    text = f"{data.get('amount')}{data.get('currency')}{data.get('transaction_id')}"
    mac = hmac.new(settings.CINETPAY_NOTIFY_TOKEN.encode(), text.encode(), hashlib.sha256).hexdigest()
    return hmac.compare_digest(mac, signature)
