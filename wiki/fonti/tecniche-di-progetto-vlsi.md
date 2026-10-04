---
tipo: fonte
titolo: "Tecniche di progetto dei sistemi VLSI"
file_raw: "Lez002-TecnicheDiProgetto.pdf"
pagine: "1-63"
data_ingest: 2026-10-02
formato: slide-pdf
argomenti: [capisaldi del progetto VLSI, livelli di astrazione, specifiche, descrizione comportamentale, RTL, gate, netlist, libreria, sintesi automatica, transistor, layout, place and route, top-down, bottom-up, progettazione gerarchica, cell-based, front-end, back-end, chiusura del timing, wireload model, sintesi fisica, in-place optimization, floorplanning, standard cell, livelli di metal, alimentazioni, channel routing, left-edge, grafo dei vincoli verticali, dogleg, routing multi-layer, maze routing]
---

# Tecniche di progetto dei sistemi VLSI — Lez002-TecnicheDiProgetto.pdf

## Sommario

La lezione descrive **come si progetta** un sistema VLSI.

- **I capisaldi**: CAD, livelli di astrazione, progettazione gerarchica, imposti dalla complessità (milioni di porte) e dal *time to market*.
- **Livelli di astrazione**: specifiche, comportamentale, RTL (con l'esempio di un microcontrollore), gate (libreria e netlist, sintesi automatica), transistor, layout (maschere, parassiti).
- **Flussi**: il flusso top-down va integrato da ritorni **bottom-up** a layout, gate o RTL, con sforzo e benefici crescenti. La **progettazione gerarchica** si mostra sull'ALU del microcontrollore.
- **Flusso semicustom a celle standard**:
  - **front-end**: HDL, vincoli di timing, sintesi logica, netlist;
  - **back-end**: floorplanning, placement, routing, estrazione e simulazione post-layout, tape-out;
  - i parassiti delle interconnessioni impongono iterazioni fino alla **chiusura del timing**, ridotte con il **wireload model** (tabella capacità/fan-out/area e suoi limiti) o con la **sintesi fisica** e l'**in-place optimization**.
- **Back-end**:
  - **floorplanning** (blocchi, I/O, alimentazioni, clock);
  - **celle standard** (pin e caratterizzazione: la tabella dei ritardi di una NAND3 ST);
  - piazzamento con **due livelli di metal** (canali di routing, scarso utilizzo) contro **molti livelli** (routing sopra le celle, righe ribaltate, utilizzo > 90 %); **power stripes**.
- **Routing**:
  - **channel routing** con l'algoritmo **left-edge** (grafo dei vincoli verticali, esempio completo con 5 tracce);
  - **dogleg** per i cicli;
  - routing **multi-layer**, **area routing** con l'algoritmo di **Lee** (propagazione e ri-tracciamento) e l'effetto dell'**ordine delle net**.

## Punti chiave

1. Progetto VLSI complicato da complessità e *time to market*; capisaldi: CAD, livelli di astrazione, progettazione gerarchica ([[Lez002-TecnicheDiProgetto.pdf#page=2]]).
2. Raffinamento attraverso i livelli: specifiche → comportamentale → RTL → gate → transistor → layout → verifica ([[Lez002-TecnicheDiProgetto.pdf#page=3]]).
3. Specifiche (operazioni + frequenza, potenza, area) in linguaggio naturale, possibilmente incomplete o contraddittorie ([[Lez002-TecnicheDiProgetto.pdf#page=4]]).
4. Comportamentale: programma eseguibile (C, MATLAB), simulabile con vettori di test ([[Lez002-TecnicheDiProgetto.pdf#page=5]]).
5. RTL: blocchi combinatori + registri in HDL (Verilog, VHDL); comportamento noto in ogni ciclo di clock; è l'«architettura» ([[Lez002-TecnicheDiProgetto.pdf#page=6]], [[Lez002-TecnicheDiProgetto.pdf#page=7]]).
6. Gate: libreria e netlist; stime più accurate; sintesi automatica da HDL a netlist ([[Lez002-TecnicheDiProgetto.pdf#page=8]], [[Lez002-TecnicheDiProgetto.pdf#page=9]]).
7. Transistor (netlist SPICE) e layout (geometria, maschere, area esatta, parassiti) ([[Lez002-TecnicheDiProgetto.pdf#page=10]], [[Lez002-TecnicheDiProgetto.pdf#page=11]]).
8. Place and route automatico a righe di celle intercalate da canali ([[Lez002-TecnicheDiProgetto.pdf#page=12]]).
9. Top-down non basta; bottom-up a layout (poco sforzo, poco guadagno), gate (più sforzo, nuovo layout), RTL (molto sforzo, molto guadagno) ([[Lez002-TecnicheDiProgetto.pdf#page=14]] – [[Lez002-TecnicheDiProgetto.pdf#page=17]]).
10. Progettazione gerarchica: scomposizione ricorsiva fino a elementi atomici; esempio dell'ALU ([[Lez002-TecnicheDiProgetto.pdf#page=18]], [[Lez002-TecnicheDiProgetto.pdf#page=19]]).
11. ASIC cell-based: celle di libreria pre-caratterizzate, stessa altezza, righe, canali, più livelli di metal ([[Lez002-TecnicheDiProgetto.pdf#page=20]], [[Lez002-TecnicheDiProgetto.pdf#page=21]]).
12. Front-end (HDL, vincoli, sintesi, netlist) e back-end (partizione, placement, routing, verifica dei parassiti R, C) ([[Lez002-TecnicheDiProgetto.pdf#page=22]], [[Lez002-TecnicheDiProgetto.pdf#page=23]]).
13. Chiusura del timing: iterazioni perché i parassiti si conoscono solo dopo il P&R ([[Lez002-TecnicheDiProgetto.pdf#page=24]]).
14. Wireload model: capacità di filo stimata da fan-out e area del blocco, da statistiche; impreciso (net A, B, C) ([[Lez002-TecnicheDiProgetto.pdf#page=25]] – [[Lez002-TecnicheDiProgetto.pdf#page=27]]).
15. Sintesi fisica e in-place optimization (buffer, sizing, risintesi) ([[Lez002-TecnicheDiProgetto.pdf#page=28]]).
16. Floorplanning: blocchi, I/O, alimentazioni, clock; obiettivi area e ritardi ([[Lez002-TecnicheDiProgetto.pdf#page=30]], [[Lez002-TecnicheDiProgetto.pdf#page=31]]).
17. Di ogni cella: posizione dei pin e caratterizzazione di ritardi e potenza; NAND3 ST con $t_p = t_0 + k_C C + k_T T$ in due condizioni ([[Lez002-TecnicheDiProgetto.pdf#page=33]], [[Lez002-TecnicheDiProgetto.pdf#page=34]]).
18. Due livelli di metal: canali, utilizzo scadente; più livelli: routing sopra le celle, righe ribaltate, utilizzo > 90 % ([[Lez002-TecnicheDiProgetto.pdf#page=35]] – [[Lez002-TecnicheDiProgetto.pdf#page=41]]).
19. Linee di alimentazione orizzontali collegate da strisce verticali ([[Lez002-TecnicheDiProgetto.pdf#page=42]]).
20. Channel routing: tracce, regole di progetto, altezza minima; algoritmo left-edge con VCG; esempio a 5 tracce ([[Lez002-TecnicheDiProgetto.pdf#page=43]] – [[Lez002-TecnicheDiProgetto.pdf#page=57]]).
21. Cicli nel VCG ⇒ dogleg ([[Lez002-TecnicheDiProgetto.pdf#page=58]], [[Lez002-TecnicheDiProgetto.pdf#page=59]]).
22. Routing multi-layer (direzione per layer); maze routing di Lee (propagazione + ri-tracciamento); importanza dell'ordine delle net ([[Lez002-TecnicheDiProgetto.pdf#page=60]] – [[Lez002-TecnicheDiProgetto.pdf#page=63]]).

## Concetti introdotti

- [[livelli-di-astrazione]]
- [[flussi-top-down-bottom-up]]
- [[progettazione-gerarchica]]
- [[flusso-di-progetto-semicustom]]
- [[wireload-model]]
- [[floorplanning]]
- [[piazzamento-celle-standard]]
- [[channel-routing-left-edge]]
- [[maze-routing]]

Entità aggiornate: [[celle-standard]] (tabella NAND3). Esercizi: [[routing-left-edge-e-maze]].
Esempio guidato (🧩, non dalla fonte): [[esempio-guidato-dal-codice-al-chip]], con l'animazione [Dal codice al chip](https://claude.ai/artifact/Wgj4KiCZDbdPXnM6tgCZjo).

## Numerazione delle pagine

Il numero stampato sulla slide coincide con la pagina del PDF.

## Figure estratte

40 immagini in `raw/assets/lez002-progetto-pN-*.png` (110 dpi): pp. 3, 7, 15, 16, 17, 19, 23, 24, 26, 27, 28, 31, 34, 35, 36, 37, 39, 40, 41, 42, 44 – 63. Le pp. 4–6 e 8–12 mostrano la stessa catena di livelli di p.3 con il livello trattato evidenziato in rosa (descritta nel wiki); p.22 è la metà superiore del flusso di p.23; pp. 29 e 32 sono separatori; pp. 21, 33 e 43 ripetono la figura delle celle standard già estratta dalla Lez001 p.57.

## Refusi e incongruenze rilevati

> ℹ️ [[Lez002-TecnicheDiProgetto.pdf#page=54]]: «assieme ad N.» → «assieme a N1».
> ℹ️ [[Lez002-TecnicheDiProgetto.pdf#page=30]]: «si definsce» → «si definisce».
> ℹ️ [[Lez002-TecnicheDiProgetto.pdf#page=6]]: «si passa dalla descrizione a livello Register-Transfer» → «alla».
> ℹ️ [[Lez002-TecnicheDiProgetto.pdf#page=26]], [[Lez002-TecnicheDiProgetto.pdf#page=34]]: le unità di capacità e ritardi non sono indicate.

## Domande aperte

- Unità della tabella NAND3 e della tabella del wireload (probabilmente pF e ns).
- La distribuzione del clock (decisa nel floorplanning) e il clock skew saranno trattati più avanti ([[Lez006-latch-registri.pdf#page=25]]).

## Domande da esame

- Capisaldi del progetto VLSI; livelli di astrazione e cosa si valuta a ciascuno; netlist e libreria.
- Flussi top-down e bottom-up; i tre ritorni con sforzo e guadagno.
- Progettazione gerarchica, con esempio.
- Flusso semicustom (front-end, back-end); chiusura del timing; wireload model e suoi limiti; sintesi fisica e in-place optimization.
- Floorplanning.
- Celle standard: cosa si conosce di una cella; leggere una tabella dei ritardi.
- Due livelli di metal contro molti livelli; percentuale di utilizzo; alimentazioni.
- Channel routing: VCG, left-edge passo per passo, dogleg.
- Maze routing (Lee): propagazione, ri-tracciamento, ordine delle net.

_Aggiornato: 2026-10-02 — ingest iniziale; revisione di copertura totale vs PDF (testo + figure)_
_Aggiornato: 2026-10-03 — collegato l'esempio guidato con animazione_
