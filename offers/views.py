from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from shop.models import Product
from .models import Offer
from .forms import OfferForm


@login_required
def make_offer(request, product_id):
    """
    Crea una nuova offerta per un prodotto
    """
    product = get_object_or_404(Product, id=product_id, available=True)
    
    # Verifica se l'utente ha già un'offerta pending per questo prodotto
    existing_offer = Offer.objects.filter(
        product=product,
        user=request.user,
        status='pending'
    ).first()
    
    if existing_offer:
        messages.warning(request, 'Hai già un\'offerta in attesa per questo prodotto.')
        return redirect('shop:product_detail', slug=product.slug)
    
    if request.method == 'POST':
        form = OfferForm(request.POST, product=product)
        if form.is_valid():
            offer = form.save(commit=False)
            offer.product = product
            offer.user = request.user
            offer.save()
            
            messages.success(
                request,
                f'Offerta inviata! Ti contatteremo presto riguardo alla tua offerta di €{offer.offered_price} per {product.name}.'
            )
            return redirect('offers:my_offers')
    else:
        form = OfferForm(product=product)
    
    context = {
        'form': form,
        'product': product,
    }
    return render(request, 'offers/make_offer.html', context)


@login_required
def my_offers(request):
    """
    Lista delle offerte dell'utente
    """
    offers = Offer.objects.filter(user=request.user).select_related('product')
    
    context = {
        'offers': offers,
    }
    return render(request, 'offers/my_offers.html', context)


@login_required
def cancel_offer(request, offer_id):
    """
    Annulla un'offerta pending
    """
    offer = get_object_or_404(Offer, id=offer_id, user=request.user, status='pending')
    
    if request.method == 'POST':
        offer.status = 'expired'
        offer.save()
        messages.success(request, 'Offerta annullata.')
        return redirect('offers:my_offers')
    
    context = {
        'offer': offer,
    }
    return render(request, 'offers/cancel_offer.html', context)
