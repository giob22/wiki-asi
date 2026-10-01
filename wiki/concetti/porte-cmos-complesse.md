---
tipo: concetto
importanza_esame: alta
prerequisiti: ["porta-logica-cmos"]
fonti_pdf: ["Lez004-Richiami CMOS.pdf#page=23", "Lez004-Richiami CMOS.pdf#page=24"]
---

# Porte CMOS complesse (AOI / OAI)

## Definizione

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=23]]

Con la struttura PUN/PDN ([[porta-logica-cmos]]) si realizzano efficacemente **porte logiche complesse** che implementano funzioni di tipo **and-or-invert (AOI)** oppure **or-and-invert (OAI)**, cioè espressioni AND/OR di ingressi seguite da una negazione.

Lo schema di una porta complessa si ottiene **per semplice ispezione della funzione logica**:
- **pull-down (NMOS):** a ogni operatore **AND** corrisponde la **serie** di due sottoreti; a ogni **OR** il **parallelo** di due sottoreti. Si continua iterativamente fino a blocchi comandati da un **unico segnale**, a cui corrisponde un **singolo NMOS**.
- **pull-up (PMOS):** a ogni **AND** corrisponde il **parallelo** di due sottoreti; a ogni **OR** la **serie**. Si continua fino a blocchi comandati da un unico segnale, a cui corrisponde un **singolo PMOS**.

## Formule

> 🧮 Formula chiave — regole di sintesi ([[Lez004-Richiami CMOS.pdf#page=23]]):
>
> | Operatore in $F$ (con $Y = \overline{F}$) | Pull-down (NMOS) | Pull-up (PMOS) |
> |---|---|---|
> | $X\cdot Z$ (AND) | serie | parallelo |
> | $X + Z$ (OR) | parallelo | serie |
> | singolo ingresso | 1 NMOS | 1 PMOS |

## Derivazioni

### Derivazione — Perché l'uscita è negata e perché le reti sono duali
**Fonte:** [[Lez004-Richiami CMOS.pdf#page=23]] (regole date senza giustificazione)
> 🧩 Derivazione mia

1. **Pull-down.** Un NMOS conduce quando il suo ingresso è 1. Una serie conduce se conducono **tutti** i MOS (AND), un parallelo se ne conduce **almeno uno** (OR). La PDN costruita sulla funzione $F$ conduce quindi esattamente quando $F = 1$, e porta l'uscita a 0: $Y = \overline F$. Per questo si ottengono solo funzioni **invertenti** (AOI/OAI).
2. **Pull-up.** Deve condurre quando $F = 0$, cioè quando $\overline F = 1$ ([[porta-logica-cmos]]: una e una sola rete conduce). Un PMOS conduce quando il suo ingresso è 0, quindi un PMOS comandato da $X$ realizza il letterale $\overline X$.
3. **De Morgan:** $\overline{X\cdot Z} = \overline X+\overline Z$ (AND → OR dei negati → **parallelo** di PMOS) e $\overline{X+Z} = \overline X\cdot\overline Z$ (OR → AND dei negati → **serie**). Da qui la regola duale della PUN.

## Spiegazione

### Esempio: $Y = \overline{A + BCD}$
> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=24]]

![[lez004-cmos-p24-porta-complessa-esempio.png]]
*Figura di [[Lez004-Richiami CMOS.pdf#page=24]], quattro passi da sinistra a destra. (1) Due blocchi generici, PUN (simbolo PMOS) e PDN (simbolo NMOS), entrambi con ingressi A, B, C, D e uscita Y. (2) La PUN diventa la serie di un blocco A e di un blocco comandato da B, C, D. (3) Il blocco BCD della PUN si scompone nel parallelo di tre blocchi B, C, D, in serie ad A. (4) Schema a transistori: PUN = PMOS B, C, D in parallelo (lato $V_{DD}$) in serie al PMOS A; PDN = NMOS A in parallelo alla serie di NMOS B, C, D. Uscita $Y = \overline{A+BCD}$.*

Applicazione delle regole (🧩 passaggi espliciti):
- $F = A + BCD$. L'operatore esterno è un **OR** tra $A$ e $BCD$.
- **PDN:** OR → parallelo di [NMOS A] e [rete di $BCD$]; $BCD$ = AND → serie di NMOS B, C, D.
- **PUN:** OR → serie di [PMOS A] e [rete di $BCD$]; $BCD$ = AND → parallelo di PMOS B, C, D.
- **Verifica con De Morgan:** $\overline{A+BCD} = \overline A\cdot(\overline B+\overline C+\overline D)$, cioè PMOS A in serie al parallelo di B, C, D ✓.

**Numero di transistori** (🧩): 4 NMOS + 4 PMOS = 8, un MOS per ingresso in ciascuna rete.

> 🎯 Esame: data una funzione AOI/OAI, disegnare PDN e PUN per ispezione; spiegare perché l'uscita è negata e perché la PUN è la duale della PDN.

## Perché importa

Una sola porta complessa realizza una funzione che richiederebbe più porte elementari. Il suo ritardo si stima riconducendola a un invertitore equivalente ([[invertitore-cmos]], [[dimensionamento-porte-complesse]]). Il riporto del [[full-adder]] è un esempio (porta AOI + invertitore).

## Connessioni

- [[porta-logica-cmos]]: struttura PUN/PDN e regola «una sola rete conduce».
- [[dimensionamento-porte-complesse]]: come scegliere le $W$ della porta così ottenuta.
- [[full-adder]]: $C_{out}$ e $S$ realizzate con porte complesse.
- [[sintesi-dimensionamento-porte-cmos]]: esercizi.
- [[logical-effort]]: la topologia fissa il $g$ di ogni ingresso; fattorizzare la funzione (es. $\overline{A(B+C)}$) riduce il $g$ di un ingresso critico ([[lezione5_appunti_a_mano.pdf#page=2]]).

## Fonti

- [[richiami-logiche-cmos]]
- [[Lez004-Richiami CMOS.pdf#page=23]], [[Lez004-Richiami CMOS.pdf#page=24]]

_Aggiornato: 2026-09-24 — creazione da ingest Lez004-Richiami CMOS.pdf_
_Aggiornato: 2026-09-28 — collegamenti alla Lez005 (electrical & logical effort)_
