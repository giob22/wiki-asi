---
tipo: esercizio
argomento: terza serie di pseudoesercizi sul modello della prima prova intercorso (porte complesse con rapporto NMOS/PMOS diverso da 2, ritardo di un cammino, Elmore con resistenze da trascurare in parte, dimensionamento ottimo con quattro stadi, ripetitori con più strati) e una domanda di teoria sul registro sense-amplifier
difficoltà: media
---

# Pseudoesercizi sul modello della prima prova intercorso — serie 3

Terza serie di cinque esercizi, uno per ciascuna tipologia A–E di [[prima-prova-intercorso]], con **dati e porte diversi** dalle serie [[pseudoesercizi-prima-prova]] e [[pseudoesercizi-prima-prova-2]], più una **domanda di teoria** (Es. 6) sul registro sense-amplifier. Come nella prova **gli Es. 2 e 3 riusano le porte progettate nell'Es. 1**. Prima le **tracce** (da svolgere senza guardare), poi le **soluzioni** con tutti i passaggi.

> 🧩 Esercizi e numeri sono inventati da me sul modello della prova: **non vengono da un PDF del corso**. Le formule sono quelle del corso, con il link accanto a ogni uso. Dove c'è una convenzione ancora da confermare col docente compare ❓. Tutti i risultati numerici sono stati ricalcolati con uno script.

**Convenzioni comuni** (come nelle serie precedenti, con **una novità: il rapporto NMOS/PMOS non è 2 ma 3**, quindi il PMOS di riferimento è $3W_o$ e $C_{go}=4\,C_0$):

