#!/usr/bin/env python
"""
Script per popolare il database con dati di esempio
Esegui: python populate_db.py
"""

import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'perpaw.settings')
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
django.setup()

from django.contrib.auth.models import User
from shop.models import Category, Product
from decimal import Decimal

def create_categories():
    """Crea categorie di esempio"""
    categories = [
        {
            'name': 'Cani',
            'description': 'Prodotti per il tuo migliore amico a quattro zampe'
        },
        {
            'name': 'Gatti',
            'description': 'Tutto ciò che serve al tuo felino domestico'
        },
        {
            'name': 'Uccelli',
            'description': 'Accessori per i tuoi amici pennuti'
        },
        {
            'name': 'Pesci',
            'description': 'Prodotti per acquari e pesci'
        },
        {
            'name': 'Roditori',
            'description': 'Accessori per criceti, conigli e altri roditori'
        },
    ]
    
    created_cats = []
    for cat_data in categories:
        cat, created = Category.objects.get_or_create(
            name=cat_data['name'],
            defaults={'description': cat_data['description']}
        )
        created_cats.append(cat)
        if created:
            print(f"✅ Categoria creata: {cat.name}")
        else:
            print(f"ℹ️  Categoria esistente: {cat.name}")
    
    return created_cats

def create_products(categories):
    """Crea prodotti di esempio"""
    products_data = [
        # Prodotti per Cani
        {
            'category': 'Cani',
            'name': 'Guinzaglio Premium in Nylon',
            'description': 'Guinzaglio resistente e comodo, perfetto per passeggiate quotidiane. Lunghezza regolabile, manico imbottito.',
            'price': Decimal('19.99'),
            'stock': 50,
            'featured': True
        },
        {
            'category': 'Cani',
            'name': 'Cuccia Imbottita Deluxe',
            'description': 'Cuccia morbida e accogliente, lavabile in lavatrice. Disponibile in varie misure.',
            'price': Decimal('49.99'),
            'stock': 30,
            'featured': True
        },
        {
            'category': 'Cani',
            'name': 'Set Ciotole Acciaio Inox',
            'description': 'Set di 2 ciotole in acciaio inossidabile, antiribaltamento. Facili da pulire.',
            'price': Decimal('24.99'),
            'stock': 75
        },
        {
            'category': 'Cani',
            'name': 'Giocattolo Corda Intrecciata',
            'description': 'Giocattolo resistente per il tiro alla fune. Ottimo per l\'igiene dentale.',
            'price': Decimal('12.99'),
            'stock': 100
        },
        
        # Prodotti per Gatti
        {
            'category': 'Gatti',
            'name': 'Tiragraffi Multilivello',
            'description': 'Tiragraffi con più livelli, piattaforme e cuccia integrata. Ideale per gatti attivi.',
            'price': Decimal('79.99'),
            'stock': 20,
            'featured': True
        },
        {
            'category': 'Gatti',
            'name': 'Lettiera Autopulente',
            'description': 'Lettiera moderna con sistema autopulente. Riduce gli odori e facilita la pulizia.',
            'price': Decimal('129.99'),
            'stock': 15,
            'featured': True
        },
        {
            'category': 'Gatti',
            'name': 'Gioco Interattivo con Piume',
            'description': 'Bacchetta con piume colorate, stimola l\'istinto di caccia del gatto.',
            'price': Decimal('8.99'),
            'stock': 150
        },
        {
            'category': 'Gatti',
            'name': 'Trasportino Pieghevole',
            'description': 'Trasportino leggero e pieghevole, perfetto per viaggi e visite veterinarie.',
            'price': Decimal('39.99'),
            'stock': 40
        },
        
        # Prodotti per Uccelli
        {
            'category': 'Uccelli',
            'name': 'Gabbia Spaziosa con Accessori',
            'description': 'Gabbia completa di posatoi, mangiatoie e giochi. Facile da pulire.',
            'price': Decimal('89.99'),
            'stock': 25
        },
        {
            'category': 'Uccelli',
            'name': 'Mix Semi Premium',
            'description': 'Miscela selezionata di semi di alta qualità per uccelli da voliera.',
            'price': Decimal('15.99'),
            'stock': 80
        },
        
        # Prodotti per Pesci
        {
            'category': 'Pesci',
            'name': 'Acquario Completo 60L',
            'description': 'Acquario completo di filtro, illuminazione LED e accessori. Pronto all\'uso.',
            'price': Decimal('149.99'),
            'stock': 10,
            'featured': True
        },
        {
            'category': 'Pesci',
            'name': 'Filtro Esterno Professionale',
            'description': 'Filtro esterno silenzioso ad alta efficienza. Ideale per acquari fino a 200L.',
            'price': Decimal('69.99'),
            'stock': 30
        },
        
        # Prodotti per Roditori
        {
            'category': 'Roditori',
            'name': 'Gabbia per Criceti Multi-Livello',
            'description': 'Gabbia spaziosa con tunnel, ruota e casa. Perfetta per criceti e piccoli roditori.',
            'price': Decimal('54.99'),
            'stock': 35
        },
        {
            'category': 'Roditori',
            'name': 'Ruota Silenziosa Premium',
            'description': 'Ruota per esercizio ultra-silenziosa. Sicura e resistente.',
            'price': Decimal('18.99'),
            'stock': 60
        },
    ]
    
    category_dict = {cat.name: cat for cat in categories}
    
    for prod_data in products_data:
        cat_name = prod_data.pop('category')
        category = category_dict.get(cat_name)
        
        if category:
            product, created = Product.objects.get_or_create(
                name=prod_data['name'],
                defaults={**prod_data, 'category': category}
            )
            if created:
                print(f"✅ Prodotto creato: {product.name} ({category.name})")
            else:
                print(f"ℹ️  Prodotto esistente: {product.name}")

