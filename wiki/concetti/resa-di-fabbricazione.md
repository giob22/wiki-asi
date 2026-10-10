---
tipo: concetto
importanza_esame: alta
prerequisiti: ["costi-dei-circuiti-integrati"]
fonti_pdf: ["Lez001-introduzione.pdf#page=34", "Lez001-introduzione.pdf#page=35"]
---

# Resa di fabbricazione (yield)

## Definizione

> 📄 Fonte: [[Lez001-introduzione.pdf#page=33]], [[Lez001-introduzione.pdf#page=34]]

La **resa** $Y_W$ è la percentuale di chip **funzionanti** (privi di difetti) su un wafer. La probabilità che un difetto renda un chip non funzionante dipende da due parametri:
- l'**area $A$** del chip;
- il **numero di difetti per unità di area** $D$.

**A parità di difettosità, la resa diminuisce quando l'area cresce**: più il chip è grande, più è probabile che contenga un difetto.

## Formule

> 📄 Fonte: [[Lez001-introduzione.pdf#page=35]]

> 🧮 Formula chiave (in prima approssimazione):
> $$Y_W \approx e^{-A\cdot D}$$

- Se $A\cdot D \ll 1$ la resa tende a 1; altrimenti **diminuisce rapidamente** con $A$.
- $D$ dipende molto dalla **maturità del processo**. Valori tipici: da **0.3 a 1.0 cm⁻²**.

## Spiegazione

![[lez001-intro-p34-resa-difetti.png]]
*Figura di p.34: lo stesso wafer, con gli stessi difetti, diviso in chip piccoli o grandi. Con i chip grandi la frazione di chip colpiti da un difetto è molto più alta.*

![[grafico-resa-vs-area.svg]]
*🧩 Grafico della formula di p.35 per $D$ = 0.3, 0.5 e 1.0 cm⁻².*

> 🎯 Esame: formula della resa; significato di $A$ e $D$; comportamento per $AD \ll 1$ e per chip grandi; effetto sul costo.

## Connessioni

- [[costi-dei-circuiti-integrati]]: $Y_W$ compare al denominatore del costo di processo.

## Fonti

- [[introduzione-al-corso]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta, senza derivazioni_
