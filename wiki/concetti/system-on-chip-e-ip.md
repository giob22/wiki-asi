---
tipo: concetto
importanza_esame: media
prerequisiti: ["tecniche-di-implementazione"]
fonti_pdf: ["Lez001-introduzione.pdf#page=48", "Lez001-introduzione.pdf#page=52"]
---

# System on Chip, Intellectual Property e co-design hardware-software

## Definizione

> 📄 Fonte: [[Lez001-introduzione.pdf#page=48]]

- Un **SoC** (*system on chip*) è un ASIC che contiene **uno o più microprocessori o DSP**, **periferiche standard**, **coprocessori hardware** e **logica dedicata**: un vero sistema su silicio.
- Per contenere i tempi di progetto si usano **macroblocchi**, spesso di terze parti: le **IP** (*intellectual property*). Esempi: blocchi aritmetici (FFT), microprocessori, PLL per il clock, convertitori A/D e D/A.
- **Una IP non è solo il blocco:** include anche i **modelli di timing** e gli **strumenti per il test**.

## Spiegazione

### Soft IP e hard IP
> 📄 Fonte: [[Lez001-introduzione.pdf#page=49]]

| | Soft IP | Hard IP |
|---|---|---|
| Forma | descritta in un **linguaggio HDL** | fornita **a livello layout** |
| Portabilità | facile da riadattare a un'altra tecnologia | ottimizzata e usabile **per una sola tecnologia** |
| Esempi | — | blocchi con parti analogiche: convertitori A/D e D/A, PLL |

### Un esempio reale
> 📄 Fonte: [[Lez001-introduzione.pdf#page=50]], [[Lez001-introduzione.pdf#page=51]]

![[lez001-intro-p51-ip-die.png]]
*Figura di p.51: un processore baseband GSM/EDGE (90 nm). Schema a blocchi e foto del die: sottosistema ARM, DSP, mixed-signal, standby. Ogni sottosistema è un insieme di IP.*

### Co-design hardware-software
> 📄 Fonte: [[Lez001-introduzione.pdf#page=52]]

In un SoC bisogna scegliere se realizzare ogni funzione con **blocchi hardware** o **in software** sul microprocessore del chip. Questa partizione si chiama ***hardware-software co-design***.

> 🎯 Esame: cos'è un SoC; cos'è una IP e cosa include oltre al blocco; soft IP e hard IP; co-design.

## Fonti

- [[introduzione-al-corso]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta_
