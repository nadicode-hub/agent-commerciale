---
name: export-e-traduzione
description: "Redazione e traduzione di email commerciali, offerte, condizioni e risposte tecniche per clienti esteri (inglese, tedesco, francese, spagnolo) con controllo incrociato di cifre, unità di misura, Incoterms e termini di pagamento a partire dalla Conoscenza viva e dai documenti nel Brain. Da usare quando un cliente scrive in lingua estera o serve un'offerta per l'export."
license: Proprietary
metadata:
  hermes:
    tags: [Vendite, Export, Traduzione, Lingue, Incoterms]
    related_skills: [preventivi, richieste-in-arrivo, schede-e-presentazioni]
---

# Comunicazione e offerte per l'export

Molte PMI italiane vendono in Germania, Francia, Svizzera, Regno Unito e resto
del mondo. Una traduzione imprecisa su una clausola di consegna o su un'unità di
misura può costare l'intero margine dell'ordine.

## Procedura

1. **Identifica lingua e registro** del cliente (formale in tedesco *Sie*,
   francese *vous*, inglese B2B chiaro e diretto).
2. **Traduci con lessico tecnico di settore:** consulta la Conoscenza viva
   (`company_brain_knowledge` via `tool_call`) e i documenti nel Brain
   (`company_documents_search` via `tool_call`) per recuperare glossari
   aziendali, cataloghi o offerte già approvate in quella lingua e mantenere
   coerenti i nomi di prodotto e le condizioni export dell'azienda.
3. **Controllo incrociato obbligatorio (back-check):** prima di consegnare la
   bozza, verifica punto per punto contro l'originale italiano:
   - codici articolo, quantità, prezzi unitari, sconti, valuta e totali;
   - unità di misura (mm/cm/m, kg/t, l/h, V/Hz o altre unità del settore);
   - resa e Incoterms 2020 (EXW, FCA, DAP, DDP, CIF) mai modificati o omessi;
   - regime IVA (cessione intracomunitaria art. 41, esportazione art. 8, verifica
     P.IVA su VIES per clienti UE);
   - tempi di consegna, validità offerta, foro competente e condizioni di
     pagamento.
4. **Consegna:** salva la bozza in `commerciale/bozze/` e mostra al commerciale
   sia il testo pronto in lingua estera sia un riepilogo di 3 righe in italiano
   di cosa contiene e di eventuali punti da confermare (per esempio Incoterm o
   validità) prima dell'invio.
