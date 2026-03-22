# ⚡ Quick Start - Per&Paw in 5 Minuti

## 🚀 Setup Velocissimo

### 1️⃣ Preparazione (1 minuto)

```bash
# Entra nella cartella
cd perpaw_ecommerce

# Crea virtual environment
python -m venv venv

# Attiva virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
```

### 2️⃣ Installazione (2 minuti)

```bash
# Installa tutto
pip install -r requirements.txt

# Crea database
python manage.py migrate

# Popola con dati di esempio
python populate_db.py
```

### 3️⃣ Avvio (30 secondi)

```bash
# Avvia il server
python manage.py runserver
```

### 4️⃣ Apri il Browser (10 secondi)

Vai su: **http://localhost:8000**

---

## 🎯 Cosa Puoi Fare Subito

### 👤 Login Admin
- URL: http://localhost:8000/admin
- **Username**: `admin`
- **Password**: `admin123`

Qui puoi:
- ✅ Aggiungere prodotti
- ✅ Caricare immagini
- ✅ Gestire ordini
- ✅ Moderare recensioni

### 🛍️ Testa il Negozio
- URL: http://localhost:8000
- **Username**: `testuser`
- **Password**: `test123`

Prova a:
1. Navigare i prodotti
2. Aggiungere al carrello
3. Fare checkout
4. Pagare con carta test

### 💳 Carta di Test Stripe
```
Numero: 4242 4242 4242 4242
Scadenza: 12/28 (qualsiasi futura)
CVC: 123
```

---

## 📂 Struttura Veloce

```
perpaw_ecommerce/
├── 📖 README.md              ← Documentazione completa
├── 🚀 GUIDA_RAPIDA.md        ← Guida dettagliata
├── 🧪 TESTING.md             ← Come testare tutto
├── 🌐 DEPLOYMENT.md          ← Deploy online
├── 🔧 manage.py              ← Comandi Django
├── 📦 requirements.txt       ← Dipendenze
└── 🐍 populate_db.py         ← Dati di esempio
```

---

## ⚙️ Comandi Utili

```bash
# Crea nuovo admin
python manage.py createsuperuser

# Reset database
python manage.py flush

# Shell interattiva
python manage.py shell

# Controlla errori
python manage.py check
```

---

## 🆘 Problemi Comuni

### "ModuleNotFoundError: No module named 'django'"
```bash
pip install -r requirements.txt
```

### "Table doesn't exist"
```bash
python manage.py migrate
```

### "Port already in use"
```bash
python manage.py runserver 8001
```

---

## 📚 Documentazione Completa

- **README.md** - Panoramica e funzionalità
- **GUIDA_RAPIDA.md** - Setup dettagliato
- **TESTING.md** - Testing completo
- **DEPLOYMENT.md** - Deploy in produzione

---

## 🎨 Personalizzazione Rapida

### Cambiare Nome/Logo
Modifica `perpaw/templates/base.html` linea ~37:
```html
<a class="navbar-brand" href="{% url 'shop:home' %}">
    <i class="fas fa-paw"></i> TUO NOME QUI
</a>
```

### Cambiare Colori
Modifica `perpaw/static/css/style.css` linee 1-6:
```css
:root {
    --primary-color: #FF6B6B;    /* Il tuo colore */
    --secondary-color: #4ECDC4;   /* Il tuo colore */
    --accent-color: #FFE66D;      /* Il tuo colore */
}
```

---

## 🌐 Deploy Veloce su Railway

```bash
# Installa Railway CLI
npm install -g @railway/cli

# Login
railway login

# Deploy
railway init
railway up
```

Fatto! Il sito sarà online in 2 minuti.

---

## ✨ Features Pronte

✅ Catalogo prodotti completo  
✅ Carrello funzionante  
✅ Checkout e ordini  
✅ Pagamenti Stripe + PayPal  
✅ Recensioni con moderazione  
✅ Admin panel completo  
✅ Responsive design  
✅ Sicurezza integrata  

---

## 🎯 Next Steps

1. **Aggiungi prodotti** dall'admin
2. **Carica immagini** belle
3. **Testa tutto** con TESTING.md
4. **Vai online** con DEPLOYMENT.md

---

**Buon divertimento con Per&Paw! 🐾**

*Hai domande? Leggi README.md o GUIDA_RAPIDA.md*
