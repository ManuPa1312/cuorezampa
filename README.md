# 🐾 Per&Paw - E-commerce Django per Animali

Un e-commerce completo e sicuro sviluppato con Django per vendere gadget e accessori per animali domestici. Include gestione prodotti, carrello, ordini, pagamenti (Stripe e PayPal) e sistema di recensioni.

## 🚀 Caratteristiche Principali

### ✅ Funzionalità Implementate

- **🛍️ Negozio**
  - Catalogo prodotti con immagini
  - Categorie prodotti
  - Ricerca e filtri avanzati
  - Paginazione
  - Prodotti in evidenza

- **👤 Gestione Utenti**
  - Registrazione con validazione sicura
  - Login/Logout
  - Profilo utente personalizzabile
  - Reset password via email
  - Storico ordini

- **🛒 Carrello**
  - Basato su sessione (no database)
  - Aggiornamento quantità in tempo reale
  - Verifica stock disponibile
  - Protezione contro manipolazione prezzi

- **📦 Ordini**
  - Checkout semplificato
  - Informazioni di spedizione
  - Tracciamento status ordine
  - Gestione stock automatica

- **💳 Pagamenti**
  - Integrazione Stripe (carte di credito/debito)
  - Integrazione PayPal
  - Webhook per conferme pagamento
  - Ambiente sandbox per test

- **⭐ Recensioni**
  - Solo per prodotti acquistati
  - Sistema di moderazione
  - Valutazione a stelle (1-5)
  - Una recensione per utente per prodotto

### 🔒 Sicurezza

- Protezione CSRF su tutti i form
- Validazione input lato server
- Prevenzione SQL Injection (ORM Django)
- Prevenzione XSS
- Password hashing con PBKDF2
- Configurazioni HTTPS per produzione
- Protezione contro manipolazione prezzi nel carrello
- Session security
- Sanitizzazione commenti recensioni

## 📋 Requisiti

- Python 3.8+
- Django 5.0+
- SQLite (sviluppo) / PostgreSQL (produzione)
- Account Stripe (per pagamenti con carta)
- Account PayPal Developer (per pagamenti PayPal)

## 🛠️ Installazione Locale

### 1. Clona il Repository

```bash
git clone <repository-url>
cd perpaw_ecommerce
```

### 2. Crea e Attiva Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Installa le Dipendenze

```bash
pip install -r requirements.txt
```

### 4. Configura le Variabili d'Ambiente

Copia `.env.example` in `.env` e modifica i valori:

```bash
cp .env.example .env
```

Modifica `.env` con le tue chiavi:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
STRIPE_PUBLISHABLE_KEY=pk_test_...
STRIPE_SECRET_KEY=sk_test_...
PAYPAL_CLIENT_ID=...
PAYPAL_CLIENT_SECRET=...
```

### 5. Esegui le Migrazioni

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Crea un Superuser

```bash
python manage.py createsuperuser
```

Segui le istruzioni per creare l'account amministratore.

### 7. Carica i File Statici

```bash
python manage.py collectstatic --noinput
```

### 8. Avvia il Server

```bash
python manage.py runserver
```

Il sito sarà disponibile su: http://localhost:8000

## 🎨 Accesso Admin

Vai su http://localhost:8000/admin e accedi con le credenziali del superuser.

Qui puoi:
- Aggiungere prodotti e categorie
- Gestire ordini
- Moderare recensioni
- Gestire utenti

## 💳 Configurazione Pagamenti

### Stripe

1. Crea un account su https://stripe.com
2. Vai su Dashboard > Developers > API Keys
3. Copia le chiavi di test e inseriscile in `.env`
4. Per webhook: Dashboard > Developers > Webhooks
   - Aggiungi endpoint: `https://yourdomain.com/payments/stripe/webhook/`
   - Seleziona eventi: `payment_intent.succeeded`, `payment_intent.payment_failed`

### PayPal

1. Crea un account su https://developer.paypal.com
2. Vai su Dashboard > Apps & Credentials
3. Crea una Sandbox App
4. Copia Client ID e Secret in `.env`
5. Imposta `PAYPAL_MODE=sandbox` per test

