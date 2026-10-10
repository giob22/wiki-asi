---
tipo: concetto
importanza_esame: alta
prerequisiti: ["costi-dei-circuiti-integrati"]
fonti_pdf: ["Lez001-introduzione.pdf#page=39", "Lez001-introduzione.pdf#page=61", "Lez001-introduzione.pdf#page=63"]
---

# Tecniche di implementazione dei sistemi integrati digitali

## Definizione

> 📄 Fonte: [[Lez001-introduzione.pdf#page=39]]

Un sistema integrato digitale si può realizzare con approcci diversi, che differiscono per **prestazioni** e **costi**:
- **FPGA** ([[fpga]]);
- **ASIC strutturati**, cioè semicustom ([[structured-asic]]);
- **ASIC custom**: **cell-based** ([[celle-standard]]) e **full-custom** ([[asic-full-custom]]).

![[lez001-intro-p39-tecniche-implementazione.png]]
*Figura di p.39. Andando dalla FPGA al full-custom:*
- *aumentano prestazioni, costi non ricorrenti e tempo di prototipazione;*
- *diminuiscono costi ricorrenti e potenza dissipata.*

## Spiegazione

### Confronto e scelta
> 📄 Fonte: [[Lez001-introduzione.pdf#page=61]], [[Lez001-introduzione.pdf#page=62]]

| FPGA | ASIC custom |
|---|---|
| costi non ricorrenti e tempi di prototipazione **minimi** | **ottimizzazione** di area, velocità e potenza |
| area elevata, prestazioni ridotte | costi non ricorrenti elevati; l'approccio più diffuso è il cell-based |

Come si sceglie:
- **volumi ridotti:** FPGA;
- **volumi molto elevati:** è indispensabile l'ASIC custom, che minimizza i costi ricorrenti;
- **via di mezzo:** structured ASIC.

Spesso si parte da una FPGA, per una prototipazione rapida ed economica, e si passa a uno structured ASIC o a un ASIC cell-based quando il volume cresce. Alcune aziende (Intel, ON Semiconductor, Baysand) offrono la **conversione automatica da FPGA ad ASIC**.

![[lez001-intro-p62-confronto-costi-volume.png]]
*Figura di p.62: costo in funzione del volume per FPGA, semi-custom e ASIC custom; i tratteggi segnano dove conviene passare da una tecnica all'altra.*

### Tabella di confronto
> 📄 Fonte: [[Lez001-introduzione.pdf#page=63]]

| | Standard cell ASIC | Structured ASIC | FPGA |
|---|---|---|---|
| **Vantaggi** | massime prestazioni (fino a $10^9$ transistori, GHz); minima potenza; minimi costi ricorrenti | costi non ricorrenti relativamente ridotti; prototipo in 6–9 mesi | minimi costi non ricorrenti; prototipo in settimane o pochi mesi; sistemi anche complessi |
| **Svantaggi** | elevati costi non ricorrenti (CAD, maschere); time to market fino a 18–24 mesi | prestazioni inferiori agli standard cell; costi ricorrenti maggiori | prestazioni limitate (milioni di porte, decine–centinaia di MHz); elevata potenza; costo unitario alto (fino a migliaia di $) |
| **Commenti** | — | usati per migliorare sistemi nati su FPGA | mercati a basso volume |

> ⚠️ Refuso a p.63: la slide scrive «elevati costi **ricorrenti** (programmi CAD, maschere)». CAD e maschere sono costi **non ricorrenti**.

![[figura-progetto-quattro-approcci.svg]]
*🧩 Lo stesso circuito (il riporto registrato) realizzato con le quattro tecniche ([[esempio-guidato-dal-codice-al-chip]]).*

> 🎯 Esame: classificare e confrontare le tecniche; spiegare con $C_1 = C_F/N + C_V$ perché la scelta dipende dal volume.

## Connessioni

- [[costi-dei-circuiti-integrati]], [[flusso-di-progetto-semicustom]] (il corso segue il flusso cell-based)

## Fonti

- [[introduzione-al-corso]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta, senza derivazioni_
