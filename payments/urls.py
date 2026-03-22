from django.urls import path
from . import views

app_name = 'payments'

urlpatterns = [
    path('process/', views.payment_process, name='payment_process'),
    path('stripe/', views.stripe_payment, name='stripe_payment'),
    path('stripe/webhook/', views.stripe_webhook, name='stripe_webhook'),
    path('paypal/', views.paypal_payment, name='paypal_payment'),
    path('paypal/execute/', views.paypal_execute, name='paypal_execute'),
    path('done/', views.payment_done, name='payment_done'),
    path('cancelled/', views.payment_cancelled, name='payment_cancelled'),
]
