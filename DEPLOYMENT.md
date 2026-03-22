# 🚀 Guida al Deployment di Per&Paw

## Piattaforme Compatibili

Per&Paw è compatibile con tutte le principali piattaforme che supportano Django e Python:

### ✅ Gratuite/Free Tier
- **Railway** ⭐ (Raccomandato)
- **PythonAnywhere**
- **Render**
- **Fly.io**
- **Heroku** (piano gratuito limitato)

### 💰 A Pagamento
- **DigitalOcean App Platform**
- **AWS Elastic Beanstalk**
- **Google Cloud Run**
- **Azure App Service**
- **VPS (DigitalOcean Droplet, Linode, etc.)**

---

## 1. Deploy su Railway ⭐

**Vantaggi**: Gratuito, facile, PostgreSQL incluso, deploy automatico da Git

### Step by Step

#### A. Preparazione

```bash
# Assicurati che requirements.txt includa:
gunicorn
psycopg2-binary
whitenoise
django-environ
```

#### B. Deploy

```bash
# Installa Railway CLI
npm install -g @railway/cli

# Login a Railway
railway login

# Inizializza progetto
railway init

# Deploy
railway up
```

#### C. Configurazione su Railway Dashboard

1. Vai su https://railway.app/dashboard
2. Seleziona il tuo progetto
3. Aggiungi PostgreSQL:
   - Click "New" > "Database" > "PostgreSQL"
4. Configura variabili d'ambiente:
   - `SECRET_KEY`: genera una nuova chiave sicura
   - `DEBUG`: False
   - `ALLOWED_HOSTS`: il dominio fornito da Railway
   - `STRIPE_PUBLISHABLE_KEY`: la tua chiave Stripe
   - `STRIPE_SECRET_KEY`: la tua chiave segreta Stripe
   - `PAYPAL_CLIENT_ID`: il tuo Client ID PayPal
   - `PAYPAL_CLIENT_SECRET`: il tuo Secret PayPal
   - `PAYPAL_MODE`: live (per produzione)

5. Railway configurerà automaticamente:
   - `DATABASE_URL`
   - `PORT`

#### D. Primo Deploy

```bash
# Railway eseguirà automaticamente:
railway run python manage.py migrate
railway run python manage.py collectstatic --noinput

# Crea superuser
railway run python manage.py createsuperuser
```

Il sito sarà live su: `https://your-app.up.railway.app`

---

## 2. Deploy su PythonAnywhere

**Vantaggi**: Molto semplice, interfaccia web, piano gratuito permanente

### Step by Step

1. **Crea account** su https://www.pythonanywhere.com

2. **Carica i file**:
   - Via Git: `git clone <your-repo>`
   - Via Upload: carica zip del progetto

3. **Crea Web App**:
   - Dashboard > Web > Add a new web app
   - Scegli Django
   - Python 3.10

4. **Configura Virtual Environment**:
```bash
mkvirtualenv --python=/usr/bin/python3.10 perpaw-env
workon perpaw-env
pip install -r requirements.txt
```

5. **Configura WSGI** (`/var/www/username_pythonanywhere_com_wsgi.py`):
```python
import sys
import os

path = '/home/username/perpaw_ecommerce'
if path not in sys.path:
    sys.path.insert(0, path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'perpaw.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

6. **Configura Static Files**:
   - URL: `/static/`
   - Directory: `/home/username/perpaw_ecommerce/staticfiles/`

7. **Configura Media Files**:
   - URL: `/media/`
   - Directory: `/home/username/perpaw_ecommerce/media/`

8. **Variabili d'Ambiente**:
   - Crea file `.env` nella directory home
   - Aggiungi tutte le variabili necessarie

9. **Esegui Migrazioni**:
```bash
python manage.py migrate
python manage.py collectstatic
python manage.py createsuperuser
```

10. **Reload** l'app dalla dashboard

---

## 3. Deploy su Render

### Step by Step

1. **Collega Repository GitHub** su https://render.com

2. **Crea nuovo Web Service**:
   - Build Command: `pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate`
   - Start Command: `gunicorn perpaw.wsgi:application`

3. **Aggiungi PostgreSQL Database**:
   - Dashboard > New > PostgreSQL

4. **Configura Environment Variables**:
   - Aggiungi tutte le variabili necessarie
   - `DATABASE_URL` sarà configurato automaticamente

---

## 4. Deploy su VPS (DigitalOcean, Linode, etc.)

### Configurazione Completa con Nginx + Gunicorn

#### A. Preparazione Server

```bash
# Aggiorna sistema
sudo apt update && sudo apt upgrade -y

# Installa dipendenze
sudo apt install python3-pip python3-venv nginx postgresql postgresql-contrib -y
```

#### B. Configura PostgreSQL

```bash
sudo -u postgres psql

CREATE DATABASE perpaw_db;
CREATE USER perpaw_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE perpaw_db TO perpaw_user;
\q
```

#### C. Setup Progetto

```bash
# Clona repository
git clone <your-repo>
cd perpaw_ecommerce

