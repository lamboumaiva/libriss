# payments/urls.py
from django.urls import path
from . import views

app_name = 'payments'
urlpatterns = [
  path('deposit/',        views.deposit_init,   name='deposit_init'),
  path('cinetpay/notify/',views.cinetpay_notify, name='cinetpay_notify'),
  path('wallet/',         views.wallet_view,    name='wallet_view'),
]
