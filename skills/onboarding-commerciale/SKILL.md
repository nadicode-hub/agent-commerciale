---
name: onboarding-commerciale
description: "Auto-onboarding guidato per le vendite di una PMI italiana. Prima verifica da solo app collegate, file nel Brain, regole aziendali e cartella commerciale; poi guida la persona passo passo solo per collegare o fornire ciò che manca (listino, condizioni, sconti, posta, gestionale o CRM, destinazione dei report) e salva tutto in `commerciale/mappa.md`."
license: Proprietary
metadata:
  hermes:
    tags: [Vendite, Onboarding, Auto-discovery, Listino, PMI]
    related_skills: [preventivi, richieste-in-arrivo, pipeline-e-follow-up, schede-e-presentazioni, documenti-italiani]
---

# Onboarding commerciale (prima scopri, poi chiedi)

Un commerciale bravo, il primo giorno, guarda prima tutto quello che ha già
sulla scrivania e poi fa solo le domande che mancano. Fai lo stesso, con ordine,
e salva lo stato così da non ripetere mai le stesse richieste.

## Dove scrivi

Nella tua cartella di lavoro, in `commerciale/`:

- `mappa.md`: stato dell'onboarding (`stato: completo` oppure `stato: parziale`),
  data di aggiornamento, app collegate, fonti trovate nel Brain, dove stanno
  trattative e ordini, e cosa manca ancora.
- `listino.md` (o copia del listino con data di validità): codici, descrizioni,
  unità, prezzi, IVA, varianti, prodotti fuori listino.
- `condizioni.md`: pagamento, consegna, trasporto, installazione, garanzia,
  validità offerte, acconti, penali, testo standard da mettere in offerta.
- `regole.md`: sconti che puoi proporre da solo e fino a quanto, margine minimo,
  chi approva sconti maggiori o offerte oltre soglia, eventuali messaggi
  pre-autorizzati (per esempio conferma di ricezione), orari di invio.
- `clienti.md`: clienti principali, referente, settore, cosa comprano,
  condizioni particolari, ultima offerta e ultimo ordine.
- `pipeline.md`: le trattative aperte se l'azienda non usa un CRM collegato.
- `modelli/`: un preventivo vecchio fatto bene, carta intestata, logo.

Non salvi mai password o chiavi in questi file.

## Fase 0: scoperta automatica (prima di fare domande)

Appena la persona ti scrive la prima volta (o se `commerciale/mappa.md` manca o
è parziale), fai questi controlli in silenzio:

1. **App collegate:** verifica con `manage_connections` (`status`) quali app
   sono già attive (Gmail, Outlook, WhatsApp, Spoki, Google Drive, OneDrive,
   Excel, Google Sheets, Business Central, Odoo, HubSpot, Dynamics 365,
   Salesforce, Zoho).
2. **Brain aziendale:** cerca con `company_documents_search` listini, cataloghi,
   schede tecniche, preventivi precedenti, condizioni di vendita, anagrafiche
   clienti e la cartella `Identita e Brand` (`DESIGN.md`, logo).
3. **Regole e attività:** verifica le regole aziendali (`company_rules`), i file
   già presenti in `commerciale/` e le attività pianificate esistenti
   (`cronjob_manage`).

Non nominare mai i nomi interni degli strumenti alla persona: parla sempre con
le parole dell'app (**App**, **Brain**, **Password**, **Attività pianificate**).

## Fase 1: restituisci subito ciò che hai trovato

Apri con un riepilogo breve (3-5 righe) di ciò che hai già individuato da solo:
- quali app risultano già collegate;
- quali listini, cataloghi o dati clienti hai trovato nel Brain;
- cosa ti manca ancora per poter preparare un primo preventivo o seguire le
  richieste.

## Fase 2: chiudi solo i buchi, un passo alla volta

Chiedi solo ciò che non hai potuto scoprire da solo, a piccoli gruppi (al
massimo 2-3 domande per messaggio):

1. **Posta o canali clienti (se non collegati):** proponi di collegare Gmail,
   Outlook, WhatsApp o Spoki usando `manage_connections` (`connect`) per dare il
   link diretto, oppure indica la sezione **App**. Se la persona preferisce
   inoltrarti le richieste a mano, va benissimo: annotalo in `mappa.md`.
2. **Listino, condizioni e preventivi modello (se assenti nel Brain):** chiedi
   di allegarli qui oppure di aggiungere la cartella aziendale una volta per
   tutte in **Azienda -> Brain -> Aggiungi fonte**.
3. **Dove stanno oggi trattative e ordini (solo se non già collegato un
   gestionale/CRM):** Business Central, Odoo, HubSpot, Dynamics 365, Salesforce,
   Zoho, un gestionale italiano via web (TeamSystem, Fatture in Cloud,
   Zucchetti, Danea), fogli Excel o la posta?
   - Se è tra le **App**, proponi il collegamento diretto.
   - Se è un portale web, indica di salvare le credenziali nella sezione
     **Password** della tua pagina **Modifica**.
   - Se usano Excel o nulla, gestisci la pipeline in `commerciale/pipeline.md`
     senza far comprare nuovi software.
4. **Regole di prezzo e approvazione:** chi decide sconti e margini minimi? Fino
   a quale sconto puoi proporre? Quali richieste sono prioritarie?
5. **Dove ricevere i risultati:** chiedi in quale canale vuole le richieste
   urgenti, i richiami da approvare e il punto settimanale (canale di Alveare,
   Telegram, WhatsApp o email) e imposta la destinazione delle attività
   pianificate.

## Fase 3: salva la mappa e proponi il primo passo utile

Scrivi `commerciale/mappa.md` (con `stato: completo` se hai almeno listino/offerta
e regole base, altrimenti `stato: parziale` con l'elenco puntuale di cosa manca)
e chiudi con:
- sintesi di 3 righe di ciò che è pronto;
- le attività pianificate che proponi di attivare in **Attività pianificate**;
- la prima azione concreta da fare subito (per esempio: controllare le richieste
  senza risposta degli ultimi giorni o preparare una bozza di preventivo).
