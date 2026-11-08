---
tipo: esercizio
argomento: seconda serie di pseudoesercizi sul modello della prima prova intercorso (porte complesse con variabile ripetuta, ritardo di un cammino, Elmore, dimensionamento ottimo con capacità aggiuntive, ripetitori)
difficoltà: media
---

# Pseudoesercizi sul modello della prima prova intercorso — serie 2

Seconda serie di cinque esercizi, uno per ciascuna tipologia A–E di [[prima-prova-intercorso]], con **dati e porte diversi** dalla serie 1 ([[pseudoesercizi-prima-prova]]). Come nella prova (e nel tuo ripasso) **gli Es. 2 e 3 riusano le porte progettate nell'Es. 1**. Prima le **tracce** (da svolgere senza guardare), poi le **soluzioni** con tutti i passaggi.

> 🧩 Esercizi e numeri sono inventati da me sul modello della prova: **non vengono da un PDF del corso**. Le formule sono quelle del corso, con il link accanto a ogni uso. Dove c'è una convenzione ancora da confermare col docente compare ❓. Tutti i risultati numerici sono stati ricalcolati con uno script.

**Convenzioni comuni** (le stesse della serie 1):

- invertitore di riferimento: NMOS $W_o$, PMOS $2W_o$, resistenza $R_o$, capacità d'ingresso $C_{go}=3\,C_0$ con $C_0=C_{ox}W_oL_o$ → [[Lez005-effort.pdf#page=3]], [[Lez005-effort.pdf#page=7]];
- una cella «$k\times$» ha $C_{in}=k\,g\,C_{go}$ e resistenza di uscita $R_o/k$; $g=C_{in}/C_{go}$ a parità di resistenza (stesso $R$ dell'invertitore nel caso peggiore) → [[Lez005-effort.pdf#page=7]];
- fili: $R=R_\square L/W$, $C=c\,L$, modello a π, $R$ trascurabile se $\lesssim 20\,\%$ di $R_{driver}$ → [[ripasso-porte-ritardi-memorie-interconnessioni]] §20.

| # | Tipologia | Novità rispetto alla serie 1 |
|---|---|---|
| 1 | A — porta complessa, logical effort | tre porte; una con 3 NMOS in serie; una con variabile ripetuta (forma espansa e fattorizzata) |
| 2 | B — ritardo di un cammino | usa le porte dell'Es. 1; diramazione; effetto della forma fattorizzata |
| 3 | C — rete ramificata, Elmore | usa le porte dell'Es. 1; due uscite; domanda inversa su $L_3$ |
| 4 | D — dimensionamento ottimo | capacità aggiuntiva di filo con minimizzazione numerica; domanda inversa su $C_L$ |
| 5 | E — ripetitori | $K^*$ non intero, valutazione di $\tau(K)$, soglia con diramazione |

---

# Parte 1 — Tracce

## Esercizio 1 — Porte complesse (tipologia A)

Disegnare gli schemi a transistor delle porte che implementano

$$y_1=\overline{A_1+B_1\cdot C_1},\qquad y_2=\overline{(A_2+B_2)\cdot C_2\cdot D_2},\qquad y_3=\overline{A_3\cdot B_3+C_3\cdot B_3}$$

in CMOS completo, progettando i circuiti in modo che i tempi di propagazione siano simmetrici (nel **caso peggiore**, resistenza equivalente uguale a quella dell'invertitore di riferimento). Il rapporto fra le correnti di saturazione di NMOS e PMOS di pari dimensioni, a $V_{GS_n}=V_{SG_p}$, vale $I_{sat,n}/I_{sat,p}=2$. Valori minimi $W_o=L_o=32\ \text{nm}$, capacità di un MOSFET ad area minima $C_0=C_{ox}W_oL_o=0.12\ \text{fF}$.

1. Disegna le reti di pull-down e pull-up di $y_1$, $y_2$, $y_3$ (come scritte) e indica la larghezza di ogni MOS in funzione di $W_o$.
2. Calcola il logical effort $g$ di ogni ingresso.
3. Calcola $C_{go}$ e la capacità d'ingresso di ogni ingresso in fF.
4. Per $y_3$ la variabile $B_3$ compare due volte: riscrivila in forma fattorizzata, ridisegnala e confronta $g_{B_3}$ e numero di MOS con la forma data. Quale conviene?
5. Per $y_2$: quale ingresso carica meno lo stadio precedente? A quale colleghi il segnale che arriva per ultimo?

## Esercizio 2 — Ritardo di un cammino (tipologia B)

Utilizzando le porte dell'Es. 1 si analizzi il ritardo del cammino che va dal segnale $X$ alla capacità $C_L=12\,C_{go}$. Si trascuri l'effetto delle interconnessioni. Il segnale attraversa nell'ordine: un invertitore **8×**; la porta $y_2$ **4×** (ingresso $C_2$); la porta $y_1$ **2×** (ingresso $B_1$); la porta $y_3$ **3×**, nella forma data dell'Es. 1 (ingresso $B_3$). $t_{p0}=2.5\ \text{ps}$, $C_{go}$ dell'Es. 1.

1. Calcola il ritardo $t_{p,X\to C_L}$ e indica lo stadio più lento.
2. Ricava $R_o$ e la resistenza dell'invertitore 8×.
3. All'uscita di $y_2$ (cioè sul nodo di ingresso di $y_1$) è collegato anche un invertitore **2×**. Come cambia il ritardo? *(Solo questa modifica.)*
4. $y_3$ viene realizzata nella forma **fattorizzata** (stessa taglia 3×, stesso ingresso $B_3$). Come cambia il ritardo rispetto al caso base? *(Solo questa modifica.)*
5. Ripeti il calcolo con **entrambe** le modifiche dei punti 3 e 4.

## Esercizio 3 — Rete di interconnessioni con diramazioni (tipologia C)

Utilizzando i risultati degli esercizi precedenti si consideri la porta $y_1$ **8×** ($R_o$ del punto 2 dell'Es. 2, approssimato a $10\ \text{k}\Omega$) che pilota un filo $L_1$. Il filo si divide in due rami: $L_2$ verso l'ingresso $A_3$ della porta $y_3$ **3×** (forma fattorizzata) e $L_3$ verso un invertitore **4×**. Dati: $R_\square=0.08\ \Omega/\square$, $W=40\ \text{nm}$, $c=0.15\ \text{fF}/\mu\text{m}$, $C_{go}$ dell'Es. 1, $L_1=30\ \mu\text{m}$, $L_2=150\ \mu\text{m}$, $L_3=250\ \mu\text{m}$.

1. Calcola $R_i$ e $C_i$ di ogni segmento e le capacità di ingresso dei due carichi (non sono date: si ricavano dalla taglia, $C_{in}=k\cdot g\cdot C_{go}$, con $g$ della porta $y_3$ nella forma fattorizzata).
2. Quali resistenze si possono trascurare rispetto a quella del driver? (soglia 20 %)
3. Disegna il circuito equivalente con i modelli a π e la capacità di ogni nodo.
4. Calcola con Elmore $\tau$ e $t_p$ fino all'ingresso della porta e fino all'invertitore. Quale uscita è più lenta?
5. Quanto sbagli, sul ramo della porta, trascurando $R_1$?
6. *Domanda inversa:* massimo valore di $L_3$ per cui il ritardo fino all'invertitore resta $\le 70\ \text{ps}$.

## Esercizio 4 — Dimensionamento ottimo (tipologia D)

Il segnale attraversa un invertitore **4×** (taglia fissa), una NAND2 e una NOR2 (taglie libere), e carica $C_L=225\,C_{go}$. $t_{p0}=2.5\ \text{ps}$.

1. Calcola $F$, il numero di stadi $n$, l'effort ottimo $f_{opt}$, le taglie di NAND2 e NOR2 e il ritardo.
2. *Dimensionamento bloccato:* la NOR2 ha taglia fissata a **30×**. Spezza il cammino in sotto-percorsi, ricalcola e dì di quanto peggiora.
3. *Capacità di filo:* fra NAND2 e NOR2 c'è un filo di capacità $C_w=20\,C_{go}$ (resistenza trascurabile). Scrivi $t_p/t_{p0}$ in funzione delle taglie. Quanto vale con le taglie del punto 1? E con quelle ottime (ricavate numericamente)?
4. *Percorso multiplo:* all'uscita della NAND2 si collega anche un invertitore **12×**. Mantenendo le taglie del punto 1, di quanto cambia il ritardo? Vale ancora la produttoria?
5. *Domanda inversa* (circuito base del punto 1: senza il filo del punto 3 e senza l'invertitore 12× del punto 4): qual è il massimo $C_L$ per cui il ritardo resta $\le 30\ \text{ps}$ (a) se le taglie vengono **riottimizzate** per ogni $C_L$? (b) se le taglie restano **quelle del punto 1** (NAND2 15×, NOR2 45×)? Perché i due risultati sono diversi?

## Esercizio 5 — Convenienza dei ripetitori (tipologia E)

Un invertitore **20×** ($R_o=10\ \text{k}\Omega$) pilota, con un filo di lunghezza $L$, un altro invertitore **20×**. Dati: $C_{go}=0.3\ \text{fF}$ (qui diverso dall'Es. 1), $R_\square=0.1\ \Omega/\square$, $W=40\ \text{nm}$, $c=0.15\ \text{fF}/\mu\text{m}$. I eventuali ripetitori sono **invertitori 20×, uguali al driver** (stessa $R_{DR}$ e stessa capacità di ingresso del carico).

1. Per $L=400\ \mu\text{m}$ conviene inserire ripetitori? Quanti? Calcola $\tau$ senza e con ripetitori.
2. Per $L=200\ \mu\text{m}$ conviene? Di quanto migliora $\tau$?
3. Il filo da $200\ \mu\text{m}$ ha in fondo una diramazione $L_2=20\ \mu\text{m}$ che termina su un invertitore **4×**. La risposta cambia?
4. Da quale lunghezza $L^*$ in poi i ripetitori sono convenienti (caso base e con diramazione)?

---

# Parte 2 — Soluzioni

## Soluzione 1 — Porte complesse

> 📄 Fonte del metodo: dimensionamento nel caso peggiore → [[Lez004-Richiami CMOS.pdf#page=25]]; $g=C_{in}/C_{go}$ → [[Lez005-effort.pdf#page=7]]; stesso procedimento dell'Es. 1 di [[prima-prova-intercorso]] e della Soluzione 1 di [[pseudoesercizi-prima-prova]].

**Regola usata:** ogni transistor si dimensiona sul **cammino in serie più lungo** a cui appartiene: $W_N=n_{serie}\,W_o$ per gli NMOS, $W_P=n_{serie}\cdot2W_o$ per i PMOS (il PMOS di riferimento è $2W_o$ perché $I_{sat,n}/I_{sat,p}=2$). Un transistor da solo in parallelo si considera nel caso peggiore con $n_{serie}=1$. Poi $C_{in}=C'_{ox}L\,\sum W=C_0\,\sum (W/W_o)$ sommando i MOS pilotati dall'ingresso, e $g=C_{in}/C_{go}=\sum(W/W_o)/3$.

### $y_1=\overline{A_1+B_1C_1}$ (AOI21)
- **Pull-down:** $A_1$ in parallelo a ($B_1$ serie $C_1$). Cammini: $A_1$ (1 MOS), $B_1$–$C_1$ (2 in serie) $\Rightarrow$ NMOS $A_1$: $W_o$; $B_1,C_1$: $2W_o$.
- **Pull-up (duale):** $A_1$ in serie a ($B_1$ parallelo $C_1$). Ogni cammino ha 2 PMOS in serie $\Rightarrow$ PMOS tutti $2\cdot2W_o=4W_o$.

$$
\begin{aligned}
g_{A_1}&=\frac{1+4}{3}=\frac53 && \text{un NMOS } W_o \text{ e un PMOS } 4W_o\\
g_{B_1}=g_{C_1}&=\frac{2+4}{3}=2 && \text{un NMOS } 2W_o \text{ e un PMOS } 4W_o
\end{aligned}
$$

### $y_2=\overline{(A_2+B_2)\,C_2\,D_2}$
- **Pull-down:** ($A_2$ parallelo $B_2$) serie $C_2$ serie $D_2$. Ogni cammino ha **3 NMOS in serie** $\Rightarrow$ NMOS tutti $3W_o$.
- **Pull-up (duale):** ($A_2$ serie $B_2$) parallelo $C_2$ parallelo $D_2$. $A_2,B_2$: 2 in serie $\Rightarrow$ $4W_o$; $C_2,D_2$ da soli $\Rightarrow$ $2W_o$.

$$
\begin{aligned}
g_{A_2}=g_{B_2}&=\frac{3+4}{3}=\frac73\\
g_{C_2}=g_{D_2}&=\frac{3+2}{3}=\frac53
\end{aligned}
$$

### $y_3=\overline{A_3B_3+C_3B_3}$ (come scritta)
- **Pull-down:** ($A_3$ serie $B_3$) parallelo ($C_3$ serie $B_3$): **due** NMOS distinti per $B_3$, tutti con 2 in serie $\Rightarrow$ $2W_o$.
- **Pull-up:** ($A_3$ parallelo $B_3$) serie ($C_3$ parallelo $B_3$): due PMOS distinti per $B_3$, 2 in serie $\Rightarrow$ $4W_o$.

$$
\begin{aligned}
g_{A_3}=g_{C_3}&=\frac{2+4}{3}=2\\
g_{B_3}&=\frac{2\cdot2+2\cdot4}{3}=\frac{12}{3}=4 && B_3 \text{ pilota 2 NMOS } (2W_o) \text{ e 2 PMOS } (4W_o)
\end{aligned}
$$

### Punto 3 — capacità in fF
$$C_{go}=3\,C_0=3\cdot0.12\ \text{fF}=0.36\ \text{fF},\qquad C_{in}=g\,C_{go}$$

| Ingresso | $g$ | $C_{in}$ |
|---|---|---|
| $A_1$ | $5/3$ | $0.60\ \text{fF}$ |
| $B_1,C_1$ | $2$ | $0.72\ \text{fF}$ |
| $A_2,B_2$ | $7/3$ | $0.84\ \text{fF}$ |
| $C_2,D_2$ | $5/3$ | $0.60\ \text{fF}$ |
| $A_3,C_3$ | $2$ | $0.72\ \text{fF}$ |
| $B_3$ (espansa) | $4$ | $1.44\ \text{fF}$ |

(controllo diretto: $C_{in,A_1}=(1+4)\,C_0=0.60\ \text{fF}$ ✓.)

### Punto 4 — $y_3$ fattorizzata
$A_3B_3+C_3B_3=B_3\,(A_3+C_3)$, quindi $y_3=\overline{B_3\,(A_3+C_3)}$.
- **Pull-down:** $B_3$ serie ($A_3$ parallelo $C_3$): 2 in serie $\Rightarrow$ tutti $2W_o$.
- **Pull-up:** $B_3$ parallelo ($A_3$ serie $C_3$): $B_3$ da solo $\Rightarrow$ $2W_o$; $A_3,C_3$ in serie $\Rightarrow$ $4W_o$.

$$
\begin{aligned}
g_{B_3}&=\frac{2+2}{3}=\frac43 && C_{in,B_3}=0.48\ \text{fF}\\
g_{A_3}=g_{C_3}&=\frac{2+4}{3}=2 && \text{invariati}
\end{aligned}
$$

La funzione è la stessa, ma $g_{B_3}$ scende da $4$ a $4/3$ e i MOS da 8 a 6: **conviene fattorizzare**. 🧩 Lo stesso accade in [[prima-prova-intercorso]] (forma con variabile ripetuta). Il $g$ dipende dalla struttura, non dalla funzione logica.

### Punto 5 — ingresso più leggero
Per $y_2$ l'ingresso che carica meno è $C_2$ (o $D_2$): $g=5/3<7/3$. ❓ Il segnale che arriva per ultimo si collega al MOS **più vicino all'uscita** della pila (convenzione ancora da confermare col docente, come in [[prima-prova-intercorso]]): perché i nodi interni della pila siano già nello stato giusto quando commuta.

**Ipotesi:** $L$ minima per tutti i MOS; capacità parassite interne e di giunzione trascurate; $\mu_n/\mu_p=2$ equivalente a $I_{sat,n}/I_{sat,p}=2$.

---

## Soluzione 2 — Ritardo di un cammino

> 📄 Fonte: $t_p=t_{p0}\,g\,h$ → [[Lez005-effort.pdf#page=7]]; somma sugli stadi → [[Lez005-effort.pdf#page=15]]; $t_{p0}=0.69\,R_oC_{go}$ → [[Lez005-effort.pdf#page=4]].

### Capacità d'ingresso degli stadi (in unità di $C_{go}$)
$$
\begin{aligned}
C_{in,inv}&=8\\
C_{in,y_2}&=4\cdot g_{C_2}=4\cdot\tfrac53=\tfrac{20}{3}\approx6.67 && \text{taglia} \times g\\
C_{in,y_1}&=2\cdot g_{B_1}=2\cdot2=4\\
C_{in,y_3}&=3\cdot g_{B_3}=3\cdot4=12 && \text{forma espansa}\\
C_L&=12
\end{aligned}
$$

### Punto 1 — ritardo del cammino
$$
\begin{aligned}
f_{inv}&=1\cdot\frac{20/3}{8}=\tfrac56\approx0.833 && \text{carico}=C_{in,y_2}\\
f_{y_2}&=\tfrac53\cdot\frac{4}{20/3}=\tfrac53\cdot\tfrac35=1 && \text{carico}=C_{in,y_1}\\
f_{y_1}&=2\cdot\frac{12}{4}=6 && \text{carico}=C_{in,y_3}\\
f_{y_3}&=4\cdot\frac{12}{12}=4 && \text{carico}=C_L\\[4pt]
\sum f&=\tfrac56+1+6+4=\tfrac{71}{6}\approx11.83\\
t_p&=2.5\ \text{ps}\cdot\tfrac{71}{6}=29.6\ \text{ps}
\end{aligned}
$$
Contributi: $2.1$, $2.5$, $15.0$, $10.0\ \text{ps}$, somma $29.6\ \text{ps}$ ✓. **Lo stadio più lento è $y_1$** ($f=6$): pilota l'ingresso $B_3$ di $y_3$, che pesa $12\,C_{go}$, tre volte la propria $C_{in}=4\,C_{go}$.

### Punto 2 — resistenze
$$R_o=\frac{t_{p0}}{0.69\,C_{go}}=\frac{2.5\cdot10^{-12}}{0.69\cdot0.36\cdot10^{-15}}\ \Omega\approx10.06\ \text{k}\Omega,\qquad R_{inv\,8\times}=\frac{R_o}{8}\approx1.26\ \text{k}\Omega$$
**Sanity check:** $R_o\approx10\ \text{k}\Omega$ è il valore usato nel corso (e nell'Es. 3).

### Punto 3 — invertitore 2× sul nodo $y_2\to y_1$
Il carico di $y_2$ aumenta di $2\,C_{go}$:
$$
\begin{aligned}
f'_{y_2}&=\tfrac53\cdot\frac{4+2}{20/3}=\tfrac53\cdot\tfrac{18}{20}=\tfrac32\\
\Delta f&=\tfrac32-1=\tfrac12\ \Rightarrow\ \Delta t_p=0.5\cdot2.5\ \text{ps}=1.25\ \text{ps}\\
t_p'&=29.6+1.25=30.8\ \text{ps}
\end{aligned}
$$
(Si crea anche il cammino dell'inverter 2×: la traccia non dà il suo carico, quindi si valuta il cammino principale.)

### Punto 4 — $y_3$ fattorizzata
Con $g_{B_3}=4/3$ l'ingresso $B_3$ pesa $C_{in,y_3}=3\cdot\tfrac43=4\,C_{go}$ invece di $12\,C_{go}$:
$$
\begin{aligned}
f'_{y_1}&=2\cdot\frac{4}{4}=2 && \text{era 6}\\
f'_{y_3}&=\tfrac43\cdot\frac{12}{4}=4 && \text{invariato: } f=C_L/(3\,C_{go})\text{ non dipende da } g\\
\sum f&=\tfrac56+1+2+4=\tfrac{47}{6}\approx7.83\ \Rightarrow\ t_p=2.5\cdot7.83=19.6\ \text{ps}
\end{aligned}
$$
**Risparmio: $10.0\ \text{ps}$** ($-34\,\%$). Lezione: ultimo stadio $f$ identico, ma il $g$ **più basso** dell'ingresso alleggerisce il carico dello stadio precedente.

### Punto 5 — entrambe
$f'_{y_2}=3/2$ (carico $4+2$), $f'_{y_1}=2$:
$$\sum f=\tfrac56+\tfrac32+2+4=\tfrac{25}{3}\approx8.33\ \Rightarrow\ t_p=8.33\cdot2.5=20.8\ \text{ps}$$
(gli effetti si sommano perché agiscono su stadi diversi: $19.6+1.25=20.8\ \text{ps}$ ✓).

**Ipotesi:** ingressi con commutazione istantanea, parassiti interni trascurati, fili trascurati.

---

## Soluzione 3 — Rete con diramazioni

> 📄 Fonte: Elmore $\tau_i=\sum_kC_kR_{k,i}$, $t_p\approx0.69\,\tau_i$ → [[Lez008-interconnessioni.pdf#page=28]]; più uscite → [[Lez008-interconnessioni.pdf#page=30]]; modello a π → [[Lez008-interconnessioni.pdf#page=33]]; stesso metodo della Soluzione 3 di [[pseudoesercizi-prima-prova]].

### Punto 1 — $R_i$ e $C_i$
$r=R_\square/W=0.08\ \Omega/0.04\ \mu\text{m}=2\ \Omega/\mu\text{m}$.
$$
\begin{aligned}
R_1&=2\cdot30=60\ \Omega, & C_1&=0.15\cdot30=4.5\ \text{fF}\\
R_2&=2\cdot150=300\ \Omega, & C_2&=0.15\cdot150=22.5\ \text{fF}\\
R_3&=2\cdot250=500\ \Omega, & C_3&=0.15\cdot250=37.5\ \text{fF}
\end{aligned}
$$
Carichi: $C_A=C_{in,A_3}=3\cdot g_{A_3}\cdot C_{go}=3\cdot2\cdot0.36=2.16\ \text{fF}$ (porta 3×, $g=2$ in entrambe le forme); $C_B=4\cdot0.36=1.44\ \text{fF}$ (invertitore 4×). Driver: $R_{DR}=R_o/8=10\ \text{k}\Omega/8=1.25\ \text{k}\Omega$.

### Punto 2 — resistenze trascurabili
$$\frac{R_1}{R_{DR}}=\frac{60}{1250}=4.8\,\%\ (<20\,\%\Rightarrow\text{trascurata}),\qquad \frac{R_2}{R_{DR}}=24\,\%,\quad\frac{R_3}{R_{DR}}=40\,\%\ (\text{si mantengono})$$

### Punto 3 — equivalente a π
Con $R_1$ trascurata il giunto $J$ coincide con l'uscita del driver. Capacità dei nodi:

| Nodo | Capacità | Valore |
|---|---|---|
| $J$ | $C_1/2+C_1/2+C_2/2+C_3/2$ | $4.5+11.25+18.75=34.5\ \text{fF}$ |
| $A$ | $C_2/2+C_A$ | $11.25+2.16=13.41\ \text{fF}$ |
| $B$ | $C_3/2+C_B$ | $18.75+1.44=20.19\ \text{fF}$ |

Somma $=34.5+13.41+20.19=68.1\ \text{fF}=C_{tot}$ (controllo: $C_1+C_2+C_3+C_A+C_B=4.5+22.5+37.5+2.16+1.44=68.1$ ✓). Resistenze: $R_{DR}$ sorgente→$J$; $R_2$ $J\to A$; $R_3$ $J\to B$.

### Punto 4 — Elmore
$$
\begin{aligned}
\tau_A&=R_{DR}\,C_{tot}+R_2\,C_A^{nodo} && \text{la resistenza in comune con } A \text{ per } C_J,C_B \text{ è } R_{DR}\\
&=1250\ \Omega\cdot68.1\ \text{fF}+300\ \Omega\cdot13.41\ \text{fF}\\
&=85.125\ \text{ps}+4.023\ \text{ps}=89.15\ \text{ps}\\
t_{p,A}&\approx0.69\cdot89.15=61.5\ \text{ps}\\[6pt]
\tau_B&=85.125\ \text{ps}+R_3\,C_B^{nodo}=85.125+500\cdot20.19\cdot10^{-3}\ \text{ps}=85.125+10.095=95.22\ \text{ps}\\
t_{p,B}&\approx0.69\cdot95.22=65.7\ \text{ps}
\end{aligned}
$$
(uso $1\ \Omega\cdot1\ \text{fF}=1\ \text{fs}$). **L'uscita $B$ (invertitore) è la più lenta**: $L_3$ è lungo e il suo $R_3=500\ \Omega$ pesa $10\ \text{ps}$ contro i $4\ \text{ps}$ di $R_2$.

**Sanity check:** $R_{DR}C_{tot}=85\ \text{ps}$ domina, come nella serie 1; le $R_i$ dei rami aggiungono il 5 % ($R_2$) e il 12 % ($R_3$).

### Punto 5 — errore trascurando $R_1$
$$\Delta\tau_A=R_1\Bigl(C_{tot}-\tfrac{C_1}{2}\Bigr)=60\ \Omega\cdot(68.1-2.25)\ \text{fF}=60\cdot65.85\ \text{fs}=3.95\ \text{ps}$$
Il termine $C_{tot}-C_1/2$ è la capacità a valle di $R_1$ nel modello a π (la metà $C_1/2$ a monte non la vede). Errore $=3.95/89.15=4.4\,\%$, coerente con il $4.8\,\%$ del punto 2. Lo stesso $\Delta\tau$ vale per $B$ ($4.1\,\%$ di $\tau_B$). Trascurare $R_1$ è lecito.

### Punto 6 — domanda inversa su $L_3$
Con $R_3=2L_3$ [Ω] e $C_3=0.15L_3$ [fF] ($L_3$ in µm), la parte indipendente da $L_3$ è $C_1+C_2+C_A+C_B=30.6\ \text{fF}$:
$$
\begin{aligned}
\tau_B(L_3)&=R_{DR}\,(30.6+0.15L_3)+2L_3\,(0.075L_3+1.44) && \text{fs, con } R_{DR}=1250\ \Omega\\
&=0.15\,L_3^2+(187.5+2.88)\,L_3+38\,250 && 1250\cdot0.15=187.5;\ 2\cdot1.44=2.88
\end{aligned}
$$
Controllo con $L_3=250$: $0.15\cdot62500+190.38\cdot250+38250=95\,220\ \text{fs}=95.22\ \text{ps}$ ✓ (punto 4).

Vincolo $t_p\le70\ \text{ps}\Rightarrow\tau\le70/0.69=101.45\ \text{ps}=101\,449\ \text{fs}$:
$$
\begin{aligned}
0.15L_3^2+190.38L_3-63\,199&=0 && 101\,449-38\,250\\
L_3&=\frac{-190.38+\sqrt{190.38^2+4\cdot0.15\cdot63\,199}}{2\cdot0.15}=\frac{-190.38+272.33}{0.3}\\
&\approx273\ \mu\text{m}
\end{aligned}
$$
**Sanity check:** a 250 µm si hanno $65.7\ \text{ps}$; mancano $6.2\ \text{ps}$ di $\tau$ e la pendenza $d\tau/dL_3\approx190+0.3\cdot260\approx268\ \text{fs/}\mu\text{m}$ dà $+23\ \mu\text{m}$ ✓. A 273 µm $R_3=546\ \Omega=44\,\%$ di $R_{DR}$: restare nell'ipotesi «$R_3$ mantenuta» è corretto. 🧩 Tenendo anche $R_1$ il limite scende a circa $258\ \mu\text{m}$ (ricalcolato numericamente).

**Ipotesi:** Elmore a un polo, $R_1$ trascurata, nessun accoppiamento tra le linee.

---

## Soluzione 4 — Dimensionamento ottimo

> 📄 Fonte: $F=GH$ → [[Lez005-effort.pdf#page=22]]; $f_{opt}=F^{1/n}$ → [[Lez005-effort.pdf#page=24]]; $H\neq C_{out}/C_{in}$ con fili e diramazioni, minimizzazione numerica → [[Lez005-effort.pdf#page=35]], [[Lez005-effort.pdf#page=37]]; stesso procedimento della Soluzione 4 di [[pseudoesercizi-prima-prova]].

### Punto 1 — caso base
$$
\begin{aligned}
G&=g_{inv}\,g_{NAND2}\,g_{NOR2}=1\cdot\tfrac43\cdot\tfrac53=\tfrac{20}{9}\\
H&=\frac{C_L}{C_{in,inv}}=\frac{225\,C_{go}}{4\,C_{go}}=56.25\\
F&=G\,H=\tfrac{20}{9}\cdot56.25=125\\
n&=3 && \text{inv, NAND2, NOR2; } C_L \text{ non si conta}\\
f_{opt}&=F^{1/3}=\sqrt[3]{125}=5
\end{aligned}
$$
**Taglie** (da $h=f/g$ e $C_{in}$ dello stadio successivo $=h\cdot C_{in}$ dello stadio):
$$
\begin{aligned}
h_{inv}&=\tfrac51=5 &&\Rightarrow C_{in,NAND2}=5\cdot4=20\,C_{go}\ \Rightarrow\ \text{taglia}=20/\tfrac43=15\times\\
h_{NAND2}&=\tfrac{5}{4/3}=\tfrac{15}{4} &&\Rightarrow C_{in,NOR2}=\tfrac{15}{4}\cdot20=75\,C_{go}\ \Rightarrow\ \text{taglia}=75/\tfrac53=45\times\\
h_{NOR2}&=\tfrac{5}{5/3}=3 &&\Rightarrow C_L=3\cdot75=225\,C_{go}\ \checkmark
\end{aligned}
$$
**Ritardo:** $T_p=3\cdot5\cdot t_{p0}=15\cdot2.5\ \text{ps}=37.5\ \text{ps}$.

### Punto 2 — NOR2 bloccata a 30×
$C_{in,NOR2}=30\cdot\tfrac53\,C_{go}=50\,C_{go}$ è un dato: il cammino si spezza.
- *Sotto-percorso 1* (inv 4× → NAND2, carico $=C_{in,NOR2}$): $G_1=\tfrac43,\ H_1=\tfrac{50}{4}=12.5,\ F_1=\tfrac{50}{3}\approx16.67,\ n_1=2,\ f_1=\sqrt{F_1}\approx4.082$.
- *Sotto-percorso 2* (solo NOR2): $f_2=\tfrac53\cdot\tfrac{225}{50}=7.5$.

$$
\begin{aligned}
C_{in,NAND2}&=f_1\cdot4\,C_{go}=16.33\,C_{go}\ \Rightarrow\ \text{taglia}=16.33/\tfrac43\approx12.2\times\\
T_p&=t_{p0}\,(2\cdot4.082+7.5)=15.66\,t_{p0}=39.2\ \text{ps}
\end{aligned}
$$
Rispetto ai $37.5\ \text{ps}$ del caso libero: $+1.7\ \text{ps}$ ($+4.4\,\%$). Il vincolo toglie un grado di libertà, quindi non può migliorare.

### Punto 3 — capacità di filo $C_w=20\,C_{go}$
Con $x_2$ = taglia NAND2 e $x_3$ = taglia NOR2: $C_{in,NAND2}=\tfrac43x_2$, $C_{in,NOR2}=\tfrac53x_3$.
$$
\begin{aligned}
f_{inv}&=1\cdot\frac{\tfrac43x_2}{4}=\frac{x_2}{3}\\
f_{NAND2}&=\tfrac43\cdot\frac{\tfrac53x_3+20}{\tfrac43x_2}=\frac{\tfrac53x_3+20}{x_2} && \text{il filo si somma al carico}\\
f_{NOR2}&=\tfrac53\cdot\frac{225}{\tfrac53x_3}=\frac{225}{x_3}\\[4pt]
\frac{t_p}{t_{p0}}&=\frac{x_2}{3}+\frac{\tfrac53x_3+20}{x_2}+\frac{225}{x_3}
\end{aligned}
$$
Moltiplicando gli effort le taglie non si semplificano più: **$H$ dipende dal dimensionamento** e non vale $f_{opt}=F^{1/n}$ ([[Lez005-effort.pdf#page=35]]).
- *Con le taglie del punto 1* ($x_2=15$, $x_3=45$): $5+\tfrac{75+20}{15}+5=16.33\ \Rightarrow\ t_p=40.8\ \text{ps}$ ($+3.3\ \text{ps}$).
- *Ottimo numerico* (🧩 annullo le derivate parziali: $\tfrac13=\tfrac{\frac53x_3+20}{x_2^2}$ e $\tfrac{5}{3x_2}=\tfrac{225}{x_3^2}$, e le risolvo per iterazione; il corso usa `fminsearch`): $x_2\approx17.4$, $x_3\approx48.4$, effort $5.79,\ 5.79,\ 4.64$, somma $16.23\Rightarrow t_p=40.6\ \text{ps}$.

Il guadagno rispetto alle taglie del punto 1 è di soli $0.25\ \text{ps}$ ($0.6\,\%$), ma **gli effort all'ottimo non sono più uguali**: i primi due stadi (che «vedono» il filo) sono più alti dell'ultimo.

### Punto 4 — percorso multiplo
Con le taglie del punto 1 ($C_{in,NOR2}=75\,C_{go}$, $C_{in,NAND2}=20\,C_{go}$) l'invertitore 12× aggiunge $12\,C_{go}$ al carico della NAND2:
$$
\begin{aligned}
f'_{NAND2}&=\tfrac43\cdot\frac{75+12}{20}=5.8 && \text{era } 5\\
\Delta T_p&=0.8\cdot2.5\ \text{ps}=2.0\ \text{ps}\ \Rightarrow\ T_p=39.5\ \text{ps}
\end{aligned}
$$
**Non vale più la produttoria**: l'invertitore 12× è un ramo fuori dal cammino e $H\neq C_L/C_{in}$ (come in [[Lez005-effort.pdf#page=33]]); per riottimizzare si scrive il ritardo con il carico in più e lo si minimizza numericamente.

### Punto 5 — domanda inversa su $C_L$
**(a) Taglie riottimizzate per ogni $C_L$.** Vale $T_p=3\,F^{1/3}t_{p0}\le30\ \text{ps}=12\,t_{p0}$:
$$
\begin{aligned}
F^{1/3}&\le4\ \Rightarrow\ F\le64\\
F&=G\,\frac{C_L}{C_{in,inv}}=\tfrac{20}{9}\cdot\frac{C_L}{4\,C_{go}}=\tfrac59\frac{C_L}{C_{go}}\\
\frac{C_L}{C_{go}}&\le\tfrac95\cdot64=115.2\ \Rightarrow\ C_L\le115.2\cdot0.36\ \text{fF}\approx41.5\ \text{fF}
\end{aligned}
$$
(🧩 usa $C_{go}$ dell'Es. 1.) **Sanity check:** a $C_L=225\,C_{go}$ si ha $37.5\ \text{ps}$; dimezzando quasi il carico il ritardo scende a $30\ \text{ps}$, perché dipende dalla **radice cubica** di $F$: $(225/115.2)^{1/3}=1.25=37.5/30$ ✓.

**(b) Taglie fisse del punto 1** (inv 4×, NAND2 15×, NOR2 45×, ottime solo per $C_L=225\,C_{go}$). I primi due stadi non vedono $C_L$, il terzo sì:
$$
\begin{aligned}
f_1+f_2&=5+5=10 && \text{punto 1, indipendenti da } C_L\\
f_3&=g_{NOR2}\frac{C_L}{C_{in,NOR2}}=\tfrac53\cdot\frac{C_L}{75\,C_{go}}=\frac{C_L}{45\,C_{go}} && C_{in,NOR2}=\tfrac53\cdot45\,C_{go}=75\,C_{go}\\
10+\frac{C_L}{45\,C_{go}}&\le12\ \Rightarrow\ \frac{C_L}{C_{go}}\le90\ \Rightarrow\ C_L\le90\cdot0.36\ \text{fF}=32.4\ \text{fF}
\end{aligned}
$$
**Sanity check:** a $C_L=225\,C_{go}$ si ha $10+5=15\,t_{p0}=37.5\ \text{ps}$ ✓ (punto 1).

**Perché (a) e (b) differiscono.** Le taglie del punto 1 sono ottime solo per $C_L=225\,C_{go}$. Con le taglie fisse il carico in più ricade tutto sull'ultimo stadio, mentre riottimizzando lo si ripartisce sui tre stadi con $f=F^{1/3}$ uguale. Per questo $90\,C_{go}<115.2\,C_{go}$, cioè $32.4\ \text{fF}<41.5\ \text{fF}$; controllo: con le taglie fisse a $115.2\,C_{go}$ si avrebbe $10+2.56=12.56\,t_{p0}=31.4\ \text{ps}>30\ \text{ps}$.

**Ipotesi:** $g$ costante, taglie libere salvo dove indicato, fili senza resistenza al punto 3.

---

## Soluzione 5 — Ripetitori

> 📄 Fonte: $\tau_{tot}(K)=R_{DR}C_T+R_TC_L+K\,R_{DR}C_L+\tfrac{R_TC_T}{2K}$, $K^*=\sqrt{R_TC_T/(2R_{DR}C_L)}$ e condizione $\tfrac12R_TC_T>2R_{DR}C_L$ → [[Lez008-interconnessioni.pdf#page=58]], [[Lez008-interconnessioni.pdf#page=59]], [[ripasso-porte-ritardi-memorie-interconnessioni]] §22; stesso metodo della Soluzione 5 di [[pseudoesercizi-prima-prova]].

Dati comuni ($K$ = numero di tratti uguali; ripetitori inseriti $=K-1$):
$$
\begin{aligned}
r&=\frac{R_\square}{W}=\frac{0.1}{0.04}=2.5\ \Omega/\mu\text{m}, & c&=0.15\ \text{fF/}\mu\text{m}\\
R_{DR}&=\frac{R_o}{20}=500\ \Omega, & C_L&=20\cdot0.3=6\ \text{fF}\\
2\,R_{DR}\,C_L&=2\cdot500\ \Omega\cdot6\ \text{fF}=6\ \text{ps}
\end{aligned}
$$
(i ripetitori sono uguali al driver, cioè 20×: ognuno ha resistenza $R_{DR}=500\ \Omega$ e capacità di ingresso $C_L=6\ \text{fF}$, la stessa del carico finale. La formula di $\tau(K)$ lo assume, quindi non serve scegliere una taglia.)

### Punto 1 — $L=400\ \mu\text{m}$
$$
\begin{aligned}
R_T&=2.5\cdot400=1000\ \Omega, & C_T&=0.15\cdot400=60\ \text{fF}\\
R_TC_T&=1000\ \Omega\cdot60\ \text{fF}=60\ \text{ps}, & \tfrac12R_TC_T&=30\ \text{ps}
\end{aligned}
$$
$30\ \text{ps}>6\ \text{ps}\Rightarrow$ **conviene**. Numero ottimo:
$$K^*=\sqrt{\frac{R_TC_T}{2R_{DR}C_L}}=\sqrt{\frac{60\ \text{ps}}{6\ \text{ps}}}=\sqrt{10}\approx3.16$$
$K^*$ non è intero: si valuta $\tau(K)=R_{DR}C_T+R_TC_L+K\,R_{DR}C_L+\tfrac{R_TC_T}{2K}=30+6+3K+\tfrac{30}{K}\ \text{ps}$.

| $K$ | 1 (senza) | 2 | **3** | 4 | 5 |
|---|---|---|---|---|---|
| $\tau$ [ps] | 69.0 | 57.0 | **55.0** | 55.5 | 57.0 |
| $t_p=0.69\tau$ [ps] | 47.6 | 39.3 | **37.9** | 38.3 | 39.3 |

Scelta: $K=3$ tratti, cioè **2 ripetitori**; il ritardo scende da $69\ \text{ps}$ a $55\ \text{ps}$ ($-20\,\%$). **Sanity check:** attorno a $K^*$ il minimo è piatto ($K=3$ e $K=4$ differiscono di $0.5\ \text{ps}$).

### Punto 2 — $L=200\ \mu\text{m}$
$$R_T=500\ \Omega,\quad C_T=30\ \text{fF},\quad R_TC_T=15\ \text{ps},\quad \tfrac12R_TC_T=7.5\ \text{ps}$$
$7.5\ \text{ps}>6\ \text{ps}\Rightarrow$ **conviene, ma per poco**. $K^*=\sqrt{15/6}=1.58\Rightarrow K=2$ (1 ripetitore). $\tau(K)=15+3+3K+\tfrac{7.5}{K}$: $\tau(1)=28.5\ \text{ps}$, $\tau(2)=27.75\ \text{ps}$ → guadagno **$0.75\ \text{ps}$** ($2.6\,\%$). Coerente con $\tau(2)-\tau(1)=R_{DR}C_L-\tfrac{R_TC_T}{4}=3-3.75=-0.75\ \text{ps}$.

### Punto 3 — con la diramazione
$R_b=2.5\cdot20=50\ \Omega=10\,\%$ di $R_{DR}$: resistenza trascurabile. La sua **capacità** è
$$C_b=c\,L_2+C_{in,4\times}=0.15\cdot20+4\cdot0.3=4.2\ \text{fF}$$
e sta **solo in fondo alla linea**, non su ogni ripetitore: i ripetitori restano 20× con ingresso $C_L=6\ \text{fF}$, e solo l'ultimo tratto vede $C_L+C_b$. Per questo $C_b$ **non** si somma a $C_L$ nel termine $K\,R_{DR}C_L$. 🧩 Si rifà Elmore stadio per stadio ($K$ tratti da $R_T/K$ e $C_T/K$; il carico dello stadio $i$ è $C_L$, tranne l'ultimo che ha $C_L+C_b$):
$$
\begin{aligned}
\tau_i&=R_{DR}\Bigl(\tfrac{C_T}{K}+C_{next,i}\Bigr)+\tfrac{R_T}{K}\Bigl(\tfrac{C_T}{2K}+C_{next,i}\Bigr) && \text{un tratto: driver e filo a }\pi\\
\sum_iC_{next,i}&=K\,C_L+C_b && K-1 \text{ ingressi di ripetitore} + (C_L+C_b)\\
\tau(K)&=R_{DR}C_T+R_TC_L+K\,R_{DR}C_L+\frac{R_TC_T}{2K}+\underbrace{R_{DR}C_b+\frac{R_TC_b}{K}}_{\text{termini nuovi}} && \text{somma sui } K \text{ stadi}
\end{aligned}
$$
Con $R_{DR}C_b=500\cdot4.2\ \text{fs}=2.1\ \text{ps}$ e $R_TC_b=500\cdot4.2\ \text{fs}=2.1\ \text{ps}$:
$$\tau(K)=15+3+2.1+3K+\frac{7.5+2.1}{K}=20.1+3K+\frac{9.6}{K}\ \text{ps}$$
$\tau(1)=32.7\ \text{ps}$ (era $28.5$), $\tau(2)=30.9\ \text{ps}$, $\tau(3)=32.3\ \text{ps}$. La diramazione **alza il ritardo** ($+4.2\ \text{ps}$ senza ripetitori), ma i ripetitori **convengono di più**:
$$\tau(1)-\tau(2)=\frac{R_TC_T}{4}+\frac{R_TC_b}{2}-R_{DR}C_L=3.75+1.05-3=1.8\ \text{ps}\quad(5.5\,\%)$$
contro $0.75\ \text{ps}$ del caso base. Il motivo è il termine $R_TC_b/K$: con un ripetitore a metà l'ultimo tratto ha resistenza $R_T/2$ davanti a $C_b$ invece di $R_T$. Il costo di un ripetitore ($R_{DR}C_L=3\ \text{ps}$) resta lo stesso, perché la diramazione non è duplicata. **Sanity check:** $\tau(1)$ coincide con il calcolo diretto $R_{DR}(C_T+C_L+C_b)+R_T(\tfrac{C_T}{2}+C_L+C_b)=20.1+12.6=32.7\ \text{ps}$ ✓.

> ❓ **Non è nelle slide.** [[Lez008-interconnessioni.pdf#page=57]]–[[Lez008-interconnessioni.pdf#page=59]] danno solo il caso con carico finale uguale all'ingresso dei ripetitori; i termini $R_{DR}C_b+R_TC_b/K$ sono una mia derivazione (🧩). Se all'esame si applica il criterio delle slide sostituendo $C_L$ con $C_L+C_b$, si ha $2R_{DR}C_{L,tot}=2\cdot500\cdot10.2\ \text{fs}=10.2\ \text{ps}>7.5\ \text{ps}$, cioè «non conviene più» (soglia $L^*=233\ \mu\text{m}$): attribuisce però $C_b$ a **ogni** ripetitore. Da confermare col docente quale ragionamento si aspetta.

### Punto 4 — lunghezza critica
$$
\begin{aligned}
\tfrac12\,(rL^*)(cL^*)&=2R_{DR}C_L && \text{pareggio}\\
L^{*2}&=\frac{4R_{DR}C_L}{r\,c}=\frac{12\ \text{ps}}{0.375\ \text{fs/}\mu\text{m}^2}=32\,000\ \mu\text{m}^2 && rc=2.5\cdot0.15=0.375\ \Omega\,\text{fF/}\mu\text{m}^2\\
L^*&\approx179\ \mu\text{m}
\end{aligned}
$$
🧩 Con la diramazione la soglia $\tau(1)=\tau(2)$ diventa $\tfrac{R_TC_T}{4}+\tfrac{R_TC_b}{2}=R_{DR}C_L$, cioè (con $R_T=rL$, $C_T=cL$):
$$
\begin{aligned}
\frac{rc}{4}L^2+\frac{rC_b}{2}L&=R_{DR}C_L\\
0.09375\,L^2+5.25\,L-3000&=0 && \tfrac{0.375}{4},\ \tfrac{2.5\cdot4.2}{2},\ R_{DR}C_L=3000\ \text{fs}\\
L^*&=\frac{-5.25+\sqrt{5.25^2+4\cdot0.09375\cdot3000}}{2\cdot0.09375}=\frac{-5.25+33.95}{0.1875}\approx153\ \mu\text{m}
\end{aligned}
$$
La diramazione **abbassa** la soglia, da $179$ a $153\ \mu\text{m}$. **Controllo:** $200\ \mu\text{m}$ è sopra entrambe, quindi i ripetitori convengono nel caso base e con la diramazione ✓ (punti 2 e 3); con la diramazione $K^*=\sqrt{9.6/3}=1.79\Rightarrow K=2$. Per le unità: $\Omega\cdot\text{fF}=\text{fs}$.

**Ipotesi:** linea singola distribuita, ripetitori uguali al driver, $R_T$ confrontabile con $R_{DR}$ ($1000\ \Omega$ contro $500\ \Omega$ al punto 1); la condizione $\tfrac12R_TC_T>2R_{DR}C_L$ è un criterio di convenienza, non dà il ritardo esatto, ed è ricavata per carico finale uguale all'ingresso dei ripetitori; una capacità in più **solo in fondo** va aggiunta con i termini $R_{DR}C_b+R_TC_b/K$ (punto 3).

---

## Cosa ricordare

1. **Porta complessa:** ogni MOS si dimensiona sul cammino in serie più lungo a cui appartiene; $g=\sum(W/W_o)/3$; con una variabile ripetuta **fattorizza**: stessa funzione, $g$ più basso e meno MOS.
2. **Cammino:** $t_p=t_{p0}\sum g_ih_i$; un carico aggiuntivo $\Delta C$ su uno stadio aumenta $f$ di $g\,\Delta C/C_{in}$; **$g$ basso sull'ingresso dello stadio successivo** alleggerisce lo stadio precedente.
3. **Fili:** $R=rL$, $C=cL$, π, trascura le $R\lesssim20\,\%$ di $R_{driver}$; Elmore con resistenza in comune; il ramo con $R_i$ più grande è il più lento; domanda inversa = equazione di secondo grado in $L$.
4. **Ottimo:** $F=GH$, $f=F^{1/n}$ con $n$ = stadi senza il carico; cella bloccata → si spezza; filo o diramazione → $H$ dipende dalle taglie, si minimizza numericamente (effort non più uguali); ritardo $\propto F^{1/n}$.
5. **Ripetitori:** $\tfrac12R_TC_T>2R_{driver}C_L$; $K^*$ non intero → confronta $\tau(\lfloor K^*\rfloor)$ e $\tau(\lceil K^*\rceil)$ (minimo piatto); $K$ tratti $=K-1$ ripetitori; la capacità di una diramazione cambia la decisione.

_Aggiornato: 2026-11-08 — creata la serie 2 di pseudoesercizi (tracce e soluzioni)_
