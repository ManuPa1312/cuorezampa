from django.urls import path
from . import views

app_name = 'offers'

urlpatterns = [
    path('make/<int:product_id>/', views.make_offer, name='make_offer'),
    path('my/', views.my_offers, name='my_offers'),
    path('cancel/<int:offer_id>/', views.cancel_offer, name='cancel_offer'),
]
