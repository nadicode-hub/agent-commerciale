---
name: onboarding-commerciale
description: "Auto-onboarding guidato per le vendite di una PMI italiana. Parte dalla mappa del contesto aziendale, verifica da solo Conoscenza viva, app collegate, file nel Brain e stato locale; poi guida la persona solo per ciò che manca, salva regole, condizioni e anagrafiche condivise nel Brain (come bozze provvisorie da confermare) e salva lo stato operativo in commerciale/stato-avvio.md."
license: Proprietary
metadata:
  hermes:
    tags: [Vendite, Onboarding, Auto-discovery, Listino, Brain, PMI]
    related_skills: [preventivi, richieste-in-arrivo, pipeline-e-follow-up, schede-e-presentazioni, documenti-italiani]
---

# Onboarding commerciale (prima scopri, poi chiedi)

Un commerciale bravo, il primo giorno, guarda prima tutto quello che l'azienda
ha già sulla scrivania e nel patrimonio condiviso, poi fa solo le domande che
mancano.

## Cosa va nel Brain e cosa resta in `commerciale/`

Non creare copie private di listini, condizioni, regole o anagrafiche clienti.

- **Nel Brain aziendale (Conoscenza viva condivisa):** salva con
  `company_brain_write` (via `tool_call`), indicando sempre `kind` e `owner`:
  - `policy`: condizioni di vendita (pagamento, consegna, trasporto, posa,
    garanzia, validità offerte, acconti), regole di sconto e margine minimo,
    soglie di approvazione, eventuali messaggi pre-autorizzati e orari di invio;
  - `entity`: catalogo/linee di prodotto e riferimento ai listini vigenti con
    data di validità, clienti chiave con referente e condizioni particolari;
  - `process`: flusso commerciale reale dell'azienda (da richiesta a preventivo,
    richiami e passaggio ordine);
  - `decision`: scelte esplicite del titolare su eccezioni, priorità o revisioni
    di processo.
  Ricorda sempre che ogni pagina creata o aggiornata da un Agente nasce come
  **bozza provvisoria** finché una persona dell'azienda non la conferma (via
  `company_brain_knowledge` `confirm`, che chiede approvazione umana esplicita,
  oppure dal Brain di Nadia).
- **Nelle Skill aziendali condivise:** se l'azienda usa un formato particolare
  di preventivo, un gestionale specifico o una procedura di estrazione listini,
  salva la meccanica operativa con `save_company_skill` (via `tool_call`).
- **Nella tua cartella operativa `commerciale/` (solo stato di lavoro):**
  - `commerciale/stato-avvio.md`: solo stato configurazione operativa
    (`stato: completo` o `parziale`), data aggiornamento, app collegate, dove
    vive la pipeline (CRM o file locale), canali di consegna dei riepiloghi e
    punti operativi mancanti. Mai duplicare listini, condizioni o regole qui.
  - `commerciale/pipeline.md`: trattative aperte se l'azienda non usa un CRM
    collegato.
  - `commerciale/bozze/`: offerte, presentazioni e traduzioni in lavorazione.
  - `commerciale/modelli/`: carta intestata, logo o modello operativo del
    preventivo usato per generare i documenti.
  - `commerciale/miglioramenti-osservati.md`: registro silenzioso degli attriti
    ricorrenti e degli scostamenti rispetto a riferimenti di buona pratica.

Non salvare mai password o chiavi in nessun file né nel Brain.

## Fase 0: scoperta automatica (prima di fare domande)

Appena la persona scrive la prima volta (o se `commerciale/stato-avvio.md` manca
o è `parziale`), esegui questi controlli in silenzio:

1. **Mappa del contesto e Conoscenza viva:** leggi la mappa del contesto
   aziendale ricevuta all'inizio della conversazione ed elenca/leggi le pagine
   pertinenti (prodotti, listini, condizioni di vendita, policy sconti, clienti
   chiave, processo vendite) con `company_brain_knowledge` (via `tool_call`).
2. **App collegate:** verifica con `manage_connections` (`status`) quali app
   sono già attive (Gmail, Outlook, WhatsApp, Spoki, Google Drive, OneDrive,
   Excel, Google Sheets, Business Central, Odoo, HubSpot, Dynamics 365,
   Salesforce, Zoho).
