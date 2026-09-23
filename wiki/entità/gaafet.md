---
tipo: entità
categoria: dispositivo
---

# GAAFET (Gate-All-Around FET) — nanosheet / nanowire

## Cos'è

> 📄 Fonte: [[Lez003-MOS.pdf#page=56]], [[Lez003-MOS.pdf#page=57]]

Evoluzione **oltre il FinFET** ([[finfet]]): **la pinna è suddivisa in più strati sovrapposti**, ognuno dei quali è un **transistor "elementare" circondato sui quattro lati dalla gate**. In questo modo si conta di **controllare ancora più efficacemente il passaggio di corrente fra source e drain** ([[Lez003-MOS.pdf#page=56]]).

**Il nodo tecnologico attuale (2026) è il Gate All Around FET (GAAFET) a 2 nm, basato su nanosheet o nanowire** ([[Lez003-MOS.pdf#page=57]]).

![[lez003-mos-p56-nanosheet.png]]
*Figura di [[Lez003-MOS.pdf#page=56]]: confronto tra due viste 3D. **FinFET**: «Surrounding the channel region on three sides with the gate gives better control and prevents current leakage» (avvolgere il canale su tre lati dà un controllo migliore e previene il leakage). **Stacked nanosheet FET**: «The gate completely surrounds the channel regions to give even better control than the FinFET» (il gate circonda completamente le regioni di canale, per un controllo ancora migliore del FinFET). Nel nanosheet la singola pinna è sostituita da una pila di fogli orizzontali sottili, ciascuno avvolto dal gate (in giallo).*

> 🧩 Nanosheet vs nanowire (dal nome, non dettagliato nelle slide): nel *nanosheet* ogni strato è un foglio sottile e largo; nel *nanowire* è un "filo" di sezione piccola. In entrambi i casi il gate avvolge ogni strato su 4 lati.

## Come si usa nel corso

Ultimo passo dell'evoluzione descritta in [[nuove-generazioni-mos]]: da 1 lato controllato (planare) a 3 (FinFET) a 4 (GAA). Lo scopo è lo stesso delle altre soluzioni ([[Lez003-MOS.pdf#page=48]]): controllo migliore di $I_D$ tramite la gate e meno leakage.

## Concetti correlati

- [[finfet]], [[nuove-generazioni-mos]]
- [[subthreshold-slope]], [[correnti-di-leakage]]

## Fonti

- [[caratteristiche-modelli-mos]] — [[Lez003-MOS.pdf#page=56]], [[Lez003-MOS.pdf#page=57]]

_Aggiornato: 2026-09-24 — creazione da ingest Lez003-MOS.pdf_
