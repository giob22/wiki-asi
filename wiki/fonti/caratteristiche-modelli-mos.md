---
tipo: fonte
titolo: "Caratteristiche e modelli per il transistore MOS"
file_raw: "Lez003-MOS.pdf"
pagine: "1-57"
data_ingest: 2026-09-24
formato: slide-pdf
argomenti: [NMOS, PMOS, capacità di gate, modello level 1, effetti di canale corto, saturazione della velocità, mobilità, DIBL, alpha-power law, temperatura, leakage, sottosoglia, subthreshold slope, strained silicon, UTB SOI, FinFET, GAAFET]
---

# Caratteristiche e modelli per il transistore MOS — [[Lez003-MOS.pdf]]

## Sommario

I circuiti digitali sono in logica CMOS: per valutarne le prestazioni servono le caratteristiche di NMOS e PMOS. La lezione parte dal modello del primo ordine e mostra perché non vale per i dispositivi attuali (effetti di canale corto). Introduce poi un modello empirico più adatto, l'α-power law. La seconda parte tratta il MOS spento:
- correnti di leakage;
- conduzione sottosoglia;
- subthreshold slope.

Chiudono le nuove generazioni di dispositivi (strained silicon, UTB SOI, FinFET, GAAFET).

## Punti chiave

1. Struttura del MOS, $L$ minima e $W$ libera, capacità di gate $C_G = WLC'_{ox}$ (pp. 2–6).
2. Modello del primo ordine (level 1) con effetto body; vale solo per $L > 1$ µm (pp. 7–9).
3. Effetti di canale corto: saturazione della velocità, mobilità che cala con $V_{GS}$, DIBL (pp. 10–23).
4. α-power law: $I_{sat} = B(V_{GS}-V_T)^\alpha(1+\lambda V_{DS})$, con $1\le\alpha\le2$ (pp. 24–28).
5. PMOS: stesse equazioni con $V_{SG}$, $V_{SD}$, $|V_{TP}|$ (pp. 29–32).
6. Temperatura: mobilità e soglia diminuiscono, con effetti opposti (p.33).
7. Leakage: giunzioni, sottosoglia (predominante), gate (pp. 34–38).
8. Sottosoglia, $I_{OFF}$, $S \approx 100$ mV, $I_{D0}/I_{OFF} = 10^{V_T/S}$ (pp. 39–47).
9. Strained silicon, UTB SOI, FinFET, GAAFET (pp. 48–57).

## Concetti introdotti

[[transistore-mos]] · [[modello-mos-primo-ordine]] · [[effetti-di-canale-corto]] · [[degradazione-della-mobilita]] · [[saturazione-della-velocita]] · [[dibl]] · [[alpha-power-law]] · [[pmos]] · [[dipendenza-dalla-temperatura]] · [[correnti-di-leakage]] · [[conduzione-sottosoglia]] · [[subthreshold-slope]] · [[nuove-generazioni-mos]] · entità: [[strained-silicon]], [[utb-soi]], [[finfet]], [[gaafet]] · esercizio: [[rapporto-id0-ioff]]

## Note

- Il numero della slide coincide con la pagina del PDF.
- Incongruenze nelle slide:
  - p.3: «la corrente fluisce dal source verso il drain» vale per gli **elettroni**; la corrente convenzionale dell'NMOS va da drain a source;
  - p.4: «B è collegato all'alimentazione positiva» è copiato dalla slide del PMOS. Per l'NMOS il body va al potenziale più basso;
  - p.32: la condizione di triodo del PMOS è $V_{SG} > |V_{TP}|$;
  - p.39 dà $V_{th}$ = 26 mV, p.43 dà 25 mV;
  - p.46: $10^{2.5}$ vale 316, non 330.

## Domande da esame

- Struttura del MOS, body, $L$ e $W$, capacità di gate.
- Modello level 1: regioni ed effetto body; perché non vale a canale corto.
- I tre effetti di canale corto e cosa cambiano nelle caratteristiche.
- α-power law: equazioni, parametri, casi $\alpha = 2$ e $\alpha = 1$, $B \propto W$.
- Temperatura; leakage; sottosoglia, $S$, $I_{D0}/I_{OFF}$.
- Strained silicon, UTB SOI, FinFET, GAAFET.

_Aggiornato: 2026-10-10 — riscritta in forma compatta, senza derivazioni_
