---
tipo: concetto
importanza_esame: alta
prerequisiti: ["costi-dei-circuiti-integrati"]
fonti_pdf: ["Lez001-introduzione.pdf#page=33", "Lez001-introduzione.pdf#page=34", "Lez001-introduzione.pdf#page=35"]
---

# Resa di fabbricazione (yield)

## Definizione

> 📄 Fonte: [[Lez001-introduzione.pdf#page=33]], [[Lez001-introduzione.pdf#page=34]]

La **resa** $Y_W$ è la **percentuale di chip funzionanti** (privi di difetti) su un wafer. È legata alla presenza di **difetti** che si formano durante la produzione. La probabilità che un difetto renda un chip non funzionante dipende da due parametri:
- l'**area $A$** del chip;
- il **numero di difetti per unità di area**, $D$.

**Per una data difettosità, la resa decresce all'aumentare dell'area del chip**: più il chip è grande, più è probabile che contenga un difetto.

## Formule

> 🧮 Formula chiave ([[Lez001-introduzione.pdf#page=35]]):
> $$Y_W \approx e^{-A\cdot D}$$
> - quando $A\cdot D \ll 1$ la resa tende a 1;
> - altrimenti la resa **decresce rapidamente** con $A$.
> - $D$ è **molto legato alla maturità del processo tecnologico**: valori tipici fra **0.3 cm⁻² e 1.0 cm⁻²**.

| Simbolo | Significato | Unità |
|---|---|---|
| $Y_W$ | resa (frazione di chip funzionanti) | — |
| $A$ | area del chip | cm² |
| $D$ | densità di difetti | cm⁻² |
| $A\cdot D$ | numero medio di difetti per chip | — |

## Derivazioni

### Derivazione — $Y_W = e^{-AD}$ (modello di Poisson)
**Fonte:** [[Lez001-introduzione.pdf#page=35]] («in prima approssimazione, si può dimostrare che…», senza dimostrazione)
> 📚 Dimostrazione standard (modello di Poisson dei difetti), non presente nelle slide

**Ipotesi:** i difetti sono puntiformi, distribuiti **a caso e indipendentemente** sul wafer con densità media $D$, e **un solo difetto basta** a rendere il chip inutilizzabile.

1. Divido il chip in $n$ quadratini di area $A/n$, così piccoli che ciascuno contiene al massimo un difetto. La probabilità che un quadratino sia difettoso è $p = D\cdot A/n$.
2. Il chip funziona se **nessuno** degli $n$ quadratini è difettoso:
$$Y_W = (1-p)^n = \left(1-\frac{AD}{n}\right)^n$$
3. Facendo $n\to\infty$ (quadratini infinitesimi) si usa il limite notevole $\lim_{n\to\infty}(1 - x/n)^n = e^{-x}$:
$$Y_W = e^{-AD}$$
È la probabilità di **zero** eventi in una distribuzione di Poisson di media $\lambda = AD$.

**Sanity check:** per $AD \ll 1$, $e^{-AD}\approx 1 - AD$: la frazione di chip persi è circa il numero medio di difetti per chip, come ci si aspetta quando i difetti sono rari ✓.

### Esempio numerico
> 🧩 Calcolo mio con i valori di $D$ della slide

| $A$ | $D$ = 0.3 cm⁻² | $D$ = 0.5 cm⁻² | $D$ = 1.0 cm⁻² |
|---|---|---|---|
| 0.1 cm² | 0.970 | 0.951 | 0.905 |
| 0.5 cm² | 0.861 | 0.779 | 0.607 |
| 1 cm² | 0.741 | 0.607 | 0.368 |
| 2 cm² | 0.549 | 0.368 | 0.135 |

Un chip di 2 cm² su un processo immaturo ($D$ = 1) ha resa 13.5 %: quasi 7 chip su 8 si buttano.

![[grafico-resa-vs-area.svg]]
*🧩 Grafico mio di $Y_W = e^{-AD}$ ([[Lez001-introduzione.pdf#page=35]]) per i tre valori di $D$; i punti indicano la resa a $A$ = 1 cm².*

## Spiegazione

> 📄 Fonte: [[Lez001-introduzione.pdf#page=34]]

![[lez001-intro-p34-resa-difetti.png]]
*Figura di [[Lez001-introduzione.pdf#page=34]]: lo stesso wafer, con gli stessi 6 difetti (punti blu), diviso in chip piccoli (sinistra, molti chip) o grandi (destra, pochi chip). 🧩 Conteggio mio dalla figura: a sinistra 6 difetti colpiscono 6 dei circa 32 chip (resa ≈ 80 %); a destra 2 difetti cadono nello stesso chip e uno fuori dai chip, quindi restano rovinati 4 chip su 8 (resa 50 %). Stessi difetti, resa molto più bassa per i chip grandi.*

🧩 **Perché $D$ dipende dalla maturità del processo:** all'inizio della produzione di un nuovo nodo i difetti sono molti; con l'esperienza le fonderie li riducono. Per questo i chip grandi (per esempio i processori di fascia alta) costano molto di più sui nodi nuovi.

> 🎯 Esame: formula della resa, significato di $A$ e $D$, comportamento per $AD \ll 1$ e per chip grandi; effetto sul costo di processo.

## Connessioni

- [[costi-dei-circuiti-integrati]]: $Y_W$ al denominatore del costo di processo, da cui il fattore $e^{AD}$.
- [[fabbricazione-cmos]]: i difetti nascono nei passi di processo.

## Fonti

- [[introduzione-al-corso]]
- [[Lez001-introduzione.pdf#page=33]], [[Lez001-introduzione.pdf#page=34]], [[Lez001-introduzione.pdf#page=35]]

_Aggiornato: 2026-10-02 — creazione da ingest Lez001-introduzione.pdf_
