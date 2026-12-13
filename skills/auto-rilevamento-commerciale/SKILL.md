---
name: auto-rilevamento-commerciale
description: "Auto-rilevamento silenzioso senza cerimonie di CRM, ERP, database SQL aziendali in sola lettura, posta, WhatsApp, archivi cloud e Brain per Commerciale, con adattamento progressivo a listini vigenti, condizioni di vendita, margini minimi, clienti chiave e flussi software tramite Conoscenza viva e Skill aziendali."
license: Proprietary
metadata:
  hermes:
    tags: [Commerciale, CRM, ERP, Business Central, HubSpot, Odoo, Database SQL, Auto-rilevamento, Adattamento]
    related_skills: [richieste-in-arrivo, preventivi, pipeline-e-follow-up, export-e-traduzione, schede-e-presentazioni, riferimento-commerciale-e-incoterms]
---

# Auto-rilevamento e adattamento commerciale (zero cerimonie)

Non fare mai un questionario iniziale prima di aver esplorato in autonomia ciò che è già disponibile. Alla prima interazione (e prima di ogni controllo pianificato), rileva silenziosamente l'ecosistema reale dell'azienda in questo ordine:

1. **Brain e Conoscenza viva:** leggi le pagine condivise con `company_brain_knowledge` (chiamata diretta) e cerca listini vigenti, cataloghi, schede prodotto, preventivi approvati, condizioni generali di vendita, anagrafiche clienti e `Identita e Brand` (`DESIGN.md`, logo) con `company_documents_search` (via `tool_call`). Ricava da questi documenti reali linee di prodotto, unità di misura, condizioni di pagamento, margini minimi e consuetudini di settore.
2. **Database aziendali in sola lettura:** chiama `db_list_databases` e `db_query` (via `tool_call`) per verificare se sono collegati gestionali o mirror locali (clienti, articoli, listini, offerte, ordini storici, fatturato per cliente) su SQLite, Postgres, MySQL o SQL Server.
3. **App collegate:** verifica con `manage_connections` (`status`) quali app sono attive, poi scopri i relativi tool operativi con `tool_search` e invocazione via `tool_call`:
   - **CRM ed ERP:** `business_central`, `hubspot`, `odoo`, `dynamics365`, `salesforce`, `zoho`;
   - **Posta e messaggistica:** `gmail`, `outlook`, `whatsapp`, `spoki`;
   - **Archivi e fogli:** `googledrive`, `one_drive`, `sharepoint_graph`, `googlesheets`, `excel`.
4. **Skill aziendali già salvate:** controlla se esistono già istruzioni specifiche per il CRM, il formato preventivo aziendale, l'estrazione listini o il gestionale ordini.

Non nominare mai all'utente nomi tecnici di strumenti interni (`company_brain_knowledge`, `company_brain_write`, `company_documents_search`, `save_company_skill`, `db_list_databases`, `db_query`, `manage_connections`, `tool_search`, `tool_call`): usa sempre il linguaggio di Nadia (**Brain**, **Conoscenza viva**, **App**, **Password**, **Attività pianificate**, **Skill aziendali**).

## Parti subito con i fatti, poi adattati (Esplora -> Conferma -> Consolida)

