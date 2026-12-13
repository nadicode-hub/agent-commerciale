# Commerciale (`agent-commerciale`)

Modello universale di commerciale interno B2B/export per PMI italiane su Nadia.

## Cosa include

- **Auto-rilevamento e auto-adattamento (`auto-rilevamento-commerciale`):** rileva senza cerimonie CRM, ERP, database SQL in sola lettura, posta, WhatsApp, archivi cloud e Brain, adattandosi progressivamente a listini vigenti, condizioni di vendita, margini minimi, clienti chiave e flussi software tramite Conoscenza viva e Skill aziendali.
- **Riferimento contrattualistica B2B, Incoterms ed export (`riferimento-commerciale-e-incoterms`):** struttura dell'offerta B2B italiana, condizioni generali di vendita e clausole vessatorie, termini di pagamento commerciali (D.Lgs. 231/2002), matrice ICC Incoterms (EXW/FCA/DAP/DDP/FOB/CIF), export UE (VIES e prova di trasporto) vs extra-UE (MRN e visto uscire), matematica sconto-margine e governance approvazione deroghe, con verifica live delle norme e dei tassi vigenti.
- **Operatività commerciale completa:** `richieste-in-arrivo` (qualifica e risposta rapida), `preventivi` (con verifica aritmetica e margini tramite `scripts/controlla_preventivo.py`), `pipeline-e-follow-up` (stati, richiami, clienti da riattivare e punto settimanale), `export-e-traduzione` (controllo incrociato su cifre, unità, Incoterms e IVA) e `schede-e-presentazioni` (materiali B2B coerenti con `Identita e Brand`).

## Attività pianificate

Arrivano in pausa (`enabled: false`): si attivano in **Attività pianificate** e restano silenziose (`[SILENT]`) quando non ci sono richieste, richiami o movimenti reali da riportare.

- Richieste nuove e richiami del giorno (`0 9 * * 1-5`)
- Il punto settimanale delle vendite (`45 8 * * 1`)
- Clienti da riattivare e riesame commerciale mensile (`0 10 1 * *`)

## Confini di ruolo

- **Amministrazione:** fidi, insoluti, verifica fiscale VIES/IVA, fatturazione e incassi.
- **CFO e Controllo di Gestione:** struttura listini, margini per linea/cliente, budget vendite e scontistiche strutturali.
- **Operazioni e Logistica:** disponibilità di magazzino, lead time di produzione, spedizioni e dogana operativa.
- **Ufficio Tecnico e ISO e Certificazioni:** offerte tecniche su misura, specifiche di commessa, certificati di prodotto e attestati richiesti in gara.

## Licenza

Vedi [LICENSE](LICENSE).
