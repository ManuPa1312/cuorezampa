#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'perpaw.settings')
django.setup()

from django.contrib.auth.models import User

print("\n=== UTENTI NEL DATABASE ===\n")

users = User.objects.all()

if users.count() == 0:
    print("❌ NESSUN UTENTE TROVATO!\n")
else:
    for u in users:
        print(f"Username: '{u.username}'")
        print(f"  Email: {u.email}")
        print(f"  is_staff: {u.is_staff}")
        print(f"  is_superuser: {u.is_superuser}")
        print(f"  is_active: {u.is_active}")
        print("---")
    
    print(f"\nTotale utenti: {users.count()}\n")