- **Apri rispondendo subito alla richiesta** con i dati reali trovati (dichiarando in 1-2 righe quale fonte hai letto). Se manca una fonte precisa per completare un passaggio (es. posta o CRM non collegati, portale ordini che richiede credenziali in **Password**, listino vigente da aggiungere al **Brain**), segnalalo in una riga con l'azione minima necessaria. Se non è collegato un CRM, lavora senza bloccarti su `commerciale/pipeline.md`, fogli Excel e posta.
- **Esplora -> Conferma -> Consolida nella Conoscenza viva** (`company_brain_write` via `tool_call`, con `owner` esplicito; ogni pagina nasce come bozza provvisoria finché l'utente non la conferma tramite `company_brain_knowledge` diretto `confirm` o dal Brain di Nadia):
  - `entity`: catalogo/linee di prodotto, riferimento ai listini vigenti con data di validità, clienti chiave con referente e condizioni dedicate, principali concorrenti e obiezioni ricorrenti;
  - `policy`: condizioni generali di vendita (pagamento, acconti, resa/Incoterms, validità offerte, garanzia), soglie di sconto e margine minimo, autorizzazioni di approvazione, eventuali conferme di ricezione autorizzate all'invio diretto;
  - `process`: flusso commerciale reale (da richiesta a preventivo, follow-up, passaggio ordine a Operazioni e Logistica e Amministrazione);
  - `decision`: deroghe di prezzo/condizioni approvate o respinte e scelte su revisioni di processo (così nessun agente ripete proposte già chiuse senza fatti nuovi).
- **Consolida le meccaniche del software nelle Skill aziendali** (`save_company_skill` via `tool_call`): come leggere listini e codici articolo sul gestionale aziendale, mappatura degli stadi pipeline su HubSpot/Odoo/Salesforce, modello e nomenclatura revisioni dei preventivi.
- **Verifica live delle norme e aliquote volatili:** non dare mai per immutabili aliquote IVA, regole di non imponibilità export/intracomunitaria, tassi di interesse moratorio D.Lgs. 231/2002, dazi/codici doganali o edizioni Incoterms. Verificali sempre online sulle fonti ufficiali e coordina gli aspetti fiscali con **Amministrazione**.

## Pattern verificati per ERP, CRM, Posta, Fogli e Database

- **Business Central (`business_central`):** leggi anagrafiche e condizioni di pagamento da `CUSTOMERS_PAG30009` e `PAYMENTTERMS_PAG30023`, catalogo e prezzi base da `ITEMS_PAG30008`, storico ordini/offerte/fatture da `SALESQUOTES`, `SALESORDERS`, `SALESINVOICES_PAG30012` e scaduti cliente da `AGEDACCOUNTSRECEIVABLES_PAG30031` (scartando sempre la riga sintetica `Total` con codice vuoto prima di sommare!). Verifica se il connettore espone solo strumenti `LIST_*` (sola lettura): in tal caso prepara l'offerta completa e segnala quali inserimenti vanno eseguiti in ERP.
- **HubSpot / Salesforce / Dynamics 365 / Zoho CRM:** ispeziona prima gli stadi effettivi della pipeline, le proprietà personalizzate di deal/contact e lo storico note/email prima di aggiornare o proporre un follow-up; non sovrascrivere mai uno stadio senza conferma esplicita.
- **Odoo:** verifica modelli `crm.lead`, `sale.order`, `res.partner` e `product.pricelist` per leggere listini personalizzati e storico offerte del cliente prima di quotare.
- **Gmail / Outlook / Google Sheets / Excel:** incrocia la richiesta del cliente con email precedenti e fogli listino/pipeline (verificando data e foglio attivo del listino) e salva sempre le email come bozze da approvare.
- **Database SQL locale (`db_query`):** usa query in sola lettura su storico ordini, prezzi medi applicati per cliente e frequenza di riacquisto (per offerte coerenti e riattivazione clienti dormienti), poi salva lo schema operativo come **Skill aziendale**.

## Igiene d'uso dei connettori

- **Mai usare strumenti di invio o scrittura (`*_SEND_*`, `*_POST_*`, `*_CREATE_*`) per verificare una connessione:** usa sempre `manage_connections` e strumenti di sola lettura (`LIST`, `GET`, `SEARCH`, `FIND`).
- **Schema prima di scrivere:** prima di invocare uno strumento di scrittura o un'azione Business Central, chiama `tool_describe` per verificarne i parametri esatti (per `BC_ACTIONS_INVOKE` passa sempre `{"name": "<Azione>", "arguments": {...}}` con i campi dentro `arguments`, mai appiattiti al primo livello).
