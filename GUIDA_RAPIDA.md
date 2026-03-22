# 🚀 Guida Rapida - Per&Paw

## Avvio Veloce in Locale

### 1. Installazione

```bash
# Crea virtual environment
python -m venv venv

# Attiva virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Installa dipendenze
pip install -r requirements.txt
```

### 2. Configurazione Database

```bash
# Crea le tabelle nel database
python manage.py makemigrations
python manage.py migrate

# Crea superuser per accedere all'admin
python manage.py createsuperuser
```

### 3. Avvia il Server

```bash
python manage.py runserver
```

Vai su: http://localhost:8000

## 🎯 Primi Passi

### 1. Accedi all'Admin

URL: http://localhost:8000/admin

- Usa le credenziali del superuser
- Aggiungi categorie (es: Cani, Gatti, Uccelli)
- Aggiungi prodotti con immagini

### 2. Testa il Negozio

1. Vai alla homepage
2. Registra un nuovo account utente
3. Naviga i prodotti
4. Aggiungi prodotti al carrello
5. Procedi al checkout

### 3. Test Pagamenti

**IMPORTANTE**: Per default i pagamenti sono in modalità test!

#### Stripe (Test)
- Carta: `4242 4242 4242 4242`
- Scadenza: qualsiasi data futura
- CVC: qualsiasi 3 cifre

#### PayPal (Sandbox)
- Usa account sandbox di PayPal
- Nessun pagamento reale verrà effettuato

## 📝 Configurazione Pagamenti

### Stripe

1. Registrati su https://stripe.com
2. Vai su Dashboard > Developers > API Keys
3. Copia le chiavi TEST in `.env`:

```env
STRIPE_PUBLISHABLE_KEY=pk_test_...
STRIPE_SECRET_KEY=sk_test_...
```

### PayPal

1. Registrati su https://developer.paypal.com
2. Crea un'app Sandbox
3. Copia credenziali in `.env`:

```env
PAYPAL_CLIENT_ID=...
PAYPAL_CLIENT_SECRET=...
PAYPAL_MODE=sandbox
```

## 🌐 Deploy Online

### Opzione 1: Railway (Gratuito)

```bash
# Installa Railway CLI
npm install -g @railway/cli

# Login
railway login

# Deploy
railway init
railway up
```

Poi su Railway Dashboard:
- Aggiungi PostgreSQL database
- Configura variabili d'ambiente
- Il sito sarà live!

### Opzione 2: PythonAnywhere

1. Carica file su PythonAnywhere
2. Crea Web App (Django)
3. Configura virtual environment
4. Modifica WSGI file
5. Imposta variabili d'ambiente

## ⚙️ Configurazioni Importanti

### Per Produzione

Modifica `settings.py`:

```python
DEBUG = False
ALLOWED_HOSTS = ['tuodominio.com', 'www.tuodominio.com']
```

E configura:
- PostgreSQL invece di SQLite
- HTTPS
- Email SMTP
- Storage S3 per media files

## 🎨 Personalizzazione

### Modificare Logo e Nome

In `templates/base.html`:

```html
<a class="navbar-brand" href="{% url 'shop:home' %}">
    <i class="fas fa-paw"></i> TUO NOME
</a>
```

### Modificare Colori

In `templates/base.html` sezione `<style>`:

```css
:root {
    --primary-color: #FF6B6B;     /* Colore principale */
    --secondary-color: #4ECDC4;   /* Colore secondario */
    --accent-color: #FFE66D;      /* Colore accento */
}
```

## 🔧 Comandi Utili

```bash
# Creare nuovo superuser
python manage.py createsuperuser

# Raccogliere file statici
python manage.py collectstatic

# Shell Django (per test)
python manage.py shell

# Vedere log errori
python manage.py runserver --verbosity 3
```

## 🆘 Problemi Comuni

### "No such table"
```bash
python manage.py migrate
```

### "Static files not found"
```bash
python manage.py collectstatic
```

### "Import Error"
```bash
pip install -r requirements.txt
```

### Pagamenti non funzionano
- Verifica chiavi API in `.env`
- Controlla che Stripe/PayPal siano in modalità test
- Verifica console browser per errori JavaScript

## 📚 Risorse

- Django Docs: https://docs.djangoproject.com
- Stripe Docs: https://stripe.com/docs
- PayPal Docs: https://developer.paypal.com
- Bootstrap: https://getbootstrap.com

## 💡 Suggerimenti

1. **Prima di andare live**: Testa tutto in locale
2. **Backup**: Fai backup regolari del database
3. **Sicurezza**: Cambia SECRET_KEY in produzione
4. **Email**: Configura SMTP per invio email reali
5. **Monitoring**: Usa strumenti come Sentry per tracciare errori

---

✨ Buon lavoro con Per&Paw!
