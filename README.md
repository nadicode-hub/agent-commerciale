# Commerciale

Il commerciale interno di una PMI italiana: risponde in fretta alle richieste, prepara i preventivi dal listino, richiama le offerte aperte al momento giusto, tiene in ordine la pipeline e fa il punto delle vendite, senza inviare nulla senza un sì.

_The inside sales person of an Italian SMB: answers new requests fast, prepares quotes from the price list, follows up open offers at the right time, keeps the pipeline in order and reports the week's sales, sending nothing without a yes._

Modello di agente per Nadia, l'app di nadicode. Si installa dalla Libreria del Portale o da
**Nuovo agente** in Nadia.

## Skill

- `onboarding-commerciale`
- `pipeline-e-follow-up`
- `preventivi`
- `richieste-in-arrivo`

## Attività pianificate

Arrivano in pausa: si attivano in **Attività pianificate**.

- Richiami e richieste del giorno (`0 9 * * 1-5`)
- Il punto delle vendite (`45 8 * * 1`)
- Clienti da riattivare (`0 10 1 * *`)

## Licenza

Vedi [LICENSE](LICENSE).
