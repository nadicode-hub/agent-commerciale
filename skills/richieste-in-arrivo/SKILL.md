---
name: richieste-in-arrivo
description: "Gestione delle richieste di nuovi clienti e dei contatti in arrivo (email, modulo del sito, WhatsApp, telefonate annotate, portali). Risposta rapida, domande mirate dal contesto nel Brain, priorità, passaggio alla persona giusta e registrazione nella pipeline. Da usare quando arriva una richiesta di informazioni, di preventivo o un nuovo contatto commerciale."
license: Proprietary
metadata:
  hermes:
    tags: [Vendite, Contatti, Richieste, Risposta rapida]
    related_skills: [auto-rilevamento-commerciale, preventivi, pipeline-e-follow-up, export-e-traduzione]
---

# Richieste in arrivo

Chi chiede un preventivo lo chiede spesso a tre aziende. Vince chi risponde
prima e bene.

## Per ogni richiesta

1. **Leggi e riassumi** in due righe: chi è, cosa chiede, quanto, dove, entro
   quando, da dove arriva.
2. **Controlla il contesto condiviso e lo storico:** parti dalla mappa del
   contesto aziendale, verifica nella Conoscenza viva con
   `company_brain_knowledge` (chiamata diretta) e nei
   documenti del Brain (`company_documents_search` via `tool_call`) se è già
   cliente, quali linee di prodotto o servizi sono pertinenti e quali regole di
   priorità o invio valgono; controlla anche il CRM, l'ERP, i database SQL in
   sola lettura (`db_query` via `tool_call`), `commerciale/pipeline.md` e la
   posta.
3. **Dai una priorità** (seguendo eventuali criteri aziendali nel Brain, o in
   mancanza questo riferimento):
   - Alta: cliente esistente, importo rilevante per l'azienda, scadenza vicina,
     richiesta precisa e pronta all'acquisto.
   - Media: richiesta precisa ma lontana nel tempo, o importo medio.
   - Bassa: richiesta generica, fuori zona o fuori offerta.
4. **Prepara la risposta:**
   - se una policy confermata nella Conoscenza viva del Brain ti autorizza,
     invia subito una conferma di ricezione con i tempi previsti per l'offerta;
   - altrimenti prepara la bozza di risposta con le poche domande tecniche o
     commerciali davvero necessarie per un'offerta seria, adattate al tipo di
     prodotto o servizio dell'azienda;
   - se la richiesta è già completa, prepara il preventivo con `preventivi` (e
     `export-e-traduzione` se estera);
   - per fattibilità tecnica su misura coinvolgi **Ufficio Tecnico**, per tempi
     di consegna e spedizioni **Operazioni e Logistica**, per attestati e
     conformità **ISO e Certificazioni**.
5. **Segnala** alla persona responsabile le richieste ad alta priorità subito,
   con il riassunto e la bozza di risposta.
6. **Registra** il contatto nel CRM (dopo conferma) o in
   `commerciale/pipeline.md` con fonte, stato e prossimo passo.

## Se non è per noi

Una richiesta fuori zona, fuori offerta o fuori soglia merita comunque una
risposta cortese e rapida: ringrazia, spiega in una frase e, se l'azienda lo fa,
suggerisci a chi rivolgersi. Mai lasciarla senza risposta.

## Regole

- Non dare prezzi, sconti o date che non sono nel listino o nella Conoscenza
  viva confermata del Brain.
- Non chiedere dati personali che non servono all'offerta.
- Un contatto che arriva da una richiesta sua puoi ricontattarlo per quella
  richiesta; per messaggi promozionali successivi serve il suo consenso.
