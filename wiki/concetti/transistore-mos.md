---
tipo: concetto
importanza_esame: alta
prerequisiti: []
fonti_pdf: ["Lez003-MOS.pdf#page=2", "Lez003-MOS.pdf#page=3", "Lez003-MOS.pdf#page=4", "Lez003-MOS.pdf#page=5", "Lez003-MOS.pdf#page=6"]
---

# Transistore MOS (NMOS): struttura, simboli, geometria, capacità di gate

## Definizione

> 📄 Fonte: [[Lez003-MOS.pdf#page=3]]

Il **transistore MOS a canale N (NMOS)** è un dispositivo a quattro terminali: **Source (S)**, **Drain (D)**, **Gate (G)** e **Body/substrato (B)**.
- Source e Drain sono due regioni drogate di **tipo N** (nella figura $n^+$, cioè fortemente drogate) ricavate **all'interno di un substrato di tipo P**.
- Tra Source e Drain c'è la **regione di canale** (*channel region*), di lunghezza $L$. Sopra il canale c'è un sottile strato isolante di **biossido di silicio** (SiO₂, l'*ossido di gate*) e sopra l'ossido l'elettrodo di **Gate** (metallo o polisilicio, «Metal (or polysilicon)»).
- Il dispositivo **conduce quando** $V_{GS} > V_T$, dove $V_T$ è la **tensione di soglia**.

![[lez003-mos-p3-nmos-struttura.png]]
*Figura di [[Lez003-MOS.pdf#page=3]]: struttura 3D dell'NMOS. Si leggono le regioni $n^+$ di Source e Drain, la *Channel region* di lunghezza $L$, la larghezza $W$ (dimensione perpendicolare al flusso di corrente), il gate in metallo/polisilicio sopra l'ossido SiO₂ e il substrato di tipo p (*body*) con il suo contatto B.*

### Collegamento del substrato

> 📄 Fonte: [[Lez003-MOS.pdf#page=3]]

**Nei circuiti integrati il substrato (Body) si collega al nodo a potenziale più basso presente nel circuito**, per **polarizzare inversamente le giunzioni**.

> 🧩 Derivazione mia — perché: Source-substrato e Drain-substrato sono giunzioni **pn** (lato p = substrato, lato n = S/D). Una giunzione pn non conduce (a parte una debole corrente inversa) se il lato p è a potenziale **non superiore** al lato n. Se il substrato è al potenziale più basso del circuito, qualunque tensione assumano S e D sarà $\ge V_B$, e le giunzioni saranno sempre in inversa. Queste stesse giunzioni polarizzate inversamente sono l'origine del leakage $I_1$ ([[correnti-di-leakage]]).

### Verso della corrente

> 📄 Fonte: [[Lez003-MOS.pdf#page=3]]

La slide scrive: «In conduzione la corrente fluisce dal source verso il drain».

> ⚠️ Contraddizione (interna alla slide): nell'NMOS i portatori sono **elettroni** ([[Lez003-MOS.pdf#page=13]]) e vanno davvero dal source al drain. La **corrente convenzionale**, però, va nel verso opposto, **dal drain al source**. Lo conferma il simbolo semplificato di [[Lez003-MOS.pdf#page=4]]: la freccia, che «evidenzia il verso della corrente», sta sul source e punta **verso l'esterno**, cioè la corrente esce dal source. La frase della slide va quindi letta come riferita al moto degli elettroni. Nel PMOS, invece, «dal source verso il drain» vale anche per la corrente convenzionale ([[pmos]]).

## Simboli circuitali

> 📄 Fonte: [[Lez003-MOS.pdf#page=4]]

![[lez003-mos-p4-nmos-simboli.png]]
*Figura di [[Lez003-MOS.pdf#page=4]].*

- **Simbolo a 4 terminali** (G, D, S, B): evidenzia la presenza del substrato. **Non viene usato nel corso**, per non appesantire gli schemi.
- **Simboli semplificati** (3 terminali, G, D, S):
  - con **freccia sul source**: la freccia evidenzia il **verso della corrente**;
  - senza freccia: la versione più essenziale.

> ⚠️ Contraddizione: per il simbolo NMOS la slide giustifica l'omissione di B con «sappiamo già che B è collegato all'alimentazione positiva». Questo contraddice [[Lez003-MOS.pdf#page=3]], dove il body dell'NMOS va al **potenziale più basso** (massa). La frase è identica a quella della slide PMOS ([[Lez003-MOS.pdf#page=30]]), dove è corretta: quasi certamente è un copia-incolla. Per l'NMOS: **B a massa / al potenziale più basso**.

## Parametri geometrici

> 📄 Fonte: [[Lez003-MOS.pdf#page=5]]

![[lez003-mos-p5-struttura-l-w.png]]

I parametri geometrici principali sono:
- la **lunghezza di canale $L$**: la distanza tra Source e Drain, cioè la direzione in cui scorre la corrente;
- la **larghezza di canale $W$**: la dimensione perpendicolare alla corrente.

Regola di progetto della logica CMOS:
- **tutti i dispositivi sono realizzati con la $L$ minima consentita dalla tecnologia**, perché **riducendo $L$ migliorano tutti i parametri di prestazione**: velocità, area, potenza dissipata;
- **la larghezza $W$ è il grado di libertà a disposizione del progettista.**

> 💡 Connessione: siccome $L$ è fissa e uguale per tutti, la corrente del dispositivo si regola con $W$. Nell'[[alpha-power-law]] questo si traduce in «$B$ proporzionale a $W$» ([[Lez003-MOS.pdf#page=28]]). Nel [[finfet]] invece anche $W$ è quantizzata: si sceglie solo **quante pinne** mettere in parallelo ([[Lez003-MOS.pdf#page=55]]).

## Formule

### Capacità di gate

> 📄 Fonte: [[Lez003-MOS.pdf#page=6]]

![[lez003-mos-p6-capacita-gate.png]]
*Figura di [[Lez003-MOS.pdf#page=6]]: gate, ossido e canale formano un condensatore piano con area $W\cdot L$ e distanza tra le armature $t_{ox}$.*

Tra Gate e canale si forma un **condensatore a facce piane e parallele**: un'armatura è il gate, l'altra è il canale, il dielettrico è l'ossido. La sua capacità, la **capacità di gate**, è:

> 🧮 Formula chiave ([[Lez003-MOS.pdf#page=6]]):
> $$C_G = \varepsilon_{ox}\,\frac{W L}{t_{ox}} = W L\, C'_{ox}, \qquad C'_{ox} = \frac{\varepsilon_{ox}}{t_{ox}}$$

| Simbolo | Significato | Unità |
|---|---|---|
| $C_G$ | capacità di gate | F |
| $\varepsilon_{ox}$ | costante dielettrica dell'ossido di gate | F/m |
| $t_{ox}$ | spessore dell'ossido | m |
| $W, L$ | larghezza e lunghezza di canale | m |
| $C'_{ox}$ | capacità di gate **per unità di area** | F/m² |

## Derivazioni

### Derivazione — $C_G = W L\,C'_{ox}$
**Fonte:** [[Lez003-MOS.pdf#page=6]] (le due forme sono date senza commento)
**Si parte da:** capacità di un condensatore piano, $C = \varepsilon A/d$ (area delle armature $A$, distanza $d$)

$$
\begin{aligned}
C_G &= \varepsilon_{ox}\,\frac{A}{d} && \text{condensatore piano} \\
    &= \varepsilon_{ox}\,\frac{W L}{t_{ox}} && A = W L \text{ (area del canale sotto il gate)},\ d = t_{ox} \\
    &= W L\cdot\frac{\varepsilon_{ox}}{t_{ox}} = W L\, C'_{ox} && \text{raccolgo i termini tecnologici in } C'_{ox}
\end{aligned}
$$

**Controllo dimensionale:** $[\varepsilon_{ox}/t_{ox}] = (\text{F/m})/\text{m} = \text{F/m}^2$ ✓ (capacità per area); moltiplicata per $WL$ [m²] dà F ✓.
**Lettura:** $C'_{ox}$ dipende **solo dalla tecnologia** ($\varepsilon_{ox}$, $t_{ox}$); $W L$ dipende **dal progetto**. A parità di tecnologia la capacità di gate cresce con l'area del dispositivo.
**Ipotesi:** armature piane e parallele, campi di bordo trascurati.

## Spiegazione

- **Perché si parte dal MOS** ([[Lez003-MOS.pdf#page=2]]): i circuiti digitali sono realizzati in **logica CMOS**. Per valutarne le prestazioni bisogna conoscere le caratteristiche dei dispositivi **NMOS** e **PMOS**. La lezione fa un breve richiamo sul modello del primo ordine ([[modello-mos-primo-ordine]]) e poi illustra le caratteristiche e i modelli dei **dispositivi attuali** ([[effetti-di-canale-corto]], [[alpha-power-law]], [[correnti-di-leakage]]), **senza velleità di studiare la derivazione fisica dei modelli** e privilegiando la semplicità.
- **Il MOS come interruttore comandato:** con $V_{GS} < V_T$ il dispositivo è (idealmente) aperto; con $V_{GS} > V_T$ il gate richiama portatori nel canale e il dispositivo conduce. Quanto il MOS reale si discosta da un interruttore ideale (corrente di spegnimento non nulla) è il tema di [[conduzione-sottosoglia]] e [[subthreshold-slope]].
- **La capacità di gate ha due ruoli:** è il condensatore che, caricato da $V_{GS}$, induce la carica nel canale, per cui compare nel fattore di corrente $K'_n = \mu_n C'_{ox}$ ([[modello-mos-primo-ordine]]). È anche il **carico capacitivo** che uno stadio logico deve pilotare.

> 🎯 Esame: saper disegnare la struttura (S/D $n^+$ in substrato p, ossido, gate), dire dove si collega il body e perché, definire $L$ e $W$ e dire quale dei due è il grado di libertà del progettista. Scrivere $C_G$ e $C'_{ox}$.

## Perché importa

È la base di tutta la lezione: ogni modello successivo ([[modello-mos-primo-ordine]], [[alpha-power-law]], [[conduzione-sottosoglia]]) descrive la corrente di questo dispositivo in funzione di $V_{GS}$ e $V_{DS}$, e i parametri geometrici $W$, $L$, $t_{ox}$ entrano nei coefficienti.

## Connessioni

- [[modello-mos-primo-ordine]]: usa $C'_{ox}$ e $W/L$ nel fattore $K_n$.
- [[pmos]]: dispositivo complementare (S/D di tipo P in substrato N, body al potenziale più alto).
- [[correnti-di-leakage]]: le giunzioni polarizzate inversamente e l'ossido sottile sono sorgenti di leakage.
- [[nuove-generazioni-mos]]: strained silicon, UTB SOI e FinFET modificano questa struttura planare.
- [[capacita-di-carico]]: $C_G = \sum W_iL_iC'_{ox}$ sui MOS pilotati da una porta ([[Lez004-Richiami CMOS.pdf#page=13]]).
- [[dimensionamento-dei-dispositivi]]: $L$ minima e $W$ grado di libertà, ripresi per le porte logiche ([[Lez004-Richiami CMOS.pdf#page=14]]).
- [[fabbricazione-cmos]]: come si realizzano in pratica substrato, n-well, diffusioni, ossido di gate e polisilicio; $L$ = larghezza della striscia di poly ([[Lez001-introduzione.pdf#page=29]]).

## Fonti

- [[caratteristiche-modelli-mos]]
- [[Lez003-MOS.pdf#page=2]], [[Lez003-MOS.pdf#page=3]], [[Lez003-MOS.pdf#page=4]], [[Lez003-MOS.pdf#page=5]], [[Lez003-MOS.pdf#page=6]]

_Aggiornato: 2026-09-24 — creazione da ingest Lez003-MOS.pdf; revisione di copertura totale vs PDF_
_Aggiornato: 2026-09-24 — collegamenti alla Lez004 (logiche CMOS)_
_Aggiornato: 2026-10-02 — collegamenti alle Lez001/Lez002_
