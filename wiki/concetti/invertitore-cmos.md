---
tipo: concetto
importanza_esame: alta
prerequisiti: ["porta-logica-cmos", "pmos", "alpha-power-law"]
fonti_pdf: ["Lez004-Richiami CMOS.pdf#page=3", "Lez004-Richiami CMOS.pdf#page=12"]
---

# Invertitore CMOS

## Definizione

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=3]]

Nell'**invertitore CMOS** la rete di pull-up è un **singolo PMOS** e la rete di pull-down un **singolo NMOS** ([[porta-logica-cmos]]). I gate sono collegati insieme all'ingresso $V_{in}$ e i drain insieme all'uscita $V_{out}$.

- **Livelli logici:** $V_{OH} = V_{DD}$ e $V_{OL} = 0$, **indipendentemente dalle dimensioni dei dispositivi**.
- **Lo studio di una porta CMOS complessa può essere ricondotto a quello di un invertitore equivalente.**

![[lez004-cmos-p3-inverter.png]]
*Figura di [[Lez004-Richiami CMOS.pdf#page=3]]: PMOS in alto (source a $V_{DD}$, dimensioni $W_P/L_P$) e NMOS in basso (source a massa, $W_N/L_N$). Le frecce indicano le tensioni di comando: $V_{SG,P}$ (rossa, dal gate verso il source a $V_{DD}$) e $V_{GS,N}$ (blu, dal gate verso massa).*

## Formule

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=3]]

Tensioni di comando, 🧩 ricavate dallo schema (source del PMOS a $V_{DD}$, source dell'NMOS a massa):
$$V_{GS,N} = V_{in},\qquad V_{SG,P} = V_{DD}-V_{in}$$
| $V_{in}$ | $V_{GS,N}$ | $V_{SG,P}$ | NMOS | PMOS | $V_{out}$ |
|---|---|---|---|---|---|
| 0 | 0 | $V_{DD}$ | spento | acceso | $V_{DD} = V_{OH}$ |
| $V_{DD}$ | $V_{DD}$ | 0 | acceso | spento | $0 = V_{OL}$ |

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=12]]

> 🧮 Formula chiave — invertitore simmetrico:
> $$R_P\approx R_N \iff \left(\frac WL\right)_P\approx 2\left(\frac WL\right)_N$$
> con $R_P$, $R_N$ resistenze equivalenti del [[modello-switch-level]]. Il fattore 2 è il **valore di riferimento** del corso: quello vero dipende dalla tecnologia.