- invertitore di riferimento: NMOS $W_o$, PMOS $3W_o$ (Es. 1, punto 3), resistenza $R_o$, capacità d'ingresso $C_{go}$ → [[Lez005-effort.pdf#page=3]], [[Lez005-effort.pdf#page=7]];
- una cella «$k\times$» ha $C_{in}=k\,g\,C_{go}$ e resistenza di uscita $R_o/k$; $g=C_{in}/C_{go}$ a parità di resistenza nel caso peggiore → [[Lez005-effort.pdf#page=7]];
- fili: $R=R_\square L/W$, $C=c\,L$, modello a π, $R$ trascurabile se $\lesssim 20\,\%$ di $R_{driver}$ → [[ripasso-porte-ritardi-memorie-interconnessioni]] §20.

| # | Tipologia | Novità rispetto alle serie 1 e 2 |
|---|---|---|
| 1 | A — porta complessa, logical effort | rapporto $I_{sat,n}/I_{sat,p}=3$ e dimostrazione del PMOS $3W_o$; porte AOI31, OAI31 e una con variabile ripetuta |
| 2 | B — ritardo di un cammino | usa le porte dell'Es. 1; ramo extra a metà cammino; fattorizzazione di $y_3$ |
| 3 | C — rete ramificata, Elmore | **si trascurano solo alcune resistenze**; errore dell'approssimazione; domanda inversa su $L_2$ |
| 4 | D — dimensionamento ottimo | quattro stadi, invertitore finale bloccato, filo, ramo extra; inversa con taglie riottimizzate **o** fisse |
| 5 | E — ripetitori | fasce di $L$ per 1, 2, 3, 4 ripetitori; due strati di metallo; $\tau$ in forma chiusa con $K^*$ |
| 6 | Teoria | registro sense-amplifier |

---

# Parte 1 — Tracce

## Esercizio 1 — Porte complesse (tipologia A)

Disegnare gli schemi a transistor delle porte che implementano

$$y_1=\overline{A_1+B_1\cdot C_1\cdot D_1},\qquad y_2=\overline{(A_2+B_2+C_2)\cdot D_2},\qquad y_3=\overline{A_3+B_3\cdot C_3+B_3\cdot D_3}$$

in CMOS completo, progettando i circuiti in modo che i tempi di propagazione siano simmetrici (nel **caso peggiore**, resistenza equivalente uguale a quella dell'invertitore di riferimento). A parità di larghezza il rapporto fra le correnti di saturazione vale $I_{sat,n}/I_{sat,p}=3$ (a $V_{GS_n}=V_{SG_p}$). Valori minimi $W_o=L_o$ e capacità di un MOSFET ad area minima $C_0=C_{ox}W_oL_o=0.1\ \text{fF}$.

1. Disegna le reti di pull-down e pull-up di $y_1$, $y_2$, $y_3$ (come scritta) e indica la larghezza di ogni MOS in funzione di $W_o$.
2. Calcola il logical effort $g$ di ogni ingresso.
3. **Dimostra con le formule** che il PMOS dell'invertitore di riferimento deve essere $3W_o$. Calcola poi $C_{go}$ e la capacità d'ingresso di ogni ingresso in fF.
4. Per $y_3$ la variabile $B_3$ compare due volte: riscrivila in forma fattorizzata, ridisegnala e confronta $g_{B_3}$ e numero di MOS con la forma data.
5. Se il rapporto $I_{sat,n}/I_{sat,p}$ fosse 2 invece di 3, cosa cambia nelle larghezze, in $C_{go}$ e nei $g$ di $y_1$? Cosa resta uguale?

## Esercizio 2 — Ritardo di un cammino (tipologia B)

Utilizzando le porte dell'Es. 1 si analizzi il ritardo del cammino che va dal segnale $X$ alla capacità $C_L=20\,C_{go}$. Si trascuri l'effetto delle interconnessioni. Il segnale attraversa nell'ordine: un invertitore **6×**; la porta $y_2$ **2×** (ingresso $D_2$); la porta $y_1$ **4×** (ingresso $A_1$); la porta $y_3$ **3×**, nella forma data dell'Es. 1 (ingresso $B_3$). $t_{p0}=2.76\ \text{ps}$, $C_{go}$ dell'Es. 1.

1. Calcola il ritardo $t_{p,X\to C_L}$, il contributo di ogni stadio in ps e indica lo stadio più lento.
2. Ricava $R_o$ e la resistenza dell'invertitore 6×.
3. Sul nodo di uscita di $y_1$ (cioè all'ingresso $B_3$ di $y_3$) è collegato anche un invertitore **3×**. Come cambia il ritardo? *(Solo questa modifica.)*
4. $y_3$ viene realizzata nella forma **fattorizzata** (stessa taglia 3×, stesso ingresso $B_3$). Come cambia il ritardo rispetto al caso base? *(Solo questa modifica.)*
5. Ripeti il calcolo con **entrambe** le modifiche dei punti 3 e 4.

## Esercizio 3 — Rete di interconnessioni con diramazioni (tipologia C)

Utilizzando i risultati degli esercizi precedenti si consideri la porta $y_1$ **10×** ($R_o$ del punto 2 dell'Es. 2) che pilota un filo $L_1$. Il filo si divide in due rami: $L_2$ verso l'ingresso $D_2$ della porta $y_2$ **6×** e $L_3$ verso l'ingresso $A_3$ della porta $y_3$ **2×** (forma fattorizzata). Dati: $R_\square=0.1\ \Omega/\square$, $W=50\ \text{nm}$, $c=0.2\ \text{fF}/\mu\text{m}$, $C_{go}$ dell'Es. 1, $L_1=80\ \mu\text{m}$, $L_2=150\ \mu\text{m}$, $L_3=90\ \mu\text{m}$.

1. Calcola $R_i$ e $C_i$ di ogni segmento e le capacità di ingresso dei due carichi (non sono date: si ricavano dalla taglia, $C_{in}=k\cdot g\cdot C_{go}$).
2. Quali resistenze si possono trascurare rispetto a quella del driver? (soglia 20 %)
3. Disegna il circuito equivalente con i modelli a π (con le sole resistenze che non hai trascurato) e la capacità di ogni nodo.
4. Calcola con Elmore $\tau$ e $t_p$ fino all'ingresso di $y_2$ e fino all'ingresso di $y_3$. Quale uscita è più lenta?
5. Quanto sbagli, su ciascun ramo, con le approssimazioni del punto 2 rispetto al calcolo senza trascurare nessuna resistenza?
6. *Domanda inversa:* massimo valore di $L_2$ per cui il ritardo fino all'ingresso di $y_2$ resta $\le 60\ \text{ps}$ (stesse approssimazioni del punto 2).

## Esercizio 4 — Dimensionamento ottimo (tipologia D)

Il segnale attraversa un invertitore **5×** (taglia fissa), una NAND2 e una NOR2 (taglie libere), un invertitore finale (taglia libera) e carica $C_L=576\,C_{go}$. $t_{p0}=2.76\ \text{ps}$.

1. Calcola $F$, il numero di stadi $n$, l'effort ottimo $f_{opt}$, le taglie di NAND2, NOR2 e invertitore finale e il ritardo.
2. *Dimensionamento bloccato:* l'invertitore finale ha taglia fissata a **100×**. Spezza il cammino in sotto-percorsi, ricalcola e dì di quanto peggiora.
3. *Capacità di filo:* fra NOR2 e invertitore finale c'è un filo di capacità $C_w=40\,C_{go}$ (resistenza trascurabile). Scrivi $t_p/t_{p0}$ in funzione delle taglie. Quanto vale con le taglie del punto 1? E con quelle ottime (ricavate numericamente)?
4. *Percorso multiplo:* all'uscita della NOR2 si collega anche una NAND2 **8×** (ramo fuori dal cammino). Mantenendo le taglie del punto 1, di quanto cambia il ritardo? Vale ancora la produttoria?
5. *Domanda inversa:* qual è il massimo $C_L$ per cui il ritardo resta $\le 40\ \text{ps}$, (a) se le taglie vengono **riottimizzate** per ogni $C_L$? (b) se le taglie restano **quelle del punto 1**? Perché i due risultati sono diversi?

## Esercizio 5 — Convenienza dei ripetitori (tipologia E)

Un invertitore **16×** ($R_o=10\ \text{k}\Omega$) pilota, con un filo di lunghezza $L$, un altro invertitore **16×**. Dati: $C_{go}=0.4\ \text{fF}$ (come Es. 1), $R_\square=0.1\ \Omega/\square$, $W=50\ \text{nm}$, $c=0.2\ \text{fF}/\mu\text{m}$. I eventuali ripetitori sono **invertitori 16×, uguali al driver** (stessa $R_{DR}$ e stessa capacità di ingresso del carico).

1. Per $L=600\ \mu\text{m}$ conviene inserire ripetitori? Quanti? Calcola $\tau$ senza e con ripetitori.
2. Per $L=220\ \mu\text{m}$ conviene? Di quanto migliora $\tau$?
3. In funzione di $L$: da quale lunghezza conviene 1 ripetitore? E 2, 3, 4? (Dà le soglie in µm.)
4. Lo stesso filo viene realizzato su uno strato più largo: $r'=0.5\ \Omega/\mu\text{m}$, $c'=0.25\ \text{fF}/\mu\text{m}$. Da quale $L^*$ conviene il primo ripetitore? Cosa succede per $L=600\ \mu\text{m}$?
5. Scrivi $\tau$ con il numero ottimo di ripetitori in forma chiusa. Calcolalo per $L=600\ \mu\text{m}$ e per $L=1200\ \mu\text{m}$: come cresce con $L$? Confrontalo con il caso senza ripetitori a $1200\ \mu\text{m}$.

## Esercizio 6 — Teoria: il registro sense-amplifier

Descrivi il **registro sense-amplifier**:

1. quali sono i due stadi e che funzione ha ciascuno;
2. cosa succede con $clk=0$ (precarica) e cosa al fronte di salita $clk:0\to1$ (valutazione), nel caso $D=1$;
3. che cosa accade se $D$ cambia **dopo** il fronte di salita e perché;
4. perché il registro è **edge-triggered** pur **non** essere due latch in cascata (master–slave);
5. quali vantaggi ha (setup, clock-to-q) e su cosa si può migliorare.

---

# Parte 2 — Soluzioni

## Soluzione 1 — Porte complesse

> 📄 Fonte del metodo: dimensionamento nel caso peggiore → [[Lez004-Richiami CMOS.pdf#page=25]]; $R=V_{DD}/(1.4\,I_{sat})$ e $R\propto 1/W$ → [[Lez004-Richiami CMOS.pdf#page=10]], [[Lez004-Richiami CMOS.pdf#page=11]]; $g=C_{in}/C_{go}$ → [[Lez005-effort.pdf#page=7]]; stesso procedimento dell'Es. 1 di [[prima-prova-intercorso]] e della Soluzione 1 di [[pseudoesercizi-prima-prova-2]].

**Regola usata:** ogni transistor si dimensiona sul **cammino in serie più lungo** a cui appartiene: $W_N=n\,W_o$ per gli NMOS, $W_P=n\cdot3W_o$ per i PMOS (il PMOS di riferimento è $3W_o$: lo dimostra il punto 3). Poi $C_{in}=C_0\sum(W/W_o)$ sommando i MOS pilotati dall'ingresso, e $g=C_{in}/C_{go}=\sum(W/W_o)/4$, perché $C_{go}=(1+3)\,C_0=4\,C_0$.

### $y_1=\overline{A_1+B_1C_1D_1}$ (AOI31)
- **Pull-down:** $A_1$ in parallelo a ($B_1$–$C_1$–$D_1$ in serie). Cammini: $A_1$ (1 MOS), $B_1C_1D_1$ (3 in serie) $\Rightarrow$ NMOS $A_1$: $W_o$; $B_1,C_1,D_1$: $3W_o$.
- **Pull-up (duale):** $A_1$ in serie a ($B_1\parallel C_1\parallel D_1$). Ogni cammino ha 2 PMOS in serie $\Rightarrow$ PMOS tutti $2\cdot3W_o=6W_o$.

$$
\begin{aligned}
g_{A_1}&=\frac{1+6}{4}=\frac74 && \text{un NMOS } W_o \text{ e un PMOS } 6W_o\\
g_{B_1}=g_{C_1}=g_{D_1}&=\frac{3+6}{4}=\frac94 && \text{un NMOS } 3W_o \text{ e un PMOS } 6W_o
\end{aligned}
$$

### $y_2=\overline{(A_2+B_2+C_2)\,D_2}$ (OAI31)
- **Pull-down:** ($A_2\parallel B_2\parallel C_2$) serie $D_2$. Ogni cammino ha 2 NMOS in serie $\Rightarrow$ NMOS tutti $2W_o$.
- **Pull-up (duale):** ($A_2$–$B_2$–$C_2$ in serie) parallelo $D_2$. $A_2,B_2,C_2$: 3 in serie $\Rightarrow$ $9W_o$; $D_2$ da solo $\Rightarrow$ $3W_o$.

$$
\begin{aligned}
g_{A_2}=g_{B_2}=g_{C_2}&=\frac{2+9}{4}=\frac{11}4\\
g_{D_2}&=\frac{2+3}{4}=\frac54
\end{aligned}
$$

### $y_3=\overline{A_3+B_3C_3+B_3D_3}$ (come scritta)
- **Pull-down:** $A_3$ parallelo ($B_3$–$C_3$) parallelo ($B_3$–$D_3$): **due** NMOS distinti per $B_3$. $A_3$: $W_o$; gli altri 4 NMOS hanno 2 in serie $\Rightarrow$ $2W_o$.
- **Pull-up:** $A_3$ serie ($B_3\parallel C_3$) serie ($B_3\parallel D_3$): due PMOS distinti per $B_3$, e ogni cammino ha 3 PMOS in serie $\Rightarrow$ tutti $3\cdot3W_o=9W_o$.

$$
\begin{aligned}
g_{A_3}&=\frac{1+9}{4}=\frac52\\
g_{B_3}&=\frac{2\cdot2+2\cdot9}{4}=\frac{22}{4}=\frac{11}2 && B_3 \text{ pilota 2 NMOS } (2W_o) \text{ e 2 PMOS } (9W_o)\\
g_{C_3}=g_{D_3}&=\frac{2+9}{4}=\frac{11}4
\end{aligned}
$$

### Punto 3 — dimostrazione del PMOS $3W_o$ e capacità in fF
**Si parte da** $R\simeq V_{DD}/(1.4\,I_{sat})$ ([[Lez004-Richiami CMOS.pdf#page=10]]) e da $I_{sat}\propto W$, cioè $R\propto1/W$ ([[Lez004-Richiami CMOS.pdf#page=11]]). Simmetria dei tempi: $t_{pLH}=t_{pHL}\Leftrightarrow R_P=R_N$.

$$
\begin{aligned}
R_P=R_N&\ \Rightarrow\ \frac{V_{DD}}{1.4\,I_{satp}}=\frac{V_{DD}}{1.4\,I_{satn}} && \text{stessa } V_{DD}\text{ e stesso } 1.4\\
&\ \Rightarrow\ I_{satp}(W_P)=I_{satn}(W_o) && \text{si semplifica } V_{DD}/1.4\\
I_{satp}(W_P)&=I_{satp}(W_o)\,\frac{W_P}{W_o}=\frac{I_{satn}(W_o)}{3}\,\frac{W_P}{W_o} && I_{sat}\propto W;\ I_{satn}/I_{satp}=3 \text{ a pari } W\\
&\ \Rightarrow\ \frac{W_P}{3W_o}=1\ \Rightarrow\ W_P=3W_o
\end{aligned}
$$

**Sanity check:** con il rapporto 2 dei casi precedenti lo stesso calcolo dà $W_P=2W_o$ ✓. **Ipotesi:** stessa $L$ e stessa $V_{DD}$ per NMOS e PMOS; $R\propto1/I_{sat}$.

$$C_{go}=C_0\,(1+3)=4\cdot0.1\ \text{fF}=0.4\ \text{fF},\qquad C_{in}=g\,C_{go}$$

| Ingresso | $g$ | $C_{in}$ |
|---|---|---|
| $A_1$ | $7/4$ | $0.70\ \text{fF}$ |
| $B_1,C_1,D_1$ | $9/4$ | $0.90\ \text{fF}$ |
| $A_2,B_2,C_2$ | $11/4$ | $1.10\ \text{fF}$ |
| $D_2$ | $5/4$ | $0.50\ \text{fF}$ |
| $A_3$ | $5/2$ | $1.00\ \text{fF}$ |
| $B_3$ (espansa) | $11/2$ | $2.20\ \text{fF}$ |
| $C_3,D_3$ | $11/4$ | $1.10\ \text{fF}$ |

(controllo diretto: $C_{in,A_1}=(1+6)\,C_0=0.70\ \text{fF}$ ✓.)

### Punto 4 — $y_3$ fattorizzata
$B_3C_3+B_3D_3=B_3(C_3+D_3)$, quindi $y_3=\overline{A_3+B_3\,(C_3+D_3)}$.
- **Pull-down:** $A_3$ parallelo ($B_3$ serie ($C_3\parallel D_3$)): $A_3$: $W_o$; $B_3,C_3,D_3$: 2 in serie $\Rightarrow$ $2W_o$.
- **Pull-up:** $A_3$ serie ($B_3\parallel(C_3\text{ serie }D_3)$). I cammini sono $A_3B_3$ (2 PMOS) e $A_3C_3D_3$ (3 PMOS): $A_3,C_3,D_3$ appartengono al cammino da 3 $\Rightarrow$ $9W_o$; **$B_3$ sta solo nel cammino da 2** $\Rightarrow$ $6W_o$.

$$
\begin{aligned}
g_{B_3}&=\frac{2+6}{4}=2 && C_{in,B_3}=0.80\ \text{fF}\\
g_{A_3}&=\frac{1+9}{4}=\frac52,\quad g_{C_3}=g_{D_3}=\frac{2+9}{4}=\frac{11}4 && \text{invariati}
\end{aligned}
$$

La funzione è la stessa, ma $g_{B_3}$ scende da $11/2$ a $2$ e i MOS da 10 a 8: **conviene fattorizzare**. 🧩 Attenzione alla regola: $B_3$ è un PMOS «da solo» in un ramo parallelo, ma il suo cammino comprende anche $A_3$, quindi $n=2$ e non 1.

### Punto 5 — rapporto $I_{sat,n}/I_{sat,p}=2$
Il PMOS di riferimento diventa $2W_o$ (stessa derivazione con $2$ al posto di $3$) e $C_{go}=3\,C_0=0.3\ \text{fF}$. Per $y_1$: NMOS invariati ($A_1$: $W_o$; $B_1,C_1,D_1$: $3W_o$); PMOS con 2 in serie $\Rightarrow$ $2\cdot2W_o=4W_o$.
$$g_{A_1}=\frac{1+4}{3}=\frac53,\qquad g_{B_1}=g_{C_1}=g_{D_1}=\frac{3+4}{3}=\frac73$$
(prima $7/4$ e $9/4$). **Cosa resta uguale:** la struttura delle reti e le larghezze degli NMOS; cambiano le larghezze dei PMOS, $C_{go}$ e quindi tutti i $g$. Il $g$ dipende dalla tecnologia attraverso il rapporto $I_{sat,n}/I_{sat,p}$.

**Ipotesi:** $L$ minima per tutti i MOS; capacità parassite interne e di giunzione trascurate.

---

## Soluzione 2 — Ritardo di un cammino

> 📄 Fonte: $t_p=t_{p0}\,g\,h$ → [[Lez005-effort.pdf#page=7]]; somma sugli stadi → [[Lez005-effort.pdf#page=15]]; $t_{p0}=0.69\,R_oC_{go}$ → [[Lez005-effort.pdf#page=4]].

### Capacità d'ingresso degli stadi (in unità di $C_{go}$)
$$
\begin{aligned}
C_{in,inv}&=6\\
C_{in,y_2}&=2\cdot g_{D_2}=2\cdot\tfrac54=\tfrac52=2.5 && \text{taglia} \times g\\
C_{in,y_1}&=4\cdot g_{A_1}=4\cdot\tfrac74=7\\
C_{in,y_3}&=3\cdot g_{B_3}=3\cdot\tfrac{11}2=\tfrac{33}2=16.5 && \text{forma espansa}\\
C_L&=20
\end{aligned}
$$

### Punto 1 — ritardo del cammino
$$
\begin{aligned}
f_{inv}&=1\cdot\frac{5/2}{6}=\tfrac5{12}\approx0.417 && \text{carico}=C_{in,y_2}\\
f_{y_2}&=\tfrac54\cdot\frac{7}{5/2}=\tfrac72=3.5 && \text{carico}=C_{in,y_1}\\
f_{y_1}&=\tfrac74\cdot\frac{33/2}{7}=\tfrac{33}8=4.125 && \text{carico}=C_{in,y_3}\\
f_{y_3}&=\tfrac{11}2\cdot\frac{20}{33/2}=\tfrac{20}3\approx6.667 && \text{carico}=C_L\\[4pt]
\sum f&=\tfrac5{12}+\tfrac72+\tfrac{33}8+\tfrac{20}3=\tfrac{353}{24}\approx14.71\\
t_p&=2.76\ \text{ps}\cdot\tfrac{353}{24}=40.6\ \text{ps}
\end{aligned}
$$
Contributi $f\cdot t_{p0}$: $1.15$, $9.66$, $11.39$, $18.40\ \text{ps}$, somma $40.6\ \text{ps}$ ✓. **Lo stadio più lento è $y_3$** ($f=20/3$): l'ultimo stadio vale sempre $f=C_L/k=20/3$, **indipendentemente da $g_{B_3}$**, perché $f=g\cdot C_L/(k\,g\,C_{go})$.

### Punto 2 — resistenze
$$R_o=\frac{t_{p0}}{0.69\,C_{go}}=\frac{2.76\cdot10^{-12}}{0.69\cdot0.4\cdot10^{-15}}\ \Omega=10\ \text{k}\Omega,\qquad R_{inv\,6\times}=\frac{R_o}{6}\approx1.67\ \text{k}\Omega$$
**Sanity check:** $R_o=10\ \text{k}\Omega$ è il valore dell'Es. 3 e dell'Es. 5 (per costruzione $t_{p0}=2.76\ \text{ps}$).

### Punto 3 — invertitore 3× sul nodo $y_1\to y_3$
Il carico di $y_1$ aumenta di $3\,C_{go}$:
$$
\begin{aligned}
f'_{y_1}&=\tfrac74\cdot\frac{33/2+3}{7}=\tfrac{39}8=4.875 && \text{era }4.125\\
\Delta f&=0.75\ \Rightarrow\ \Delta t_p=0.75\cdot2.76\ \text{ps}=2.07\ \text{ps}\\
t_p'&=40.6+2.07=42.7\ \text{ps}
\end{aligned}
$$
(Si crea anche il cammino dell'invertitore 3×: la traccia non dà il suo carico, quindi si valuta il cammino principale.)

### Punto 4 — $y_3$ fattorizzata
Con $g_{B_3}=2$ l'ingresso $B_3$ pesa $C_{in,y_3}=3\cdot2=6\,C_{go}$ invece di $16.5\,C_{go}$:
$$
\begin{aligned}
f'_{y_1}&=\tfrac74\cdot\frac{6}{7}=\tfrac32 && \text{era }4.125\\
f'_{y_3}&=2\cdot\frac{20}{6}=\tfrac{20}3 && \text{invariato}\\
\sum f&=\tfrac5{12}+\tfrac72+\tfrac32+\tfrac{20}3=\tfrac{145}{12}\approx12.08\ \Rightarrow\ t_p=2.76\cdot12.08=33.4\ \text{ps}
\end{aligned}
$$
**Risparmio: $7.2\ \text{ps}$** ($-17.8\,\%$). Lezione: l'ultimo stadio ha $f$ identico, ma il $g$ più basso dell'ingresso alleggerisce lo stadio precedente.

### Punto 5 — entrambe
Con $C_{in,y_3}=6$ e il carico extra $3$: $f'_{y_1}=\tfrac74\cdot\tfrac{6+3}{7}=\tfrac94$:
$$\sum f=\tfrac5{12}+\tfrac72+\tfrac94+\tfrac{20}3=\tfrac{154}{12}\approx12.83\ \Rightarrow\ t_p=12.83\cdot2.76=35.4\ \text{ps}$$
(gli effetti si sommano: $33.4+2.07=35.4\ \text{ps}$ ✓. Il carico extra pesa $\Delta f=g_{A_1}\cdot\tfrac{3}{C_{in,y_1}}=\tfrac74\cdot\tfrac37=0.75$ sia nel caso base sia nel caso fattorizzato, perché dipende solo da $y_1$ e non da $y_3$.)

**Ipotesi:** ingressi con commutazione istantanea, parassiti interni trascurati, fili trascurati.

---

## Soluzione 3 — Rete con diramazioni

> 📄 Fonte: Elmore $\tau_i=\sum_kC_kR_{k,i}$, $t_p\approx0.69\,\tau_i$ → [[Lez008-interconnessioni.pdf#page=28]]; più uscite → [[Lez008-interconnessioni.pdf#page=30]]; modello a π → [[Lez008-interconnessioni.pdf#page=33]]; soglia 20 % ✍️ → [[ripasso-porte-ritardi-memorie-interconnessioni]] §20; stesso metodo della Soluzione 3 di [[pseudoesercizi-prima-prova-2]].

### Punto 1 — $R_i$ e $C_i$
$r=R_\square/W=0.1\ \Omega/0.05\ \mu\text{m}=2\ \Omega/\mu\text{m}$.
$$
\begin{aligned}
R_1&=2\cdot80=160\ \Omega, & C_1&=0.2\cdot80=16\ \text{fF}\\
R_2&=2\cdot150=300\ \Omega, & C_2&=0.2\cdot150=30\ \text{fF}\\
R_3&=2\cdot90=180\ \Omega, & C_3&=0.2\cdot90=18\ \text{fF}
\end{aligned}
$$
Carichi: $C_A=C_{in,D_2}=6\cdot g_{D_2}\cdot C_{go}=6\cdot\tfrac54\cdot0.4=3.0\ \text{fF}$ (porta 6×); $C_B=C_{in,A_3}=2\cdot g_{A_3}\cdot C_{go}=2\cdot\tfrac52\cdot0.4=2.0\ \text{fF}$ (porta 2×, forma fattorizzata). Driver: $R_{DR}=R_o/10=10\ \text{k}\Omega/10=1\ \text{k}\Omega$.

### Punto 2 — resistenze trascurabili
$$\frac{R_1}{R_{DR}}=\frac{160}{1000}=16\,\%\ (<20\,\%),\qquad \frac{R_2}{R_{DR}}=30\,\%\ (\text{si mantiene}),\qquad\frac{R_3}{R_{DR}}=\frac{180}{1000}=18\,\%\ (<20\,\%)$$
Si trascurano $R_1$ e $R_3$; si mantiene solo $R_2$.

### Punto 3 — equivalente a π
Senza $R_1$ e $R_3$ il driver, il giunto $J$ e l'ingresso $A_3$ (punto $B$) sono **lo stesso nodo** $X$. La capacità di $X$ comprende per intero $C_1$ e $C_3$ (entrambe le metà), la metà di $C_2$ verso $J$ e $C_B$:

| Nodo | Capacità | Valore |
|---|---|---|
| $X$ (driver, $J$, $B$) | $C_1+C_2/2+C_3+C_B$ | $16+15+18+2=51\ \text{fF}$ |
| $A$ | $C_2/2+C_A$ | $15+3=18\ \text{fF}$ |

Somma $=51+18=69\ \text{fF}=C_{tot}$ (controllo: $C_1+C_2+C_3+C_A+C_B=16+30+18+3+2=69$ ✓). Resistenze: $R_{DR}$ sorgente→$X$; $R_2$ $X\to A$.

### Punto 4 — Elmore
$$
\begin{aligned}
\tau_A&=R_{DR}\,C_{tot}+R_2\,C_A^{nodo} && \text{la resistenza in comune con } A \text{ per } C_X \text{ è } R_{DR}\\
&=1000\ \Omega\cdot69\ \text{fF}+300\ \Omega\cdot18\ \text{fF}=69.0\ \text{ps}+5.4\ \text{ps}=74.4\ \text{ps}\\
t_{p,A}&\approx0.69\cdot74.4=51.3\ \text{ps}\\[6pt]
\tau_B&=R_{DR}\,C_{tot}=69.0\ \text{ps} && B\equiv X \text{ (nessuna resistenza propria)}\\
t_{p,B}&\approx0.69\cdot69.0=47.6\ \text{ps}
\end{aligned}
$$
(uso $1\ \Omega\cdot1\ \text{fF}=1\ \text{fs}$). **L'uscita $A$ (ingresso di $y_2$) è la più lenta**: $L_2$ è il ramo più lungo e il suo $R_2=300\ \Omega$ pesa $5.4\ \text{ps}$.

**Sanity check:** $R_{DR}C_{tot}=69\ \text{ps}$ domina, come nelle serie precedenti.

### Punto 5 — errore delle approssimazioni 🧩
Calcolo **senza trascurare nulla**: nodi $D$ (uscita del driver, $C_1/2=8\ \text{fF}$), $J$ ($C_1/2+C_2/2+C_3/2=8+15+9=32\ \text{fF}$), $A$ ($C_2/2+C_A=18\ \text{fF}$), $B$ ($C_3/2+C_B=9+2=11\ \text{fF}$); somma $=69\ \text{fF}$ ✓. A valle di $R_1$ ci sono $J$, $A$, $B$: $32+18+11=61\ \text{fF}$.
$$
\begin{aligned}
\tau_A^{esatto}&=R_{DR}C_{tot}+R_1\cdot61\ \text{fF}+R_2\cdot18\ \text{fF}=69.0+9.76+5.4=84.2\ \text{ps}\\
\tau_B^{esatto}&=R_{DR}C_{tot}+R_1\cdot61\ \text{fF}+R_3\cdot11\ \text{fF}=69.0+9.76+1.98=80.7\ \text{ps}
\end{aligned}
$$
Errori delle approssimazioni: $A$: $\dfrac{84.2-74.4}{84.2}=11.6\,\%$ per difetto; $B$: $\dfrac{80.7-69.0}{80.7}=14.5\,\%$ per difetto.
**Perché sono alti:** $R_1$ è «solo» il $16\,\%$ di $R_{DR}$, ma tutta la capacità dei rami ($61$ dei $69\ \text{fF}$) sta **a valle** di $R_1$: la soglia del $20\,\%$ sulla sola resistenza non limita l'errore su $\tau$. Il criterio del corso è una regola pratica, non un bound.

### Punto 6 — domanda inversa su $L_2$
Con $R_2=2L_2$ [Ω] e $C_2=0.2L_2$ [fF] ($L_2$ in µm) la parte indipendente da $L_2$ è $C_1+C_3+C_A+C_B=16+18+3+2=39\ \text{fF}$:
$$
\begin{aligned}
\tau_A(L_2)&=R_{DR}\,(39+0.2L_2)+2L_2\,(0.1L_2+3) && \text{fs, con } R_{DR}=1000\ \Omega;\ C_A^{nodo}=0.1L_2+3\\
&=0.2\,L_2^2+(200+6)\,L_2+39\,000 && 1000\cdot0.2=200;\ 2\cdot3=6
\end{aligned}
$$
Controllo con $L_2=150$: $0.2\cdot22500+206\cdot150+39000=4500+30900+39000=74\,400\ \text{fs}=74.4\ \text{ps}$ ✓ (punto 4).

Vincolo $t_p\le60\ \text{ps}\Rightarrow\tau\le60/0.69=86.96\ \text{ps}=86\,957\ \text{fs}$:
$$
\begin{aligned}
0.2L_2^2+206L_2-47\,957&=0 && 86\,957-39\,000\\
L_2&=\frac{-206+\sqrt{206^2+4\cdot0.2\cdot47\,957}}{2\cdot0.2}=\frac{-206+284.3}{0.4}\\
&\approx196\ \mu\text{m}
\end{aligned}
$$
**Sanity check:** a $150\ \mu\text{m}$ si hanno $51.3\ \text{ps}$; mancano $12.6\ \text{ps}$ di $\tau$ rispetto al vincolo e la pendenza $d\tau/dL_2\approx206+0.4\cdot170\approx274\ \text{fs/}\mu\text{m}$ dà $+46\ \mu\text{m}$ ✓. A $196\ \mu\text{m}$ $R_2=391\ \Omega=39\,\%$ di $R_{DR}$: restare nell'ipotesi «$R_2$ mantenuta» è corretto; $R_1$ e $R_3$ restano trascurate come al punto 2.

**Trappole:** (1) nel termine noto vanno **solo** le capacità che non dipendono da $L_2$ ($39\ \text{fF}$): la $C_X=51\ \text{fF}$ del punto 3 contiene già $C_2/2$, quindi non va riusata. (2) Con $c=2\cdot10^{-10}\ \text{F/m}$ e $r=2\cdot10^{6}\ \Omega/\text{m}$ il risultato esce in **metri**: $1.96\cdot10^{-4}\ \text{m}=196\ \mu\text{m}$.

**Ipotesi:** Elmore a un polo, $R_1$ e $R_3$ trascurate al punto 2 (e nel punto 6), nessun accoppiamento tra le linee.

---

## Soluzione 4 — Dimensionamento ottimo

> 📄 Fonte: $F=GH$ → [[Lez005-effort.pdf#page=22]]; $f_{opt}=F^{1/n}$ → [[Lez005-effort.pdf#page=24]]; $H\neq C_{out}/C_{in}$ con fili e diramazioni, minimizzazione numerica → [[Lez005-effort.pdf#page=35]], [[Lez005-effort.pdf#page=37]]; stesso procedimento della Soluzione 4 di [[pseudoesercizi-prima-prova-2]].

### Punto 1 — caso base
$$
\begin{aligned}
G&=g_{inv}\,g_{NAND2}\,g_{NOR2}\,g_{inv}=1\cdot\tfrac43\cdot\tfrac53\cdot1=\tfrac{20}{9}\\
H&=\frac{C_L}{C_{in,inv\,5\times}}=\frac{576\,C_{go}}{5\,C_{go}}=115.2\\
F&=G\,H=\tfrac{20}{9}\cdot115.2=256\\
n&=4 && \text{inv, NAND2, NOR2, inv; } C_L \text{ non si conta}\\
f_{opt}&=F^{1/4}=\sqrt[4]{256}=4
\end{aligned}
$$
**Taglie** (da $h=f/g$ e $C_{in}$ dello stadio successivo $=h\cdot C_{in}$ dello stadio):
$$
\begin{aligned}
h_{inv}&=\tfrac41=4 &&\Rightarrow C_{in,NAND2}=4\cdot5=20\,C_{go}\ \Rightarrow\ \text{taglia}=20/\tfrac43=15\times\\
h_{NAND2}&=\tfrac{4}{4/3}=3 &&\Rightarrow C_{in,NOR2}=3\cdot20=60\,C_{go}\ \Rightarrow\ \text{taglia}=60/\tfrac53=36\times\\
h_{NOR2}&=\tfrac{4}{5/3}=\tfrac{12}5 &&\Rightarrow C_{in,inv2}=\tfrac{12}5\cdot60=144\,C_{go}\ \Rightarrow\ \text{taglia}=144\times\\
h_{inv2}&=4 &&\Rightarrow C_L=4\cdot144=576\,C_{go}\ \checkmark
\end{aligned}
$$
**Ritardo:** $T_p=4\cdot4\cdot t_{p0}=16\cdot2.76\ \text{ps}=44.2\ \text{ps}$.

### Punto 2 — invertitore finale bloccato a 100×
$C_{in,inv2}=100\,C_{go}$ è un dato: il cammino si spezza.
- *Sotto-percorso 1* (inv 5× → NAND2 → NOR2, carico $=100\,C_{go}$): $G_1=\tfrac{20}9,\ H_1=\tfrac{100}5=20,\ F_1=\tfrac{400}9\approx44.4,\ n_1=3,\ f_1=\sqrt[3]{44.4}\approx3.542$.
- *Sotto-percorso 2* (solo invertitore finale): $f_2=1\cdot\tfrac{576}{100}=5.76$.

$$
\begin{aligned}
C_{in,NAND2}&=f_1\cdot5\,C_{go}=17.7\,C_{go}\ \Rightarrow\ \text{taglia}=17.7/\tfrac43\approx13.3\times\\
C_{in,NOR2}&=\frac{f_1}{4/3}\cdot17.7\approx47.1\,C_{go}\ \Rightarrow\ \text{taglia}\approx28.2\times\\
T_p&=t_{p0}\,(3\cdot3.542+5.76)=16.39\,t_{p0}=45.2\ \text{ps}
\end{aligned}
$$
Rispetto ai $44.2\ \text{ps}$ del caso libero: $+1.1\ \text{ps}$ ($+2.4\,\%$). Il vincolo toglie un grado di libertà, quindi non può migliorare.

### Punto 3 — capacità di filo $C_w=40\,C_{go}$
Con $x_2$ = taglia NAND2, $x_3$ = taglia NOR2, $x_4$ = taglia dell'invertitore finale: $C_{in,NAND2}=\tfrac43x_2$, $C_{in,NOR2}=\tfrac53x_3$.
$$
\begin{aligned}
f_{inv}&=1\cdot\frac{\tfrac43x_2}{5}=\frac{4x_2}{15}\\
f_{NAND2}&=\tfrac43\cdot\frac{\tfrac53x_3}{\tfrac43x_2}=\frac{5x_3}{3x_2}\\
f_{NOR2}&=\tfrac53\cdot\frac{x_4+40}{\tfrac53x_3}=\frac{x_4+40}{x_3} && \text{il filo si somma al carico}\\
f_{inv2}&=\frac{576}{x_4}\\[4pt]
\frac{t_p}{t_{p0}}&=\frac{4x_2}{15}+\frac{5x_3}{3x_2}+\frac{x_4+40}{x_3}+\frac{576}{x_4}
\end{aligned}
$$
Moltiplicando gli effort le taglie non si semplificano più: **$H$ dipende dal dimensionamento** e non vale $f_{opt}=F^{1/n}$ ([[Lez005-effort.pdf#page=35]]).
- *Con le taglie del punto 1* ($x_2=15$, $x_3=36$, $x_4=144$): $4+4+\tfrac{184}{36}+4=17.11\ \Rightarrow\ t_p=47.2\ \text{ps}$ ($+3.1\ \text{ps}$).
- *Ottimo numerico* (🧩 annullo le derivate parziali: $x_2^2=6.25\,x_3$, $x_3^2=0.6\,(x_4+40)\,x_2$, $x_4^2=576\,x_3$, e le risolvo per iterazione; il corso usa `fminsearch`): $x_2\approx16.8$, $x_3\approx44.9$, $x_4\approx160.9$, effort $4.47,\ 4.47,\ 4.47,\ 3.58$, somma $16.99\Rightarrow t_p=46.9\ \text{ps}$.

Il guadagno rispetto alle taglie del punto 1 è di soli $0.34\ \text{ps}$ ($0.7\,\%$), ma **gli effort all'ottimo non sono più uguali**: i primi tre stadi (che «vedono» il filo) sono più alti dell'ultimo.

### Punto 4 — percorso multiplo
Con le taglie del punto 1 ($C_{in,NOR2}=60\,C_{go}$, $C_{in,inv2}=144\,C_{go}$) la NAND2 8× aggiunge $8\cdot\tfrac43=\tfrac{32}3\approx10.7\,C_{go}$ al carico della NOR2:
$$
\begin{aligned}
f'_{NOR2}&=\tfrac53\cdot\frac{144+32/3}{60}\approx4.30 && \text{era } 4\\
\Delta T_p&=0.296\cdot2.76\ \text{ps}=0.82\ \text{ps}\ \Rightarrow\ T_p=45.0\ \text{ps}
\end{aligned}
$$
**Non vale più la produttoria**: la NAND2 8× è un ramo fuori dal cammino e $H\neq C_L/C_{in}$ (come in [[Lez005-effort.pdf#page=33]]); per riottimizzare si scrive il ritardo con il carico in più e lo si minimizza numericamente.

### Punto 5 — domanda inversa su $C_L$
**(a) Taglie riottimizzate per ogni $C_L$.** Vale $T_p=4\,F^{1/4}t_{p0}\le40\ \text{ps}$:
$$
\begin{aligned}
F^{1/4}&\le\frac{40}{4\cdot2.76}=3.623\ \Rightarrow\ F\le172.3\\
F&=G\,\frac{C_L}{C_{in,inv}}=\tfrac{20}9\cdot\frac{C_L}{5\,C_{go}}=\tfrac49\frac{C_L}{C_{go}}\\
\frac{C_L}{C_{go}}&\le\tfrac94\cdot172.3=387.7\ \Rightarrow\ C_L\le387.7\cdot0.4\ \text{fF}\approx155\ \text{fF}
\end{aligned}
$$
**(b) Taglie fisse del punto 1** (inv 5×, NAND2 15×, NOR2 36×, inv 144×, ottime solo per $C_L=576\,C_{go}$). I primi tre stadi non vedono $C_L$, il quarto sì:
$$
\begin{aligned}
f_{inv}+f_{NAND2}+f_{NOR2}&=4+4+4=12 && \text{punto 1, indipendenti da } C_L\\
f_{inv2}&=\frac{C_L}{144\,C_{go}} && g=1,\ C_{in}=144\,C_{go}\\
12+\frac{C_L}{144\,C_{go}}&\le\frac{40}{2.76}=14.49\ \Rightarrow\ \frac{C_L}{C_{go}}\le359\ \Rightarrow\ C_L\le359\cdot0.4\ \text{fF}=144\ \text{fF}
\end{aligned}
$$
**Sanity check:** a $C_L=576\,C_{go}$ si ha $44.2\ \text{ps}>40\ \text{ps}$, quindi serve un carico minore ✓. **Perché (a) e (b) differiscono:** con le taglie fisse il carico in meno si «sente» solo sull'ultimo stadio, mentre riottimizzando si ridistribuisce su tutti gli stadi con $f=F^{1/4}$ uguale; per questo $359\,C_{go}<387.7\,C_{go}$. 🎯 All'esame, se la traccia dice «con il dimensionamento ottimo del punto 1», è più letterale la lettura (b); la (a) richiede che la traccia dica di riottimizzare.

**Ipotesi:** $g$ costante, taglie libere salvo dove indicato, fili senza resistenza al punto 3.

---

## Soluzione 5 — Ripetitori

> 📄 Fonte: $\tau_{tot}(K)=R_{DR}C_T+R_TC_L+K\,R_{DR}C_L+\tfrac{R_TC_T}{2K}$ → [[Lez008-interconnessioni.pdf#page=58]]; $K^*=\sqrt{R_TC_T/(2R_{DR}C_L)}$ e ritardo con $K^*$ lineare in $L$ → [[Lez008-interconnessioni.pdf#page=59]]; condizione $a>2$ → [[Lez008-interconnessioni.pdf#page=57]]; stesso metodo della Soluzione 5 di [[pseudoesercizi-prima-prova-2]].

Dati comuni ($K$ = numero di tratti uguali; ripetitori inseriti $=K-1$):
$$
\begin{aligned}
r&=\frac{R_\square}{W}=\frac{0.1}{0.05}=2\ \Omega/\mu\text{m}, & c&=0.2\ \text{fF/}\mu\text{m}\\
R_{DR}&=\frac{R_o}{16}=625\ \Omega, & C_L&=16\cdot0.4=6.4\ \text{fF}\\
R_{DR}C_L&=625\ \Omega\cdot6.4\ \text{fF}=4\ \text{ps}, & 2\,R_{DR}C_L&=8\ \text{ps}
\end{aligned}
$$
(i ripetitori sono uguali al driver, cioè 16×: ognuno ha $R_{DR}=625\ \Omega$ e capacità di ingresso $C_L=6.4\ \text{fF}$, la stessa del carico finale. La formula di $\tau(K)$ lo assume, quindi non serve scegliere una taglia.) Il rapporto di convenienza del corso è
$$a=\frac{\tfrac12R_TC_T}{R_{DR}C_L}=\frac{\tfrac12\,rc\,L^2}{R_{DR}C_L}=\frac{0.2\,L^2\ [\text{fs}]}{4000\ \text{fs}}=\frac{L^2}{20\,000}\qquad(L\ \text{in}\ \mu\text{m})$$
e il primo ripetitore conviene se $a>2$ ([[Lez008-interconnessioni.pdf#page=57]]).

### Punto 1 — $L=600\ \mu\text{m}$
$$
\begin{aligned}
R_T&=2\cdot600=1200\ \Omega, & C_T&=0.2\cdot600=120\ \text{fF}\\
R_TC_T&=1200\ \Omega\cdot120\ \text{fF}=144\ \text{ps}, & \tfrac12R_TC_T&=72\ \text{ps}
\end{aligned}
$$
$72\ \text{ps}>8\ \text{ps}$ (cioè $a=18>2$) $\Rightarrow$ **conviene**. Numero ottimo:
$$K^*=\sqrt{\frac{R_TC_T}{2R_{DR}C_L}}=\sqrt{\frac{144\ \text{ps}}{8\ \text{ps}}}=\sqrt{18}\approx4.24$$
$K^*$ non è intero: si valuta $\tau(K)=R_{DR}C_T+R_TC_L+K\,R_{DR}C_L+\tfrac{R_TC_T}{2K}=75+7.68+4K+\tfrac{72}{K}\ \text{ps}$ (con $R_{DR}C_T=625\cdot120\ \text{fs}=75\ \text{ps}$ e $R_TC_L=1200\cdot6.4\ \text{fs}=7.68\ \text{ps}$).

| $K$ | 1 (senza) | 2 | 3 | **4** | 5 | 6 |
|---|---|---|---|---|---|---|
| $\tau$ [ps] | 158.7 | 126.7 | 118.7 | **116.7** | 117.1 | 118.7 |

Scelta: $K=4$ tratti, cioè **3 ripetitori**; il ritardo scende da $158.7\ \text{ps}$ a $116.7\ \text{ps}$ ($-26.5\,\%$). **Sanity check:** $K=4$ e $K=5$ differiscono di $0.4\ \text{ps}$ (minimo piatto); coerente con $12<a=18\le20$, fascia di $K=4$ (punto 3).

### Punto 2 — $L=220\ \mu\text{m}$
$$R_T=440\ \Omega,\quad C_T=44\ \text{fF},\quad R_TC_T=19.36\ \text{ps},\quad \tfrac12R_TC_T=9.68\ \text{ps},\quad a=2.42$$
$9.68\ \text{ps}>8\ \text{ps}\Rightarrow$ **conviene, ma per poco**. $K^*=\sqrt{19.36/8}=1.56\Rightarrow K=2$. $\tau(1)=44.00\ \text{ps}$, $\tau(2)=43.16\ \text{ps}$ → guadagno **$0.84\ \text{ps}$** ($1.9\,\%$). Coerente con $\tau(1)-\tau(2)=\tfrac{R_TC_T}{4}-R_{DR}C_L=4.84-4.00=0.84\ \text{ps}$.

### Punto 3 — soglie in funzione di $L$ 🧩
Il passaggio da $K$ a $K+1$ tratti conviene se $a>K(K+1)$ (da $\tau(K)=K+a/K$ normalizzato, [[Lez008-interconnessioni.pdf#page=57]], [[Lez008-interconnessioni.pdf#page=58]]):
$$K+\frac aK>K+1+\frac a{K+1}\ \Rightarrow\ a\Bigl(\frac1K-\frac1{K+1}\Bigr)>1\ \Rightarrow\ a>K(K+1)\ \Rightarrow\ L_K=\sqrt{20\,000\,K(K+1)}$$

| Ripetitori | Tratti $K$ | Serve $a>$ | Lunghezza $L>$ |
|---|---|---|---|
| 1 | 2 | $2$ | $200\ \mu\text{m}$ |
| 2 | 3 | $6$ | $346\ \mu\text{m}$ |
| 3 | 4 | $12$ | $490\ \mu\text{m}$ |
| 4 | 5 | $20$ | $632\ \mu\text{m}$ |

**Controlli:** $L=220\ \mu\text{m}$ cade fra $200$ e $346$: 1 ripetitore ✓ (punto 2); $L=600\ \mu\text{m}$ cade fra $490$ e $632$: 3 ripetitori ✓ (punto 1).

### Punto 4 — strato più largo
Con $r'=0.5\ \Omega/\mu\text{m}$ e $c'=0.25\ \text{fF}/\mu\text{m}$: $r'c'=0.125\ \Omega\,\text{fF}/\mu\text{m}^2$ (contro $rc=0.4$).
$$
\begin{aligned}
\tfrac12\,(r'L^*)(c'L^*)&=2R_{DR}C_L && \text{pareggio}\\
L^{*2}&=\frac{4R_{DR}C_L}{r'c'}=\frac{16\,000\ \text{fs}}{0.125\ \text{fs/}\mu\text{m}^2}=128\,000\ \mu\text{m}^2 && \text{unità: }\Omega\cdot\text{fF}=\text{fs}\\
L^*&\approx358\ \mu\text{m}
\end{aligned}
$$
(contro $200\ \mu\text{m}$ dello strato sottile). Per $L=600\ \mu\text{m}$: $R_T=300\ \Omega$, $C_T=150\ \text{fF}$, $\tfrac12R_TC_T=22.5\ \text{ps}$, $a=5.6$, $K^*=2.37$. $\tau(K)=93.75+1.92+4K+\tfrac{22.5}{K}$: $\tau(1)=122.2$, $\tau(2)=114.9$, $\tau(3)=115.2\ \text{ps}$ $\Rightarrow$ $K=2$, **1 ripetitore**. Il filo più largo ha $R_T$ minore: il ritardo intrinseco scende e servono meno ripetitori (anche se $c'$ maggiore alza $R_{DR}C_T$).

### Punto 5 — $\tau$ in forma chiusa con $K^*$ 🧩
Con $K^{*2}=\tfrac{R_TC_T}{2R_{DR}C_L}$ i due termini dipendenti da $K$ sono uguali: $K^*R_{DR}C_L=\tfrac{R_TC_T}{2K^*}$. Quindi
$$
\begin{aligned}
\tau^*&=R_{DR}C_T+R_TC_L+K^*R_{DR}C_L+\frac{R_TC_T}{2K^*}\\
&=R_{DR}C_T+R_TC_L+2K^*R_{DR}C_L && \text{i due termini sono uguali}\\
&=R_{DR}C_T+R_TC_L+\sqrt{2\,R_{DR}C_L\,R_TC_T} && 2K^*R_{DR}C_L=2\sqrt{\tfrac{R_TC_T\,R_{DR}C_L}{2}}
\end{aligned}
$$
Ogni termine è **proporzionale a $L$** ($C_T\propto L$, $R_T\propto L$, $\sqrt{R_TC_T}\propto L$), quindi $\tau^*$ cresce **linearmente** con $L$ ([[Lez008-interconnessioni.pdf#page=59]]).
- $L=600$: $\tau^*=75+7.68+\sqrt{2\cdot4\cdot144}=75+7.68+33.94=116.6\ \text{ps}$ (con $K=4$ intero: $116.7\ \text{ps}$ ✓).
- $L=1200$: $R_T=2400\ \Omega$, $C_T=240\ \text{fF}$: $\tau^*=150+15.36+\sqrt{2\cdot4\cdot576}=150+15.36+67.88=233.2\ \text{ps}$, esattamente il doppio.

Senza ripetitori a $1200\ \mu\text{m}$: $\tau(1)=150+15.36+4+288=457.4\ \text{ps}$, quindi i ripetitori portano un risparmio del $49\,\%$. **Sanity check:** $K^*=\sqrt{72}=8.49$ ($a=72=8\cdot9$ è esattamente sulla soglia fra 8 e 9 tratti), infatti $\tau(8)=\tau(9)=233.4\ \text{ps}$.

**Ipotesi:** linea singola distribuita, ripetitori uguali al driver, $R_T$ confrontabile con $R_{DR}$ ($1200\ \Omega$ contro $625\ \Omega$ al punto 1); la condizione $\tfrac12R_TC_T>2R_{DR}C_L$ è un criterio di convenienza. Nessuna capacità extra solo in fondo alla linea (vedi la ❓ in [[pseudoesercizi-prima-prova-2]], Soluzione 5, punto 3).

---

## Soluzione 6 — Il registro sense-amplifier

> 📄 Fonte: struttura → [[Lez006-latch-registri.pdf#page=39]]; precarica → [[Lez006-latch-registri.pdf#page=40]]; valutazione → [[Lez006-latch-registri.pdf#page=41]]; caratteristiche → [[Lez006-latch-registri.pdf#page=42]]; spiegazione estesa in [[lez006-latch-registri]] §12. 🎯 Argomento che il docente non ha spiegato a lezione: potrebbe non essere materia d'esame.

**1. I due stadi.** Il registro è fatto da due stadi in cascata: (1) un **sense-amplifier** (con due PMOS di precarica) che produce i segnali $\bar S$ e $\bar R$; (2) un **latch SR a due porte NAND**, con ingressi $\bar S$ e $\bar R$ **attivi bassi**, che memorizza il risultato e fornisce $Q$.

**2. Precarica e valutazione.**
- Con $clk=0$ (**precarica**) i due PMOS del sense-amplifier conducono e portano $\bar S$ e $\bar R$ a $1$. Il latch a NAND con $\bar S=\bar R=1$ (ingressi attivi bassi, quindi nessun comando) è in **memorizzazione**: tiene l'uscita precedente.
- Al fronte $clk:0\to1$ (**valutazione**), con $D=1$: all'inizio $\bar S=\bar R=1$; $\bar S$ va a $0$ mentre $\bar R$ resta a $1$, e il latch SR scrive il nuovo valore ($\bar S=0$ imposta $Q=1$). 🧩 Con $D=0$ è simmetrico: $\bar R$ va a $0$, $\bar S$ resta a $1$ e il latch si azzera.

**3. $D$ cambia dopo il fronte.** L'NMOS pilotato da $\bar S$ si spegne quando $\bar S$ scende a $0$: **ogni successiva commutazione di $D$ non altera più lo stato** del sense-amplifier, fino alla prossima precarica. Il circuito «decide» una volta sola.

**4. Perché è edge-triggered senza essere master–slave.** Un master–slave sono due latch in cascata, ciascuno **trasparente** per una fase del clock. Qui il secondo stadio è un latch, ma **il primo non lo è**: il sense-amplifier non è trasparente per una fase intera, campiona $D$ **solo al fronte di salita** e poi si blocca fino alla precarica successiva. Quindi l'uscita può cambiare solo in corrispondenza del fronte: è edge-triggered, ma non ha l'architettura a due latch in cascata ([[Lez006-latch-registri.pdf#page=42]]).

**5. Vantaggi e miglioramenti.** È un circuito **molto veloce**: il **tempo di setup è molto piccolo**. Il **ritardo clock-to-q** si può migliorare sostituendo il latch a due NAND con un circuito più efficace ([[Lez006-latch-registri.pdf#page=42]]).

> ❓ Non ho dettagli sulle slide su come ottenere $q$ più veloce: la pagina dice solo «un circuito più efficace».

Approfondimento interattivo (simulatore e diagramma temporale): `output/registro-sense-amplifier.html`.

---

_Aggiornato: 2026-11-09 — creata la serie 3 degli pseudoesercizi con la domanda di teoria sul sense-amplifier_
