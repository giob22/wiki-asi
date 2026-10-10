---
tipo: concetto
importanza_esame: media
prerequisiti: ["alpha-power-law", "conduzione-sottosoglia"]
fonti_pdf: ["Lez003-MOS.pdf#page=33", "Lez003-MOS.pdf#page=47"]
---

# Dipendenza dalla temperatura

## Definizione

> 📄 Fonte: [[Lez003-MOS.pdf#page=33]]

Quando la temperatura aumenta ci sono **due fenomeni contrastanti**:
1. **mobilità e velocità dei portatori diminuiscono**, quindi la corrente di saturazione **diminuisce**;
2. **la tensione di soglia diminuisce**, quindi la corrente di saturazione **aumenta**.

A seconda della tecnologia prevale l'uno o l'altro:
- se prevale il primo, la condizione più critica per la velocità è la **temperatura massima**;
- se prevale il secondo, è la **temperatura minima**.

**Nelle ultime generazioni tende a prevalere il secondo.**

## Spiegazione

### Effetti termici sulla corrente di OFF
> 📄 Fonte: [[Lez003-MOS.pdf#page=47]]

$$I_{OFF} = I_{D0}\,e^{\frac{-V_T}{nV_{th}}}$$

Con la temperatura la corrente di OFF **aumenta esponenzialmente**:
- la tensione termica $V_{th}$ è proporzionale alla temperatura assoluta;
- la soglia $V_T$ si riduce con la temperatura.

> 🎯 Esame: i due effetti della temperatura su $I_{sat}$ e quale prevale oggi; perché $I_{OFF}$ cresce con la temperatura.

## Connessioni

- [[degradazione-della-mobilita]], [[conduzione-sottosoglia]], [[correnti-di-leakage]]

## Fonti

- [[caratteristiche-modelli-mos]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta, senza derivazioni_
