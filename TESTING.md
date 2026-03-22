# 🧪 Guida Completa al Testing - Per&Paw

## Test Checklist Completa

### ✅ Setup Iniziale

```bash
# 1. Crea virtual environment
python -m venv venv
source venv/bin/activate  # Mac/Linux
# oppure
venv\Scripts\activate  # Windows

# 2. Installa dipendenze
pip install -r requirements.txt

# 3. Esegui migrazioni
python manage.py makemigrations
python manage.py migrate

# 4. Popola database con dati di esempio
python populate_db.py

# 5. Avvia server
python manage.py runserver
```

Vai su: http://localhost:8000

---

## 📋 Test Funzionali

### 1. Test Homepage

- [ ] Homepage carica correttamente
- [ ] Logo e menu visibili
- [ ] Categorie visualizzate
- [ ] Prodotti in evidenza mostrati
- [ ] Footer completo
- [ ] Link funzionanti

**Come testare:**
1. Vai su http://localhost:8000
2. Verifica che tutti gli elementi siano presenti
3. Clicca su vari link per verificare navigazione

---

### 2. Test Autenticazione

#### Registrazione
- [ ] Form registrazione accessibile
- [ ] Validazione campi (email, password)
- [ ] Controllo email duplicata
- [ ] Controllo username duplicato
- [ ] Password requirements (min 8 caratteri)
- [ ] Redirect dopo registrazione
- [ ] Profilo creato automaticamente

**Come testare:**
1. Vai su http://localhost:8000/account/register/
2. Prova a registrare con dati validi
3. Verifica messaggi di errore con dati invalidi
4. Conferma creazione account

#### Login
- [ ] Form login accessibile
- [ ] Login con credenziali corrette
- [ ] Errore con credenziali errate
- [ ] Redirect dopo login
- [ ] Sessione persistente

**Come testare:**
1. Vai su http://localhost:8000/account/login/
2. Prova credenziali: username=testuser, password=test123
3. Verifica redirect alla homepage
4. Verifica nome utente nel menu

#### Password Reset
- [ ] Form reset password funzionante
- [ ] Email inviata (check console)
- [ ] Link reset funzionante
- [ ] Cambio password completato

**Come testare:**
1. Vai su http://localhost:8000/account/password-reset/
2. Inserisci email esistente
3. Check console per link di reset
4. Completa procedura

---

### 3. Test Catalogo Prodotti

#### Lista Prodotti
- [ ] Tutti i prodotti visualizzati
- [ ] Immagini caricate (o placeholder)
- [ ] Prezzi visualizzati correttamente
- [ ] Paginazione funzionante
- [ ] Filtro per categoria
- [ ] Ordinamento (prezzo, nome, data)
- [ ] Badge "Esaurito" se stock = 0

**Come testare:**
1. Vai su http://localhost:8000/prodotti/
2. Verifica visualizzazione prodotti
3. Testa filtri e ordinamenti
4. Naviga tra le pagine

#### Dettaglio Prodotto
- [ ] Pagina prodotto carica
- [ ] Immagine principale visibile
- [ ] Descrizione completa
- [ ] Prezzo e stock mostrati
- [ ] Form aggiungi al carrello presente
- [ ] Recensioni visualizzate
- [ ] Prodotti correlati mostrati

**Come testare:**
1. Clicca su un prodotto qualsiasi
2. Verifica tutti i dettagli
3. Scroll verso il basso per recensioni

#### Ricerca
- [ ] Form ricerca funzionante
- [ ] Risultati pertinenti
- [ ] Messaggio se nessun risultato
- [ ] Paginazione risultati

**Come testare:**
1. Usa barra di ricerca
2. Cerca "guinzaglio"
3. Verifica risultati

---

### 4. Test Carrello

#### Aggiungere Prodotti
- [ ] Pulsante "Aggiungi" funzionante
- [ ] Quantità personalizzabile
- [ ] Messaggio di conferma
- [ ] Badge carrello aggiornato
- [ ] Controllo stock disponibile

