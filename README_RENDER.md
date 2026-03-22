# 🚀 DEPLOY CUOREZAMPA SU RENDER.COM

Guida completa per deployare CuoreZampa su Render (100% GRATIS!)

---

## ✅ PREREQUISITI

- Account GitHub (già fatto!)
- Repository su GitHub (già fatto!)
- Account Render.com (da creare - 2 minuti)

---

## 📋 DEPLOY IN 3 STEP

### STEP 1: Push su GitHub (2 minuti)

```bash
# 1. Estrai questo ZIP
# 2. Vai nella cartella estratta
cd cuorezampa-main

# 3. Inizializza git (se non già fatto)
git init
git add .
git commit -m "Ready for Render deployment"

# 4. Collega a GitHub
git remote add origin https://github.com/ManuPa1312/cuorezampa.git
git branch -M main
git push -u origin main --force
```

---

### STEP 2: Crea Account Render (2 minuti)

1. Vai su: **https://render.com**
2. Click **"Get Started"**
3. **"Sign up with GitHub"**
4. Autorizza Render

---

### STEP 3: Deploy Automatico con render.yaml (5 minuti)

**OPZIONE A: Deploy Automatico (CONSIGLIATO!)**

1. Dashboard Render → Click **"New +"**
2. Seleziona **"Blueprint"**
3. Connetti repository: `ManuPa1312/cuorezampa`
4. Render legge `render.yaml` e configura tutto automaticamente! 🎉
5. Click **"Apply"**
6. Aspetta 5-10 minuti per il primo deploy

✅ **FATTO!** Il sito è online!

---

**OPZIONE B: Deploy Manuale**

Se l'opzione A non funziona, segui questi step:

#### A) Crea Database PostgreSQL

1. Dashboard → **"New +"** → **"PostgreSQL"**
2. Configurazione:
   ```
   Name: cuorezampa-db
   Database: cuorezampa
   User: cuorezampa
   Region: Frankfurt (EU-Central)
   Plan: Free
   ```
3. **"Create Database"**
4. Aspetta che venga creato
5. **Copia "Internal Database URL"**

#### B) Crea Web Service

1. Dashboard → **"New +"** → **"Web Service"**
2. Connetti repository: `ManuPa1312/cuorezampa`
3. Configurazione:
   ```
   Name: cuorezampa
   Region: Frankfurt
   Branch: main
   Runtime: Python 3
   Build Command: ./build.sh
   Start Command: python manage.py ensuresu && gunicorn perpaw.wsgi:application
   Plan: Free
   ```

4. **Environment Variables:**
   ```
   DATABASE_URL = [incolla Internal Database URL]
   SECRET_KEY = [genera random: django-prod-xyz123abc]
   DEBUG = False
   RENDER = True
   PYTHON_VERSION = 3.12.8
   ```

5. **"Create Web Service"**

---

## 🎉 DOPO IL DEPLOY

### 1. Trova l'URL del Sito

Render ti darà un URL tipo:
```
https://cuorezampa.onrender.com
```

### 2. Test Homepage

Vai su: `https://cuorezampa.onrender.com`

✅ Dovresti vedere la homepage di CuoreZampa!

### 3. Login Admin

Vai su: `https://cuorezampa.onrender.com/admin`

**Credenziali:**
- Username: `admin`
- Password: `Admin2026!`

⚠️ **IMPORTANTE:** Cambia la password dopo il primo login!

Admin → In alto a destra → "Cambia password"

---

## 💡 UPTIMEROBOT (Evita "Sleep")

Render mette il sito in "sleep" dopo 15 minuti di inattività.
Per tenerlo sempre sveglio (GRATIS):

1. Vai su: **https://uptimerobot.com**
2. Sign up gratis
3. **"Add New Monitor"**:
   ```
   Monitor Type: HTTP(s)
   Friendly Name: CuoreZampa
   URL: https://cuorezampa.onrender.com
   Monitoring Interval: 5 minutes
   ```
4. **"Create Monitor"**

✅ Il sito non dormirà mai! 🎉

---

## 🎨 PERSONALIZZAZIONE

### Dominio Personalizzato (cuorezampa.it)

Dopo aver comprato il dominio:

1. Render → Web Service → **"Settings"** → **"Custom Domain"**
2. Aggiungi `cuorezampa.it` e `www.cuorezampa.it`
3. Configura DNS come indicato da Render
4. SSL automatico! ✅

---

## 📊 POPOLA IL DATABASE

### Opzione 1: Manualmente via Admin

1. Login admin
2. Crea 3 categorie (Cani, Gatti, Accessori)
3. Crea 5-10 prodotti con varianti (taglie/colori)

### Opzione 2: Script Automatico

Usa lo script `populate_db.py` incluso:

```bash
# Sulla tua macchina locale
python populate_db.py

# Oppure da Render Console
# Render → Web Service → Shell
python populate_db.py
```

---

## 🆘 TROUBLESHOOTING

### Errore "Bad Request (400)"

**Causa:** ALLOWED_HOSTS non configurato

**Fix:** Verifica che `settings.py` abbia:
```python
if os.environ.get('RENDER'):
    ALLOWED_HOSTS.extend(['.onrender.com'])
```

### Errore "No such table"

**Causa:** Migrazioni non eseguite

**Fix:** Controlla logs Render, dovresti vedere:
```
Running database migrations...
```

Se non c'è, ri-deploya manualmente.

### Errore "CSRF verification failed"

**Causa:** CSRF_TRUSTED_ORIGINS non configurato

**Fix:** Verifica che `settings.py` abbia:
```python
CSRF_TRUSTED_ORIGINS = ['https://*.onrender.com']
```

---

## 📋 CHECKLIST FINALE

```
✅ Repository su GitHub aggiornato
✅ Account Render creato
✅ Database PostgreSQL creato
✅ Web Service deployato
✅ Homepage funziona
✅ Admin login funziona
✅ Password admin cambiata
✅ UptimeRobot configurato
✅ Categorie create
✅ Prodotti con varianti caricati
✅ Dominio personalizzato (opzionale)
```

---

## 💰 COSTI

- **Render Free Plan:** €0/mese ✅
- **PostgreSQL Free:** €0/mese ✅
- **UptimeRobot:** €0/mese ✅
- **Totale:** **€0/mese!** 🎉

---

## 🚀 UPGRADE FUTURO

Se il sito cresce:

**Render Starter ($7/mese):**
- Nessun "sleep"
- 512MB RAM
- Sempre veloce

**Render Standard ($25/mese):**
- 2GB RAM
- Autoscaling
- Professionale

---

## 📞 SUPPORTO

**Problemi?**

1. Controlla i **logs** su Render (Dashboard → Web Service → Logs)
2. Verifica le **environment variables**
3. Ri-deploya: Settings → "Manual Deploy" → "Deploy latest commit"

---

## ✅ TUTTO PRONTO!

Il tuo e-commerce CuoreZampa è **LIVE su Render**! 🎉

**URL:** https://cuorezampa.onrender.com
**Admin:** https://cuorezampa.onrender.com/admin

Buone vendite! 🐾❤️
