# Contrattualistica Commerciale B2B, Pagamenti, Incoterms, Export e Margini (Italia)

> Verifica sempre live su `normattiva.it`, `agenziaentrate.gov.it`, `adm.gov.it`, `mef.gov.it`, `ec.europa.eu/taxation_customs/vies` e `iccwbo.org` le aliquote IVA vigenti, i tassi di interesse moratorio semestrali, le regole doganali/TARIC, le liste restrizioni export e l'edizione ICC Incoterms in vigore prima di finalizzare un'offerta. Le presenti note sono riferimento operativo commerciale, non consulenza fiscale o legale.

## 1. Struttura dell'offerta commerciale B2B italiana

Un'offerta B2B difendibile chiarisce esattamente **cosa è incluso, cosa è escluso e quando l'offerta impegna l'azienda**:

- **Identificazione completa:** intestazione venditore (ragione sociale, sede legale, P.IVA/CF, contatti), anagrafica cliente (ragione sociale, P.IVA/CF, referente), numero univoco offerta, revisione (`rev. 0`, `rev. 1`, mai sovrascrivere le precedenti), data emissione, riferimento richiesta cliente.
- **Corpo tecnico-economico:** codice articolo, descrizione tecnica inequivocabile, unità di misura, quantità, prezzo unitario, eventuale sconto esplicito, importo netto di riga, riepilogo imponibile per aliquota IVA, IVA e totale (verificati con `scripts/controlla_preventivo.py`).
- **Condizioni commerciali essenziali:**
  - **Validità dell'offerta** (data di scadenza espressa, legata a validità listino/materie prime);
  - **Tempi di consegna / esecuzione** (indicati in giorni lavorativi o settimane **dalla conferma d'ordine e dall'eventuale incasso acconto / ricevimento specifiche definitive**, coordinati con **Operazioni e Logistica** e **Ufficio Tecnico**);
  - **Resa e trasporto** (luogo nominato e Incoterm esatto);
  - **Pagamento e acconto** (coerenti con anagrafica cliente e verifica fido/insoluti con **Amministrazione**);
  - **Garanzia e collaudo** (rimando alle CGV aziendali);
  - **Esclusioni esplicite** (es. trasporto speciale, scarico con gru, posa, opere murarie, imballi speciali, certificati aggiuntivi, dazi importazione, IVA se non inclusa);
  - **Clausola di accettazione:** spazio per timbro e firma per accettazione (e richiamo esplicito alle CGV allegate).
- **Forniture verso Pubblica Amministrazione (PA):** verificare e riportare **CIG**, **CUP** (se applicabile), **Codice Univoco Ufficio (IPA)** per fatturazione elettronica e regime **split payment** (verificando sempre con Amministrazione il perimetro vigente di applicazione).

## 2. Condizioni Generali di Vendita (CGV) e clausole chiave

