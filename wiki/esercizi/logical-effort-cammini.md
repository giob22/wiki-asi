---
tipo: esercizio
argomento: "Ritardo e dimensionamento ottimo di cammini con il metodo electrical & logical effort"
difficoltà: media
---

# Ritardo e dimensionamento con electrical & logical effort

## Metodo

**A. Ritardo di un cammino dato** ([[ritardo-su-un-cammino]])
1. Per ogni stadio $i$: logical effort $g_i$ dell'ingresso usato (tabella o calcolo dalle larghezze, [[logical-effort]]).
2. Capacità d'ingresso di ogni stadio: $C_{in,i} = g_i\,x_i\,C_{go}$ ($x_i$ = fattore di sizing, "$x_i$x").
3. Carico di ogni stadio: $C_{L,i}$ = capacità d'ingresso di **tutte** le porte pilotate + fili.
4. $h_i = C_{L,i}/C_{in,i}$, $f_i = g_ih_i$; ritardo $t_p = t_{p0}\sum f_i$ (con $\max$ sui rami paralleli).
5. Se servono i ps: $t_{p0} = FO4/4$ (1.8 ps nella tecnologia del corso).

**B. Dimensionamento ottimo** ([[effort-complessivo]], [[dimensionamento-ottimo]])
1. Controllare che **non** ci siano fili o diramazioni. Se ci sono, si minimizza la somma numericamente ([[cammini-con-diramazioni]]).
2. $G = \prod g_i$, $H = C_{out}/C_{in}$, $F = GH$.
3. $f_{opt} = F^{1/N}$, $T_{p,min} = N\,f_{opt}\,t_{p0}$.
4. Sizing **a ritroso** dall'uscita: $C_{in,i} = g_iC_{L,i}/f_{opt}$, $x_i = C_{in,i}/(g_iC_{go})$. Il primo stadio deve ritornare al suo valore dato: è la verifica.

## Formule usate

