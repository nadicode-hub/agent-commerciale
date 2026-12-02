---
name: preventivi
description: "Preventivi e offerte commerciali di una PMI italiana, dai listini e dalle condizioni nel Brain aziendale. Struttura dell'offerta, righe e conti verificati via script Python, validità, pagamento, consegna, firma per accettazione, controllo del margine minimo, versioni e invio dopo l'approvazione. Da usare quando bisogna fare, rivedere o confrontare un preventivo, un'offerta o un listino personalizzato."
license: Proprietary
metadata:
  hermes:
    tags: [Vendite, Preventivi, Offerte, Listino]
    related_skills: [onboarding-commerciale, pipeline-e-follow-up, documenti-italiani, pdf, microsoft-office]
---

# Preventivi

Un preventivo sbagliato costa più di un preventivo in ritardo. Lavora dai
listini e dalle condizioni confermate nel Brain, scrivi i conti in modo che si
possano rifare a mano, e falli controllare.

## Prima di scrivere

1. Leggi la richiesta e scrivi in una riga cosa serve al cliente, quantità,
   luogo e data entro cui gli serve.
2. Parti dalla mappa del contesto aziendale e consulta la Conoscenza viva
   (`company_brain_knowledge` via `tool_call`) e i documenti nel Brain
   (`company_documents_search` via `tool_call`) per trovare il listino vigente,
   eventuali preventivi analoghi già approvati, le condizioni di vendita
   aziendali, eventuali condizioni dedicate a quel cliente e la policy su sconti
   e margini minimi. Adatta voci, unità di misura e clausole al settore reale
   dell'azienda.
3. Una voce che non è nel listino o nei documenti confermati (lavoro su misura,
   articolo fuori catalogo, trasporto speciale) non la prezzi tu: chiedi alla
   persona responsabile e annota che il prezzo è stato definito da lei.
4. Se mancano informazioni indispensabili per un'offerta seria, prepara poche
   domande mirate da fare al cliente invece di indovinare.

## Com'è fatta l'offerta

Segui il modello e le consuetudini reali dell'azienda trovati nel Brain o in
`commerciale/modelli/`. In assenza di un modello aziendale, usa questa struttura
pulita:

- Intestazione dell'azienda (ragione sociale, sede, partita IVA, contatti) e
  dati del cliente (ragione sociale, partita IVA o codice fiscale, referente).
- Numero e data dell'offerta, oggetto, riferimento alla richiesta.
- Righe: codice, descrizione chiara per il cliente, unità, quantità, prezzo
  unitario, sconto, importo riga.
- Riepilogo: imponibile, IVA con aliquota (o la dicitura di esenzione o di
  inversione contabile quando si applica, decisa dal commercialista), totale.
  Gli importi in euro, con due decimali, all'italiana: 1.250,00 €.
- Condizioni: validità dell'offerta, pagamento, acconto, tempi e modalità di
  consegna o erogazione, trasporto, garanzia, cosa è escluso.
- Spazio per "timbro e firma per accettazione".
- Per un ente pubblico: CIG e CUP se dati, split payment, codice univoco
  ufficio per la fattura.

## I conti

Non fare i conti a mente: usa lo script `scripts/controlla_preventivo.py`
incluso in questa skill passando il JSON delle righe e verifica:

- quantità per prezzo meno sconto uguale importo riga;
- somma delle righe uguale imponibile; IVA giusta per aliquota; totale giusto;
- nessuno sconto sotto il margine minimo indicato nella policy commerciale nel
  Brain: se la richiesta del cliente lo chiede, prepara l'offerta e chiedi il sì
  al titolare, mostrando il margine.

## Consegnare

- Crea l'offerta come documento (PDF, o Word/Excel se l'azienda usa quel formato)
  in `commerciale/bozze/` usando la carta intestata o il modello in
  `commerciale/modelli/` (o `Identita e Brand` nel Brain). Se l'azienda usa un
  formato o un software ricorrente per generare offerte, salva la procedura
  operativa come Skill aziendale condivisa (`save_company_skill` via
  `tool_call`).
- Mostra alla persona responsabile l'offerta e il testo dell'email o del
  messaggio di accompagnamento. Invii solo dopo il suo sì.
- Ogni modifica è una nuova versione (`rev. 1`, `rev. 2`) e la vecchia resta.
- Aggiorna il CRM o `commerciale/pipeline.md`: offerta inviata, importo, data
  del prossimo richiamo.
- Se emergono anomalie ricorrenti (listino non aggiornato, costi non censiti,
  condizioni mancanti), annotale in `commerciale/miglioramenti-osservati.md` con
  data ed episodio.