**Come testare:**
1. Vai su un prodotto
2. Cambia quantità a 3
3. Clicca "Aggiungi al Carrello"
4. Verifica messaggio successo
5. Check badge carrello (dovrebbe mostrare 3)

#### Gestione Carrello
- [ ] Visualizzazione prodotti nel carrello
- [ ] Prezzi corretti
- [ ] Totale calcolato correttamente
- [ ] Aggiornamento quantità
- [ ] Rimozione prodotto
- [ ] Carrello vuoto mostra messaggio

**Come testare:**
1. Vai su http://localhost:8000/cart/
2. Verifica prodotti aggiunti
3. Modifica quantità
4. Rimuovi un prodotto
5. Verifica totale

---

### 5. Test Checkout e Ordini

#### Processo Checkout
- [ ] Pulsante checkout accessibile solo se loggato
- [ ] Form dati spedizione funzionante
- [ ] Pre-compilazione dati utente
- [ ] Validazione campi obbligatori
- [ ] Riepilogo ordine corretto
- [ ] Creazione ordine

**Come testare:**
1. Con carrello pieno, clicca "Procedi al Checkout"
2. Compila form spedizione
3. Verifica riepilogo
4. Invia ordine

#### Gestione Ordini
- [ ] Ordine creato nel database
- [ ] Stock prodotti aggiornato
- [ ] Ordine visibile in profilo
- [ ] Dettaglio ordine completo
- [ ] Status ordine corretto

**Come testare:**
1. Vai su http://localhost:8000/account/profile/
2. Verifica ordini effettuati
3. Clicca su "Dettagli"
4. Verifica tutte le informazioni

---

### 6. Test Pagamenti

⚠️ **IMPORTANTE**: I test pagamenti usano modalità SANDBOX (nessun addebito reale)

#### Stripe
- [ ] Pagina pagamento Stripe carica
- [ ] Form carta visibile
- [ ] Validazione numero carta
- [ ] Test carta: 4242 4242 4242 4242
- [ ] Pagamento completato
- [ ] Redirect a conferma
- [ ] Status ordine aggiornato

**Come testare:**
1. Completa checkout
2. Seleziona "Paga con Stripe"
3. Usa carta test: 4242 4242 4242 4242
4. Scadenza: qualsiasi futura (es. 12/28)
5. CVC: 123
6. Verifica conferma pagamento

#### PayPal Sandbox
- [ ] Redirect a PayPal funzionante
- [ ] Account sandbox accessibile
- [ ] Pagamento completato
- [ ] Redirect indietro al sito
- [ ] Status ordine aggiornato

**Come testare:**
1. Seleziona "Paga con PayPal"
2. Usa credenziali PayPal Sandbox
3. Completa pagamento su PayPal
4. Verifica redirect

---

### 7. Test Recensioni

#### Creazione Recensioni
- [ ] Pulsante recensione visibile
- [ ] Solo per prodotti acquistati
- [ ] Form recensione completo
- [ ] Validazione rating (1-5)
- [ ] Validazione testo
- [ ] Una recensione per prodotto
- [ ] Status "In moderazione"

**Come testare:**
1. Effettua un ordine completo
2. Vai sul prodotto acquistato
3. Clicca "Scrivi Recensione"
4. Compila form
5. Invia

#### Gestione Recensioni
- [ ] Lista recensioni utente
- [ ] Modifica recensione
- [ ] Eliminazione recensione
- [ ] Moderazione admin

**Come testare:**
1. Vai su http://localhost:8000/reviews/my/
2. Visualizza tue recensioni
3. Testa modifica/eliminazione
4. Accedi all'admin per moderare

---

### 8. Test Admin Panel

