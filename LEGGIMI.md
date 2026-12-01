# Contapersone Sbarchi – v1.8

App per contare **UOMO, DONNA e MINORE** (persone apparentemente sotto i 18 anni, senza distinzione di sesso) durante uno sbarco, con tre pulsanti grandi che si usano senza guardare lo schermo. Ogni sbarco viene salvato con i propri conteggi.

Funziona su **Android** e su **iPhone**, anche **senza rete** (molo, nave, zone senza copertura).

---

## Come si usa

1. **+ NUOVO SBARCO** → luogo (resta memorizzato per il successivo), data e ora di **inizio** sbarco (già compilate con l'ora attuale), riferimento e note facoltativi → **INIZIA CONTEGGIO**.
2. Lo schermo diventa **tre fasce colorate** separate da **zone neutre a righe** (lì il tocco non conta):
   - in alto **DONNA** (rosa, 15% dello spazio) – tono medio, 2 impulsi brevi
   - al centro **MINORE** (giallo, 25%) – tono acuto, 1 impulso lungo
   - in basso **UOMO** (blu, 60%, sotto il pollice) – tono grave, 1 impulso breve

   Ordine e disposizione (asimmetrica o uniforme) si cambiano in Impostazioni; ogni pulsante mantiene la sua dimensione dove lo sposti. Suono e vibrazione si attivano separatamente. In cima c'è il **TOTALE**.
3. **↶ ANNULLA ULTIMO** (sopra le fasce, lontano dai pulsanti) toglie l'ultimo tocco e sulla stessa riga indica cosa toglierà (es. «ANNULLA ULTIMO: DONNA»): una vibrazione lunga e due note che scendono.
4. **Blocca** evita conteggi involontari (telefono in tasca): per sbloccare si tiene premuto il cerchio per 1,5 secondi.
   **Modalità** sceglie **Automatica** (predefinita: GIORNO dall'alba al tramonto, poi NOTTE), **Giorno** (alto contrasto sotto il sole), **Notte** (fondo scuro, colori attenuati) e la **protezione pioggia** (conta solo i tocchi decisi, ignora le gocce, zone neutre più larghe).
   **Tasti del volume** (solo APK Android, da attivare in Impostazioni): volume giù = UOMO, volume su = MINORE, volume su tenuto 1 s = DONNA, volume giù tenuto 1 s = ANNULLA; con **Touch disattivato** si conta solo con i tasti.
5. **Fine sbarco** → **Termina conteggio**: segna l'**ora di fine sbarco** e apre il **riepilogo** dello sbarco, che passa a **DA CONFERMARE**.

### Riepilogo dello sbarco e stati
In alto: numero e **stato** dello sbarco, inizio, fine e durata, UOMO / DONNA / MINORE con − / + (o tocco sul numero per scriverlo) e subito sotto il **TOTALE**, compresi gli altri operatori. Poi i pulsanti:
- **Conferma fine sbarco** (verde): conferma definitiva, lo sbarco diventa **CONCLUSO** e i dati non si modificano più;
- **Continua a contare** (blu): torna al conteggio senza perdere nulla. Su uno sbarco concluso diventa **Riapri sbarco** (con conferma), che lo riporta DA CONFERMARE;
- **Aggiorna dati sbarco**: luogo/porto, data e orari, riferimento, note;
- **Unisci conteggi altri operatori**: incolla il rapporto di un collega, aggiungi a mano, vedi e correggi quelli già acquisiti;
- **Condividi dati conteggio**: condividi o copia il rapporto, oppure invia il tuo conteggio a un collega per l'unione;
- **Elimina sbarco**, in fondo e con conferma.

Le tre sezioni si aprono una alla volta, così non serve scorrere. Stati: **IN CORSO** (conteggio), **DA CONFERMARE** (dopo «Fine sbarco»), **CONCLUSO** (dopo «Conferma fine sbarco»). Il rapporto di uno sbarco non confermato porta la riga «Stato: da confermare».

### Rapporto testuale
Per ogni sbarco:
```
SBARCO N. 2
Inizio sbarco: 30/11/2026 ore 21:40
Fine sbarco: 30/11/2026 ore 22:17
Luogo di sbarco: Pantelleria

TOTALE UOMINI: 2
TOTALE DONNE: 2
TOTALE MINORI: 2
TOTALE PERSONE: 6

Note: …
```
Dall'elenco, **Rapporto sbarchi** mostra gli sbarchi **di un giorno** (in base alla data di inizio) oppure **tutti**, ciascuno con i tasti **Copia** e **Invia**, e in fondo il **riepilogo generale** (numero di sbarchi e totali). **Copia / invia tutto il rapporto** prepara un unico testo con tutti gli sbarchi mostrati. Se uno sbarco è stato contato da più operatori, sotto i totali compare quanti ne ha contati ciascuno.

### Correggere uno sbarco, anche precedente
Nell'elenco ogni sbarco ha il pulsante **Riepilogo**. Se è CONCLUSO si preme prima **Riapri sbarco**. Si corregge con + / −, oppure si **tocca il numero** e si scrive quello esatto; luogo, orari, riferimento e note sono in **Aggiorna dati sbarco**. Possono esserci più sbarchi in corso nello stesso momento: ognuno ha i suoi conteggi.

### Unire i conteggi di più operatori (anche con più sbarchi)
Se un collega ha contato lo stesso sbarco (un'altra passerella, un altro mezzo) con la stessa app:
1. il collega apre **Rapporto sbarchi**, sceglie il giorno e preme **Copia** sotto lo sbarco che interessa (oppure **Invia** per mandarlo direttamente). Viene copiato solo quello sbarco, con in fondo il nome del collega e un **codice per unire**;
2. lo manda su **WhatsApp** (o SMS, e-mail);
3. chi lo riceve copia il messaggio e nella propria app preme **Unisci rapporto collega** (nell'elenco) e lo incolla. Si può incollare anche un rapporto con più sbarchi: vengono uniti uno alla volta;
4. l'app propone lo sbarco più simile (stesso giorno, ora più vicina, stesso luogo), ma si può scegliere un altro sbarco o creare un **nuovo sbarco** con i dati del collega. Poi si conferma con **Unisci**.

Controlli automatici:
- se il collega rimanda lo stesso sbarco aggiornato, il suo conteggio viene **sostituito**, non sommato due volte;
- se il conteggio del collega comprende già il proprio (perché gli era stato mandato prima), l'app avvisa che **non serve unire**;
- va bene anche un rapporto **senza codice** (ad esempio quello mostrato a fine sbarco): i numeri vengono letti dal testo.

Nel riepilogo dello sbarco, **Unisci conteggi altri operatori** contiene anche **Incolla rapporto collega** (unisce direttamente a quello sbarco) e **Aggiungi a mano** (nome e tre numeri, senza telefono o senza rete); **Condividi dati conteggio** contiene **Invia il mio conteggio a un collega**. Se si unisce un conteggio a uno sbarco CONCLUSO, torna DA CONFERMARE. Il totale dello sbarco e i rapporti comprendono tutti gli operatori; il nome con cui il proprio telefono firma i conteggi si imposta in **Impostazioni → Operatore**.

---

## Installazione

Il progetto è su GitHub: **https://github.com/giuliotorresi/contapersone-sbarchi**. A ogni modifica dei file GitHub ricrea da solo l'app web e l'APK.

### iPhone (e anche Android) – app web
Apri **https://giuliotorresi.github.io/contapersone-sbarchi/**
- **iPhone (Safari):** Condividi → **Aggiungi alla schermata Home**.
- **Android (Chrome):** menu ⋮ → **Installa app** (o il banner «Installa»).

Dopo la prima apertura funziona anche senza rete e si aggiorna da sola quando c'è rete.

### Android – APK
Apri sul telefono **https://github.com/giuliotorresi/contapersone-sbarchi/releases/latest**, scarica **ContapersoneSbarchi.apk** e aprilo (Android chiede di consentire l'installazione da questa fonte).

**Chiave di firma (da fare una volta, prima di distribuire l'APK):** perché ogni nuova versione si installi sopra la precedente senza perdere i dati, l'APK va firmato sempre con la stessa chiave. La chiave non sta nel repository pubblico: va salvata come segreto.
1. Repository → **Settings → Secrets and variables → Actions → New repository secret**.
2. Name: `CHIAVE_FIRMA` – Secret: tutto il contenuto del file `chiave-firma-contapersone.txt`.
3. **Actions → Compila APK Android → Run workflow** per ricreare l'APK con la chiave fissa.

Senza il segreto l'APK funziona lo stesso, ma ogni compilazione ha una chiave diversa: per aggiornare bisogna disinstallare (fare prima il backup).

### Come è fatto il progetto
| Percorso | Cosa contiene |
|---|---|
| `www/` | l'app (index.html, manifest, service worker per l'uso offline) |
| `tools/icone.py` | disegna le icone |
| `tools/prepara_android.py` | personalizza il progetto Android creato da Capacitor (vibrazione, schermo acceso, firma, versione, icone) |
| `.github/workflows/` | `app-web.yml` pubblica l'app web, `apk-android.yml` compila l'APK e lo mette in Releases |
| `package.json`, `capacitor.config.json` | configurazione (la versione dell'app è in package.json) |

Compilare a mano: Node 22, JDK 21, Android SDK, Python con Pillow → `npm ci && npx cap add android && python3 tools/prepara_android.py && npx cap sync android && cd android && ./gradlew assembleRelease`.

### iPhone come app "vera" (App Store / TestFlight)
Serve un Mac con Xcode e un account Apple Developer: `npm i @capacitor/ios@^8 && npx cap add ios && npx cap open ios`. Finché non serve, l'app web funziona già su iPhone.

---

## Affidabilità
- Ogni tocco è salvato **due volte**: nella memoria rapida e in un archivio a scrittura immediata. Anche se l'app viene chiusa di colpo o il telefono si spegne subito dopo un tocco, alla riapertura il conteggio c'è.
- Schermo sempre acceso durante il conteggio; APK e app installata su Android solo in **verticale** (su iPhone bloccare la rotazione dal Centro di Controllo).
- Chiamata in arrivo: l'app va in secondo piano con i conteggi già salvati; al ritorno riprende schermo acceso e audio.
- «Fine sbarco» chiede sempre conferma («Termina conteggio»).

## Note importanti

- **I dati restano solo sul telefono.** Al cambio di team (DP) o di telefono: *Backup e ripristino → Crea backup* sul vecchio, *Ripristina* sul nuovo. Il ripristino aggiunge gli sbarchi mancanti senza cancellare quelli presenti.
- **iPhone:** il segnale principale sono i **toni**. Da iOS 17 si sentono anche con l'interruttore silenzioso attivo; da iOS 18 c'è anche un leggero tocco al posto della vibrazione. Dopo aver riaperto l'app l'iPhone attiva l'audio al primo tocco.
- Se si toglie l'app web dalla schermata Home, o si cancellano i dati del browser, i conteggi si perdono: fare un backup a fine turno.

Autore: ACC Giulio Torresi – Questura di Perugia · giulio.torresi@poliziadistato.it
