---
tipo: fonte
titolo: "Tecniche di progetto dei sistemi VLSI"
file_raw: "Lez002-TecnicheDiProgetto.pdf"
pagine: "1-63"
data_ingest: 2026-10-02
formato: slide-pdf
argomenti: [livelli di astrazione, top-down e bottom-up, progettazione gerarchica, flusso semicustom, chiusura del timing, wireload model, sintesi fisica, floorplanning, celle standard, livelli di metal, channel routing, left-edge, dogleg, maze routing]
---

# Tecniche di progetto dei sistemi VLSI — [[Lez002-TecnicheDiProgetto.pdf]]

## Sommario

La lezione spiega **come si progetta** un sistema VLSI. Il progetto è complesso (milioni di porte) e deve arrivare presto sul mercato. Per questo si basa su tre capisaldi:
- programmi CAD;
- livelli di astrazione;
- progettazione gerarchica.

Si studiano poi:
- il flusso a celle standard (front-end e back-end) e il problema della chiusura del timing;
- il back-end: floorplanning, piazzamento delle celle in righe, routing nei canali (left-edge) e nelle aree (maze routing).

## Punti chiave

1. Livelli di astrazione: specifiche → comportamentale → RTL → gate → transistor → layout (pp. 2–12).
2. Il solo top-down non basta: si risale a layout, gate o RTL, con sforzo e guadagno crescenti (pp. 13–17).
3. Progettazione gerarchica, con l'esempio dell'ALU (pp. 18–19).
4. Flusso semicustom: front-end (HDL, vincoli, sintesi, netlist) e back-end (floorplan, placement, routing, verifica) (pp. 20–24).
5. Stima dei fili in sintesi: wireload model, sintesi fisica e in-place optimization (pp. 25–28).
6. Floorplanning (pp. 29–31).
7. Celle standard; due livelli di metal contro molti livelli; alimentazioni (pp. 32–42).
8. Channel routing con il left-edge; dogleg; routing multi-layer; maze routing (pp. 43–63).

## Concetti introdotti

[[livelli-di-astrazione]] · [[flussi-top-down-bottom-up]] · [[progettazione-gerarchica]] · [[flusso-di-progetto-semicustom]] · [[wireload-model]] · [[floorplanning]] · [[piazzamento-celle-standard]] · [[channel-routing-left-edge]] · [[maze-routing]] · entità: [[celle-standard]] · esercizio: [[routing-left-edge-e-maze]] · ripasso: [[esempio-guidato-dal-codice-al-chip]]

## Note

- Il numero stampato sulle slide coincide con la pagina del PDF.
- Refuso a p.54: «assieme ad N.» → «assieme a N1».
- Le unità delle tabelle di p.26 e p.34 non sono indicate.

## Domande da esame

- Livelli di astrazione e cosa si valuta a ciascuno; netlist e libreria.
- Top-down e bottom-up; progettazione gerarchica.
- Front-end e back-end; chiusura del timing; wireload model e suoi limiti; sintesi fisica.
- Floorplanning; celle standard; due livelli di metal contro molti livelli.
- Left-edge passo per passo, dogleg; maze routing e ordine delle net.

_Aggiornato: 2026-10-10 — riscritta in forma compatta, senza derivazioni_
