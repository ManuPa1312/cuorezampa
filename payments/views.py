from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse, JsonResponse
from django.urls import reverse
from orders.models import Order
from datetime import datetime
import json

# Import condizionali (gestiamo il caso in cui le librerie non siano installate)
try:
    import stripe
    stripe.api_key = settings.STRIPE_SECRET_KEY
    STRIPE_AVAILABLE = True
except ImportError:
    STRIPE_AVAILABLE = False

try:
    import paypalrestsdk
    paypalrestsdk.configure({
        "mode": settings.PAYPAL_MODE,
        "client_id": settings.PAYPAL_CLIENT_ID,
        "client_secret": settings.PAYPAL_CLIENT_SECRET
    })
    PAYPAL_AVAILABLE = True
except ImportError:
    PAYPAL_AVAILABLE = False


@login_required
def payment_process(request):
    """
    Pagina di selezione metodo di pagamento
    """
    order_id = request.session.get('order_id')
    
    if not order_id:
        messages.error(request, 'Nessun ordine trovato.')
        return redirect('shop:product_list')
    
    order = get_object_or_404(Order, id=order_id, user=request.user)
    
    # Permetti pagamento solo se ordine è pending
    if order.payment_status != 'pending':
        messages.info(request, 'Questo ordine è già stato pagato.')
        return redirect('orders:order_detail', order_id=order.id)
    
    context = {
        'order': order,
        'stripe_available': STRIPE_AVAILABLE and settings.STRIPE_PUBLISHABLE_KEY,
        'paypal_available': PAYPAL_AVAILABLE and settings.PAYPAL_CLIENT_ID,
        'stripe_publishable_key': settings.STRIPE_PUBLISHABLE_KEY,
    }
    
    return render(request, 'payments/payment_process.html', context)


@login_required
def stripe_payment(request):
    """
    Gestisce il pagamento con Stripe
    """
    if not STRIPE_AVAILABLE:
        messages.error(request, 'Stripe non è configurato.')
        return redirect('payments:payment_process')
    
    order_id = request.session.get('order_id')
    order = get_object_or_404(Order, id=order_id, user=request.user)
    
    if request.method == 'POST':
        try:
            # Crea PaymentIntent Stripe
            intent = stripe.PaymentIntent.create(
                amount=int(order.total * 100),  # Converti in centesimi
                currency='eur',
                metadata={
                    'order_id': order.id,
                    'user_id': order.user.id
                }
            )
            
            return JsonResponse({
                'clientSecret': intent.client_secret
            })
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    
    context = {
        'order': order,
        'stripe_publishable_key': settings.STRIPE_PUBLISHABLE_KEY,
    }
    
    return render(request, 'payments/stripe_payment.html', context)


@csrf_exempt
def stripe_webhook(request):
    """
    Webhook per gestire eventi Stripe (pagamento completato, fallito, ecc.)
    IMPORTANTE: Questo endpoint deve essere configurato su Stripe Dashboard
    """
    if not STRIPE_AVAILABLE:
        return HttpResponse(status=400)
    
    payload = request.body
    sig_header = request.META.get('HTTP_STRIPE_SIGNATURE')
    
    try:
        event = stripe.Webhook.construct_event(
            payload, sig_header, settings.STRIPE_WEBHOOK_SECRET
        )
    except ValueError:
        return HttpResponse(status=400)
    except stripe.error.SignatureVerificationError:
        return HttpResponse(status=400)
    
    # Gestisci l'evento
    if event['type'] == 'payment_intent.succeeded':
        payment_intent = event['data']['object']
        order_id = payment_intent['metadata']['order_id']
        
        try:
            order = Order.objects.get(id=order_id)
            order.payment_status = 'completed'
            order.payment_method = 'Stripe'
            order.payment_id = payment_intent['id']
            order.paid_at = datetime.now()
            order.status = 'processing'
            order.save()
        except Order.DoesNotExist:
            pass
    
    elif event['type'] == 'payment_intent.payment_failed':
        payment_intent = event['data']['object']
        order_id = payment_intent['metadata']['order_id']
        
        try:
            order = Order.objects.get(id=order_id)
            order.payment_status = 'failed'
            order.save()
        except Order.DoesNotExist:
            pass
    
    return HttpResponse(status=200)


@login_required
def paypal_payment(request):
    """
    Crea un pagamento PayPal
    """
    if not PAYPAL_AVAILABLE:
        messages.error(request, 'PayPal non è configurato.')
        return redirect('payments:payment_process')
    
    order_id = request.session.get('order_id')
    order = get_object_or_404(Order, id=order_id, user=request.user)
    
    # Crea il pagamento PayPal
    payment = paypalrestsdk.Payment({
        "intent": "sale",
        "payer": {
            "payment_method": "paypal"
        },
        "redirect_urls": {
            "return_url": request.build_absolute_uri(reverse('payments:paypal_execute')),
            "cancel_url": request.build_absolute_uri(reverse('payments:payment_cancelled'))
        },
        "transactions": [{
            "item_list": {
                "items": [{
                    "name": f"Ordine #{order.id}",
                    "sku": str(order.id),
                    "price": str(order.total),
                    "currency": "EUR",
                    "quantity": 1
                }]
            },
            "amount": {
                "total": str(order.total),
                "currency": "EUR"
            },
            "description": f"Ordine Per&Paw #{order.id}"
        }]
    })
    
    if payment.create():
        # Salva il payment ID nella sessione
        request.session['paypal_payment_id'] = payment.id
        
        # Reindirizza l'utente a PayPal
        for link in payment.links:
            if link.rel == "approval_url":
                return redirect(link.href)
    else:
        messages.error(request, 'Errore nella creazione del pagamento PayPal.')
        return redirect('payments:payment_process')


@login_required
def paypal_execute(request):
    """
    Esegue il pagamento PayPal dopo l'approvazione dell'utente
    """
    if not PAYPAL_AVAILABLE:
        messages.error(request, 'PayPal non è configurato.')
        return redirect('shop:product_list')
    
    payment_id = request.session.get('paypal_payment_id')
    payer_id = request.GET.get('PayerID')
    order_id = request.session.get('order_id')
    
    if not payment_id or not payer_id:
        messages.error(request, 'Pagamento non valido.')
        return redirect('shop:product_list')
    
    payment = paypalrestsdk.Payment.find(payment_id)
    
    if payment.execute({"payer_id": payer_id}):
        # Aggiorna l'ordine
        order = get_object_or_404(Order, id=order_id, user=request.user)
        order.payment_status = 'completed'
        order.payment_method = 'PayPal'
        order.payment_id = payment_id
        order.paid_at = datetime.now()
        order.status = 'processing'
        order.save()
        
        # Pulisci la sessione
        del request.session['paypal_payment_id']
        del request.session['order_id']
        
        messages.success(request, 'Pagamento completato con successo!')
        return redirect('payments:payment_done')
    else:
        messages.error(request, 'Errore nell\'esecuzione del pagamento.')
        return redirect('payments:payment_process')


@login_required
def payment_done(request):
    """
    Pagina di conferma pagamento completato
    """
    return render(request, 'payments/payment_done.html')


@login_required
def payment_cancelled(request):
    """
    Pagina mostrata quando l'utente annulla il pagamento
    """
    messages.warning(request, 'Pagamento annullato.')
    return render(request, 'payments/payment_cancelled.html')
