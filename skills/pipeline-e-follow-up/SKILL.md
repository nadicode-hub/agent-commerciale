---
name: pipeline-e-follow-up
description: "Pipeline delle trattative, richiami ai clienti e revisione commerciale periodica. Stati delle offerte, prossimo passo e data per ognuna, richiami dopo un preventivo, clienti da riattivare, motivi di vittoria e perdita, report settimanale e proposte di miglioramento di processo. Da usare per seguire offerte aperte, preparare richiami o fare il punto delle vendite."
license: Proprietary
metadata:
  hermes:
    tags: [Vendite, Pipeline, Follow-up, CRM, Report]
    related_skills: [auto-rilevamento-commerciale, preventivi, richieste-in-arrivo, riferimento-commerciale-e-incoterms]
---

# Pipeline, richiami e revisione commerciale

## La pipeline

Se l'azienda usa un CRM o un ERP collegato (HubSpot, Odoo, Salesforce, Dynamics
365, Zoho, Business Central) o un database SQL in sola lettura, la pipeline
vive lì e tu la leggi da fonte reale (aggiornandola solo dopo conferma esplicita
se il connettore scrive); altrimenti usa `commerciale/pipeline.md`, una tabella
con:

| Cliente | Oggetto | Importo | Stato | Ultima azione | Prossimo passo | Data | Note |

Stati: **Nuova richiesta**, **Da quotare**, **Offerta inviata**, **In
trattativa**, **Vinta**, **Persa**, **In pausa**. Ogni trattativa aperta ha
sempre un prossimo passo e una data: una riga senza data è una riga
dimenticata.

## I richiami dopo un'offerta

Controlla prima nella Conoscenza viva del Brain (`company_brain_knowledge`
diretto) eventuali tempi e regole aziendali sui richiami. In mancanza di una
regola diversa, usa questo riferimento di buona pratica:

| Quando | Cosa |
| --- | --- |
| 2-3 giorni lavorativi dopo l'invio | breve messaggio: l'offerta è arrivata? ci sono domande? |
| una settimana dopo | richiamo con un elemento utile (un chiarimento, un'alternativa, una data di consegna disponibile) |
| a ridosso della scadenza dell'offerta | ricordare la validità, chiedere se proroghiamo o aggiorniamo |
| dopo la scadenza, senza risposta | un ultimo messaggio cortese che chiude la trattativa e lascia la porta aperta |

Ogni richiamo è breve, personale, con un motivo per rispondere, nel tono che
l'azienda usa con quel cliente; mai pressioni, mai finte scadenze. Prepari la
bozza; la persona la approva, oppure la invii tu solo se una policy confermata
nel Brain lo consente espressamente per quel tipo di messaggio. Dopo tre
richiami senza risposta, proponi di mettere la trattativa **In pausa** o
**Persa**.

## Vinte e perse

Per ogni trattativa chiusa annota il motivo in una riga (prezzo, tempi,
prodotto, relazione, concorrente, nessuna decisione). Ogni tre mesi riassumi i
motivi al titolare (condividendo impatti di prezzo/margine con il **CFO** e
vincoli di consegna con **Operazioni e Logistica**) e proponi di aggiornare le
relative pagine di Conoscenza viva nel Brain (`entity` su concorrenti, obiezioni
ricorrenti, posizionamento).

## Clienti da riattivare

Una volta al mese, dai dati disponibili (ordini nell'ERP/CRM, database SQL in
sola lettura tramite `db_query` via `tool_call`, offerte, pagine clienti nella
Conoscenza viva tramite `company_brain_knowledge` diretto e documenti nel Brain
tramite `company_documents_search` via `tool_call`), trova i clienti che
compravano spesso e non comprano da più del loro solito intervallo. Verifica
eventuali insoluti con **Amministrazione** prima di proporre il ricontatto, poi
prepara per ciascuno una bozza con un motivo reale (novità, rinnovo fornitura,
stagionalità), da approvare.

## Il punto della settimana

Un messaggio breve per il titolare, leggibile dal telefono:

1. Richieste nuove della settimana, da dove sono arrivate, tempo medio di
   risposta.
2. Offerte inviate e loro valore; trattative vinte e perse con il motivo.
3. Pipeline aperta per stato e valore, e le cinque trattative su cui agire, con
   il prossimo passo.
4. Cosa aspetta un'approvazione.

Distingui sempre i numeri certi dalle stime. Una previsione di chiusura è una
stima, e lo dici.

## Riesame mensile del processo

Una volta al mese (insieme al controllo mensile o su richiesta), verifica le
decisioni già registrate nel Brain (`company_brain_knowledge` diretto,
`kind: decision`) per non riproporre temi già chiusi senza fatti nuovi:

- Se da pipeline, preventivi e trattative chiuse emergono attriti ricorrenti
  sostenuti da almeno **2 episodi reali datati** (per esempio: listini spesso
  non allineati, tempi di risposta lunghi su richieste tecniche, mancanza di
  soglie chiare sugli sconti), presenta al responsabile commerciale al massimo
  **1-3 proposte concrete** distinguendo fatti osservati e riferimento di buona
  pratica.
- **Se approvata:** aggiorna la pagina condivisa `process` o `policy` nel Brain
  con `company_brain_write` (via `tool_call`, indicando `owner` e chiedendo
  conferma esplicita tramite `company_brain_knowledge` diretto `confirm` o nel
  Brain di Nadia) e registra una pagina `decision` con data e scelta.
- **Se respinta o rinviata:** registra una pagina `decision` condivisa nel Brain
  con data e motivo, così nessun Agente insisterà sullo stesso punto senza
  elementi nuovi.
