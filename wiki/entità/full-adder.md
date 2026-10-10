---
tipo: entità
categoria: architettura
---

# Full-adder in CMOS

## Cos'è

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=29]]

L'**addizionatore elementare** si usa molto spesso nei circuiti aritmetici (sommatori, moltiplicatori).
- Ingressi: $a$, $b$, $c$. Uscite: **$C_{out}$** (riporto) e **$s$** (somma).
- Le uscite rappresentano in binario la **somma dei tre ingressi**: $s$ ha peso 1, $C_{out}$ ha peso 2.
- Esempio: con $c = 1$, $b = 0$, $a = 1$ la somma è 2, cioè 10 in binario, quindi $C_{out} = 1$ e $s = 0$.

![[lez004-cmos-p29-full-adder-tabella.png]]
*Figura di p.29: simbolo e tabella di verità.*

## Funzioni logiche

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=30]]

> 🧮 Formula chiave:
> $$C_{out} = ab+ac+bc = c\,(a+b)+ab$$
> $$S = a\,\overline b\,\overline c+\overline a\,b\,\overline c+\overline a\,\overline b\,c+a\,b\,c$$
> $$S = \overline{C_{out}}\,(a+b+c)+a\,b\,c$$

- $C_{out}$ si realizza con una porta **AND-OR-INVERT seguita da un invertitore**.
- $s$ è lo **XOR** dei tre ingressi, che **non si realizza facilmente** in CMOS. Conviene quindi esprimerla usando $C_{out}$.

## Cella del riporto

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=31]], [[Lez004-Richiami CMOS.pdf#page=32]]

- **Semplificazione:** nello schema di partenza c'è una rete che conduce quando **A = 0 e B = 0**. In quel caso il parallelo dei PMOS comandati da A e B è comunque acceso, e il circuito si può semplificare.
- **Risultato:** pull-up e pull-down **identici**, con **al massimo due dispositivi in serie**; lo schema di partenza ne aveva tre.
- **Dimensionamento minimo:** NMOS $2W_o$, PMOS $4W_o$.

![[lez004-cmos-p31-cout-originale.png]]
*Figura di p.31: lo schema di partenza, con la rete evidenziata.*

![[lez004-cmos-p32-cout-ottimizzato.png]]
*Figura di p.32: la cella del riporto ottimizzata.*

## Cella della somma

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=33]], [[Lez004-Richiami CMOS.pdf#page=34]]

- **Semplificazione:** la rete evidenziata conduce quando **A, B, C sono 0**. In quel caso il parallelo dei PMOS comandati da A, B, C è sempre acceso, e la porta si semplifica.
- **Risultato:** pull-up e pull-down **identici**, con **al massimo tre dispositivi in serie**; lo schema di partenza ne aveva quattro.
- **Dimensionamento minimo:** sui rami con 2 MOS in serie NMOS $2W_o$ e PMOS $4W_o$; sulla serie A–B–C NMOS $3W_o$ e PMOS $6W_o$.

![[lez004-cmos-p34-somma-ottimizzata.png]]
*Figura di p.34: la cella della somma ottimizzata.*

## Schema completo

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=35]], [[Lez004-Richiami CMOS.pdf#page=36]]

Il full-adder è «**AOI + inverter**» due volte: una porta per $\overline{C_{out}}$ con il suo invertitore, e una porta per $\overline S$ (che usa $\overline{C_{out}}$) con il suo invertitore.

![[lez004-cmos-p36-full-adder-blocchi.png]]
*Figura di p.36: la rappresentazione semplificata a blocchi.*

## Logical effort delle celle (Lezione 5)

> 📄 Fonte: [[Lez005-effort.pdf#page=13]], [[Lez005-effort.pdf#page=14]]

| Cella | $g_A$ | $g_B$ | $g_C$ | $g_{\overline{C_{out}}}$ |
|---|---|---|---|---|
| carry | 4 | 4 | **2** | — |
| sum | 5 | 5 | 5 | 2 |

Nella cella del riporto l'ingresso **C** ha il logical effort più basso: è l'ingresso del riporto entrante, cioè del cammino critico del [[addizionatore-ripple-carry]].

> 🎯 Esame: tabella e funzioni; perché si scrive $S$ con $C_{out}$; le semplificazioni e il dimensionamento delle due celle.

## Link ai concetti correlati

- [[porte-cmos-complesse]], [[dimensionamento-porte-complesse]], [[logical-effort]], [[addizionatore-ripple-carry]], [[sintesi-dimensionamento-porte-cmos]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta, senza derivazioni_