> ⚠️ Refuso in [[Lez004-Richiami CMOS.pdf#page=12]]: la slide scrive «$(W/L)_P\approx2\,(W/L)_P$». Il secondo membro è $(W/L)_N$, come confermano il testo («PMOS con un fattore $W/L$ maggiore rispetto al NMOS») e gli esempi ($2W_o$ contro $W_o$, [[Lez004-Richiami CMOS.pdf#page=15]]).

## Derivazioni

### Derivazione — $V_{OH} = V_{DD}$ e $V_{OL} = 0$ indipendenti dalle dimensioni
**Fonte:** [[Lez004-Richiami CMOS.pdf#page=3]] (affermato)
> 🧩 Derivazione mia

Con $V_{in} = 0$ l'NMOS ha $V_{GS,N} = 0 < V_{TN}$ ed è interdetto: la corrente nell'uscita (a vuoto o su un carico capacitivo carico) è nulla. Il PMOS acceso porta quindi corrente nulla, e questo succede solo con $V_{SD} = 0$ (nel [[modello-mos-primo-ordine]] in triodo $I_D = 0 \Leftrightarrow V_{DS} = 0$). Da qui $V_{out} = V_{DD}$. Con $V_{in} = V_{DD}$ il ragionamento è simmetrico e dà $V_{out} = 0$.
Le dimensioni $W/L$ non intervengono in nessun passaggio: fissano **quanto velocemente** si raggiunge il livello, non il livello.

### Derivazione — Perché $(W/L)_P\approx 2(W/L)_N$ rende $R_P\approx R_N$
**Fonte:** [[Lez004-Richiami CMOS.pdf#page=12]]
**Si parte da:** [[modello-switch-level]] — $R = V_{DD}/(1.4\,I_{sat})$, con $I_{sat} = B(V_{DD}-|V_T|)^\alpha$ e $B\propto W/L$ ([[Lez003-MOS.pdf#page=28]])

$$
\begin{aligned}
R_P \approx R_N &\iff \frac{V_{DD}}{1.4\,I_{satp}} \approx \frac{V_{DD}}{1.4\,I_{satn}} && \text{espressioni di p.10}\\
&\iff I_{satp}\approx I_{satn} && \text{stessa } V_{DD}\\
&\iff B_P(V_{DD}-|V_{TP}|)^{\alpha_P} \approx B_N(V_{DD}-V_{TN})^{\alpha_N} && \alpha\text{-power senza } \lambda
\end{aligned}
$$
A parità di $W/L$ si ha $B_P < B_N$ **a causa della ridotta mobilità delle lacune rispetto agli elettroni** (p.12). Poiché $B\propto W/L$, per pareggiare le correnti bisogna aumentare $(W/L)_P$ di un fattore $\approx B_N/B_P$ (supponendo soglie ed esponenti simili, 🧩), che il corso fissa a 2.

## Spiegazione

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=12]]

- **Perché conviene la simmetria.** Da $t_{pLH} = 0.69R_PC$ e $t_{pHL} = 0.69R_NC$ segue che, con $R_P\approx R_N$, i due ritardi sono **simili**. È vantaggioso: il caso peggiore (il più lento dei due) non è penalizzato da una transizione molto più lenta dell'altra ([[ritardo-di-propagazione]]).
- **Nel seguito del corso il PMOS ha larghezza doppia**: invertitore base $W_N = W_o$, $W_P = 2W_o$ ([[dimensionamento-dei-dispositivi]], [[Lez004-Richiami CMOS.pdf#page=15]]). Lo stesso fattore 2 si usa nelle porte complesse ([[dimensionamento-porte-complesse]]).
- **«Invertitore equivalente».** Una porta complessa, nel caso peggiore, si comporta come un invertitore con una certa $R_P$ e una certa $R_N$. Per questo tutto lo studio del ritardo si fa sull'invertitore e poi si estende ([[dimensionamento-porte-complesse]]).

> 🎯 Esame: livelli logici dell'invertitore e perché non dipendono dalle dimensioni; condizione di simmetria e fattore 2 del PMOS (motivo: mobilità delle lacune).

## Perché importa

È la porta di riferimento per ritardo ([[ritardo-di-propagazione]]), resistenza equivalente ([[modello-switch-level]]) e metrica tecnologica ([[fo4]]).

## Connessioni

- [[porta-logica-cmos]]: caso minimo della struttura PUN/PDN.
- [[pmos]]: la mobilità minore delle lacune impone il fattore 2.
- [[modello-switch-level]]: $R_P$, $R_N$ e simmetria.
- [[dimensionamento-dei-dispositivi]]: invertitori 1x, 2x, 5x.
- [[conduzione-sottosoglia]]: $I_{OFF}$ dell'inverter con ingresso fermo ([[Lez003-MOS.pdf#page=42]]).
- [[bistabile-e-metastabilita]]: due invertitori in anello formano il bistabile dei latch ([[Lez006-latch-registri.pdf#page=3]]).

## Fonti

- [[richiami-logiche-cmos]]
- [[Lez004-Richiami CMOS.pdf#page=3]], [[Lez004-Richiami CMOS.pdf#page=12]]

_Aggiornato: 2026-09-24 — creazione da ingest Lez004-Richiami CMOS.pdf_
_Aggiornato: 2026-10-01 — collegamenti alla Lez006 (latch e registri)_