def create_admin_user():
    """Crea utente admin di default se non esiste"""
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser(
            username='admin',
            email='admin@perpaw.it',
            password='admin123',
            first_name='Admin',
            last_name='Per&Paw'
        )
        print("✅ Utente admin creato (username: admin, password: admin123)")
        print("⚠️  IMPORTANTE: Cambia la password in produzione!")
    else:
        print("ℹ️  Utente admin già esistente")

def create_test_user():
    """Crea utente di test"""
    if not User.objects.filter(username='testuser').exists():
        user = User.objects.create_user(
            username='testuser',
            email='test@perpaw.it',
            password='test123',
            first_name='Mario',
            last_name='Rossi'
        )
        # Aggiorna profilo
        if hasattr(user, 'profile'):
            user.profile.phone = '+39 123 456 7890'
            user.profile.address = 'Via Roma 123'
            user.profile.city = 'Milano'
            user.profile.postal_code = '20100'
            user.profile.save()
        print("✅ Utente test creato (username: testuser, password: test123)")
    else:
        print("ℹ️  Utente test già esistente")

def main():
    """Funzione principale"""
    print("\n" + "="*60)
    print("🐾 POPOLAMENTO DATABASE PER&PAW")
    print("="*60 + "\n")
    
    print("📦 Creazione categorie...")
    categories = create_categories()
    
    print("\n🛍️  Creazione prodotti...")
    create_products(categories)
    
    print("\n👤 Creazione utenti...")
    create_admin_user()
    create_test_user()
    
    print("\n" + "="*60)
    print("✨ DATABASE POPOLATO CON SUCCESSO!")
    print("="*60)
    print("\n📊 Riepilogo:")
    print(f"   - Categorie: {Category.objects.count()}")
    print(f"   - Prodotti: {Product.objects.count()}")
    print(f"   - Utenti: {User.objects.count()}")
    print("\n🔐 Credenziali di accesso:")
    print("   Admin: username=admin, password=admin123")
    print("   Test:  username=testuser, password=test123")
    print("\n💡 Prossimi passi:")
    print("   1. Accedi all'admin: http://localhost:8000/admin")
    print("   2. Aggiungi immagini ai prodotti")
    print("   3. Personalizza le categorie")
    print("   4. Testa il sito!")
    print("\n")

if __name__ == '__main__':
    main()
