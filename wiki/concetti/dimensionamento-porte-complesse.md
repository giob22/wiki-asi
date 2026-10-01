---
tipo: concetto
importanza_esame: alta
prerequisiti: ["porte-cmos-complesse", "modello-switch-level", "dimensionamento-dei-dispositivi", "invertitore-cmos"]
fonti_pdf: ["Lez004-Richiami CMOS.pdf#page=25", "Lez004-Richiami CMOS.pdf#page=26", "Lez004-Richiami CMOS.pdf#page=27", "Lez004-Richiami CMOS.pdf#page=28"]
---

# Dimensionamento delle porte CMOS complesse

## Definizione

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=25]]

Obiettivo: **ottenere una data resistenza equivalente $R$ per la porta logica** e scegliere di conseguenza le $W$ dei dispositivi. Si impone che **nel caso peggiore** (cammino conduttivo con il maggior numero di MOS in serie) la resistenza di ciascuna rete valga $R$.

Esempio usato in tutte le slide: $Y = \overline{A+B+CD}$.
> ℹ️ È una funzione diversa dall'esempio di p.24 ($\overline{A+BCD}$): le slide 25–28 cambiano esempio.

## Formule

> 🧮 Formula chiave — regola del cammino peggiore (🧩 sintesi mia di pp. 25–27):
> se il cammino peggiore di una rete ha $n$ MOS in serie, ognuno deve avere resistenza $R/n$. Da $R\propto1/W$:
> $$W_{NMOS} = n\,W_o,\qquad W_{PMOS} = 2n\,W_o$$
> dove $W_o$ è la larghezza dell'NMOS che ha resistenza $R$ e il fattore 2 compensa la mobilità delle lacune ([[invertitore-cmos]]).

## Derivazioni

