from .cart import Cart


def cart(request):
    """
    Context processor per rendere il carrello disponibile in tutti i template
    """
    return {'cart': Cart(request)}
