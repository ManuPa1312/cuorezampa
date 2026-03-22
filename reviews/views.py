from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from shop.models import Product
from orders.models import Order, OrderItem
from .models import Review
from .forms import ReviewForm


@login_required
def add_review(request, product_id):
    """
    Aggiungi una recensione per un prodotto
    Solo se l'utente ha acquistato il prodotto
    """
    product = get_object_or_404(Product, id=product_id)
    
    # Verifica se l'utente ha acquistato il prodotto
    has_purchased = OrderItem.objects.filter(
        order__user=request.user,
        order__payment_status='completed',
        product=product
    ).exists()
    
    if not has_purchased:
        messages.error(request, 'Puoi recensire solo prodotti che hai acquistato.')
        return redirect('shop:product_detail', slug=product.slug)
    
    # Verifica se ha già recensito questo prodotto
    existing_review = Review.objects.filter(user=request.user, product=product).first()
    
    if existing_review:
        messages.info(request, 'Hai già recensito questo prodotto.')
        return redirect('shop:product_detail', slug=product.slug)
    
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.user = request.user
            review.product = product
            review.save()
            
            messages.success(
                request, 
                'Grazie per la tua recensione! Verrà pubblicata dopo la moderazione.'
            )
            return redirect('shop:product_detail', slug=product.slug)
    else:
        form = ReviewForm()
    
    context = {
        'form': form,
        'product': product,
    }
    return render(request, 'reviews/add_review.html', context)


@login_required
def my_reviews(request):
    """
    Lista delle recensioni dell'utente
    """
    reviews = Review.objects.filter(user=request.user).select_related('product')
    
    context = {
        'reviews': reviews,
    }
    return render(request, 'reviews/my_reviews.html', context)


@login_required
def edit_review(request, review_id):
    """
    Modifica una recensione esistente
    """
    review = get_object_or_404(Review, id=review_id, user=request.user)
    
    if request.method == 'POST':
        form = ReviewForm(request.POST, instance=review)
        if form.is_valid():
            review = form.save(commit=False)
            review.approved = False  # Richiede nuova moderazione
            review.save()
            
            messages.success(request, 'Recensione aggiornata! Verrà moderata nuovamente.')
            return redirect('reviews:my_reviews')
    else:
        form = ReviewForm(instance=review)
    
    context = {
        'form': form,
        'review': review,
    }
    return render(request, 'reviews/edit_review.html', context)


@login_required
def delete_review(request, review_id):
    """
    Elimina una recensione
    """
    review = get_object_or_404(Review, id=review_id, user=request.user)
    
    if request.method == 'POST':
        product_slug = review.product.slug
        review.delete()
        messages.success(request, 'Recensione eliminata.')
        return redirect('shop:product_detail', slug=product_slug)
    
    context = {
        'review': review,
    }
    return render(request, 'reviews/delete_review.html', context)
