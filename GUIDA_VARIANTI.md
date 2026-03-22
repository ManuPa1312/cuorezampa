# 🎨 GUIDA SISTEMA VARIANTI - CuoreZampa

## ✨ NUOVA FUNZIONALITÀ: Taglie e Colori

Ora puoi aggiungere **taglie** e **colori** ai tuoi prodotti!

---

## 📋 COME USARE LE VARIANTI

### 1️⃣  **Nell'Admin Panel**

#### Passo 1: Abilita le Varianti
1. Vai su **Admin** → **Prodotti**
2. Modifica un prodotto (o creane uno nuovo)
3. Nella sezione **"Opzioni Varianti"**:
   - ✅ Spunta **"Ha Taglie"** se vuoi aggiungere taglie
   - ✅ Spunta **"Ha Colori"** se vuoi aggiungere colori
4. **Salva** il prodotto

#### Passo 2: Aggiungi Taglie (se abilitate)
1. Scorri in basso alla sezione **"Taglie Disponibili"**
2. Click su **"Aggiungi altra Taglia Prodotto"**
3. Seleziona:
   - **Taglia**: XXS, XS, S, M, L, XL, XXL
   - **Scorta**: Quanti pezzi hai per questa taglia
   - **Disponibile**: ✅ (attiva)
4. Ripeti per ogni taglia
5. **Salva** il prodotto

#### Passo 3: Aggiungi Colori (se abilitati)
1. Scorri in basso alla sezione **"Colori Disponibili"**
2. Click su **"Aggiungi altro Colore Prodotto"**
3. Seleziona:
   - **Colore**: Nero, Bianco, Rosso, Blu, etc.
   - **Scorta**: Quanti pezzi hai per questo colore
   - **Disponibile**: ✅ (attiva)
4. Il codice colore hex viene assegnato automaticamente!
5. Ripeti per ogni colore
6. **Salva** il prodotto

---

### 2️⃣  **Nel Front-End (Pagina Prodotto)**

Quando il cliente visita un prodotto con varianti:

#### Se ha Taglie:
```
┌─────────────────────────────┐
│ 🔹 Seleziona Taglia         │
│                              │
│ [XS]  [S]  [M]  [L]  [XL]   │
│  5     10   15   8    3      │
│ disp. disp. disp. disp. disp │
└─────────────────────────────┘
```

#### Se ha Colori:
```
┌─────────────────────────────┐
│ 🎨 Seleziona Colore         │
│                              │
│ [⚫ Nero]  [⚪ Bianco]       │
│   12 disp    8 disp          │
│                              │
│ [🔴 Rosso] [🔵 Blu]         │
│   5 disp     10 disp         │
└─────────────────────────────┘
```

Il cliente **deve** selezionare taglia e/o colore prima di aggiungere al carrello!

---

### 3️⃣  **Nel Carrello**

Le varianti selezionate vengono mostrate come badge:

```
┌───────────────────────────────────────┐
│ Collare Premium                       │
│ [Taglia: M]  [Colore: Rosso]         │
│ €29.99                                │
└───────────────────────────────────────┘
```

---

### 4️⃣  **Negli Ordini (Admin)**

Quando visualizzi un ordine nell'admin, vedi:

```
Prodotto: Collare Premium
Taglia: M
Colore: Rosso
Quantità: 2
Prezzo: €29.99
```

Tutto salvato e tracciato!

---

## 🎨 TAGLIE DISPONIBILI

- **XXS** - Extra Extra Small
- **XS** - Extra Small
- **S** - Small
- **M** - Medium
- **L** - Large
- **XL** - Extra Large
- **XXL** - Extra Extra Large

---

## 🌈 COLORI DISPONIBILI

Colori con codice hex automatico:

| Colore    | Hex Code | Anteprima |
|-----------|----------|-----------|
| Nero      | #000000  | ⚫       |
| Bianco    | #FFFFFF  | ⚪       |
| Rosso     | #FF0000  | 🔴       |
| Blu       | #0000FF  | 🔵       |
| Verde     | #008000  | 🟢       |
| Giallo    | #FFFF00  | 🟡       |
| Rosa      | #FFC0CB  | 🌸       |
| Viola     | #800080  | 🟣       |
| Arancione | #FFA500  | 🟠       |
| Grigio    | #808080  | ⚫       |
| Marrone   | #8B4513  | 🟤       |
| Beige     | #F5F5DC  | 🟤       |
| Oro       | #FFD700  | 🟡       |
| Argento   | #C0C0C0  | ⚪       |

