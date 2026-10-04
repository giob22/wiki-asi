---
tipo: concetto
importanza_esame: media
prerequisiti: ["flusso-di-progetto-semicustom"]
fonti_pdf: ["Lez002-TecnicheDiProgetto.pdf#page=29", "Lez002-TecnicheDiProgetto.pdf#page=30", "Lez002-TecnicheDiProgetto.pdf#page=31"]
---

# Floorplanning

## Definizione

> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=30]]

La fase di piazzamento comincia con il **floorplanning**: si decide il **piazzamento dei macroblocchi** che compongono il sistema (**memorie, IP, blocchi di celle standard, terminali di I/O**, ecc.), allocando lo spazio opportuno fra i blocchi.

Durante il floorplan:
- si **organizzano i blocchi** sul chip;
- si decide la **posizione dei terminali di I/O**;
- si decide la **posizione e il numero dei terminali di alimentazione**;
- si decide il **tipo di distribuzione delle alimentazioni**;
- si definisce la **modalità di distribuzione del clock**.

**Obiettivi:** **minimizzare l'area** del chip e **minimizzare i ritardi**.

## Spiegazione

### Un esempio di chip planning
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=31]]

![[lez002-progetto-p31-chip-planning.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=31]]: floorplan di un chip di 1872.08 µm × 1432.48 µm. Lungo il bordo i **pad di I/O e d'angolo** sul *padframe*. All'interno un **core power ring** (anello di $V_{DD}$ e GND attorno al core), una **power stripe** verticale, le **standard cell row** con le **standard cell power connections**, una **macro cell (RAM)** con il suo **block power ring**, l'**halo** di rispetto attorno al blocco, le **block power connection** e le **power pad connections**. Indicata anche la distanza «I/O to core spacing».*

🧩 **Perché queste decisioni si prendono all'inizio:**
- **Area e ritardi.** Blocchi che si scambiano molti segnali vanno messi vicini, perché fili lunghi significano capacità grandi e ritardi grandi ([[capacita-di-carico]]).
- **Alimentazione.** Anelli e strisce di $V_{DD}$ e GND vanno dimensionati prima del routing dei segnali, perché occupano i livelli di metal e devono portare corrente a tutte le celle ([[piazzamento-celle-standard]], [[Lez002-TecnicheDiProgetto.pdf#page=42]]).
- **Clock.** La rete del clock raggiunge tutti i registri, e il suo ritardo verso registri diversi deve essere il più possibile uguale. Le differenze (*clock skew*) riducono il tempo utile per la logica e possono violare l'hold ([[parametri-di-timing-flip-flop]], [[Lez006-latch-registri.pdf#page=25]]).

> 🧩 **Esempio concreto** ([[esempio-guidato-dal-codice-al-chip]]). Il riporto registrato (5 celle) non ha un floorplan suo: le sue celle finiscono in una delle **righe di celle standard** del chip, possibilmente vicino ai pad degli ingressi $a$, $b$, $c$ e al blocco che usa $y$. La RAM accanto è una **macro**: non si costruisce con le celle, si piazza come un blocco unico con il suo anello di alimentazione e il suo *halo*.


![[figura-progetto-floorplan.svg]]
*🧩 Figura mia (`output/grafici/genera_figure_progetto.py`), versione semplificata del chip planning di [[Lez002-TecnicheDiProgetto.pdf#page=31]].*
- *Sul bordo i pad di I/O (fra cui a, b, c, clk, y) e l'anello di alimentazione del core.*
- *Una macro RAM con il suo halo e le righe di celle standard attraversate da una power stripe.*
- *Il riporto registrato occupa un tratto della riga evidenziata.*

> 🎯 Esame: cosa si decide nel floorplanning e con quali obiettivi; leggere un floorplan (pad, power ring, righe di celle, macro).

## Connessioni

- [[flusso-di-progetto-semicustom]]: primo passo del back-end.
- [[piazzamento-celle-standard]]: viene dopo, dentro i blocchi di celle standard.
- [[system-on-chip-e-ip]]: le IP e le memorie sono i macroblocchi.

## Fonti

- [[tecniche-di-progetto-vlsi]]
- [[Lez002-TecnicheDiProgetto.pdf#page=29]], [[Lez002-TecnicheDiProgetto.pdf#page=30]], [[Lez002-TecnicheDiProgetto.pdf#page=31]]

_Aggiornato: 2026-10-02 — creazione da ingest Lez002-TecnicheDiProgetto.pdf_
_Aggiornato: 2026-10-03 — aggiunto esempio concreto (riporto registrato, [[esempio-guidato-dal-codice-al-chip]])_
_Aggiornato: 2026-10-03 — aggiunte figure (porte, celle, RTL, netlist, back-end) da `output/grafici/genera_figure_progetto.py`_
