---
tipo: concetto
importanza_esame: alta
prerequisiti: ["electrical-effort", "logical-effort", "capacita-di-carico"]
fonti_pdf: ["Lez005-effort.pdf#page=9", "Lez005-effort.pdf#page=10", "Lez005-effort.pdf#page=11", "Lez005-effort.pdf#page=12", "Lez005-effort.pdf#page=15", "lezione5_appunti_a_mano.pdf#page=1", "lezione5_appunti_a_mano.pdf#page=2"]
---

# Ritardo su un cammino di porte

## Definizione

> 📄 Fonte: [[Lez005-effort.pdf#page=15]]

Il ritardo di un **cammino** (cascata di porte) è la **somma dei ritardi dei singoli stadi**. Con il modello a effort ogni stadio vale $t_{p0}\,g_ih_i$:

> 🧮 Formula chiave ([[Lez005-effort.pdf#page=15]]):
> $$t_p = t_{p0}\sum_i h_i\,g_i = t_{p0}\sum_i f_i$$

dove, per lo stadio $i$:
$$g_i = \text{logical effort della porta } i,\qquad h_i = \frac{C_{L,i}}{C_{in,i}} = \frac{\text{capacità d'ingresso degli stadi a valle} + C_{W,i}}{\text{capacità d'ingresso dello stadio } i}$$

## Formule

| Simbolo | Significato | Unità |
|---|---|---|
| $g_i$ | logical effort dello stadio $i$ (dell'ingresso usato dal cammino) | — |
| $h_i$ | electrical effort dello stadio $i$ | — |
| $f_i = g_ih_i$ | effort dello stadio, ritardo in unità di $t_{p0}$ | — |
| $C_{in,i}$ | capacità d'ingresso dello stadio $i$ = $g_i\,x_i\,C_{go}$ ($x_i$ fattore di sizing) | F |
| $C_{L,i}$ | carico dello stadio $i$: $C_{in,i+1}$ (+ fili, + diramazioni) | F |

**Regola pratica** (🧩): il carico di uno stadio è la capacità d'ingresso dello stadio successivo. Per questo **$C_{in,i+1}$ compare due volte**: al numeratore di $h_i$ e al denominatore di $h_{i+1}$. È questo legame che rende il ritardo del cammino sensibile al dimensionamento ([[dimensionamento-ottimo]]).

## Derivazioni

### Derivazione — Esempio del cammino di p.15
**Fonte:** [[Lez005-effort.pdf#page=15]]
**Cammino:** invertitore 1x ($C_{in} = C_{go}$) → NAND3 1x ($\tfrac53C_{go}$) → NOR2 1x ($\tfrac53C_{go}$) → invertitore 1x ($C_{go}$) → $C_L = 5C_{go}$.

| Stadio | Porta | $g_i$ | $h_i = C_{L,i}/C_{in,i}$ | $f_i$ |
|---|---|---|---|---|
| 1 | INV | 1 | $\tfrac53C_{go}/C_{go} = 5/3$ | 5/3 |
| 2 | NAND3 | 5/3 | $\tfrac53C_{go}/\tfrac53C_{go} = 1$ | 5/3 |
| 3 | NOR2 | 5/3 | $C_{go}/\tfrac53C_{go} = 3/5$ | $\tfrac35\cdot\tfrac53 = 1$ |
| 4 | INV | 1 | $5C_{go}/C_{go} = 5$ | 5 |

$$
T_p = t_{p0}\left[\frac53+\frac53+1+5\right] = t_{p0}\,\frac{5+5+3+15}{3} = \frac{28}{3}\,t_{p0} = 9.33\,t_{p0}
$$
🧩 Con $t_{p0}$ = 1.8 ps: $T_p = 16.8$ ps.

![[lez005-effort-p15-ritardo-cammino.png]]
*Figura di [[Lez005-effort.pdf#page=15]]: cammino invertitore 1X → NAND3 1X → NOR2 1X → invertitore 1X con carico $C_L = 5C_{go}$. In azzurro le capacità d'ingresso: $C_{go}$, $(5/3)C_{go}$, $(5/3)C_{go}$, $C_{go}$. Sotto, la tabella di $g_i$, $h_i$, $f_i$ e la somma $T_p = 9.33\,t_{po}$.*

### Derivazione — Esempio 1 di p.9 (NAND2 1x → invertitore 3x)
**Fonte:** [[Lez005-effort.pdf#page=9]] («usiamo i dati della lezione precedente: $t_{p0} = FO4/4 = 1.8$ ps, $C_{go}$ = 0.36 fF»)
**Circuito:** NAND2 1x con un ingresso collegato a $V_{DD}$ (🧩 così si comporta da invertitore), capacità d'ingresso $\tfrac43C_{go}$; interconnessione $C_1$ = 2 fF; invertitore 3x ($3C_{go}$); interconnessione d'uscita $C_2$ = 8 fF.
$$
\begin{aligned}
C_{L1} &= 3C_{go}+C_1 = 3\cdot0.36+2 = 3.08\ \text{fF}\approx3.1\ \text{fF} && \text{ingresso del 3x + filo}\\
C_{L2} &= C_2 = 8\ \text{fF} &&\\
t_{p1} &= t_{p0}\,g_1h_1 = t_{p0}\cdot\tfrac43\cdot\frac{C_{L1}}{\tfrac43C_{go}} && h_1 = C_{L1}/C_{in,\text{nand}}\\
       &= 1.8\cdot\tfrac43\cdot\frac{3.08}{0.48} = 1.8\cdot\tfrac43\cdot6.42 = 15.4\ \text{ps} && \text{slide: } 1.8\cdot1.3\cdot3.1/0.48 = 15\ \text{ps}\\
t_{p2} &= t_{p0}\,g_2h_2 = 1.8\cdot1\cdot\frac{8}{3\cdot0.36} = 1.8\cdot7.41 = 13.3\ \text{ps} && \text{slide: 13 ps}
\end{aligned}
$$
**Totale:** ≈ 28.7 ps (🧩). La slide arrotonda $4/3$ a 1.3 e $C_{L1}$ a 3.1 fF.
**Sanity check** (🧩): per uno stadio 1x vale $g\cdot h = C_L/C_{go}$ ([[logical-effort]]), quindi $t_{p1} = 1.8\cdot3.08/0.36 = 15.4$ ps ✓, e con lo switch-level $0.69\cdot7.1\,\text{k}\Omega\cdot3.08\,\text{fF} = 15.1$ ps ✓.

![[lez005-effort-p9-esempio1.png]]
*Figura di [[Lez005-effort.pdf#page=9]]: NAND 1x (un ingresso a VDD, capacità d'ingresso $(4/3)C_{go}$) → nodo con C1 = 2 fF → invertitore 3x (capacità d'ingresso $3C_{go}$) → nodo con C2 = 8 fF.*

### Derivazione — Esempio 2 di p.10 (NAND2 1x → NAND3 3x)
**Fonte:** [[Lez005-effort.pdf#page=10]]
**Circuito:** come l'esempio 1, ma il secondo stadio è una **NAND3 3x** con due ingressi collegati a $V_{DD}$ ($g = 5/3$, capacità d'ingresso $3\cdot\tfrac53C_{go} = 5C_{go}$).
$$
\begin{aligned}
C_{L1} &= 3\cdot\tfrac53C_{go}+C_1 = 5\cdot0.36+2 = 3.8\ \text{fF} &&\\
t_{p1} &= 1.8\cdot\tfrac43\cdot\frac{3.8}{0.48} = 1.8\cdot\tfrac43\cdot7.92 = 19.0\ \text{ps} && \text{slide: } 1.8\cdot1.3\cdot3.8/0.48 = 18\ \text{ps}\\
t_{p2} &= t_{p0}\cdot\tfrac53\cdot\frac{C_2}{3\cdot\tfrac53C_{go}} = 1.8\cdot\tfrac53\cdot\frac{8}{1.1\cdot\tfrac53} = 1.8\cdot\frac{8}{1.08} = 13.3\ \text{ps} && \tfrac53 \text{ si semplifica; slide: 13 ps}
\end{aligned}
$$
> ℹ️ Il valore esatto di $t_{p1}$ è 19.0 ps: il 18 ps della slide viene dall'arrotondamento $4/3\approx1.3$ ($1.8\cdot1.3\cdot3.8/0.48 = 18.5$).

**Confronto fra i due esempi** (🧩): lo stadio 2 ha **lo stesso ritardo** (13.3 ps), perché NAND3 3x e invertitore 3x hanno la stessa $R = R_o/3$ e lo stesso carico. È lo **stadio 1** a rallentare, da 15.4 a 19.0 ps, perché la NAND3 presenta a monte $5/3$ della capacità dell'invertitore. Il logical effort di una porta si "paga" nello stadio che la pilota.

![[lez005-effort-p10-esempio2.png]]
*Figura di [[Lez005-effort.pdf#page=10]]: NAND 1x → C1 = 2 fF → NAND3 3x (due ingressi a VDD, capacità d'ingresso $3(5/3)C_{go}$) → C2 = 8 fF.*

## Spiegazione

### Limiti del modello
> 📄 Fonte: [[Lez005-effort.pdf#page=11]], [[Lez005-effort.pdf#page=12]]

**I risultati ottenuti sono molto approssimati** per diverse ragioni, fra cui:
- **(a)** si ipotizza che i segnali in ingresso alle porte **cambino istantaneamente**, mentre in realtà hanno **tempi di salita/discesa nient'affatto trascurabili** ([[tempi-di-salita-e-discesa]], già visto nella simulazione di [[Lez004-Richiami CMOS.pdf#page=21]]);
- **(b)** si **trascurano le capacità parassite interne alle porte logiche**, legate alle **diffusioni delle regioni di source e drain** dei dispositivi.

![[lez005-effort-p12-capacita-interne.png]]
*Figura di [[Lez005-effort.pdf#page=12]]: NAND3 (PMOS A, B, C in parallelo; NMOS C, B, A in serie verso massa, C vicino all'uscita Y). Ellissi rosse evidenziano le capacità di diffusione sui drain dei PMOS e sui nodi fra gli NMOS in serie: «tralasciamo le capacità interne alle porte logiche, legate alle diffusioni delle regioni di source e drain dei dispositivi».*

![[lez005-effort-p11-esempio2-cont.png]]
*Figura di [[Lez005-effort.pdf#page=11]]: lo stesso circuito dell'esempio 2 con l'elenco delle approssimazioni (a) e (b).*

Gli appunti ([[lezione5_appunti_a_mano.pdf#page=1]], «cosa stiamo trascurando») riportano gli stessi limiti: si considera un valore medio del ritardo, non si considerano le capacità interne, e c'è l'**effetto delle interconnessioni**, disegnato come una capacità di filo $5C_{go}$ aggiunta in mezzo a una catena.

### Esempio — La catena di invertitori degli appunti
> 📄 Fonte: [[lezione5_appunti_a_mano.pdf#page=1]] («esempio: $t_{p0}$ = 1 ps»)

Catena di invertitori ×1, ×2, ×4 ($C_{in} = C_{go}$, $2C_{go}$, $4C_{go}$) con carico finale $8C_{go}$:
$$
h_1 = \frac{2C_{go}}{C_{go}} = 2,\quad h_2 = \frac{4C_{go}}{2C_{go}} = 2,\quad h_3 = \frac{8C_{go}}{4C_{go}} = 2\qquad\Rightarrow\qquad t_p = t_{p0}(2+2+2) = 6\,t_{p0} = 6\ \text{ps}
$$
(tutti invertitori, $g = 1$: negli appunti «electrical effort»).

🧩 **Con il filo degli appunti.** Aggiungiamo $5C_{go}$ sul nodo fra il ×2 e il ×4:
$$h_2 = \frac{4C_{go}+5C_{go}}{2C_{go}} = 4.5\qquad\Rightarrow\qquad t_p = t_{p0}(2+4.5+2) = 8.5\ \text{ps}$$
Il filo pesa sullo stadio che lo pilota: +2.5 $t_{p0}$, cioè +42 %.

![[lez005-appunti-p1-esempio-catena.png]]
*Appunti [[lezione5_appunti_a_mano.pdf#page=1]]: catena ×1, ×2, ×4 con $C_{in}$ = $C_{go}$, $2C_{go}$, $4C_{go}$ e carico $8C_{go}$; $t_p = t_{p0}(2+2+2)$ «electrical effort»; «cosa stiamo trascurando: il valore medio, le capacità interne, l'effetto delle interconnessioni»; stessa catena con la capacità di filo $5C_{go}$ (in verde).*

### Esempio — Il cammino degli appunti («possibile esercizio all'intercorso»)
> 📄 Fonte: [[lezione5_appunti_a_mano.pdf#page=2]]

Invertitore 1x ($C_{go}$) → NAND2 3x ($3\cdot\tfrac43C_{go} = 4C_{go}$) → NOR2 3x ($3\cdot\tfrac53C_{go} = 5C_{go}$) → invertitore 3x ($3C_{go}$) → carico $20C_{go}$.

| Stadio | $g$ | $h$ | $f$ |
|---|---|---|---|
| INV 1x | 1 | $4C_{go}/C_{go} = 4$ | 4 |
| NAND2 3x | 4/3 | $5C_{go}/4C_{go} = 5/4$ | 5/3 |
| NOR2 3x | 5/3 | $3C_{go}/5C_{go} = 3/5$ | 1 |
| INV 3x | 1 | $20C_{go}/3C_{go} = 20/3$ | 20/3 |

$$t_p = t_{p0}\left(1\cdot4+\frac43\cdot\frac54+\frac53\cdot\frac35+\frac{20}{3}\right) = t_{p0}\left(4+\frac53+1+\frac{20}{3}\right) = \frac{40}{3}\,t_{p0} = 13.3\,t_{p0}$$
Gli appunti si fermano alla somma: il valore finale è 🧩 mio. Il dimensionamento ottimo di questo cammino è svolto in [[logical-effort-cammini]] (caso 7).

![[lez005-appunti-p2-g-segnale-cammino.png]]
*Appunti [[lezione5_appunti_a_mano.pdf#page=2]]: «$g$ è una caratteristica intrinseca del segnale»; strategie per ridurre il $g$ di un segnale ($\overline{AB+AC}$: «metto in evidenza A»); cammino INV 1x → NAND 3x → NOR 3x → INV 3x → $20C_{go}$ fra due blocchi grigi, con la somma $t_{p0}(1\cdot4+\tfrac43\cdot\tfrac54+\tfrac53\cdot\tfrac35+\tfrac{20}{3})$ e la nota in rosso «possibile esercizio all'intercorso».*

> 🎯 Esame: calcolare il ritardo di un cammino dato ($g_i$, $h_i$, $f_i$, somma); ricordare che il carico di uno stadio include la capacità d'ingresso dello stadio successivo e i fili; elencare i limiti del modello (pendenza dell'ingresso, capacità interne).

## Perché importa

Riduce il ritardo di un cammino a una somma di numeri puri. È il punto di partenza per ottimizzarlo ([[dimensionamento-ottimo]]) e per valutare cammini reali come il riporto di un addizionatore ([[addizionatore-ripple-carry]]).

## Connessioni

- [[electrical-effort]], [[logical-effort]]: gli ingredienti $h_i$ e $g_i$.
- [[effort-complessivo]]: prodotti $G$, $H$, $F$ lungo il cammino.
- [[dimensionamento-ottimo]]: come scegliere i fattori di sizing per minimizzare la somma.
- [[cammini-con-diramazioni]]: quando $h_i$ contiene fili o diramazioni.
- [[ritardo-switch-level]]: stessi esempi della Lez004 risolti con $0.69RC$.
- [[parametri-di-timing-flip-flop]]: il cammino fra due registri deve stare in $T_{clk} - t_q - t_s$ ([[Lez006-latch-registri.pdf#page=21]]).

## Fonti

- [[electrical-logical-effort]], [[appunti-lezione-5]]
- [[Lez005-effort.pdf#page=9]], [[Lez005-effort.pdf#page=10]], [[Lez005-effort.pdf#page=11]], [[Lez005-effort.pdf#page=12]], [[Lez005-effort.pdf#page=15]]
- [[lezione5_appunti_a_mano.pdf#page=1]], [[lezione5_appunti_a_mano.pdf#page=2]]

_Aggiornato: 2026-09-28 — creazione da ingest Lez005-effort.pdf + appunti lezione 5_
_Aggiornato: 2026-10-01 — collegamenti alla Lez006 (latch e registri)_