- $t_p = t_{p0}\,g\,h$, $t_{p0} = 0.69R_oC_{go} = FO4/4$ — [[electrical-effort]], [[logical-effort]] ([[Lez005-effort.pdf#page=7]])
- $g$: INV 1, NAND2 4/3, NAND3 5/3, NOR2 5/3, NOR3 7/3 — [[logical-effort]] ([[Lez005-effort.pdf#page=8]])
- $t_p = t_{p0}\sum g_ih_i$ — [[ritardo-su-un-cammino]] ([[Lez005-effort.pdf#page=15]])
- $F = GH$, $H = C_{out}/C_{in}$ — [[effort-complessivo]] ([[Lez005-effort.pdf#page=22]])
- $f_{opt} = F^{1/N}$ — [[dimensionamento-ottimo]] ([[Lez005-effort.pdf#page=25]])

## Casi svolti

**Dati comuni** ([[Lez005-effort.pdf#page=9]]): $t_{p0} = FO4/4 = 1.8$ ps, $C_{go}$ = 0.36 fF.

### Caso 1 — NAND2 1x → invertitore 3x con fili
**Traccia** ([[Lez005-effort.pdf#page=9]]): NAND2 1x (un ingresso a $V_{DD}$), filo $C_1$ = 2 fF, invertitore 3x, filo $C_2$ = 8 fF. Ritardi dei due stadi.
$$
\begin{aligned}
C_{in,1} &= \tfrac43C_{go} = 0.48\ \text{fF}, & C_{L1} &= 3C_{go}+C_1 = 1.08+2 = 3.08\ \text{fF}\\
t_{p1} &= t_{p0}\,g_1h_1 = 1.8\cdot\tfrac43\cdot\frac{3.08}{0.48} = 1.8\cdot8.56 = 15.4\ \text{ps} && \text{(slide: 15 ps)}\\
t_{p2} &= t_{p0}\cdot1\cdot\frac{8}{1.08} = 1.8\cdot7.41 = 13.3\ \text{ps} && \text{(slide: 13 ps)}
\end{aligned}
$$
**Risultato:** 15.4 + 13.3 = 28.7 ps.

### Caso 2 — NAND2 1x → NAND3 3x
**Traccia** ([[Lez005-effort.pdf#page=10]]): come il caso 1, con una NAND3 3x (due ingressi a $V_{DD}$) al posto dell'invertitore.
$$
\begin{aligned}
C_{L1} &= 3\cdot\tfrac53C_{go}+C_1 = 1.8+2 = 3.8\ \text{fF}\\
t_{p1} &= 1.8\cdot\tfrac43\cdot\frac{3.8}{0.48} = 1.8\cdot10.56 = 19.0\ \text{ps} && \text{(slide: 18 ps, con } 4/3\approx1.3)\\
t_{p2} &= 1.8\cdot\tfrac53\cdot\frac{8}{5\cdot0.36} = 1.8\cdot\tfrac53\cdot4.44 = 13.3\ \text{ps} && \text{(slide: 13 ps)}
\end{aligned}
$$
**Risultato:** 32.3 ps. Rispetto al caso 1 rallenta solo lo stadio 1, per il maggior $g$ della porta pilotata.

### Caso 3 — Ritardo del cammino INV → NAND3 → NOR2 → INV (tutti 1x)
**Traccia** ([[Lez005-effort.pdf#page=15]]): carico $5C_{go}$.
$$f = \left(\tfrac53,\ \tfrac53,\ 1,\ 5\right)\quad\Rightarrow\quad T_p = \tfrac{28}{3}t_{p0} = 9.33\,t_{p0} = 16.8\ \text{ps}$$

### Caso 4 — Dimensionamento ottimo dello stesso cammino
**Traccia** ([[Lez005-effort.pdf#page=16]]–[[Lez005-effort.pdf#page=26]]): invertitore d'ingresso minimo; scegliere $X_2$, $X_3$, $X_4$.
$$
G = \tfrac{25}{9},\quad H = 5,\quad F = \tfrac{125}{9} = 13.89,\quad f_{opt} = 13.89^{1/4} = 1.93,\quad T_{p,min} = 4\cdot1.93 = 7.72\,t_{p0}
$$
A ritroso: $C_{in,4} = 5/1.93 = 2.59\,C_{go}$ ⇒ $X_4 = 2.59$; $C_{in,3} = \tfrac53\cdot2.59/1.93 = 2.24\,C_{go}$ ⇒ $X_3 = 1.34$; $C_{in,2} = \tfrac53\cdot2.24/1.93 = 1.93\,C_{go}$ ⇒ $X_2 = 1.16$; $C_{in,1} = 1.93/1.93 = 1$ ✓.
**Risultato:** $X_2 = 1.16$, $X_3 = 1.34$, $X_4 = 2.59$; $T_p = 7.72\,t_{p0}$ = 13.9 ps (da 16.8 ps).

### Caso 5 — Catena di invertitori (appunti)
**Traccia** ([[lezione5_appunti_a_mano.pdf#page=1]]): $t_{p0}$ = 1 ps; invertitori ×1, ×2, ×4 su $8C_{go}$.
$$h_i = 2,\ 2,\ 2\ \Rightarrow\ t_p = t_{p0}(2+2+2) = 6\ \text{ps}$$
🧩 **È già l'ottimo:** $F = H = 8$, $N = 3$, $f_{opt} = 8^{1/3} = 2$ ✓.
🧩 **Con il filo $5C_{go}$ degli appunti** fra ×2 e ×4: $h_2 = (4+5)/2 = 4.5$ ⇒ $t_p = 2+4.5+2 = 8.5$ ps.

### Caso 6 — Logical effort e sizing di una porta complessa (appunti)
**Traccia** ([[lezione5_appunti_a_mano.pdf#page=2]]): $Y = \overline{ABC+DE}$ dimensionata come l'invertitore minimo; blocco 3x con carico $C_L = X\,C_{go}$ sull'ingresso A.
$$g_A = \tfrac{4+3}{3} = \tfrac73,\qquad g_D = \tfrac{4+2}{3} = 2$$
$$\text{1x: } t_p = t_{p0}\cdot\tfrac73\cdot\frac{X}{7/3} = t_{p0}X;\qquad \text{3x: } t_p = t_{p0}\cdot\tfrac73\cdot\frac{X}{7} = t_{p0}\frac X3$$
**Risultato:** $g$ non cambia col sizing, $h$ sì ([[logical-effort]], dove è discussa la svista degli appunti).

### Caso 7 — Il cammino «da intercorso» degli appunti, ritardo e ottimo
**Traccia** ([[lezione5_appunti_a_mano.pdf#page=2]]): INV 1x → NAND2 3x → NOR2 3x → INV 3x → $C_L = 20C_{go}$. (a) Ritardo. (b) 🧩 Dimensionamento ottimo con l'invertitore d'ingresso fisso.

**(a)** Capacità d'ingresso: $C_{go}$, $3\cdot\tfrac43C_{go} = 4C_{go}$, $3\cdot\tfrac53C_{go} = 5C_{go}$, $3C_{go}$.
$$
f = \left(1\cdot\tfrac41,\ \tfrac43\cdot\tfrac54,\ \tfrac53\cdot\tfrac35,\ 1\cdot\tfrac{20}{3}\right) = \left(4,\ \tfrac53,\ 1,\ \tfrac{20}3\right),\qquad t_p = \tfrac{40}{3}t_{p0} = 13.33\,t_{p0} = 24.0\ \text{ps}
$$
**(b)** 🧩
$$
G = 1\cdot\tfrac43\cdot\tfrac53\cdot1 = \tfrac{20}9,\quad H = \frac{20C_{go}}{C_{go}} = 20,\quad F = \tfrac{400}{9} = 44.4,\quad f_{opt} = 44.4^{1/4} = 2.58,\quad T_{p,min} = 4\cdot2.58 = 10.33\,t_{p0}
$$
$$
\begin{aligned}
C_{in,4} &= \frac{1\cdot20C_{go}}{2.582} = 7.75\,C_{go} &&\Rightarrow\ \text{INV } 7.75\text{x}\\
C_{in,3} &= \frac{\tfrac53\cdot7.75C_{go}}{2.582} = 5.00\,C_{go} &&\Rightarrow\ \text{NOR2 } 5.00/\tfrac53 = 3.00\text{x}\\
C_{in,2} &= \frac{\tfrac43\cdot5.00C_{go}}{2.582} = 2.58\,C_{go} &&\Rightarrow\ \text{NAND2 } 2.58/\tfrac43 = 1.94\text{x}\\
C_{in,1} &= \frac{1\cdot2.58C_{go}}{2.582} = 1.00\,C_{go} && ✓
\end{aligned}
$$
**Risultato:** da 13.33 a 10.33 $t_{p0}$ (−22.5 %), cioè da 24.0 a 18.6 ps. Rispetto agli appunti conviene rimpicciolire la NAND (1.94x invece di 3x), lasciare la NOR a 3x e ingrandire molto l'invertitore finale (7.75x), che pilota il carico grande.

### Caso 8 — Cella carry del ripple-carry
**Traccia** ([[Lez005-effort.pdf#page=30]]–[[Lez005-effort.pdf#page=32]]): cella carry $X_c$ (ingresso C, $g = 2$) + invertitore $X_i$, ripetuti a ogni bit. Rapporto ottimo e ritardo per bit.
$$G = 2,\quad H = \frac{2C_{go}X_c}{2C_{go}X_c} = 1,\quad F = 2,\quad f_{opt} = \sqrt2,\quad X_i = \sqrt2X_c,\quad T_{min} = 2\sqrt2\,t_{p0} = 5.09\ \text{ps/bit}$$
Svolgimento completo in [[addizionatore-ripple-carry]].

### Caso 9 — Cammino con fili: impostazione della minimizzazione numerica
**Traccia** ([[Lez005-effort.pdf#page=34]]–[[Lez005-effort.pdf#page=37]]): il cammino del caso 4 con $3C_{go}$ e $2C_{go}$ di filo.
$$\frac{t_p}{t_{p0}} = \tfrac53X_2 + \frac{\tfrac53X_3+3}{X_2} + \frac{X_4+2}{X_3} + \frac5{X_4}$$
**Risultato (slide, `fminsearch`):** $X = (2.117,\ 2.682,\ 3.662)$, $f = (3.53,\ 3.53,\ 2.11,\ 1.37)$, $t_p = 10.53\,t_{p0}$ (somma 🧩 mia). Senza ottimizzare (tutti 1): $14.33\,t_{p0}$.

### Caso 10 — Reconvergent fanout
**Traccia** ([[Lez005-effort.pdf#page=38]]–[[Lez005-effort.pdf#page=40]]): minimizzare $f_1+\max(f_2,f_3)+f_4+f_5$.
**Risultato (slide):** $x = (1.6186,\ 1.6186,\ 3.3686,\ 6.3577)$, $d_{opt} = 16.45$ ([[cammini-con-diramazioni]]).

## Trappole

- **$h$ va calcolato con la capacità d'ingresso vera** della porta pilotata: $g\cdot x\cdot C_{go}$, non $x\cdot C_{go}$. Una NAND3 3x presenta $5C_{go}$, non $3C_{go}$.
- **Per uno stadio 1x isolato $g$ si semplifica** ($g\cdot h = C_L/C_{go}$): il logical effort "si paga" nell'$h$ dello stadio **precedente**.
- **$g$ è per ingresso:** in una porta complessa ogni ingresso ha il suo (carry: $g_A = 4$, $g_C = 2$).
- **$H = C_{out}/C_{in}$ solo senza fili né diramazioni.** Altrimenti si scrivono gli $h_i$ con le capacità aggiuntive e si minimizza la somma.
- **Arrotondamenti:** le slide usano $4/3\approx1.3$ e $t_{p0}\approx1.8$ ps: differenze di qualche % (18 contro 19 ps al caso 2).
- **Dimensionare a ritroso**: si parte dal carico noto e si risale; se non si torna al $C_{in}$ dato dell'ingresso, c'è un errore.
- **$n$ nel ripple-carry**: in $T_{min} = nF^{1/n}t_{p0}$ di p.31, $n = 2$ è il numero di stadi per bit, non il numero di bit.

## Fonti

- [[electrical-logical-effort]], [[appunti-lezione-5]]
- [[Lez005-effort.pdf#page=9]], [[Lez005-effort.pdf#page=10]], [[Lez005-effort.pdf#page=15]] – [[Lez005-effort.pdf#page=26]], [[Lez005-effort.pdf#page=30]] – [[Lez005-effort.pdf#page=40]]
- [[lezione5_appunti_a_mano.pdf#page=1]], [[lezione5_appunti_a_mano.pdf#page=2]]

_Aggiornato: 2026-09-28 — creazione da ingest Lez005-effort.pdf + appunti lezione 5_
