---
tipo: concetto
importanza_esame: alta
prerequisiti: ["modello-switch-level", "capacita-di-carico"]
fonti_pdf: ["Lez004-Richiami CMOS.pdf#page=14", "Lez004-Richiami CMOS.pdf#page=15"]
---

# Dimensionamento dei dispositivi

## Definizione

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=14]]

- **$L$** si sceglie pari al **minimo** della tecnologia. Ha solo effetti positivi:
  - si riduce la $R$ del driver;
  - si riduce la $C_G$ del fan-out;
  - si riducono le dimensioni.
- **$W$** è il **grado di libertà**, in un compromesso fra resistenza, capacità e dimensioni. Aumentando $W$:
  - la $R$ del driver diminuisce;
  - ma aumentano la $C_G$ offerta al circuito a monte e l'ingombro.

## Spiegazione

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=15]]

Sia $W_o$ la minima $W$ che si vuole usare. Della stessa porta esistono **più versioni**:

| Invertitore | NMOS | PMOS |
|---|---|---|
| 1x | $W_o$ | $2W_o$ |
| 2x | $2W_o$ | $4W_o$ |
| 5x | $5W_o$ | $10W_o$ |

Si sceglie la versione grande per **pilotare carichi elevati**, quella piccola per **offrire poca capacità** alla logica a monte.

![[lez004-cmos-p15-invertitori-1x-2x-5x.png]]
*Figura di p.15: invertitori 1x, 2x e 5x.*

> 🎯 Esame: perché $L$ minima; il compromesso su $W$; le versioni 1x, 2x, 5x.

## Connessioni

- [[modello-switch-level]], [[capacita-di-carico]], [[dimensionamento-porte-complesse]], [[celle-standard]]

## Fonti

- [[richiami-logiche-cmos]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta_