# Crea virtual environment
python3 -m venv venv
source venv/bin/activate

# Installa dipendenze
pip install -r requirements.txt
pip install gunicorn

# Configura .env
cp .env.example .env
nano .env  # Modifica con i valori corretti

# Esegui migrazioni
python manage.py migrate
python manage.py collectstatic
python manage.py createsuperuser
```

#### D. Configura Gunicorn

Crea `/etc/systemd/system/perpaw.service`:

```ini
[Unit]
Description=Gunicorn daemon for Per&Paw
After=network.target

[Service]
User=your-user
Group=www-data
WorkingDirectory=/path/to/perpaw_ecommerce
ExecStart=/path/to/perpaw_ecommerce/venv/bin/gunicorn \
          --workers 3 \
          --bind unix:/path/to/perpaw_ecommerce/perpaw.sock \
          perpaw.wsgi:application

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl start perpaw
sudo systemctl enable perpaw
```

#### E. Configura Nginx

Crea `/etc/nginx/sites-available/perpaw`:

```nginx
server {
    listen 80;
    server_name your-domain.com www.your-domain.com;

    location = /favicon.ico { access_log off; log_not_found off; }
    
    location /static/ {
        root /path/to/perpaw_ecommerce;
    }
    
    location /media/ {
        root /path/to/perpaw_ecommerce;
    }

    location / {
        include proxy_params;
        proxy_pass http://unix:/path/to/perpaw_ecommerce/perpaw.sock;
    }
}
```

```bash
sudo ln -s /etc/nginx/sites-available/perpaw /etc/nginx/sites-enabled
sudo nginx -t
sudo systemctl restart nginx
```

#### F. Configura HTTPS con Let's Encrypt

```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d your-domain.com -d www.your-domain.com
```

---

## Checklist Pre-Produzione

### ⚙️ Settings

- [ ] `DEBUG = False`
- [ ] `SECRET_KEY` sicura (genera nuova)
- [ ] `ALLOWED_HOSTS` configurato correttamente
- [ ] Database PostgreSQL configurato
- [ ] Whitenoise per static files
- [ ] Security settings attivate (in settings.py)

### 🔐 Sicurezza

- [ ] HTTPS configurato
- [ ] CSRF protection attivo
- [ ] SQL Injection protection (ORM)
- [ ] XSS protection attiva
- [ ] Password hashing sicuro
- [ ] File .env non committato

### 💳 Pagamenti

- [ ] Chiavi Stripe di PRODUZIONE (non test)
- [ ] Chiavi PayPal di PRODUZIONE
- [ ] Webhook configurati correttamente
- [ ] `PAYPAL_MODE = live`
- [ ] Test completi effettuati

### 📧 Email

- [ ] SMTP configurato per email reali
- [ ] Email ordini funzionanti
- [ ] Email reset password funzionante

### 📦 Media Files

- [ ] Storage configurato (S3 o equivalente)
- [ ] Upload immagini funzionante
- [ ] Backup media files configurato

### 🔍 Monitoring

- [ ] Log configurati
- [ ] Error tracking (Sentry consigliato)
- [ ] Backup database automatici
- [ ] Monitoring uptime

---

## Webhook Configuration

### Stripe Webhook

1. Vai su Stripe Dashboard > Developers > Webhooks
2. Aggiungi endpoint: `https://your-domain.com/payments/stripe/webhook/`
3. Seleziona eventi:
   - `payment_intent.succeeded`
   - `payment_intent.payment_failed`
4. Copia Webhook Secret in `.env`

### PayPal Webhook (Opzionale)

1. PayPal Dashboard > Apps & Credentials
2. Seleziona la tua app
3. Aggiungi Webhook: `https://your-domain.com/payments/paypal/webhook/`
4. Seleziona eventi necessari

---

## Backup e Manutenzione

### Backup Database

```bash
# PostgreSQL
pg_dump perpaw_db > backup_$(date +%Y%m%d).sql

# Restore
psql perpaw_db < backup_20260215.sql
```

### Aggiornamenti

```bash
git pull origin main
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
sudo systemctl restart perpaw
```

---

## Troubleshooting

### Static Files non caricati
```bash
python manage.py collectstatic --noinput
# Verifica STATIC_ROOT in settings.py
```

### Database Error
```bash
# Verifica connessione database
python manage.py dbshell
# Esegui migrazioni
python manage.py migrate
```

### 500 Error
```bash
# Attiva debug temporaneamente
DEBUG=True python manage.py runserver
# Controlla log
sudo journalctl -u perpaw -n 50
```

---

## Supporto

Per problemi specifici alla piattaforma:
- Railway: https://docs.railway.app
- PythonAnywhere: https://help.pythonanywhere.com
- Render: https://render.com/docs
- DigitalOcean: https://www.digitalocean.com/community/tutorials

---

✨ Buon deployment!