## 🚀 Deploy in Produzione

### Piattaforme Consigliate

#### 1. **Railway** (Raccomandato - Gratuito)

```bash
# Installa Railway CLI
npm install -g @railway/cli

# Login
railway login

# Deploy
railway init
railway up
```

Configura le variabili d'ambiente su Railway Dashboard.

#### 2. **Heroku**

```bash
# Installa Heroku CLI
# Poi:
heroku login
heroku create your-app-name
git push heroku main
```

Aggiungi Procfile:
```
web: gunicorn perpaw.wsgi
```

#### 3. **PythonAnywhere**

1. Carica i file su PythonAnywhere
2. Configura WSGI file
3. Imposta variabili d'ambiente
4. Configura PostgreSQL

#### 4. **DigitalOcean / AWS / Google Cloud**

Per deploy su VPS:
1. Usa Gunicorn + Nginx
2. Configura PostgreSQL
3. Usa Whitenoise per file statici
4. Configura HTTPS con Let's Encrypt

### Checklist Produzione

- [ ] `DEBUG = False`
- [ ] Configura `ALLOWED_HOSTS`
- [ ] Usa PostgreSQL invece di SQLite
- [ ] Configura variabili d'ambiente sicure
- [ ] Attiva HTTPS
- [ ] Configura email SMTP
- [ ] Configura storage per media files (S3)
- [ ] Testa webhook Stripe/PayPal
- [ ] Configura backup database

## 📁 Struttura Progetto

```
perpaw_ecommerce/
├── perpaw/              # Configurazione progetto
│   ├── settings.py      # Impostazioni Django
│   ├── urls.py          # URL principale
│   ├── static/          # CSS, JS, immagini
│   └── templates/       # Template HTML
├── accounts/            # App gestione utenti
├── shop/                # App negozio e prodotti
├── cart/                # App carrello
├── orders/              # App ordini
├── payments/            # App pagamenti
├── reviews/             # App recensioni
├── media/               # File upload (immagini)
├── requirements.txt     # Dipendenze Python
├── manage.py            # Script gestione Django
└── README.md            # Questa documentazione
```

## 🧪 Test

Per testare l'applicazione in locale:

1. Aggiungi prodotti dall'admin
2. Registra un nuovo utente
3. Aggiungi prodotti al carrello
4. Procedi al checkout
5. Testa pagamenti con:
   - **Stripe Test Card**: 4242 4242 4242 4242, data futura, CVC qualsiasi
   - **PayPal Sandbox**: Usa account sandbox di PayPal

## 📝 Aggiungere Dati di Test

Puoi creare dati di test dall'admin oppure creare un comando personalizzato:

```python
# management/commands/populate_db.py
from django.core.management.base import BaseCommand
from shop.models import Category, Product

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        # Crea categorie e prodotti di esempio
        cat_cani = Category.objects.create(name="Cani", description="Prodotti per cani")
        Product.objects.create(
            category=cat_cani,
            name="Guinzaglio Premium",
            description="Guinzaglio resistente e comodo",
            price=19.99,
            stock=50
        )
        # ... altri prodotti
```

## 🔧 Personalizzazioni

### Modificare Colori

Modifica le variabili CSS in `templates/base.html`:

```css
:root {
    --primary-color: #FF6B6B;
    --secondary-color: #4ECDC4;
    --accent-color: #FFE66D;
}
```

### Aggiungere Nuove Funzionalità

Il progetto è modulare. Puoi aggiungere:
- Sistema di wishlist
- Codici sconto
- Spedizione con tracking
- Chat supporto
- Newsletter

## 📧 Supporto

Per problemi o domande:
- Apri una issue su GitHub
- Email: info@perpaw.it

## 📄 Licenza

Questo progetto è rilasciato sotto licenza MIT.

## 👨‍💻 Sviluppo

Sviluppato con ❤️ usando Django e Bootstrap 5.

---

**Note Sicurezza:**
- Non committare mai `.env` con chiavi reali
- Usa sempre SECRET_KEY sicure in produzione
- Abilita HTTPS in produzione
- Testa sempre i pagamenti in sandbox prima di andare live
