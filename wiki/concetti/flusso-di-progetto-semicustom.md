---
tipo: concetto
importanza_esame: alta
prerequisiti: ["livelli-di-astrazione", "celle-standard"]
fonti_pdf: ["Lez002-TecnicheDiProgetto.pdf#page=22", "Lez002-TecnicheDiProgetto.pdf#page=28"]
---

# Flusso di progetto semicustom e chiusura del timing

## Definizione

> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=22]], [[Lez002-TecnicheDiProgetto.pdf#page=23]]

Il flusso a celle standard ha due fasi. Per le FPGA il flusso è concettualmente simile.

**Front-end:**
1. si descrive il sistema a **livello RTL** in un **HDL**;
2. si assegnano i **vincoli di temporizzazione**;
3. la **sintesi logica** produce la **netlist**, cioè l'interconnessione di celle di libreria.

**Back-end** (implementazione fisica):
1. si **partiziona** il sistema;
2. si **piazzano** le celle sul chip (*placement*);
3. si **collegano** con interconnessioni metalliche (*routing*);
4. sul layout si fa la **verifica finale**: il sistema deve funzionare anche con i **parassiti R, C** delle interconnessioni.

![[lez002-progetto-p23-semicustom-flow.png]]
*Figura di p.23: Design capture (RTL) → simulazione pre-layout → sintesi → netlist → floorplanning → placement → routing → tape-out, con estrazione dei parassiti e simulazione post-layout.*

## Spiegazione

### Chiusura del timing
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=24]]

- I **parassiti del layout** contano molto per le prestazioni.
- In sintesi il layout non esiste ancora: l'effetto dei fili si può solo **stimare**.
- Se dopo il place and route il circuito non ha le prestazioni richieste, servono **più iterazioni**, finché il progetto rispetta le specifiche: è la **chiusura del timing**.

Per ridurre le iterazioni si stimano i fili già in sintesi ([[wireload-model]]).

![[lez002-progetto-p24-chiusura-timing.png]]
*Figura di p.24: la freccia «Design Iteration» riporta dal back-end al front-end.*

### Sintesi fisica e in-place optimization
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=28]]

I CAD più recenti usano tecniche più avanzate del wireload model:
- **sintesi fisica:** già durante la sintesi si fa un **piazzamento e collegamento di tentativo**, per stimare bene i parassiti;
- **in-place optimization:** durante il place and route si modificano le **net critiche** per il timing. Si aggiungono **buffer**, si cambiano le **dimensioni delle celle**, si **risintetizza** una parte del circuito.

Sintesi e place and route **non sono più fasi nettamente distinte**.

> 🎯 Esame: front-end e back-end; netlist; chiusura del timing; wireload model contro sintesi fisica; in-place optimization.

## Connessioni

- [[wireload-model]], [[floorplanning]], [[piazzamento-celle-standard]], [[channel-routing-left-edge]], [[maze-routing]], [[verilog]]

## Fonti

- [[tecniche-di-progetto-vlsi]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta, senza derivazioni_