---

## ⚙️ GESTIONE STOCK VARIANTI

### Stock Principale vs Stock Varianti

**IMPORTANTE**: Se un prodotto ha varianti:
- Lo **stock principale** del prodotto diventa riferimento
- Lo **stock per variante** è quello effettivo vendibile

**Esempio:**
```
Prodotto: Collare Premium
Stock principale: 50 pezzi

Varianti:
- Taglia S, Colore Rosso: 10 pezzi
- Taglia M, Colore Blu: 15 pezzi
- Taglia L, Colore Nero: 25 pezzi

Totale: 50 pezzi distribuiti nelle varianti
```

---

## 🚀 DOPO LE MODIFICHE

### 1. Applica le Migrazioni

```bash
python manage.py makemigrations
python manage.py migrate
```

### 2. Crea Varianti per Prodotti Esistenti

1. Vai nell'admin
2. Per ogni prodotto che vuoi con varianti:
   - ✅ Abilita "Ha Taglie" e/o "Ha Colori"
   - Salva
   - Aggiungi taglie/colori
   - Salva di nuovo

### 3. Testa

1. Vai sul sito
2. Visita un prodotto con varianti
3. Seleziona taglia/colore
4. Aggiungi al carrello
5. Verifica nel carrello che appaiano le varianti

---

## 💡 CASI D'USO

### Prodotto SOLO con Taglie
**Es: Pettorina regolabile**
- ✅ Ha Taglie: Sì
- ❌ Ha Colori: No
- Taglie: XS, S, M, L, XL

### Prodotto SOLO con Colori
**Es: Cuscino**
- ❌ Ha Taglie: No
- ✅ Ha Colori: Sì
- Colori: Beige, Grigio, Rosa

### Prodotto con ENTRAMBI
**Es: Collare personalizzato**
- ✅ Ha Taglie: Sì
- ✅ Ha Colori: Sì
- Taglie: S, M, L
- Colori: Nero, Rosso, Blu

### Prodotto SENZA Varianti
**Es: Ciotola unica**
- ❌ Ha Taglie: No
- ❌ Ha Colori: No
- Solo stock normale

---

## 🎨 STYLE FRONTEND

I selettori di varianti mantengono lo stile **CuoreZampa**:

### Taglia:
- Bottoni beige/oro
- Icona ruler 📏
- Stock visibile sotto ogni taglia

### Colore:
- Bottoni con pallino colorato
- Icona palette 🎨
- Codice hex visualizzato
- Stock visibile

### Responsive:
- Mobile: Stack verticale
- Tablet/Desktop: Griglia orizzontale

---

## 📊 REPORT ADMIN

Nella lista prodotti vedi:
```
Nome              | Varianti
Collare Premium   | Taglie (5), Colori (3)
Guinzaglio       | -
Pettorina        | Taglie (7)
```

---

## 🆘 FAQ

**Q: Posso avere lo stesso prodotto con e senza varianti?**
A: Sì! Disabilita semplicemente le varianti per alcuni prodotti.

**Q: Cosa succede se finisce una taglia?**
A: Quella taglia non sarà più selezionabile. Le altre restano visibili.

**Q: Posso aggiungere nuovi colori in futuro?**
A: Sì, modifica semplicemente `ProductColor.COLOR_CHOICES` in `shop/models.py`

**Q: Il prezzo cambia per variante?**
A: No, il prezzo è unico per prodotto. Per prezzi diversi crea prodotti separati.

---

## ✅ CHECKLIST SETUP

- [ ] Applicato migrazioni
- [ ] Abilitato varianti su alcuni prodotti
- [ ] Aggiunto almeno 3 taglie a un prodotto
- [ ] Aggiunto almeno 2 colori a un prodotto
- [ ] Testato acquisto con varianti
- [ ] Verificato carrello mostra varianti
- [ ] Controllato ordine admin mostra varianti

---

**Sistema Varianti pronto! 🎨✨**
*Rendi unici i tuoi prodotti con taglie e colori personalizzabili*
