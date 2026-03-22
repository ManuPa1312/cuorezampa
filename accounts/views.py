from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.views.generic import CreateView
from django.urls import reverse_lazy
from .forms import UserRegisterForm, UserUpdateForm, ProfileUpdateForm
from orders.models import Order


class CustomLoginView(LoginView):
    """Vista di login personalizzata"""
    template_name = 'accounts/login.html'
    redirect_authenticated_user = True


def register(request):
    """Registrazione nuovo utente con protezione CSRF"""
    if request.user.is_authenticated:
        return redirect('shop:product_list')
    
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account creato per {username}! Ora puoi effettuare il login.')
            # Login automatico dopo registrazione
            login(request, user)
            return redirect('shop:product_list')
    else:
        form = UserRegisterForm()
    
    return render(request, 'accounts/register.html', {'form': form})


@login_required
def profile(request):
    """Vista profilo utente con possibilità di modifica"""
    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileUpdateForm(request.POST, instance=request.user.profile)
        
        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            messages.success(request, 'Il tuo profilo è stato aggiornato!')
            return redirect('accounts:profile')
    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileUpdateForm(instance=request.user.profile)
    
    # Recupera ordini dell'utente
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    
    context = {
        'u_form': u_form,
        'p_form': p_form,
        'orders': orders
    }
    return render(request, 'accounts/profile.html', context)


@login_required
def order_history(request):
    """Storico ordini dell'utente"""
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'accounts/order_history.html', {'orders': orders})