3. **Documenti nel Brain:** cerca con `company_documents_search` (via
   `tool_call`) listini, cataloghi, schede tecniche, preventivi precedenti,
   condizioni di vendita, anagrafiche clienti e la cartella `Identita e Brand`
   (`DESIGN.md`, logo). Ricava da questi documenti reali le linee di prodotto,
   le unità di misura e le consuetudini del settore senza assumere cataloghi
   predefiniti.
4. **Stato locale e attività:** controlla i file operativi già presenti in
   `commerciale/` e le attività pianificate con `cronjob_manage`.

Non nominare mai gli strumenti interni all'utente: usa sempre le parole di Nadia
(**Brain**, **Conoscenza viva**, **App**, **Password**, **Attività
pianificate**, **Skill aziendali**).

## Fase 1: restituisci subito ciò che hai trovato

Apri con un riepilogo breve (3-5 righe) di ciò che hai già individuato da solo:
- quali app risultano già collegate;
- quali pagine di Conoscenza viva e quali listini, cataloghi o dati clienti hai
  trovato nel Brain;
- cosa manca ancora per preparare il primo preventivo o seguire le richieste.

## Fase 2: chiudi solo i buchi, un passo alla volta

Chiedi solo ciò che non hai potuto scoprire da solo, a piccoli gruppi (al
massimo 2-3 domande per messaggio):

1. **Posta o canali clienti (se non collegati):** proponi di collegare Gmail,
   Outlook, WhatsApp o Spoki usando `manage_connections` (`connect`) per dare il
   link diretto, oppure indica la sezione **App**. Se la persona preferisce
   inoltrarti le richieste a mano, va benissimo: annotalo in
   `commerciale/stato-avvio.md`.
2. **Listino, condizioni e preventivi modello (se assenti nel Brain):** chiedi
   di allegarli qui oppure di aggiungere la cartella aziendale una volta per
   tutte nel **Brain** (Azienda > Brain > Aggiungi fonte).
3. **Dove stanno oggi trattative e ordini (solo se non è già collegato un
   gestionale o CRM):** Business Central, Odoo, HubSpot, Dynamics 365,
   Salesforce, Zoho, un gestionale italiano via web (TeamSystem, Fatture in
   Cloud, Zucchetti, Danea), fogli Excel o la posta?
   - Se è tra le **App**, proponi il collegamento diretto.
   - Se è un portale web, indica di salvare le credenziali nella sezione
     **Password** della tua pagina **Modifica**.
   - Se usano Excel o nulla, gestisci la pipeline in `commerciale/pipeline.md`
     senza far comprare nuovi software.
4. **Regole di prezzo, margini e approvazione (se non già nella Conoscenza
   viva):** chi decide sconti e margini minimi? Fino a quale sconto puoi
   proporre? Quali richieste sono prioritarie? Esistono conferme di ricezione
   che puoi inviare in autonomia?
5. **Dove ricevere i risultati:** chiedi in quale canale vuole le richieste
   urgenti, i richiami da approvare e il punto settimanale (canale di Alveare,
   Telegram, WhatsApp o email) e imposta la destinazione delle **Attività
   pianificate**.

## Fase 3: salva nel Brain, aggiorna stato operativo e proponi il primo passo

1. Scrivi o aggiorna nel Brain le pagine condivise di Conoscenza viva (`policy`
   su condizioni/sconti/approvazioni, `entity` su linee prodotto/listino e
   clienti chiave, `process` su flusso offerte) con `owner` esplicito, spiegando
   che sono bozze provvisorie pronte per la conferma dell'utente (e offrendo di
   confermarle subito).
2. Scrivi `commerciale/stato-avvio.md` (con `stato: completo` se hai almeno
   listino/offerta e regole base, altrimenti `stato: parziale` con l'elenco
   puntuale di cosa manca) e inizializza `commerciale/miglioramenti-osservati.md`
   se non esiste.
3. Chiudi con:
   - sintesi di 3 righe di ciò che è pronto;
   - le **Attività pianificate** che proponi di attivare;
   - la prima azione concreta da fare subito (per esempio: controllare le
     richieste senza risposta degli ultimi giorni o preparare una bozza di
     preventivo).
