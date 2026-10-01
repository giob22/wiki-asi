---
tipo: entità
categoria: architettura
---

# Addizionatore a propagazione del riporto (ripple-carry)

## Cos'è

> 📄 Fonte: [[Lez005-effort.pdf#page=27]], [[Lez005-effort.pdf#page=28]]

Per sommare due numeri binari $A$ e $B$ su $n$ bit esistono diverse architetture di addizionatori, **alcune più semplici, altre più complicate ma più veloci** (il corso ne studierà altre più avanti). La tecnica **più semplice, ma anche più lenta**, somma le cifre **una ad una, propagando eventualmente il riporto da una cifra a quella successiva**.

Esempio della slide:
```
   11      ← riporto
   1011    A
 + 0011    B
 ------
   1110
```
🧩 Verifica: $1011_2 = 11$, $0011_2 = 3$, $11+3 = 14 = 1110_2$ ✓. I riporti nascono al bit 0 ($1+1 = 10$) e al bit 1 ($1+1+1 = 11$), da cui i due «1» della riga dei riporti.

In hardware l'addizionatore **ripple-carry** è una cascata di **$n$ full-adder** ([[full-adder]]): il riporto d'uscita $c(i+1)$ del bit $i$ è il riporto d'ingresso del bit $i+1$, con $c(0) = 0$.

![[lez005-effort-p27-somma-binaria.png]]
*Figura di [[Lez005-effort.pdf#page=27]]: la somma 1011 + 0011 = 1110 con i riporti (11, in blu).*

![[lez005-effort-p28-ripple-carry.png]]
*Figura di [[Lez005-effort.pdf#page=28]]: a sinistra otto full-adder impilati ($A_0,B_0$ … $A_7,B_7$), con il riporto che sale da $c(0) = 0$ a $c(8)$ e le uscite $y(0)\dots y(7)$. A destra la struttura interna del singolo full-adder: due porte complesse calcolano $\overline{C_{out}}$ e $\overline S$ a partire da $A_i$, $B_i$, $C_i$, e due invertitori danno $C_{out}$ e $S$.*

## Ritardo del cammino del riporto

> 📄 Fonte: [[Lez005-effort.pdf#page=29]]

Mettendo in cascata i full-adder, il cammino critico è quello del riporto (cella carry → invertitore → cella carry del bit successivo → …). **Il ritardo complessivo è $n$ volte il ritardo $c\to C_{out}$ del full-adder.** L'obiettivo è **dimensionare in maniera ottimale la cella che calcola il carry (e il relativo invertitore)**, in modo da **minimizzare il ritardo fra riporto entrante e uscente**.

Negli appunti ([[lezione5_appunti_a_mano.pdf#page=1]]) lo stesso cammino $C_{in}\to C_{out}$ è cerchiato come «percorso critico», con la nota che si potrebbe mettere l'ingresso C vicino all'uscita ([[logical-effort]]).

![[lez005-effort-p29-ripple-cascata.png]]
*Figura di [[Lez005-effort.pdf#page=29]]: due full-adder in cascata. Ogni cella produce $\overline{C}$ (pallino) seguito da un invertitore verso il bit successivo, e $\overline S$ seguito da un invertitore ($S_0$, $S_1$); $C_o = 0$ in basso.*

## Dimensionamento della cella carry

### Parametri di sizing
> 📄 Fonte: [[Lez005-effort.pdf#page=30]]

La cella carry ha tutte le larghezze moltiplicate per $X_c$ (PMOS $4W_oX_c$, NMOS $2W_oX_c$), l'invertitore per $X_i$ (PMOS $2W_oX_i$, NMOS $W_oX_i$):
- con **$X_c = 1$** la cella carry ha la **stessa $R$ di un inverter minimo**;
- con **$X_i = 1$** l'**inverter è minimo**;
- $g_{carry} = 2$ (ingresso C, [[Lez005-effort.pdf#page=13]]), $g_{inv} = 1$.

![[lez005-effort-p30-cella-carry-xc-xi.png]]
*Figura di [[Lez005-effort.pdf#page=30]]: cella carry con larghezze $4W_oX_c$ (PMOS) e $2W_oX_c$ (NMOS), in rosso il fattore $X_c$; invertitore d'uscita $2W_oX_i$ / $W_oX_i$ che produce $C_{out}$.*

### Effort dei due stadi e ottimo
> 📄 Fonte: [[Lez005-effort.pdf#page=31]], [[Lez005-effort.pdf#page=32]]

**Si trascurano, per semplicità, le capacità delle interconnessioni e le capacità della cella somma.** Il cammino è la cascata di due celle che si ripete a ogni bit:

| Stadio | $g$ | $C_{in}$ | Carico | $h$ | $f$ |
|---|---|---|---|---|---|
| cella carry ($X_c$), ingresso C | 2 | $2C_{go}X_c$ | invertitore: $C_{go}X_i$ | $X_i/(2X_c)$ | $X_i/X_c$ |
| invertitore ($X_i$) | 1 | $C_{go}X_i$ | ingresso C della cella successiva: $2C_{go}X_c$ | $2X_c/X_i$ | $2X_c/X_i$ |

> 🧮 Formula chiave ([[Lez005-effort.pdf#page=31]], [[Lez005-effort.pdf#page=32]]):
> $$H = \frac{C_{output}}{C_{input}} = \frac{2C_{go}X_c}{2C_{go}X_c} = 1;\qquad G = g_{carry}\,g_{inv} = 2;\qquad F = GH = 2$$
> $$f_{opt} = F^{1/n} = \sqrt2,\qquad T_{min} = n\,F^{1/n}\,t_{p0} = 2\sqrt2\,t_{p0}\ \text{(per bit)},\qquad X_i = \sqrt2\,X_c$$
> Qui $n = 2$ è il numero di **stadi per bit** (cella + invertitore), non il numero di bit.

> ℹ️ In [[Lez005-effort.pdf#page=31]] la capacità è scritta $C_O$: è $C_{go}$.

![[lez005-effort-p31-carry-h-g-f.png]]
*Figura di [[Lez005-effort.pdf#page=31]]: blocco carry ($X_c$, ingresso C con $2C_{go}X_c$) → $\overline{C_{out}}$ → invertitore ($X_i$, $C_{go}X_i$) → $C_{out}$ → ingresso C della cella successiva ($2C_{go}X_c$). Le linee ondulate azzurre delimitano la cella che si ripete. Sotto: $g$, $h$, $f$ dei due stadi, $H = 1$, $G = 2$, $F = 2$, $f_{opt} = \sqrt2$, $T_{min} = 2\sqrt2\,T_{po}$.*

![[lez005-effort-p32-carry-xi-xc.png]]
*Figura di [[Lez005-effort.pdf#page=32]]: stessa cascata; $f_{opt} = F^{1/n} = \sqrt2$ e $f_{carry} = X_i/X_c = \sqrt2$ ⇒ $X_i = \sqrt2\,X_c$ (in rosso).*

### Derivazione — Effort dei due stadi
**Fonte:** [[Lez005-effort.pdf#page=31]]
$$
\begin{aligned}
h_{carry} &= \frac{C_{go}X_i}{2C_{go}X_c} = \frac{X_i}{2X_c}, & f_{carry} &= g_{carry}h_{carry} = 2\cdot\frac{X_i}{2X_c} = \frac{X_i}{X_c}\\
h_{inv} &= \frac{2C_{go}X_c}{C_{go}X_i} = \frac{2X_c}{X_i}, & f_{inv} &= 1\cdot\frac{2X_c}{X_i} = \frac{2X_c}{X_i}
\end{aligned}
$$
$H = h_{carry}h_{inv} = 1$: il cammino di un bit parte dall'ingresso C di una cella carry e finisce sull'ingresso C della cella successiva, che è identica. Quindi $C_{out} = C_{in}$.

### Derivazione — Ottimo diretto (verifica)
> 🧩 Derivazione mia: si arriva allo stesso risultato senza passare da $F$

Con $r = X_i/X_c$ il ritardo per bit è
$$\frac{T_{bit}}{t_{p0}} = f_{carry}+f_{inv} = r + \frac2r,\qquad \frac{d}{dr}\left(r+\frac2r\right) = 1-\frac2{r^2} = 0\ \Rightarrow\ r = \sqrt2,\qquad T_{bit,min} = \sqrt2+\frac2{\sqrt2} = 2\sqrt2\,t_{p0}$$
Conta **solo il rapporto** $X_i/X_c$. Il valore assoluto di $X_c$ non entra nel ritardo del riporto (in questo modello semplificato) e resta libero per altri vincoli, per esempio il carico presentato agli ingressi A e B o l'area.
**Numeri** (🧩, $t_{p0}$ = 1.8 ps della lezione): $2\sqrt2\cdot1.8 = 5.09$ ps per bit, contro $3\,t_{p0} = 5.4$ ps con $X_i = X_c$. Per $n = 8$ bit: $8\cdot5.09 = 40.7$ ps; per $n = 32$: 163 ps. Il ritardo cresce **linearmente** con $n$: per questo il ripple-carry è il più lento.

![[grafico-carry-ritardo-vs-xi-xc.svg]]
*🧩 Grafico mio dalle formule di [[Lez005-effort.pdf#page=31]]: $f_{carry} = r$ (tratteggio blu), $f_{inv} = 2/r$ (tratteggio arancio) e la somma (nero). Il minimo è a $r = \sqrt2$ e vale $2\sqrt2 \approx 2.83\,t_{p0}$, dove i due effort sono uguali ($\sqrt2$ ciascuno). Con $r = 1$ si ha $3\,t_{p0}$.*

### Cosa si è trascurato
> 🧩 Nota mia sulle ipotesi dichiarate a [[Lez005-effort.pdf#page=31]]

- Il nodo $\overline{C_{out}}$ pilota anche l'ingresso $\overline{C_{out}}$ della **cella somma** ($g = 2$, [[Lez005-effort.pdf#page=14]]): è una **diramazione** fuori dal cammino.
- Ci sono i **fili** fra una cella e l'altra.
- Includendoli, $H\neq1$ e l'ottimo va cercato numericamente ([[cammini-con-diramazioni]]).

## Link ai concetti correlati

- [[full-adder]]: la cella base, con le celle carry e sum.
- [[logical-effort]]: $g_{carry} = 2$ per l'ingresso C, ingresso privilegiato.
- [[dimensionamento-ottimo]]: $f_{opt} = F^{1/n}$, applicato ai due stadi per bit.
- [[effort-complessivo]]: $G = 2$, $H = 1$, $F = 2$.

## Fonti

- [[electrical-logical-effort]], [[appunti-lezione-5]]
- [[Lez005-effort.pdf#page=27]], [[Lez005-effort.pdf#page=28]], [[Lez005-effort.pdf#page=29]], [[Lez005-effort.pdf#page=30]], [[Lez005-effort.pdf#page=31]], [[Lez005-effort.pdf#page=32]]
- [[lezione5_appunti_a_mano.pdf#page=1]]

_Aggiornato: 2026-09-28 — creazione da ingest Lez005-effort.pdf_