- [ ] Login admin funzionante
- [ ] Dashboard completa
- [ ] CRUD Categorie
- [ ] CRUD Prodotti
- [ ] Upload immagini
- [ ] Gestione ordini
- [ ] Cambio status ordini
- [ ] Moderazione recensioni
- [ ] Gestione utenti

**Come testare:**
1. Vai su http://localhost:8000/admin
2. Login: admin / admin123
3. Esplora tutte le sezioni
4. Aggiungi/modifica elementi

---

### 9. Test Sicurezza

#### CSRF Protection
- [ ] Token CSRF in tutti i form
- [ ] Richiesta senza token bloccata

#### XSS Prevention
- [ ] Input con HTML non eseguito
- [ ] Script tag sanitizzati

#### SQL Injection
- [ ] ORM Django previene injection
- [ ] Input speciali gestiti

#### Session Security
- [ ] Timeout sessione
- [ ] Logout pulisce sessione

**Come testare:**
1. Ispeziona form HTML (F12)
2. Verifica presenza input `csrfmiddlewaretoken`
3. Prova a inserire `<script>alert('test')</script>` nei campi
4. Verifica che venga sanitizzato

---

### 10. Test Responsive Design

- [ ] Mobile (320px - 480px)
- [ ] Tablet (768px - 1024px)
- [ ] Desktop (1024px+)
- [ ] Menu hamburger mobile
- [ ] Immagini responsive
- [ ] Layout adattivo

**Come testare:**
1. Apri DevTools (F12)
2. Toggle Device Toolbar
3. Testa varie risoluzioni
4. Verifica layout

---

## 🐛 Bug Testing Checklist

### Carrello
- [ ] Stock negativo bloccato
- [ ] Quantità massima rispettata
- [ ] Prezzi non manipolabili
- [ ] Carrello pulito dopo ordine

### Ordini
- [ ] Stock aggiornato correttamente
- [ ] Ordine salvato anche se pagamento fallisce
- [ ] Dati spedizione obbligatori
- [ ] Totale calcolato server-side

### Pagamenti
- [ ] Doppio pagamento bloccato
- [ ] Timeout gestito
- [ ] Webhook ricevuti
- [ ] Ordini senza pagamento non processati

---

## 📊 Performance Testing

### Load Time
- [ ] Homepage < 2 secondi
- [ ] Lista prodotti < 2 secondi
- [ ] Dettaglio prodotto < 1 secondo

### Database
- [ ] Query ottimizzate (N+1 evitato)
- [ ] Index su campi chiave
- [ ] Paginazione efficiente

### Media Files
- [ ] Immagini ottimizzate
- [ ] Lazy loading implementato
- [ ] CDN per static files

---

## 🔍 Test Automatici

### Unit Tests
```bash
python manage.py test
```

### Coverage
```bash
pip install coverage
coverage run --source='.' manage.py test
coverage report
```

---

## ✅ Test Pre-Produzione

Prima del deploy finale:

- [ ] DEBUG = False testato
- [ ] ALLOWED_HOSTS configurato
- [ ] Database PostgreSQL funzionante
- [ ] Static files serviti correttamente
- [ ] Media files accessibili
- [ ] HTTPS configurato
- [ ] Email SMTP funzionante
- [ ] Backup database testato
- [ ] Webhook Stripe/PayPal attivi
- [ ] Monitoring attivo

---

## 📝 Report Bug

Se trovi bug, annota:
1. **Cosa stavi facendo**
2. **Cosa è successo**
3. **Cosa ti aspettavi**
4. **Come riprodurre**
5. **Screenshot** (se possibile)

---

## 🎯 Obiettivi Test

- ✅ **Funzionalità**: Tutto funziona come previsto
- ✅ **Sicurezza**: Nessuna vulnerabilità critica
- ✅ **UX**: Interfaccia intuitiva e responsive
- ✅ **Performance**: Tempi di caricamento accettabili
- ✅ **Stabilità**: Nessun crash o errore

---

**Happy Testing! 🚀**