### Passo 1 — Pull-down: resistenze
**Fonte:** [[Lez004-Richiami CMOS.pdf#page=25]]

PDN di $\overline{A+B+CD}$: NMOS A ‖ NMOS B ‖ (NMOS C in serie a NMOS D).
- Il cammino con **più dispositivi in serie** passa per i MOS comandati da **C e D**. Ognuno deve avere **resistenza $R/2$**, in modo che la serie dia $R$.
- **I due NMOS pilotati da A e da B avranno resistenza $R$.**
- Così **la resistenza equivalente del pull-down, nel caso peggiore, sarà $R$.**

🧩 Verifica: casi di conduzione della PDN, con un solo cammino acceso:
$$R_{A} = R,\qquad R_{B} = R,\qquad R_{C}+R_{D} = \tfrac R2+\tfrac R2 = R$$
Se conducono più cammini insieme (es. A e B) i paralleli danno meno di $R$: è il caso migliore, non quello di progetto.

### Passo 2 — Pull-up: resistenze
**Fonte:** [[Lez004-Richiami CMOS.pdf#page=26]]

PUN (duale): PMOS A in serie a PMOS B in serie a (PMOS C ‖ PMOS D).
- Si evidenziano **due cammini con tre dispositivi in serie**: **A-B-C** e **A-B-D**.
- Per avere resistenza equivalente $R$, **ognuno dei PMOS su questi cammini dovrà avere resistenza $R/3$**.

🧩 Attenzione: C e D sono in parallelo, ma nel caso peggiore ne conduce **uno solo** (es. C = 0, D = 1 accende solo il PMOS C). Il loro parallelo non si può contare come $R/6$: ognuno deve valere $R/3$ da solo.
$$R_A+R_B+R_C = \tfrac R3+\tfrac R3+\tfrac R3 = R\qquad(\text{idem con } D)$$

![[lez004-cmos-p26-dimensionamento-r.png]]
*Figura di [[Lez004-Richiami CMOS.pdf#page=26]]: schema della porta $Y = \overline{A+B+CD}$ con le resistenze richieste in azzurro. PUN: PMOS C e D in parallelo verso $V_{DD}$ ($R/3$ ciascuno), poi B ($R/3$) e A ($R/3$) in serie verso l'uscita. PDN: NMOS A ($R$), B ($R$) e la serie C ($R/2$)–D ($R/2$), tre rami in parallelo verso massa. La slide di p.25 mostra lo stesso schema con le sole resistenze della PDN.*

### Passo 3 — Da resistenze a larghezze
**Fonte:** [[Lez004-Richiami CMOS.pdf#page=27]] («ricordando che $R$ è inversamente proporzionale a $W$ e che i PMOS necessitano di una dimensione circa doppia rispetto a un NMOS per ottenere una medesima resistenza equivalente»)
**Si parte da:** NMOS $W_o$ ↔ resistenza $R$; $R\propto1/W$ ([[modello-switch-level]]); PMOS $2W_o$ ↔ resistenza $R$ ([[invertitore-cmos]])

$$
\begin{aligned}
\text{NMOS A, B}: && R &\Rightarrow W = W_o\\
\text{NMOS C, D}: && \tfrac R2 &\Rightarrow W = 2\,W_o && \text{metà resistenza} \Rightarrow \text{doppia } W\\
\text{PMOS A, B, C, D}: && \tfrac R3 &\Rightarrow W = 3\cdot2W_o = 6\,W_o && \text{un terzo di } R \Rightarrow \text{tripla della } W \text{ del PMOS "da } R\text{"}
\end{aligned}
$$

![[lez004-cmos-p27-dimensionamento-w.png]]
*Figura di [[Lez004-Richiami CMOS.pdf#page=27]]: a sinistra lo schema con le resistenze (come p.26), a destra lo stesso schema con le larghezze: tutti i PMOS $6W_o$; NMOS A e B $W_o$, NMOS C e D $2W_o$.*

**Sanity check** (🧩): nel caso peggiore la porta ha la stessa $R$ in salita e in discesa dell'invertitore 1x ($W_o$ / $2W_o$), quindi si comporta come un **invertitore equivalente 1x** ([[Lez004-Richiami CMOS.pdf#page=3]]) ✓.

### Passo 4 — Gate 1x, 2x, 4x
**Fonte:** [[Lez004-Richiami CMOS.pdf#page=28]]

Moltiplicando **tutte** le larghezze per $k$ si ottiene la versione $k$x della porta, con resistenza $R/k$ ([[dimensionamento-dei-dispositivi]]):

| MOS | gate 1x | gate 2x | gate 4x |
|---|---|---|---|
| PMOS A, B, C, D | $6W_o$ | $12W_o$ | $24W_o$ |
| NMOS A, B | $W_o$ | $2W_o$ | $4W_o$ |
| NMOS C, D | $2W_o$ | $4W_o$ | $8W_o$ |

![[lez004-cmos-p28-gate-1x-2x-4x.png]]
*Figura di [[Lez004-Richiami CMOS.pdf#page=28]]: le tre versioni della porta $\overline{A+B+CD}$ affiancate, con le larghezze della tabella.*

## Spiegazione

- **Principio:** ogni cammino che può condurre da solo deve avere resistenza al massimo $R$. Il dimensionamento si fa sul **caso peggiore** perché è quello che fissa il ritardo massimo (🧩).
- **Costo:** le reti con molti MOS in serie richiedono MOS larghi. La PUN di questa porta usa 4 PMOS da $6W_o$ (24 $W_o$ in tutto) contro i $2W_o$ dell'invertitore: più area e più capacità d'ingresso ([[capacita-di-carico]]). Per questo nel [[full-adder]] si cerca di ridurre il numero di PMOS in serie (🧩).
- **Porta $k$x:** stessa logica degli invertitori 1x/2x/5x di [[Lez004-Richiami CMOS.pdf#page=15]].

> 🎯 Esame: dimensionare una porta complessa assegnata. Individuare i cammini peggiori in PDN e PUN, assegnare $R/n$, convertire in $W$ (NMOS $nW_o$, PMOS $2nW_o$), scalare per ottenere 2x/4x.

## Perché importa

Permette di trattare ogni porta complessa come un invertitore equivalente di "forza" nota, e quindi di stimarne il ritardo con $0.69RC$.

## Connessioni

- [[porte-cmos-complesse]]: come si ottiene la topologia da dimensionare.
- [[modello-switch-level]]: $R\propto1/W$, resistenze in serie che si sommano.
- [[invertitore-cmos]]: PMOS con $W$ doppia per la stessa $R$.
- [[dimensionamento-dei-dispositivi]]: versioni $k$x.
- [[full-adder]]: dimensionamento delle celle di riporto e somma.
- [[sintesi-dimensionamento-porte-cmos]]: esercizi svolti.
- [[logical-effort]]: dalle larghezze così ottenute si calcola il $g$ di ogni ingresso, cioè $\sum W/(3W_o)$ ([[Lez005-effort.pdf#page=13]]).

## Fonti

- [[richiami-logiche-cmos]]
- [[Lez004-Richiami CMOS.pdf#page=25]], [[Lez004-Richiami CMOS.pdf#page=26]], [[Lez004-Richiami CMOS.pdf#page=27]], [[Lez004-Richiami CMOS.pdf#page=28]]

_Aggiornato: 2026-09-24 — creazione da ingest Lez004-Richiami CMOS.pdf_
_Aggiornato: 2026-09-28 — collegamenti alla Lez005 (electrical & logical effort)_
