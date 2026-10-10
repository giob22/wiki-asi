---
tipo: concetto
importanza_esame: alta
prerequisiti: ["effetti-di-canale-corto"]
fonti_pdf: ["Lez003-MOS.pdf#page=22", "Lez003-MOS.pdf#page=23"]
---

# DIBL (Drain Induced Barrier Lowering)

## Definizione

> 📄 Fonte: [[Lez003-MOS.pdf#page=22]]

Nei dispositivi a canale corto la tensione fra drain e source **altera la tensione di soglia**, che **diminuisce al crescere di $V_{DS}$**. Questo fenomeno si chiama **DIBL**.

## Formule

> 🧮 Formula chiave:
> $$V_T \approx V_{TO} - \eta\,V_{DS}$$

$\eta$ è il coefficiente del DIBL.

![[lez003-mos-p22-dibl-vt-vds.png]]
*Figura di p.22: $V_T$ diminuisce al crescere di $V_{DS}$.*

## Spiegazione

> 📄 Fonte: [[Lez003-MOS.pdf#page=22]], [[Lez003-MOS.pdf#page=23]]

Per il DIBL, in «saturazione» la corrente **non è affatto costante**: **cresce con $V_{DS}$**, perché la soglia diminuisce.

![[lez003-mos-p23-dibl-id-vds.png]]
*Figura di p.23: dispositivo da 45 nm. La corrente aumenta sensibilmente con $V_{DS}$ anche in saturazione.*

> 🎯 Esame: definizione e modello del DIBL; effetto sulla corrente in saturazione (e sulla corrente di OFF, [[conduzione-sottosoglia]]).

## Connessioni

- [[effetti-di-canale-corto]], [[alpha-power-law]] (termine $1+\lambda V_{DS}$), [[conduzione-sottosoglia]]

## Fonti

- [[caratteristiche-modelli-mos]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta_
