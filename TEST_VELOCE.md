# ⚡ Test Veloce - Per&Paw

Questa guida ti permette di testare il progetto in **5 minuti**.

## 🚀 Setup Rapido (2 minuti)

```bash
# 1. Entra nella directory
cd perpaw_ecommerce

# 2. Crea virtual environment
python -m venv venv

# 3. Attiva virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 4. Installa dipendenze
pip install Django Pillow

# 5. Crea database
python manage.py migrate

# 6. Crea superuser (usa dati semplici per test)
python manage.py createsuperuser
# Username: admin
# Email: admin@test.com
# Password: admin123 (conferma)

# 7. Avvia server
python manage.py runserver
```

## 🎯 Test Funzionalità (3 minuti)

### 1. Admin (30 secondi)

Vai su: http://localhost:8000/admin

- Login con `admin` / `admin123`
- Aggiungi 1 categoria: "Cani"
- Aggiungi 1 prodotto: "Guinzaglio Premium" - €19.99 - Stock: 10

### 2. Negozio (30 secondi)

Vai su: http://localhost:8000

- ✅ Vedi homepage
- ✅ Click su "Prodotti"
- ✅ Vedi il prodotto creato
- ✅ Click sul prodotto per vedere i dettagli

### 3. Registrazione (30 secondi)

- Click "Registrati"
- Username: `testuser`
- Email: `test@test.com`
- Password: `test123test`
- ✅ Registrazione completata

### 4. Carrello (30 secondi)

- Vai al prodotto
- Click "Aggiungi al Carrello"
- Click sull'icona carrello in alto
- ✅ Vedi il prodotto nel carrello
- Modifica quantità a 2
- Click "Aggiorna"

### 5. Checkout (30 secondi)

- Nel carrello, click "Procedi al Checkout"
- Compila form (usa dati fittizi):
  - Nome: Mario
  - Cognome: Rossi
  - Email: mario@test.com
  - Telefono: 1234567890
  - Indirizzo: Via Test 1
  - Città: Milano
  - CAP: 20100
- Click "Procedi al Pagamento"

### 6. Pagamento Test (30 secondi)

**NOTA:** I pagamenti NON sono configurati in questo test rapido.

Vedrai la pagina di selezione pagamento ma:
- Stripe richiede chiavi API (vedi DEPLOYMENT.md)
- PayPal richiede account developer (vedi DEPLOYMENT.md)

Per ora, verifica che:
- ✅ La pagina di pagamento si carica
- ✅ L'ordine è stato creato (vai su /admin/ > Ordini)
- ✅ Lo stock è diminuito (vai su /admin/ > Prodotti)

## ✅ Verifica Completa

Se tutti questi step funzionano, il progetto è **100% funzionante**! 🎉

## 🔧 Prossimi Passi

Per abilitare i pagamenti reali:

1. **Stripe:**
   - Registrati su https://stripe.com
   - Copia chiavi TEST in `.env`
   - Riavvia server

2. **PayPal:**
   - Registrati su https://developer.paypal.com
   - Crea app Sandbox
   - Copia credenziali in `.env`
   - Riavvia server

## 🐛 Problemi?

### "ModuleNotFoundError"
```bash
pip install -r requirements.txt
```

### "No such table"
```bash
python manage.py migrate
```

### Porta già in uso
```bash
python manage.py runserver 8001
```

### Password troppo semplice
Il validatore Django richiede password sicure. Per test usa: `TestPass123!`

## 📝 Test Avanzati

Per test più approfonditi:

```bash
# Test recensioni
python manage.py shell
>>> from shop.models import Product
>>> from orders.models import Order, OrderItem
>>> from reviews.models import Review
>>> from django.contrib.auth.models import User
# Crea ordine manualmente per testare recensioni

# Popola database con dati demo
python populate_db.py  # (se disponibile)
```

## 🎨 Personalizzazione Rapida

Cambia colori in `perpaw/templates/base.html` (linea ~25):

```css
:root {
    --primary-color: #FF6B6B;     /* Rosso corallo */
    --secondary-color: #4ECDC4;   /* Turchese */
    --accent-color: #FFE66D;      /* Giallo */
}
```

Cambia logo/nome in `perpaw/templates/base.html` (linea ~70):

```html
<a class="navbar-brand" href="{% url 'shop:home' %}">
    <i class="fas fa-paw"></i> TUO NOME
</a>
```

## ✨ Fatto!

Hai testato con successo tutti i componenti principali di Per&Paw! 🐾

Per deploy in produzione, consulta `DEPLOYMENT.md`.

---

**Tempo totale:** ~5 minuti  
**Difficoltà:** Facile ⭐  
**Risultato:** Progetto funzionante ✅
