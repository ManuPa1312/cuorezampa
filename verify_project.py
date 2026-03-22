#!/usr/bin/env python
"""
Script di verifica del progetto Per&Paw
Controlla che tutti i componenti siano presenti e configurati correttamente
"""

import os
import sys

# Colori per output
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
RESET = '\033[0m'
BLUE = '\033[94m'

def check_mark():
    return f"{GREEN}✓{RESET}"

def x_mark():
    return f"{RED}✗{RESET}"

def warning_mark():
    return f"{YELLOW}⚠{RESET}"

print(f"\n{BLUE}{'='*60}")
print("🐾 VERIFICA PROGETTO PER&PAW")
print(f"{'='*60}{RESET}\n")

errors = []
warnings = []
successes = []

# 1. Verifica file di configurazione
print("📋 Verifica File di Configurazione...")
config_files = {
    'manage.py': 'Script di gestione Django',
    'requirements.txt': 'Dipendenze Python',
    'Procfile': 'Configurazione deploy',
    '.env.example': 'Template variabili ambiente',
    '.gitignore': 'File Git ignore',
    'README.md': 'Documentazione',
}

for file, desc in config_files.items():
    if os.path.exists(file):
        print(f"  {check_mark()} {file:20} - {desc}")
        successes.append(file)
    else:
        print(f"  {x_mark()} {file:20} - MANCANTE")
        errors.append(f"File mancante: {file}")

# 2. Verifica app Django
print(f"\n📦 Verifica App Django...")
apps = ['accounts', 'shop', 'cart', 'orders', 'payments', 'reviews', 'perpaw']
required_files = ['__init__.py', 'models.py', 'views.py', 'urls.py', 'admin.py']

for app in apps:
    if os.path.exists(app):
        print(f"  {check_mark()} App '{app}' presente")
        
        # Verifica file essenziali
        missing = []
        for req_file in required_files:
            file_path = os.path.join(app, req_file)
            if not os.path.exists(file_path):
                missing.append(req_file)
        
        if missing and app != 'cart':  # Cart non ha models
            print(f"    {warning_mark()} File mancanti: {', '.join(missing)}")
            warnings.append(f"App {app}: mancano {', '.join(missing)}")
    else:
        print(f"  {x_mark()} App '{app}' MANCANTE")
        errors.append(f"App mancante: {app}")

# 3. Verifica template
print(f"\n🎨 Verifica Template HTML...")
template_dir = 'perpaw/templates'
if os.path.exists(template_dir):
    print(f"  {check_mark()} Directory templates presente")
    
    # Conta template
    template_count = 0
    for root, dirs, files in os.walk(template_dir):
        template_count += len([f for f in files if f.endswith('.html')])
    
    print(f"  {check_mark()} Trovati {template_count} template HTML")
    
    # Verifica template essenziali
    essential_templates = [
        'base.html',
        'shop/home.html',
        'shop/product_list.html',
        'shop/product_detail.html',
        'cart/cart_detail.html',
        'accounts/login.html',
        'accounts/register.html',
        'orders/order_create.html',
        'payments/payment_process.html',
    ]
    
    for tmpl in essential_templates:
        tmpl_path = os.path.join(template_dir, tmpl)
        if os.path.exists(tmpl_path):
            print(f"    {check_mark()} {tmpl}")
        else:
            print(f"    {x_mark()} {tmpl} MANCANTE")
            errors.append(f"Template mancante: {tmpl}")
else:
    print(f"  {x_mark()} Directory templates MANCANTE")
    errors.append("Directory templates mancante")

# 4. Verifica static files
print(f"\n🎨 Verifica File Statici...")
static_dir = 'perpaw/static'
if os.path.exists(static_dir):
    print(f"  {check_mark()} Directory static presente")
    
    # Verifica subdirectory
    for subdir in ['css', 'js', 'images']:
        subdir_path = os.path.join(static_dir, subdir)
        if os.path.exists(subdir_path):
            print(f"    {check_mark()} {subdir}/")
        else:
            print(f"    {warning_mark()} {subdir}/ mancante (opzionale)")
else:
    print(f"  {warning_mark()} Directory static mancante (verrà creata)")
    warnings.append("Directory static mancante")

# 5. Verifica settings.py
print(f"\n⚙️  Verifica Settings...")
settings_file = 'perpaw/settings.py'
if os.path.exists(settings_file):
    print(f"  {check_mark()} settings.py presente")
    
    with open(settings_file, 'r') as f:
        settings_content = f.read()
    
    # Verifica configurazioni chiave
    checks = {
        'INSTALLED_APPS': 'App installate',
        'MIDDLEWARE': 'Middleware configurati',
        'DATABASES': 'Database configurato',
        'TEMPLATES': 'Template configurati',
        'STATIC_URL': 'Static files configurati',
        'MEDIA_URL': 'Media files configurati',
    }
    
    for check, desc in checks.items():
        if check in settings_content:
            print(f"    {check_mark()} {desc}")
        else:
            print(f"    {x_mark()} {desc} MANCANTE")
            errors.append(f"Settings: {desc} mancante")
else:
    print(f"  {x_mark()} settings.py MANCANTE")
    errors.append("settings.py mancante")

# 6. Verifica URLS
print(f"\n🔗 Verifica URL Configuration...")
urls_file = 'perpaw/urls.py'
if os.path.exists(urls_file):
    print(f"  {check_mark()} urls.py presente")
    
    with open(urls_file, 'r') as f:
        urls_content = f.read()
    
    # Verifica include principali
    url_includes = ['accounts', 'shop', 'cart', 'orders', 'payments', 'reviews']
    for app in url_includes:
        if app in urls_content:
            print(f"    {check_mark()} URL {app} configurati")
        else:
            print(f"    {warning_mark()} URL {app} potrebbero mancare")
            warnings.append(f"Verifica URL per app: {app}")
else:
    print(f"  {x_mark()} urls.py MANCANTE")
    errors.append("urls.py mancante")

# Riepilogo
print(f"\n{BLUE}{'='*60}")
print("📊 RIEPILOGO VERIFICA")
print(f"{'='*60}{RESET}")

print(f"\n{GREEN}✓ Successi: {len(successes)}{RESET}")
if warnings:
    print(f"{YELLOW}⚠ Warning: {len(warnings)}{RESET}")
    for w in warnings:
        print(f"  - {w}")

if errors:
    print(f"\n{RED}✗ Errori: {len(errors)}{RESET}")
    for e in errors:
        print(f"  - {e}")
    print(f"\n{RED}Il progetto presenta degli errori. Sistemali prima di procedere.{RESET}")
    sys.exit(1)
else:
    print(f"\n{GREEN}{'='*60}")
    print("✅ PROGETTO VERIFICATO CON SUCCESSO!")
    print(f"{'='*60}{RESET}")
    print(f"\n{BLUE}🚀 Il progetto Per&Paw è pronto all'uso!{RESET}")
    print(f"\n{YELLOW}Prossimi passi:{RESET}")
    print("  1. pip install -r requirements.txt")
    print("  2. python manage.py migrate")
    print("  3. python manage.py createsuperuser")
    print("  4. python manage.py runserver")
    print(f"\n{GREEN}Buon lavoro! 🐾{RESET}\n")
    sys.exit(0)
