from decimal import Decimal
from django.conf import settings
from shop.models import Product


class Cart:
    """
    Carrello della spesa basato su sessione
    Implementa protezione contro manipolazione dei prezzi
    """

    def __init__(self, request):
        """
        Inizializza il carrello
        """
        self.session = request.session
        cart = self.session.get(settings.CART_SESSION_ID)
        if not cart:
            cart = self.session[settings.CART_SESSION_ID] = {}
        self.cart = cart

    def add(self, product, quantity=1, override_quantity=False, personalization_image=None, personalization_notes='', size='', color=''):
        """
        Aggiungi un prodotto al carrello con personalizzazione e varianti
        """
        product_id = str(product.id)
        
        # Verifica stock disponibile
        if product.stock < quantity:
            return False
        
        if product_id not in self.cart:
            self.cart[product_id] = {
                'quantity': 0,
                'price': str(product.price),
                'personalization_image': None,
                'personalization_notes': '',
                'size': '',
                'color': ''
            }
        
        if override_quantity:
            self.cart[product_id]['quantity'] = quantity
        else:
            self.cart[product_id]['quantity'] += quantity
        
        # Salva personalizzazione
        if personalization_image:
            self.cart[product_id]['personalization_image'] = str(personalization_image)
        if personalization_notes:
            self.cart[product_id]['personalization_notes'] = personalization_notes
        
        # Salva varianti
        if size:
            self.cart[product_id]['size'] = size
        if color:
            self.cart[product_id]['color'] = color
        
        # Verifica che la quantità non superi lo stock
        if self.cart[product_id]['quantity'] > product.stock:
            self.cart[product_id]['quantity'] = product.stock
        
        self.save()
        return True

    def save(self):
        """
        Marca la sessione come modificata
        """
        self.session.modified = True

    def remove(self, product):
        """
        Rimuovi un prodotto dal carrello
        """
        product_id = str(product.id)
        if product_id in self.cart:
            del self.cart[product_id]
            self.save()

    def __iter__(self):
        """
        Itera sugli articoli nel carrello e recupera i prodotti dal database
        """
        product_ids = self.cart.keys()
        products = Product.objects.filter(id__in=product_ids)
        cart = self.cart.copy()
        
        for product in products:
            cart[str(product.id)]['product'] = product
        
        for item in cart.values():
            # Usa il prezzo salvato nel carrello, non quello corrente del prodotto
            item['price'] = Decimal(item['price'])
            item['total_price'] = item['price'] * item['quantity']
            yield item

    def __len__(self):
        """
        Conta tutti gli articoli nel carrello
        """
        return sum(item['quantity'] for item in self.cart.values())

    def get_total_price(self):
        """
        Calcola il prezzo totale degli articoli nel carrello
        Usa i prezzi salvati nel carrello per prevenire manipolazioni
        """
        return sum(Decimal(item['price']) * item['quantity'] 
                   for item in self.cart.values())

    def clear(self):
        """
        Svuota il carrello
        """
        del self.session[settings.CART_SESSION_ID]
        self.save()

    def update_quantity(self, product_id, quantity):
        """
        Aggiorna la quantità di un prodotto
        """
        product_id = str(product_id)
        if product_id in self.cart:
            product = Product.objects.get(id=product_id)
            if quantity <= product.stock and quantity > 0:
                self.cart[product_id]['quantity'] = quantity
                self.save()
                return True
        return False

    def get_item_count(self):
        """
        Numero di articoli unici nel carrello
        """
        return len(self.cart)
