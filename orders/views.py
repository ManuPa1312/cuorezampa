from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.files import File
from cart.cart import Cart
from .models import Order, OrderItem
from .forms import OrderCreateForm
from shop.models import Product
import os


@login_required
def order_create(request):
    """
    Crea un nuovo ordine dal carrello con personalizzazioni
    """
    cart = Cart(request)
    
    if len(cart) == 0:
        messages.warning(request, 'Il tuo carrello è vuoto!')
        return redirect('shop:product_list')
    
    if request.method == 'POST':
        form = OrderCreateForm(request.POST, user=request.user)
        if form.is_valid():
            # Crea l'ordine
            order = form.save(commit=False)
            order.user = request.user
            order.total = cart.get_total_price()
            order.save()
            
            # Crea gli OrderItem con personalizzazioni
            for item in cart:
                product = item['product']
                
                # Verifica stock disponibile
                if product.stock < item['quantity']:
                    messages.error(request, f'Stock insufficiente per {product.name}')
                    order.delete()
                    return redirect('cart:cart_detail')
                
                # Crea OrderItem con personalizzazione e varianti
                order_item = OrderItem.objects.create(
                    order=order,
                    product=product,
                    price=item['price'],
                    quantity=item['quantity'],
                    product_name=product.name,
                    personalization_notes=item.get('personalization_notes', ''),
                    size=item.get('size', ''),
                    color=item.get('color', '')
                )
                
                # Gestisci immagine personalizzazione se presente
                if item.get('personalization_image'):
                    image_path = item['personalization_image']
                    # Verifica se il path è relativo a MEDIA_ROOT
                    full_path = os.path.join('media', image_path) if not image_path.startswith('media') else image_path
                    
                    if os.path.exists(full_path):
                        with open(full_path, 'rb') as f:
                            order_item.personalization_image.save(
                                os.path.basename(image_path),
                                File(f),
                                save=True
                            )
                
                # Aggiorna stock
                product.stock -= item['quantity']
                product.save()
            
            # Svuota il carrello
            cart.clear()
            
            # Salva l'ID dell'ordine nella sessione
            request.session['order_id'] = order.id
            
            # Reindirizza alla pagina di selezione pagamento
            return redirect('payments:payment_process')
            return redirect('payments:payment_process')
    else:
        form = OrderCreateForm(user=request.user)
    
    return render(request, 'orders/order_create.html', {
        'cart': cart,
        'form': form
    })


@login_required
def order_detail(request, order_id):
    """
    Dettaglio di un ordine
    """
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'orders/order_detail.html', {'order': order})


@login_required
def order_list(request):
    """
    Lista degli ordini dell'utente
    """
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'orders/order_list.html', {'orders': orders})
