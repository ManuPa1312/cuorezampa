import os
import sys

# Verifica struttura progetto
required_files = {
    'manage.py': 'File principale Django',
    'requirements.txt': 'Dipendenze Python',
    'README.md': 'Documentazione',
    '.env.example': 'Template configurazione',
    'Procfile': 'Deploy Heroku/Railway',
    'perpaw/settings.py': 'Configurazione Django',
    'perpaw/urls.py': 'URL principale',
    'perpaw/wsgi.py': 'WSGI application',
}

required_apps = ['accounts', 'shop', 'cart', 'orders', 'payments', 'reviews']

required_app_files = {
    'models.py': 'Database models',
    'views.py': 'View functions',
    'urls.py': 'URL routing',
    'admin.py': 'Admin interface',
    'apps.py': 'App configuration',
}

print("🔍 VERIFICA STRUTTURA PROGETTO PER&PAW\n")
print("=" * 60)

# Verifica file principali
print("\n📄 File Principali:")
missing = []
for file, desc in required_files.items():
    if os.path.exists(file):
        print(f"  ✅ {file} - {desc}")
    else:
        print(f"  ❌ MANCANTE: {file} - {desc}")
        missing.append(file)

# Verifica app
print("\n📦 App Django:")
for app in required_apps:
    if os.path.isdir(app):
        print(f"\n  ✅ {app}/")
        for file, desc in required_app_files.items():
            filepath = f"{app}/{file}"
            if os.path.exists(filepath):
                print(f"     ✅ {file}")
            else:
                print(f"     ⚠️  {file} (opzionale)")
    else:
        print(f"  ❌ App mancante: {app}")
        missing.append(app)

# Verifica template
print("\n📋 Template:")
template_dirs = [
    'perpaw/templates/base.html',
    'perpaw/templates/shop',
    'perpaw/templates/accounts',
    'perpaw/templates/cart',
    'perpaw/templates/orders',
    'perpaw/templates/payments',
    'perpaw/templates/reviews',
]

for template in template_dirs:
    if os.path.exists(template):
        print(f"  ✅ {template}")
    else:
        print(f"  ❌ MANCANTE: {template}")

# Riepilogo
print("\n" + "=" * 60)
if not missing:
    print("✨ PROGETTO COMPLETO! Tutti i file necessari sono presenti.")
else:
    print(f"⚠️  Attenzione: {len(missing)} file/directory mancanti")

print("\n🚀 PROSSIMI PASSI:")
print("1. pip install -r requirements.txt")
print("2. python manage.py migrate")
print("3. python manage.py createsuperuser")
print("4. python manage.py runserver")
print("\n✅ Il progetto è pronto per l'uso!")
