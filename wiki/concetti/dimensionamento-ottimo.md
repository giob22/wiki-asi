---
tipo: concetto
importanza_esame: alta
prerequisiti: ["effort-complessivo", "ritardo-su-un-cammino"]
fonti_pdf: ["Lez005-effort.pdf#page=16", "Lez005-effort.pdf#page=17", "Lez005-effort.pdf#page=23", "Lez005-effort.pdf#page=24", "Lez005-effort.pdf#page=25", "Lez005-effort.pdf#page=26", "lezione5_appunti_a_mano.pdf#page=2"]
---

# Dimensionamento ottimo di un cammino

## Definizione

> 📄 Fonte: [[Lez005-effort.pdf#page=16]], [[Lez005-effort.pdf#page=17]]

Dato un cammino con l'**ingresso fissato** (nell'esempio l'invertitore d'ingresso è ad area minima) e il **carico finale fissato**, si cercano i **fattori di sizing** delle porte intermedie ($X_2$, $X_3$, $X_4$) che **minimizzano il ritardo complessivo**. Bisogna calcolare **la somma degli effort** delle gate e minimizzarla rispetto a $X_2$, $X_3$, $X_4$.

Per il cammino INV (1) → NAND3 ($X_2$) → NOR2 ($X_3$) → INV ($X_4$) → $C_L = 5C_{go}$:

| Stadio | $g_i$ | $h_i$ | $f_i = g_ih_i$ |
|---|---|---|---|
| 1 | 1 | $(5/3)X_2$ | $(5/3)X_2$ |
| 2 | 5/3 | $X_3/X_2$ | $(5/3)(X_3/X_2)$ |
| 3 | 5/3 | $(3/5)(X_4/X_3)$ | $X_4/X_3$ |
| 4 | 1 | $5/X_4$ | $5/X_4$ |

$$t_p = t_{p0}\sum h_ig_i = t_{p0}\sum f_i = t_{p0}\left[\frac53X_2+\frac53\frac{X_3}{X_2}+\frac{X_4}{X_3}+\frac5{X_4}\right] = f(X_2, X_3, X_4)$$

**La somma degli effort non sembra facilmente minimizzabile.** Si sfrutta allora il fatto che **il prodotto degli effort è facile da calcolare** e non dipende dal sizing ([[effort-complessivo]]).

![[lez005-effort-p17-cammino-dimensionabile.png]]
*Figura di [[Lez005-effort.pdf#page=17]]: cammino con invertitore d'ingresso 1, NAND3 $X_2$, NOR2 $X_3$, invertitore $X_4$, carico $C_L = 5C_{go}$; capacità d'ingresso $C_{go}$, $(5/3)C_{go}X_2$, $(5/3)C_{go}X_3$, $C_{go}X_4$; tabella di $g_i$, $h_i$, $f_i$ e la somma da minimizzare. La slide di p.16 ha lo stesso cammino con il testo del problema.*

## Formule

> 🧮 Formula chiave ([[Lez005-effort.pdf#page=25]], [[Lez005-effort.pdf#page=31]], [[Lez005-effort.pdf#page=33]]):
> $$f_1 = f_2 = \dots = f_N = f_{opt} = F^{1/N},\qquad T_{p,min} = N\,F^{1/N}\,t_{p0},\qquad F = GH$$
> **Con il dimensionamento ottimo i ritardi dei vari stadi sono uguali fra loro**: l'effort è lo stesso per tutti gli stadi.
> **Validità:** cammino senza diramazioni né capacità di filo (altrimenti $F$ dipende dal sizing: [[cammini-con-diramazioni]]).

| Simbolo | Significato | Unità |
|---|---|---|
| $N$ | numero di stadi del cammino (nelle slide anche $n$) | — |
| $F$ | effort complessivo, $G\cdot H$ | — |
| $f_{opt}$ | effort ottimo di ogni stadio | — |
| $T_{p,min}$ | ritardo minimo del cammino | s |
| $X_i$ | fattore di sizing dello stadio $i$ | — |

## Derivazioni

### Derivazione — Minimo di una somma a prodotto costante ($n = 3$)
**Fonte:** [[Lez005-effort.pdf#page=23]], [[Lez005-effort.pdf#page=24]]
**Problema:** minimizzare $x + y + z$ sapendo che $xyz = K$ ($K$ costante).
$$
\begin{aligned}
z &= \frac{K}{xy} && \text{elimino } z \text{ con il vincolo}\\
f(x,y) &= x + y + \frac{K}{xy} && \text{funzione di due variabili libere}\\
\frac{\partial f}{\partial x} &= 1-\frac{K}{x^2y} = 0\ \Rightarrow\ y = Kx^{-2} && \text{derivo } K x^{-1}y^{-1} \text{ rispetto a } x\\
\frac{\partial f}{\partial y} &= 1-\frac{K}{xy^2} = 0\ \Rightarrow\ x = Ky^{-2} && \text{simmetrico}\\
x &= K\,(Kx^{-2})^{-2} = K\cdot K^{-2}x^4 = \frac{x^4}{K} && \text{sostituisco la prima nella seconda}\\
x^3 &= K\ \Rightarrow\ x = K^{1/3} && \text{divido per } x \neq 0\\
y &= K\,(K^{1/3})^{-2} = K^{1/3},\qquad z = \frac{K}{K^{1/3}K^{1/3}} = K^{1/3} &&
\end{aligned}
$$
**L'ottimo si ottiene quando i tre valori sono uguali fra loro**, e vale $3K^{1/3}$.

### Derivazione — Caso generale con $N$ termini
> 🧩 Generalizzazione mia (le slide fanno $n = 3$ e poi applicano il risultato con $n = 4$)

**Disuguaglianza fra media aritmetica e geometrica** (per numeri positivi):
$$\frac{f_1+f_2+\dots+f_N}{N}\ \ge\ \sqrt[N]{f_1f_2\cdots f_N} = F^{1/N}\qquad\Rightarrow\qquad\sum_i f_i\ \ge\ N\,F^{1/N}$$
L'uguaglianza vale **se e solo se** tutti gli $f_i$ sono uguali. Quindi $T_{p,min} = N F^{1/N}t_{p0}$, raggiunto con $f_i = F^{1/N}$ per ogni $i$. Stesso risultato delle derivate parziali, per qualunque $N$.

### Derivazione — L'idea degli appunti: perché conviene che siano uguali
> 📄 Fonte: [[lezione5_appunti_a_mano.pdf#page=2]] («$F = \prod f$: voglio minimizzare la somma delle $f$ utilizzando la produttoria»)

Negli appunti si scrive $m + m + m + m = f_1+f_2+f_3+f_4$ con $f_1f_2f_3f_4 = m^4$. Sopra due dei termini sono annotati «2» e «$m/2$»: un modo di vedere che **sbilanciare peggiora**. 🧩 Esplicitando: $2m\cdot m\cdot\tfrac m2\cdot m = m^4$ (stesso prodotto), ma $2m + m + \tfrac m2 + m = 4.5m > 4m$.
Poi gli appunti rifanno la derivazione per tre termini: $f_1f_2f_3 = K$ ⇒ $f_1 = K/(f_2f_3)$, $S = f_2+f_3+K/(f_2f_3)$, $dS/df_2 = 0$ ⇒ $f_2^2f_3 = K$ ⇒ $f_3 = K/f_2^2$.
> ℹ️ Negli appunti la derivata è scritta «$1 + K/(f_3f_2^2)$»: il segno corretto è **meno**, $\partial S/\partial f_2 = 1 - K/(f_2^2f_3)$ (come a [[Lez005-effort.pdf#page=24]]). Il risultato $f_2^2f_3 = K$ che segue è quello giusto. Anche «$f_1+f_2\cdot f_4\cdot f_3 = m^4$» va letto come prodotto $f_1f_2f_3f_4$.

![[lez005-appunti-p2-minimizzazione.png]]
*Appunti [[lezione5_appunti_a_mano.pdf#page=2]]: «la produttoria delle $h$ è indipendente dal dimensionamento»; $F = \prod f$; il confronto $m+m+m+m$ (con le annotazioni 2 e $m/2$); la derivazione con $f_1f_2f_3 = K$ fino a $f_3 = K/f_2^2$.*

![[lez005-effort-p24-minimo-somma-prodotto.png]]
*Figura di [[Lez005-effort.pdf#page=24]]: la derivazione per $n = 3$ riportata sopra; in rosso $x = y = z = K^{1/3}$, «l'ottimo si ottiene quando i tre valori sono uguali fra loro».*

### Derivazione — Ottimo dell'esempio
**Fonte:** [[Lez005-effort.pdf#page=25]], [[Lez005-effort.pdf#page=26]]
$$
\begin{aligned}
F &= GH = \frac{125}{9} = 13.89 && G = 25/9,\ H = 5\\
f_{opt} &= F^{1/4} = 13.89^{0.25} = \sqrt{\sqrt{13.89}} = \sqrt{3.727} = 1.93 && N = 4\\
T_p &= t_{p0}(f_1+f_2+f_3+f_4) = 4\cdot1.93\,t_{p0} = 7.72\,t_{p0} &&
\end{aligned}
$$
**Ricavo i sizing** imponendo $f_i = 1.93$ stadio per stadio (p.26):
$$
\begin{aligned}
f_1 &= \tfrac53X_2 = 1.93 &&\Rightarrow\ X_2 = 1.93\cdot\tfrac35 = 1.16\\
f_2 &= \tfrac53\,\tfrac{X_3}{X_2} = 1.93 &&\Rightarrow\ X_3 = 1.93\cdot\tfrac35\cdot1.158 = 1.34\\
f_3 &= \tfrac{X_4}{X_3} = 1.93 &&\Rightarrow\ X_4 = 1.93\cdot1.342 = 2.59\\
f_4 &= \tfrac5{X_4} = 1.93 &&\Rightarrow\ X_4 = 5/1.93 = 2.59\ ✓
\end{aligned}
$$
L'ultima equazione è una **verifica**: con 4 stadi e 3 incognite, il quarto vincolo è soddisfatto automaticamente perché il prodotto è fissato.
**Confronto:** con $X_2 = X_3 = X_4 = 1$ il ritardo era $9.33\,t_{p0}$ ([[Lez005-effort.pdf#page=15]]); l'ottimo lo porta a $7.72\,t_{p0}$, cioè −17 %. 🧩 Con $t_{p0}$ = 1.8 ps: da 16.8 a 13.9 ps.
> ⚠️ Refuso in [[Lez005-effort.pdf#page=25]]: «con $X_2 = X_3 = X_4 = 1$ avevamo inizialmente $T_p = 9.93\,t_{po}$». Il valore di p.15 è **9.33** $t_{p0}$ (= 28/3).

![[lez005-effort-p25-ottimo-f.png]]
*Figura di [[Lez005-effort.pdf#page=25]]: $F = 125/9$, $f_1 = \dots = f_4 = (125/9)^{1/4} = 1.93$, $T_p = 4t_{po}\cdot1.93 = 7.72\,t_{po}$; «con il dimensionamento ottimo i ritardi dei vari stadi sono uguali fra loro».*

![[lez005-effort-p26-ottimo-x.png]]
*Figura di [[Lez005-effort.pdf#page=26]]: le quattro equazioni $f_i = 1.93$ e i sizing $X_2 = 1.16$, $X_3 = 1.34$, $X_4 = 2.59$.*

![[grafico-effort-per-stadio.svg]]
*🧩 Grafico mio con i valori delle slide: effort dei quattro stadi in quattro casi. Senza fili: tutti 1x (p.15, somma 9.33) e ottimo (p.25–26, tutti 1.93, somma 7.72). Con i fili di [[Lez005-effort.pdf#page=34]]: tutti 1x (14.33, calcolo mio) e ottimo numerico (p.37, 10.53). Senza fili l'ottimo livella gli stadi sulla linea $F^{1/4}$; con i fili no ([[cammini-con-diramazioni]]).*

## Spiegazione

### Ricetta per il progetto
> 🧩 Sintesi mia del procedimento di pp. 22–26

1. Calcolare $G = \prod g_i$, $H = C_{out}/C_{in}$, $F = GH$.
2. $f_{opt} = F^{1/N}$, $T_{p,min} = N\,f_{opt}\,t_{p0}$.
3. Dimensionare **partendo dall'uscita**. Ogni stadio deve avere $g_i\,C_{L,i}/C_{in,i} = f_{opt}$, quindi
$$C_{in,i} = \frac{g_i\,C_{L,i}}{f_{opt}},\qquad x_i = \frac{C_{in,i}}{g_iC_{go}}$$
e il $C_{in,i}$ trovato diventa il carico $C_{L,i-1}$ dello stadio precedente.

**Verifica sull'esempio:**
$$
\begin{aligned}
C_{in,4} &= 1\cdot5C_{go}/1.93 = 2.59\,C_{go} &&\Rightarrow X_4 = 2.59\\
C_{in,3} &= \tfrac53\cdot2.59\,C_{go}/1.93 = 2.24\,C_{go} &&\Rightarrow X_3 = 2.24/\tfrac53 = 1.34\\
C_{in,2} &= \tfrac53\cdot2.24\,C_{go}/1.93 = 1.93\,C_{go} &&\Rightarrow X_2 = 1.93/\tfrac53 = 1.16\\
C_{in,1} &= 1\cdot1.93\,C_{go}/1.93 = 1.00\,C_{go} && ✓\ \text{l'ingresso minimo torna}
\end{aligned}
$$

### Esempio — La catena degli appunti è già ottima
> 🧩 Esempio mio sulla catena di [[lezione5_appunti_a_mano.pdf#page=1]]: invertitori ×1, ×2, ×4 su $8C_{go}$

$G = 1$, $H = 8C_{go}/C_{go} = 8$, $F = 8$, $N = 3$ ⇒ $f_{opt} = 8^{1/3} = 2$. Gli appunti hanno proprio $f_i = 2$ per ogni stadio ($t_p = t_{p0}(2+2+2)$): la catena ×1, ×2, ×4 cresce di un fattore costante 2 ed è il dimensionamento ottimo.

### Esempio — Il cammino "da intercorso" degli appunti
> 🧩 Esempio mio sul cammino di [[lezione5_appunti_a_mano.pdf#page=2]] (svolto per esteso in [[logical-effort-cammini]], caso 7)

INV 1x → NAND2 → NOR2 → INV → $20C_{go}$: $G = 20/9$, $H = 20$, $F = 400/9 = 44.4$, $f_{opt} = 44.4^{1/4} = 2.58$, $T_{p,min} = 4\cdot2.58 = 10.33\,t_{p0}$. Sizing: NAND2 1.94x, NOR2 3.00x, INV 7.75x. Con il dimensionamento degli appunti (3x, 3x, 3x) il ritardo era $13.33\,t_{p0}$.

> 🎯 Esame: impostare la somma degli effort in funzione dei sizing; spiegare perché si passa al prodotto; dimostrare che a prodotto fisso la somma è minima con termini uguali (derivate per $n = 3$); calcolare $f_{opt}$, $T_{p,min}$ e i sizing, partendo dall'uscita.

## Perché importa

È il risultato principale della tecnica: il ritardo minimo di un cammino dipende solo da $G$, $H$ e $N$, e il dimensionamento ottimo si trova con una radice $N$-esima e qualche divisione. Si applica, ad esempio, alla cella di riporto dell'[[addizionatore-ripple-carry]].

## Connessioni

- [[effort-complessivo]]: $F = GH$ fisso è il vincolo del problema.
- [[ritardo-su-un-cammino]]: la somma da minimizzare.
- [[cammini-con-diramazioni]]: quando $F$ non è fisso serve una minimizzazione numerica.
- [[dimensionamento-dei-dispositivi]]: il compromesso "driver grande = carico grande per lo stadio prima" della Lez004, ora risolto quantitativamente.
- [[fo4]]: nell'esempio $f_{opt}$ = 1.93, cioè ogni stadio ha un ritardo pari a circa metà di un FO4 (🧩: $1.93\,t_{p0}$ contro $4\,t_{p0}$).
- [[flusso-di-progetto-semicustom]]: l'in-place optimization dei CAD (buffer, dimensioni delle celle) applica automaticamente queste idee ([[Lez002-TecnicheDiProgetto.pdf#page=28]]).

## Fonti

- [[electrical-logical-effort]], [[appunti-lezione-5]]
- [[Lez005-effort.pdf#page=16]], [[Lez005-effort.pdf#page=17]], [[Lez005-effort.pdf#page=23]], [[Lez005-effort.pdf#page=24]], [[Lez005-effort.pdf#page=25]], [[Lez005-effort.pdf#page=26]]
- [[lezione5_appunti_a_mano.pdf#page=2]]

_Aggiornato: 2026-09-28 — creazione da ingest Lez005-effort.pdf + appunti lezione 5_
_Aggiornato: 2026-10-02 — collegamenti alle Lez001/Lez002_
