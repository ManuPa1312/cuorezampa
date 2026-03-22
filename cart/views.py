from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.contrib import messages
from django.core.files.storage import default_storage
from django.core.files.base import ContentFile
from shop.models import Product
from .cart import Cart
from .forms import CartAddProductForm
import os


@require_POST
def cart_add(request, product_id):
    """
    Aggiungi prodotto al carrello con protezione CSRF, personalizzazione e varianti
    """
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    form = CartAddProductForm(request.POST, request.FILES)
    
    if form.is_valid():
        cd = form.cleaned_data
        
        # Ottieni varianti selezionate
        selected_size = request.POST.get('size', '')
        selected_color = request.POST.get('color', '')
        
        # Gestisci upload immagine personalizzazione
        personalization_image_path = None
        if cd.get('personalization_image'):
            uploaded_file = cd['personalization_image']
            user_id = request.user.id if request.user.is_authenticated else 'guest'
            filename = f"personalization_{product_id}_{user_id}_{uploaded_file.name}"
            path = default_storage.save(
                os.path.join('personalizations', filename), 
                ContentFile(uploaded_file.read())
            )
            personalization_image_path = path
        
        success = cart.add(
            product=product,
            quantity=cd['quantity'],
            override_quantity=cd['override'],
            personalization_image=personalization_image_path,
            personalization_notes=cd.get('personalization_notes', ''),
            size=selected_size,
            color=selected_color
        )
        
        if success:
            variant_info = []
            if selected_size:
                variant_info.append(f"Taglia {selected_size}")
            if selected_color:
                variant_info.append(f"Colore {selected_color}")
            variant_text = f" ({', '.join(variant_info)})" if variant_info else ""
            messages.success(request, f'{product.name}{variant_text} aggiunto al carrello!')
        else:
            messages.error(request, f'Stock insufficiente per {product.name}')
    
    return redirect('cart:cart_detail')


@require_POST
def cart_remove(request, product_id):
    """
    Rimuovi prodotto dal carrello
    """
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    messages.info(request, f'{product.name} rimosso dal carrello.')
    return redirect('cart:cart_detail')


def cart_detail(request):
    """
    Vista dettaglio carrello
    """
    cart = Cart(request)
    
    # Crea form per ogni prodotto nel carrello
    for item in cart:
        item['update_quantity_form'] = CartAddProductForm(
            initial={
                'quantity': item['quantity'],
                'override': True
            }
        )
    
    return render(request, 'cart/cart_detail.html', {'cart': cart})


@require_POST
def cart_update(request, product_id):
    """
    Aggiorna quantità prodotto nel carrello
    """
    cart = Cart(request)
    quantity = int(request.POST.get('quantity', 1))
    
    if quantity > 0:
        success = cart.update_quantity(product_id, quantity)
        if success:
            messages.success(request, 'Quantità aggiornata!')
        else:
            messages.error(request, 'Quantità non valida o stock insufficiente.')
    else:
        product = get_object_or_404(Product, id=product_id)
        cart.remove(product)
        messages.info(request, 'Prodotto rimosso dal carrello.')
    
    return redirect('cart:cart_detail')
