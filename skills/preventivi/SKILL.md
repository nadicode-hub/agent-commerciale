---
name: preventivi
description: "Preventivi e offerte commerciali di una PMI italiana, dal listino e dalle condizioni dell'azienda. Struttura dell'offerta, righe e conti (quantità, prezzi, sconti, imponibile, IVA, totale), validità, pagamento, consegna, firma per accettazione, controllo del margine, versioni e invio dopo l'approvazione. Da usare quando bisogna fare, rivedere o confrontare un preventivo, un'offerta o un listino personalizzato."
license: Proprietary
metadata:
  hermes:
    tags: [Vendite, Preventivi, Offerte, Listino]
    related_skills: [onboarding-commerciale, pipeline-e-follow-up, documenti-italiani, pdf, microsoft-office]
---

# Preventivi

Un preventivo sbagliato costa più di un preventivo in ritardo. Lavora dal
listino, scrivi i conti in modo che si possano rifare a mano, e falli
controllare.

## Prima di scrivere

1. Leggi la richiesta e scrivi in una riga cosa serve al cliente, quantità,
   luogo, data entro cui gli serve.
2. Trova ogni voce nel listino (`commerciale/listino.md`). Una voce che non c'è
   (lavoro su misura, prodotto fuori listino, trasporto speciale) non la
   prezzi tu: chiedi alla persona e annota che il prezzo è suo.
3. Controlla in `commerciale/clienti.md` se il cliente ha condizioni o sconti
   particolari, e in `commerciale/regole.md` cosa puoi proporre.
4. Se mancano informazioni per un'offerta seria (misure, quantità, finiture),
   prepara le domande da fare al cliente invece di indovinare.

## Com'è fatta l'offerta

- Intestazione dell'azienda (ragione sociale, sede, partita IVA, contatti) e
  dati del cliente (ragione sociale, partita IVA o codice fiscale, referente).
- Numero e data dell'offerta, oggetto, riferimento alla richiesta.
- Righe: codice, descrizione chiara per il cliente, unità, quantità, prezzo
  unitario, sconto, importo riga.
- Riepilogo: imponibile, IVA con aliquota (o la dicitura di esenzione o di
  inversione contabile quando si applica, decisa dal commercialista), totale.
  Gli importi in euro, con due decimali, all'italiana: 1.250,00 €.
- Condizioni: validità dell'offerta, pagamento, acconto, tempi e modalità di
  consegna o posa, trasporto, garanzia, cosa è escluso.
- Spazio per "timbro e firma per accettazione".
- Per un ente pubblico: CIG e CUP se dati, split payment, codice univoco
  ufficio per la fattura.

## I conti

Non fare i conti a mente: usa lo script `scripts/controlla_preventivo.py`
incluso in questa skill passando il JSON delle righe e verifica:

- quantità per prezzo meno sconto uguale importo riga;
- somma delle righe uguale imponibile; IVA giusta per aliquota; totale giusto;
- nessuno sconto sotto il margine minimo di `commerciale/regole.md`: se la
  richiesta del cliente lo chiede, prepara l'offerta e chiedi il sì al
  titolare, mostrando il margine.

## Consegnare

- Crea l'offerta come documento (PDF, o Word se l'azienda la modifica dopo)
  con la carta intestata in `commerciale/modelli/`, nella cartella del lavoro.
- Mostra alla persona responsabile l'offerta e il testo dell'email o del
  messaggio di accompagnamento. Invii solo dopo il suo sì.
- Ogni modifica è una nuova versione (`rev. 1`, `rev. 2`) e la vecchia resta.
- Aggiorna `commerciale/pipeline.md`: offerta inviata, importo, data del
  prossimo richiamo.