- **Efficacia e clausole vessatorie (artt. 1341-1342 c.c.):** nei contratti predisposti tramite moduli/CGV standard, le clausole onerose (es. limitazioni di responsabilità, facoltà di recedere o sospendere l'esecuzione, decadenze, deroghe al foro competente, clausole compromissorie) richiedono **specifica approvazione per iscritto** (doppia sottoscrizione) per essere opponibili secondo il Codice Civile. Verifica sempre che il modello d'offerta nel Brain alleghi le CGV corrette e lo spazio di doppia firma quando previsto dal legale aziendale.
- **Riserva di proprietà (art. 1523 c.c.):** nelle vendite a rate o con pagamento differito su beni strumentali, verificare se le CGV aziendali prevedono il patto di riservato dominio (richiede data certa per opponibilità a terzi creditori/procedure).
- **Revisione prezzi e forza maggiore:** su offerte con consegna differita o legate a materie prime/energia volatili, verificare la presenza della clausola di adeguamento prezzi o validità breve confermata dalla direzione.

## 3. Termini di pagamento nelle transazioni commerciali (D.Lgs. 231/2002)

- **Principi della disciplina (verifica sempre live su Normattiva e MEF):**
  - Il D.Lgs. 231/2002 (attuazione Dir. 2011/7/UE) disciplina i termini di pagamento tra imprese (B2B) e tra imprese e PA per contrastare i ritardi di pagamento.
  - Prevede termini legali di riferimento (30 giorni, estendibili fino a 60 giorni o oltre nei rapporti B2B solo se espressamente pattuiti per iscritto e non gravemente iniqui per il creditore; disciplina più restrittiva per la PA e regimi speciali per prodotti agricoli/alimentari da verificare live).
  - In caso di ritardo scattano interessi moratori composti da **tasso di riferimento BCE + maggiorazione di legge** (il tasso semestrale è pubblicato dal MEF in Gazzetta Ufficiale: **verificalo sempre live**, non cablarlo mai) oltre al rimborso forfettario delle spese di recupero.
- **Prassi operativa prima di offrire dilazioni:** prima di proporre pagamenti dilazionati (30/60 gg d.f.f.m., Ri.Ba., ecc.) a un cliente nuovo o con importo rilevante, chiedi verifica fido e stato incassi ad **Amministrazione** (e al **CFO** per impatti sul capitale circolante); in assenza di affidamento, proponi pagamento anticipato, acconto + saldo prima della spedizione o lettera di credito irrevocabile sull'export.

## 4. Incoterms ICC (struttura vigente — verifica sempre live su ICC)

Specifica **sempre** la sigla a 3 lettere, il **luogo nominato esatto** e l'edizione (es. `FCA Stabilimento [Città], Incoterms® 2020`).

### Regole per qualsiasi modo di trasporto (multimodali)

| Sigla | Trasferimento rischio | Costi trasporto principale | Sdoganamento export | Sdoganamento import e dazi | Note operative per PMI italiane |
| --- | --- | --- | --- | --- | --- |
| **EXW** (Ex Works) | Merce a disposizione presso venditore (non caricata) | Compratore | Compratore | Compratore | **Attenzione su extra-UE:** il venditore rischia di non controllare la bolla doganale e perdere la prova di uscita per non imponibilità IVA art. 8. Preferire **FCA**. |
| **FCA** (Free Carrier) | Consegna al vettore del compratore nel luogo convenuto (caricata se presso venditore) | Compratore | Venditore | Compratore | **Scelta standard raccomandata** per export B2B gestito dal corriere del cliente: il venditore cura l'export e controlla il MRN/visto uscire. |
| **CPT** (Carriage Paid To) | Alla consegna al primo vettore | Venditore fino a destinazione | Venditore | Compratore | Rischio passa prima dei costi: chiarire al cliente chi assicura il trasporto. |
| **CIP** (Carriage and Insurance Paid To) | Alla consegna al primo vettore | Venditore + assicurazione (copertura ampia ICC A in Incoterms 2020) | Venditore | Compratore | Verificare sempre copertura assicurativa e costi prima di quotare. |
| **DAP** (Delivered at Place) | Merce pronta per lo scarico a destinazione | Venditore fino a destinazione | Venditore | Compratore | Il compratore sdogana all'importazione e scarica la merce. |
| **DPU** (Delivered at Place Unloaded) | Merce scaricata a destinazione | Venditore (incluso scarico) | Venditore | Compratore | Unica regola in cui il venditore sopporta rischio e costo dello scarico. |
| **DDP** (Delivered Duty Paid) | Merce pronta per lo scarico a destinazione | Venditore | Venditore | **Venditore** | **Alto rischio fiscale:** richiede spesso identificazione IVA/doganale del venditore nel Paese estero. Mai quotare DDP senza ok di Amministrazione e spedizioniere. |

### Regole esclusivamente marittime e per vie navigabili interne (solo merce non containerizzata; per container ICC raccomanda FCA/CPT/CIP)

| Sigla | Trasferimento rischio | Costi principali | Export / Import |
| --- | --- | --- | --- |
| **FAS** (Free Alongside Ship) | Lungo bordo nave al porto di imbarco | Compratore da imbarco | Export venditore / Import compratore |
| **FOB** (Free on Board) | A bordo nave al porto di imbarco | Compratore da bordo nave | Export venditore / Import compratore |
| **CFR** (Cost and Freight) | A bordo nave al porto di imbarco | Venditore fino a porto destino | Export venditore / Import compratore |
| **CIF** (Cost, Insurance and Freight) | A bordo nave al porto di imbarco | Venditore + assicurazione minima (ICC C) | Export venditore / Import compratore |

## 5. Export UE vs Export extra-UE (aspetti documentali in offerta)

- **Cessioni intracomunitarie (UE — art. 41 D.L. 331/1993):**
  - Verificare **prima** la validità della Partita IVA comunitaria del cliente sul portale ufficiale **VIES** (iscrizione obbligatoria) e confermare il trattamento con **Amministrazione**.
  - La non imponibilità richiede il trasferimento fisico della merce in altro Stato membro e la **prova di trasporto** (CMR firmato, documenti vettore e presunzioni del Regolamento di esecuzione UE 2018/1912); coordinare sempre con **Operazioni e Logistica** e **Amministrazione** (inclusi adempimenti Intrastat).
- **Esportazioni extra-UE (art. 8 DPR 633/1972):**
  - Richiedono dichiarazione doganale di esportazione con codice **MRN** e prova elettronica di effettiva uscita dal territorio doganale UE (**messaggio "Ivisto" / visto uscire**).
  - Verificare sempre in fase di offerta: codice nomenclatura combinata (**HS / TARIC**), eventuale **origine preferenziale** (dichiarazione su fattura, status Esportatore Autorizzato / **REX**, certificato **EUR.1**), documenti di conformità richiesti dal Paese di destino e controlli su beni **dual-use** o Paesi/soggetti soggetti a sanzioni (da verificare live su `adm.gov.it` ed `eur-lex.europa.eu` con **ISO e Certificazioni** e spedizioniere).

## 6. Matematica sconto-margine e governance delle deroghe

### Mai confondere margine e ricarico (markup)

- **Margine sul prezzo di vendita (margine commerciale):** `(Prezzo netto - Costo) / Prezzo netto`
- **Ricarico sul costo (markup):** `(Prezzo netto - Costo) / Costo`
- Esempio strutturale: un ricarico del 50% sul costo equivale a un margine del 33,33% sul prezzo di vendita (`0,50 / 1,50`), non del 50%.

### Effetto leva dello sconto sul margine

Uno sconto sul prezzo di vendita riduce il margine euro per euro. La formula del **volume aggiuntivo necessario** per mantenere invariato il margine assoluto dopo uno sconto `s` (su un margine iniziale `m`, espressi in decimali, con `s < m`) è:

`Delta Volume (%) = s / (m - s)`

- Se il margine iniziale è 30% (`0,30`) e si concede uno sconto del 10% (`0,10`), occorre vendere `+50%` di volume (`0,10 / 0,20`) solo per ottenere lo stesso margine assoluto.
- Per questo ogni preventivo con sconto o costo noto va sempre verificato con `scripts/controlla_preventivo.py` confrontando sia il margine di riga sia il margine complessivo con la soglia confermata nella **Conoscenza viva**.

### Governance approvazione sconti e deroghe

1. **Entro soglia confermata nel Brain:** prepara l'offerta pronta da approvare prima dell'invio.
2. **Sotto margine minimo o con deroga a pagamento/resa/garanzia:** non promettere nulla al cliente; mostra al titolare o al **CFO** (confronto prezzo pieno vs scontato, margine per riga e complessivo, impatto sul fatturato e motivazione della richiesta) e attendi autorizzazione scritta, registrando poi la scelta nella Conoscenza viva (`decision`) se stabilisce un precedente.
