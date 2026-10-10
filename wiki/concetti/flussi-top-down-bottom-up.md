---
tipo: concetto
importanza_esame: media
prerequisiti: ["livelli-di-astrazione"]
fonti_pdf: ["Lez002-TecnicheDiProgetto.pdf#page=14", "Lez002-TecnicheDiProgetto.pdf#page=17"]
---

# Flussi top-down e bottom-up

## Definizione

> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=14]]

- Il flusso dalle specifiche al layout è **top-down**.
- **Spesso non basta.** Le prestazioni si valutano con precisione **solo a livello layout**, quindi non si può essere sicuri che una certa descrizione RTL porti a un circuito che rispetta potenza, area e velocità.
- Se le specifiche non sono rispettate si migliora il progetto **in verso bottom-up**: si risale a un livello superiore e si ridiscende.

## Spiegazione

> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=15]] – [[Lez002-TecnicheDiProgetto.pdf#page=17]]

| Si risale a… | Cosa si può fare | Sforzo | Miglioramento |
|---|---|---|---|
| **Layout** | ottimizzare piazzamento e collegamento per **ridurre i parassiti** | ridotto | limitato |
| **Gate** | cambiare la **struttura dei circuiti aritmetici** o i **vincoli di sintesi** | maggiore: serve **un nuovo layout** | più significativo |
| **RTL** | ridurre la potenza con **parallelismo**, o **disabilitando i blocchi** inutili in certe modalità | molto elevato: si ripassa per più livelli | molto significativo |

![[lez002-progetto-p17-bottom-up-rtl.png]]
*Figura di p.17: il ritorno fino al livello RTL. Le pp. 15 e 16 mostrano i ritorni al layout e al gate.*

> 🎯 Esame: perché il solo top-down non basta; i tre ritorni bottom-up con sforzo e guadagno.

## Connessioni

- [[livelli-di-astrazione]], [[flusso-di-progetto-semicustom]] (le iterazioni di chiusura del timing)

## Fonti

- [[tecniche-di-progetto-vlsi]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta_
