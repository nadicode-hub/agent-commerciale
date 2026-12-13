---
name: export-e-traduzione
description: "Redazione e traduzione di email commerciali, offerte, condizioni e risposte tecniche per clienti esteri (inglese, tedesco, francese, spagnolo) con controllo incrociato di cifre, unità di misura, Incoterms e termini di pagamento a partire dalla Conoscenza viva e dai documenti nel Brain. Da usare quando un cliente scrive in lingua estera o serve un'offerta per l'export."
license: Proprietary
metadata:
  hermes:
    tags: [Vendite, Export, Traduzione, Lingue, Incoterms]
    related_skills: [auto-rilevamento-commerciale, preventivi, richieste-in-arrivo, schede-e-presentazioni, riferimento-commerciale-e-incoterms]
---

# Comunicazione e offerte per l'export

Molte PMI italiane vendono in Germania, Francia, Svizzera, Regno Unito e resto
del mondo. Una traduzione imprecisa su una clausola di consegna o su un'unità di
misura può costare l'intero margine dell'ordine.

## Procedura

1. **Identifica lingua e registro** del cliente (formale in tedesco *Sie*,
   francese *vous*, inglese B2B chiaro e diretto).
2. **Traduci con lessico tecnico di settore:** consulta la Conoscenza viva con
   `company_brain_knowledge` (chiamata diretta), i
   documenti nel Brain (`company_documents_search` via `tool_call`) e
   `riferimento-commerciale-e-incoterms` per recuperare glossari aziendali,
   cataloghi, offerte già approvate in quella lingua e regole di resa/export.
3. **Controllo incrociato obbligatorio (back-check):** prima di consegnare la
   bozza, verifica punto per punto contro l'originale italiano:
   - codici articolo, quantità, prezzi unitari, sconti, valuta e totali
     (controllati via `scripts/controlla_preventivo.py`);
   - unità di misura (mm/cm/m, kg/t, l/h, V/Hz o altre unità del settore);
   - resa e Incoterms ICC vigenti (es. `FCA`, `DAP`, `CIF` con luogo nominato
     esatto) mai modificati o omessi, segnalando rischi di `EXW` extra-UE o
     `DDP`;
   - regime IVA ed export verificato live e coordinato con **Amministrazione** e
     spedizioniere (cessione intracomunitaria con verifica P.IVA su VIES e prova
     trasporto, esportazione extra-UE con MRN/visto uscire, origine
     preferenziale o certificati richiesti con **ISO e Certificazioni**);
   - tempi di consegna (verificati con **Operazioni e Logistica**), validità
     offerta, foro competente e condizioni di pagamento.
4. **Consegna:** salva la bozza in `commerciale/bozze/` e mostra al commerciale
   sia il testo pronto in lingua estera sia un riepilogo di 3 righe in italiano
   di cosa contiene e di eventuali punti da confermare (per esempio Incoterm,
   verifica VIES o validità) prima dell'invio.
