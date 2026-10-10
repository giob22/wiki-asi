---
tipo: concetto
importanza_esame: alta
prerequisiti: ["sistemi-vlsi"]
fonti_pdf: ["Lez001-introduzione.pdf#page=24", "Lez001-introduzione.pdf#page=37"]
---

# Costi di un circuito integrato

## Definizione

> 📄 Fonte: [[Lez001-introduzione.pdf#page=26]]

- **Costi ricorrenti** (variabili, $C_V$): **dipendono dalla quantità prodotta**, cioè si pagano per ogni chip.
- **Costi non ricorrenti** (fissi, $C_F$): **indipendenti dal volume**; sono i costi di progetto e di prototipazione.

## Formule

> 📄 Fonte: [[Lez001-introduzione.pdf#page=26]], [[Lez001-introduzione.pdf#page=32]], [[Lez001-introduzione.pdf#page=33]], [[Lez001-introduzione.pdf#page=36]]

> 🧮 Formula chiave — costo di un chip su $N$ esemplari:
> $$C_1 = \frac{C_F}{N} + C_V$$

$$C_V = C_{processo} + C_{package} + C_{test}$$

$$C_{processo} = \frac{C_{wafer}}{n_C\,Y_W},\qquad n_C \cong \frac{A_W}{A},\qquad Y_W \approx e^{-A D}\qquad\Rightarrow\qquad C_{processo} \approx C_{wafer}\,\frac{A}{A_W}\,e^{A D}$$

| Simbolo | Significato |
|---|---|
| $N$ | volume di produzione |
| $C_F$ | progettazione + maschere (**molto elevati**) |
| $C_{wafer}$ | costo di un wafer |
| $n_C$ | numero di chip sul wafer |
| $Y_W$ | resa: frazione di chip funzionanti ([[resa-di-fabbricazione]]) |
| $A_W$, $A$ | area del wafer e area del chip (cm²) |
| $D$ | difetti per unità di area (cm⁻²) |

$n_C$ è in realtà **minore** di $A_W/A$: i chip sono rettangolari e il wafer è circolare, quindi parte dell'area sul bordo resta inutilizzata.

## Spiegazione

### Perché integrare su un chip
> 📄 Fonte: [[Lez001-introduzione.pdf#page=24]], [[Lez001-introduzione.pdf#page=25]]

Un sistema si può realizzare con componenti già sul mercato (microprocessori, DSP, memorie): i **COTS** (*commercial off-the-shelf*). La soluzione migliore dipende da volume, tempo di progetto e prestazioni. Integrare tutto su un chip porta però tre vantaggi:
- **dimensioni ridotte:** sistemi altrimenti difficilmente concepibili;
- **meno potenza:** le capacità parassite delle interconnessioni su chip sono piccolissime, e serve meno energia per commutare. Ne seguono più autonomia a batteria, alimentatori più economici, dissipatori più semplici;
- **prestazioni migliori:** con capacità parassite minori i segnali commutano più rapidamente.

### Costi fissi e costi variabili
> 📄 Fonte: [[Lez001-introduzione.pdf#page=27]], [[Lez001-introduzione.pdf#page=32]]

- **Costi fissi:**
  - **progetto:** personale e licenze dei programmi CAD;
  - **prototipazione:** le **maschere**, molto costose nelle tecnologie avanzate per le tolleranze spinte ([[fabbricazione-cmos]]).
- **Costi variabili:**
  - i chip del wafer vengono tagliati e chiusi in un **package**;
  - per i difetti non tutti i chip funzionano, quindi ogni chip va **testato**.

### Dipendenza dall'area
> 📄 Fonte: [[Lez001-introduzione.pdf#page=36]]

Il costo di processo, e quindi il costo variabile, **dipende dall'area del chip**:
- con chip piccoli e resa alta la dipendenza è **lineare**;
- con chip grandi i costi variabili **crescono molto rapidamente**.

![[lez001-intro-p32-wafer-costi-variabili.png]]
*Figura di p.32: wafer di diametri diversi con la griglia dei chip.*

> 🎯 Esame: $C_1 = C_F/N + C_V$ e significato dei termini; da cosa dipendono costi fissi e variabili; $C_{processo} \approx C_{wafer}(A/A_W)e^{AD}$ e la dipendenza dall'area.

## Connessioni

- [[resa-di-fabbricazione]], [[tecniche-di-implementazione]] (la scelta dipende da $C_F$, $C_V$ e $N$)

## Fonti

- [[introduzione-al-corso]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta, senza derivazioni_
