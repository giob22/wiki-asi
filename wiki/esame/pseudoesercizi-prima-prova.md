---
tipo: esercizio
argomento: pseudoesercizi sul modello della prima prova intercorso (porte complesse, ritardo di un cammino, Elmore, dimensionamento ottimo, ripetitori)
difficoltà: media
---

# Pseudoesercizi sul modello della prima prova intercorso

Cinque esercizi nuovi, uno per ciascuna tipologia A–E della pagina [[prima-prova-intercorso]], con **numeri diversi** ma la stessa struttura di domande. La pagina è divisa in due parti: prima le **tracce** (da svolgere senza guardare), poi le **soluzioni** con tutti i passaggi.

> 🧩 Tutti gli esercizi e i dati numerici sono inventati da me sul modello della prova: **non vengono da un PDF del corso**. Le formule invece sono quelle del corso, con i link accanto a ogni uso. Dove compare una scelta di convenzione ancora da confermare col docente la marco con ❓.

**Convenzioni comuni** (come nella prova):

- invertitore di riferimento: NMOS $W_o$, PMOS $2W_o$, resistenza $R_o$, capacità d'ingresso $C_{go}=3\,C'_{ox}W_oL$ → [[Lez005-effort.pdf#page=3]], [[Lez005-effort.pdf#page=7]];
- una cella «$k\times$» ha $C_{in}=k\,g\,C_{go}$ e resistenza di uscita $R_o/k$;
- $g$: invertitore 1, NAND2 $4/3$, NOR2 $5/3$ → tabella [[Lez005-effort.pdf#page=8]]; full-adder, ingresso di riporto $g_{C_{in}}=2$ e $C_{in}=2\,C_{go}$ per la cella 1× → [[Lez005-effort.pdf#page=13]];
- fili: $R=R_\square L/W$, $C=c\,L$, modello a π, $R$ trascurabile se $\lesssim 20\,\%$ di $R_{driver}$ → [[ripasso-porte-ritardi-memorie-interconnessioni]] §20.

| # | Tipologia | Riferimento alla prova |
|---|---|---|
| 1 | A — porta complessa e logical effort | Es. 1 |
| 2 | B — ritardo di un cammino | Es. 2 |
| 3 | C — rete di interconnessioni ramificata, Elmore | Es. 3 |
| 4 | D — dimensionamento ottimo e varianti | Es. 4 |
| 5 | E — convenienza dei ripetitori | Es. 5 |

---

# Parte 1 — Tracce

## Esercizio 1 — Porta complessa (tipologia A)

Si considera la porta
$$Y=\overline{(A+B)\cdot C}$$
(un OAI21), realizzata in CMOS completo. Si dimensionano i MOS in modo che, **nel caso peggiore**, la porta abbia la stessa resistenza equivalente dell'invertitore di riferimento (NMOS $W_o$, PMOS $2W_o$). Si sa che $C_{go}=0.3\ \text{fF}$.

1. Disegna (a parole o con uno schizzo) la rete di pull-down e quella di pull-up e indica la larghezza di ogni MOS in funzione di $W_o$.
2. Calcola il logical effort $g$ dei tre ingressi $A$, $B$, $C$.
3. Calcola la capacità d'ingresso di ciascun ingresso in fF.
4. Quale ingresso carica meno lo stadio precedente? Dove colleghi il segnale che arriva per ultimo?
5. *Variante:* ripeti i punti 1–3 per $Y=\overline{A\cdot B+C}$ (AOI21).

## Esercizio 2 — Ritardo di un cammino (tipologia B)

Il segnale parte da $X$ e attraversa, nell'ordine: un invertitore **8×**, una **NAND2 4×** ($Y_1$), una **NOR2 4×** ($Y_2$), una **NAND2 6×** ($Y_3$), e carica $C_L=24\,C_{go}$. Dati: $t_{p0}=2.4\ \text{ps}$, $C_{go}=0.35\ \text{fF}$.

1. Calcola il ritardo $t_{p,X\to C_L}$ e indica quale stadio è il più lento.
2. Ricava la resistenza $R_o$ dell'invertitore di riferimento e quella dell'invertitore 8×.
3. All'uscita di $Y_1$ (ingresso di $Y_2$) è collegato anche un invertitore **1×**. Come cambia il ritardo del cammino? *(Considera solo questa modifica.)*
4. Tra l'invertitore 8× e $Y_1$ c'è un filo corto di capacità $C_w=3\,C_{go}$. Come cambia il ritardo rispetto al caso base? *(Considera solo questa modifica.)* Fino a quale resistenza il filo si può trattare come «solo capacità»?
5. Ripeti il calcolo con **entrambe** le modifiche dei punti 3 e 4.

## Esercizio 3 — Rete di interconnessioni con diramazioni (tipologia C)

La porta $Y_1$ (**10×**, $R_o=10\ \text{k}\Omega$) pilota un filo $L_1$ che si divide in due rami: $L_2$ verso la porta $A$ (una **NAND2 4×**) e $L_3$ verso l'invertitore $B$ (**6×**). Dati: $R_\square=0.1\ \Omega/\square$, $W=50\ \text{nm}$, $c=0.2\ \text{fF/}\mu\text{m}$, $C_{go}=0.3\ \text{fF}$, $L_1=20\ \mu\text{m}$, $L_2=200\ \mu\text{m}$, $L_3=150\ \mu\text{m}$.

1. Calcola $R_i$ e $C_i$ di ogni segmento.
2. Quali resistenze si possono trascurare rispetto a quella del driver? (soglia 20 %)
3. Disegna il circuito equivalente con i modelli a π.
4. Calcola con Elmore $\tau$ e $t_p$ fino all'ingresso di $A$ e fino all'ingresso di $B$. Quale uscita è più lenta?
5. Verifica quanto sbagli trascurando $R_1$.
6. *Domanda inversa:* qual è la **massima lunghezza $L_2$** per cui $t_{p,A}\le 70\ \text{ps}$?

## Esercizio 4 — Dimensionamento ottimo (tipologia D)

Il segnale attraversa un invertitore **3×** (taglia fissa), poi **2 full-adder** in cascata lungo il percorso del riporto, e carica $C_L=48\,C_{go}$. Dati: $g_{C_{in}}=2$ (full-adder), $C_{in}$ del full-adder 1× $=2\,C_{go}$, $t_{p0}=2.4\ \text{ps}$.

1. Calcola $F$, il numero di stadi $n$, l'effort ottimo $f_{opt}$, le taglie dei due full-adder e il ritardo del cammino.
2. *Dimensionamento bloccato:* il secondo full-adder ha taglia fissata a **8×**. Spezza il cammino in sotto-percorsi, ricalcola le taglie e il ritardo. Di quanto peggiora rispetto al punto 1?
3. *Interconnessione + buffer:* tra i due full-adder c'è un filo lungo che termina su un buffer. Come imposti il problema?
4. *Percorsi multipli:* all'uscita del primo full-adder si collega anche un invertitore **1×**. Mantenendo le taglie del punto 1, di quanto cambia il ritardo? Vale ancora la formula con la produttoria?

## Esercizio 5 — Convenienza dei ripetitori (tipologia E)

Un invertitore **10×** ($R_o=10\ \text{k}\Omega$) pilota, con un filo di lunghezza $L_1$, un invertitore **8×**. Dati: $C_{go}=0.25\ \text{fF}$, $R_\square=0.1\ \Omega/\square$, $W=50\ \text{nm}$, $c=0.2\ \text{fF/}\mu\text{m}$.

1. Per $L_1=300\ \mu\text{m}$ conviene inserire dei ripetitori? Quanti?
2. Per $L_1=150\ \mu\text{m}$ conviene?
3. Lo stesso filo da $150\ \mu\text{m}$ ha in fondo una diramazione $L_2=10\ \mu\text{m}$ che termina su un invertitore **1×**. La risposta cambia?
4. Da quale lunghezza $L^*$ in poi i ripetitori sono convenienti (caso base)?

---

# Parte 2 — Soluzioni

## Soluzione 1 — Porta complessa

> 📄 Fonte del metodo: [[Lez004-Richiami CMOS.pdf#page=25]] (dimensionamento nel caso peggiore), $g=C_{in}/C_{go}$ in [[Lez005-effort.pdf#page=7]]; stesso procedimento dell'Es. 1 in [[prima-prova-intercorso]].

### Punto 1 — reti e larghezze
- **Pull-down:** l'uscita è 0 quando $(A+B)\,C=1$. Il parallelo $A\parallel B$ è in **serie** a $C$.
- **Pull-up (duale):** $A$ e $B$ in **serie**, e questa serie in **parallelo** a $C$.

$$
\begin{aligned}
\text{NMOS (tutti):}\quad & \text{cammino peggiore} = 2\text{ NMOS in serie} \Rightarrow W_N = 2\,W_o && R\propto 1/W,\ 2\text{ in serie} \to W\text{ doppia}\\
\text{PMOS } A,B:\quad & \text{cammino } A\text{–}B = 2\text{ PMOS in serie} \Rightarrow W_P = 2\cdot 2W_o = 4\,W_o && \text{il PMOS di riferimento è }2W_o\\
\text{PMOS } C:\quad & \text{cammino da solo (1 PMOS)} \Rightarrow W_P = 2\,W_o && \text{in parallelo si considera il caso peggiore } k=1
\end{aligned}
$$

### Punto 2 — logical effort
$$
\begin{aligned}
C_{in,A} = C_{in,B} &= C'_{ox}L\,(2W_o + 4W_o) = 6\,C'_{ox}W_oL && \text{un NMOS e un PMOS per ingresso}\\
g_A = g_B &= \frac{6\,C'_{ox}W_oL}{3\,C'_{ox}W_oL} = 2 && \text{divido per } C_{go}=3C'_{ox}W_oL\\
C_{in,C} &= C'_{ox}L\,(2W_o + 2W_o) = 4\,C'_{ox}W_oL\\
g_C &= \frac{4}{3}
\end{aligned}
$$
**Sanity check:** $g_C=4/3$ è quello della NAND2; $g_A=g_B=2$ è maggiore perché hanno due MOS in serie sia sopra sia sotto. Corrisponde ai valori tabulati dell'OAI21.

### Punto 3 — capacità in fF
Da $C_{go}=3\,C'_{ox}W_oL=0.3\ \text{fF}$ si ottiene $C'_{ox}W_oL=0.1\ \text{fF}$.
$$C_{in,A}=C_{in,B}=6\cdot0.1\ \text{fF}=0.6\ \text{fF}\;(=2\,C_{go}),\qquad C_{in,C}=4\cdot0.1\ \text{fF}=0.4\ \text{fF}\;(=\tfrac43 C_{go})$$

### Punto 4 — ragionamento
- L'ingresso $C$ ha il $g$ più basso ($4/3$), quindi **carica meno lo stadio precedente**.
- 🧩 ❓ Il segnale che arriva per ultimo si collega al MOS **più vicino all'uscita** della pila: quando commuta, i nodi interni della pila sono già nello stato giusto e si carica solo la capacità d'uscita. Questa è la stessa ipotesi dell'Es. 1 di [[prima-prova-intercorso]], non ancora confermata col docente.

### Punto 5 — variante AOI21
$Y=\overline{A\,B+C}$: pull-down $(A\text{ serie }B)\parallel C$; pull-up $(A\parallel B)$ in serie a $C$.

$$
\begin{aligned}
&\text{NMOS } A,B:\ 2W_o \ (\text{2 in serie}),\quad \text{NMOS } C:\ W_o \ (\text{da solo})\\
&\text{PMOS } A,B,C:\ 4W_o \ (\text{cammino } A\text{ o }B \text{ in serie con } C)\\
&C_{in,A}=C_{in,B}=(2+4)\cdot0.1=0.6\ \text{fF}\ \Rightarrow\ g_A=g_B=2\\
&C_{in,C}=(1+4)\cdot0.1=0.5\ \text{fF}\ \Rightarrow\ g_C=\tfrac53
\end{aligned}
$$
**Sanity check:** $g_C=5/3$ è quello della NOR2, coerente con il fatto che $C$ vede una serie di due PMOS larghi.

**Ipotesi:** $L$ minima per tutti, mobilità del PMOS pari a metà di quella dell'NMOS; senza l'ipotesi «caso peggiore» il PMOS $C$ dell'OAI21 verrebbe dimensionato diversamente.

---

## Soluzione 2 — Ritardo di un cammino

> 📄 Fonte: $t_p=t_{p0}\,g\,h$ in [[Lez005-effort.pdf#page=7]]; somma dei ritardi degli stadi in [[Lez005-effort.pdf#page=15]]; $t_{p0}=0.69\,R_oC_{go}$ in [[Lez005-effort.pdf#page=4]].

### Capacità d'ingresso degli stadi (in unità di $C_{go}$)
$$
\begin{aligned}
C_{in,inv} &= 8\\
C_{in,Y_1} &= 4\cdot\tfrac43 = \tfrac{16}{3}\approx 5.33 && k\,g\\
C_{in,Y_2} &= 4\cdot\tfrac53 = \tfrac{20}{3}\approx 6.67\\
C_{in,Y_3} &= 6\cdot\tfrac43 = 8\\
C_L &= 24
\end{aligned}
$$

### Punto 1 — ritardo del cammino
$$
\begin{aligned}
f_{inv} &= g\,h = 1\cdot\frac{16/3}{8} = \tfrac23 \approx 0.667 && \text{carico} = C_{in,Y_1}\\
f_{Y_1} &= \tfrac43\cdot\frac{20/3}{16/3} = \tfrac43\cdot\tfrac54=\tfrac53\approx 1.667 && \text{carico} = C_{in,Y_2}\\
f_{Y_2} &= \tfrac53\cdot\frac{8}{20/3} = \tfrac53\cdot\tfrac65=2 && \text{carico} = C_{in,Y_3}\\
f_{Y_3} &= \tfrac43\cdot\frac{24}{8}=4 && \text{carico} = C_L\\[4pt]
\sum f &= \tfrac23+\tfrac53+2+4=\tfrac{25}{3}\approx 8.33 \\
t_p &= t_{p0}\sum f = 2.4\ \text{ps}\cdot\tfrac{25}{3} = 20.0\ \text{ps} && t_p=t_{p0}\sum_i g_ih_i
\end{aligned}
$$
Contributi in ps: $1.6$ (inv), $4.0$ ($Y_1$), $4.8$ ($Y_2$), $9.6$ ($Y_3$); somma $=20.0\ \text{ps}$ ✓. **Lo stadio più lento è $Y_3$** ($f=4$): vede un carico 3 volte la propria capacità d'ingresso.

### Punto 2 — resistenze
$$
\begin{aligned}
R_o &= \frac{t_{p0}}{0.69\,C_{go}} && \text{da } t_{p0}=0.69\,R_oC_{go}\\
&= \frac{2.4\cdot10^{-12}\ \text{s}}{0.69\cdot0.35\cdot10^{-15}\ \text{F}} = \frac{2.4\cdot10^{-12}}{2.415\cdot10^{-16}}\ \Omega \approx 9.9\ \text{k}\Omega\\
R_{inv\,8\times} &= \frac{R_o}{8}\approx 1.24\ \text{k}\Omega && R\propto 1/W
\end{aligned}
$$
**Sanity check:** $R_o\approx10\ \text{k}\Omega$ è il valore usato negli esempi del corso.

### Punto 3 — invertitore 1× su $Y_2$
Il carico di $Y_1$ aumenta di $C_{in,1\times}=C_{go}$ (cioè di $1$ nell'unità scelta):
$$
\begin{aligned}
f_{Y_1}' &= \tfrac43\cdot\frac{20/3+1}{16/3}=\tfrac43\cdot\tfrac{23}{16}=\tfrac{23}{12}\approx1.917\\
\Delta f &= \tfrac{23}{12}-\tfrac{20}{12}=\tfrac14 \;\Rightarrow\; \Delta t_p = 0.25\cdot 2.4\ \text{ps}=0.6\ \text{ps}\\
t_p' &= 20.0+0.6=20.6\ \text{ps}
\end{aligned}
$$
Si crea anche un secondo cammino (quello dell'invertitore 1×): il ritardo del circuito è quello del **cammino più lento**; qui la traccia non dà il carico dell'invertitore, quindi si confronta solo il cammino principale.

### Punto 4 — filo corto sull'uscita dell'invertitore
Il filo è corto: la sua capacità si somma al carico.
$$
\begin{aligned}
h_{inv}' &= \frac{16/3+3}{8}=\frac{25/3}{8}=\tfrac{25}{24}\approx1.042 && C_{in,Y_1}+C_w\\
\Delta f &= \tfrac{25}{24}-\tfrac23=\tfrac{9}{24}=0.375 && g_{inv}=1\\
t_p'' &= 20.0+0.375\cdot2.4=20.9\ \text{ps}
\end{aligned}
$$
Con $C_w=3\,C_{go}=1.05\ \text{fF}$. Il filo si tratta come «solo capacità» finché $R_w\lesssim 20\,\%$ di $R_{driver}=1.24\ \text{k}\Omega$, cioè $R_w\lesssim 250\ \Omega$; oltre si passa a Elmore ([[Lez008-interconnessioni.pdf#page=28]]).

### Punto 5 — entrambe le modifiche
$$\sum f=\tfrac{25}{3}+\tfrac14+\tfrac38=\tfrac{200+6+9}{24}=\tfrac{215}{24}\approx8.96\ \Rightarrow\ t_p=8.96\cdot2.4\ \text{ps}=21.5\ \text{ps}$$
(gli effetti si sommano perché agiscono su stadi diversi).

**Ipotesi:** ingressi con commutazione istantanea, parassiti interni alle porte trascurati, $g$ come da tabella.

---

## Soluzione 3 — Rete con diramazioni

> 📄 Fonte: Elmore $\tau_i=\sum_k C_kR_{k,i}$ e $t_p\approx0.69\,\tau_i$ in [[Lez008-interconnessioni.pdf#page=28]]; esempio con più uscite in [[Lez008-interconnessioni.pdf#page=30]]; modello a π in [[Lez008-interconnessioni.pdf#page=33]]; stesso metodo dell'Es. 3 di [[prima-prova-intercorso]].

### Punto 1 — $R_i$ e $C_i$
Resistenza per unità di lunghezza: $r=R_\square/W=0.1\ \Omega/0.05\ \mu\text{m}=2\ \Omega/\mu\text{m}$.
$$
\begin{aligned}
R_1&=2\cdot20=40\ \Omega, & C_1&=0.2\cdot20=4\ \text{fF}\\
R_2&=2\cdot200=400\ \Omega, & C_2&=0.2\cdot200=40\ \text{fF}\\
R_3&=2\cdot150=300\ \Omega, & C_3&=0.2\cdot150=30\ \text{fF}
\end{aligned}
$$
(controllo: $L_1/W=20\ \mu\text{m}/50\ \text{nm}=400$ quadrati → $0.1\cdot400=40\ \Omega$ ✓). Carichi: $C_A=\tfrac{16}{3}\cdot0.3=1.6\ \text{fF}$ (NAND2 4×: $4\cdot\tfrac43\,C_{go}$), $C_B=6\cdot0.3=1.8\ \text{fF}$ (invertitore 6×). Driver: $R_{DR}=R_o/10=1\ \text{k}\Omega$.

### Punto 2 — resistenze trascurabili
$$\frac{R_1}{R_{DR}}=\frac{40}{1000}=4\,\%\ll20\,\% \;\Rightarrow\; R_1 \text{ trascurata};\qquad \frac{R_2}{R_{DR}}=40\,\%,\ \ \frac{R_3}{R_{DR}}=30\,\% \;\Rightarrow\; \text{si mantengono}$$

### Punto 3 — circuito equivalente
Ogni segmento è un π ($R_i$ al centro, $C_i/2$ ai due estremi). Con $R_1$ trascurata, il giunto $J$ coincide con l'uscita del driver. Capacità sui nodi:

| Nodo | Capacità | Valore |
|---|---|---|
| $J$ (giunto) | $C_1/2+C_1/2+C_2/2+C_3/2$ | $4+20+15=39\ \text{fF}$ |
| $A$ (fine ramo 2) | $C_2/2+C_A$ | $20+1.6=21.6\ \text{fF}$ |
| $B$ (fine ramo 3) | $C_3/2+C_B$ | $15+1.8=16.8\ \text{fF}$ |

Resistenze: $R_{DR}$ tra sorgente e $J$; $R_2$ tra $J$ e $A$; $R_3$ tra $J$ e $B$.

### Punto 4 — Elmore
$$
\begin{aligned}
\tau_A&=R_{DR}\,C_J+(R_{DR}+R_2)\,C_A^{tot}+R_{DR}\,C_B^{tot} && \text{resistenza in comune con } A\text{ per ogni nodo}\\
&=R_{DR}\,(C_1+C_2+C_3+C_A+C_B)+R_2\Bigl(\tfrac{C_2}{2}+C_A\Bigr) && \text{raccolgo } R_{DR}\\
&=1000\,\Omega\cdot77.4\ \text{fF}+400\,\Omega\cdot21.6\ \text{fF} && C_1+C_2+C_3+C_A+C_B=4+40+30+1.6+1.8\\
&=77.40\ \text{ps}+8.64\ \text{ps}=86.04\ \text{ps}\\
t_{p,A}&\approx0.69\cdot86.04\ \text{ps}=59.4\ \text{ps}\\[6pt]
\tau_B&=R_{DR}\,(C_1+C_2+C_3+C_A+C_B)+R_3\Bigl(\tfrac{C_3}{2}+C_B\Bigr)=77.40+300\cdot16.8\cdot10^{-3}\ \text{ps}\\
&=77.40+5.04=82.44\ \text{ps}\\
t_{p,B}&\approx0.69\cdot82.44\ \text{ps}=56.9\ \text{ps}
\end{aligned}
$$
(uso $1\ \Omega\cdot1\ \text{fF}=1\ \text{fs}$). L'uscita **$A$ è la più lenta** (59.4 ps contro 56.9 ps): ha il ramo più lungo e resistivo, $R_2C^{tot}_A$ è il termine in più.

**Sanity check:** il termine $R_{DR}\cdot C_{tot}$ ($77.4\ \text{ps}$) domina: il ritardo è determinato soprattutto dalla capacità totale vista dal driver, come negli esempi della Lezione 8.

### Punto 5 — errore trascurando $R_1$
Se si tiene $R_1$, tutte le capacità a valle di $R_1$ lo vedono in serie al driver:
$$\Delta\tau_A=R_1\Bigl(\tfrac{C_1}{2}+\tfrac{C_2}{2}+\tfrac{C_3}{2}+\tfrac{C_2}{2}+C_A+\tfrac{C_3}{2}+C_B\Bigr)=40\,\Omega\cdot75.4\ \text{fF}=3.0\ \text{ps}$$
cioè $3.0/86.0\approx3.5\,\%$ di $\tau_A$: coerente con il rapporto $R_1/R_{DR}=4\,\%$, quindi trascurare $R_1$ è lecito.

### Punto 6 — domanda inversa su $L_2$
$R_2=2L_2$ [Ω], $C_2=0.2L_2$ [fF] con $L_2$ in µm; le grandezze che non dipendono da $L_2$ sommano $C_1+C_3+C_A+C_B=37.4\ \text{fF}$.
$$
\begin{aligned}
\tau_A(L_2)&=R_{DR}\,(37.4+0.2L_2)+2L_2\,(0.1L_2+1.6) && \text{in fs, con } R_{DR}=1000\,\Omega\\
&=0.2\,L_2^2+203.2\,L_2+37\,400\ \text{fs} && \text{raccolgo: } 200+3.2=203.2\\
\end{aligned}
$$
Controllo con $L_2=200\ \mu\text{m}$: $0.2\cdot40000+203.2\cdot200+37400=86\,040\ \text{fs}=86.04\ \text{ps}$ ✓.

Vincolo: $t_p\le70\ \text{ps}\Rightarrow\tau\le70/0.69=101.45\ \text{ps}=101\,449\ \text{fs}$.
$$
\begin{aligned}
0.2L_2^2+203.2L_2-64\,049&=0 && 101\,449-37\,400\\
L_2&=\frac{-203.2+\sqrt{203.2^2+4\cdot0.2\cdot64\,049}}{2\cdot0.2}=\frac{-203.2+304.19}{0.4} && \text{radice positiva}\\
&\approx252\ \mu\text{m}
\end{aligned}
$$
**Sanity check:** a $L_2=200\ \mu\text{m}$ si ha 59.4 ps, a 252 µm si arriva a 70 ps: servono circa $15.4\ \text{ps}$ di $\tau$ in più, e la derivata $d\tau/dL_2\approx203+0.4L_2\approx285\ \text{fs}/\mu\text{m}$ dà $15400/285\approx54\ \mu\text{m}$ ✓. Per $L_2=252\ \mu\text{m}$, $R_2=504\ \Omega\approx50\,\%$ di $R_{DR}$: la scelta di mantenere $R_2$ resta valida.

**Ipotesi:** Elmore a un polo, $R_1$ trascurata, nessun accoppiamento tra le linee; il risultato smette di valere se $L_2$ cresce tanto da rendere dominante $\tfrac12R_2C_2$.

---

## Soluzione 4 — Dimensionamento ottimo

> 📄 Fonte: $F=G\,H$ in [[Lez005-effort.pdf#page=22]]; $f_{opt}=F^{1/n}$ in [[Lez005-effort.pdf#page=24]]; $g_{C_{in}}=2$ del full-adder in [[Lez005-effort.pdf#page=13]]; cammini con diramazioni in [[Lez005-effort.pdf#page=33]]; stesso procedimento dell'Es. 4 di [[prima-prova-intercorso]].

### Punto 1 — caso base
$$
\begin{aligned}
G&=g_{inv}\cdot g_{FA}^2=1\cdot2^2=4 && \text{due FA con } g_{C_{in}}=2\\
H&=\frac{C_L}{C_{in,inv}}=\frac{48\,C_{go}}{3\,C_{go}}=16 && \text{carico finale su capacità iniziale}\\
F&=G\,H=64\\
n&=3 && \text{invertitore + 2 FA; il carico } C_L \text{ non si conta}\\
f_{opt}&=F^{1/3}=\sqrt[3]{64}=4
\end{aligned}
$$
**Taglie** (da $h=f/g$ e $C_{in}$ dello stadio successivo $=h\cdot C_{in}$ dello stadio):
$$
\begin{aligned}
h_{inv}&=\tfrac{4}{1}=4 &&\Rightarrow C_{in,FA_1}=4\cdot3\,C_{go}=12\,C_{go}\ \Rightarrow\ \text{size}=12/2=6\times\\
h_{FA_1}&=\tfrac{4}{2}=2 &&\Rightarrow C_{in,FA_2}=2\cdot12\,C_{go}=24\,C_{go}\ \Rightarrow\ \text{size}=24/2=12\times\\
h_{FA_2}&=\tfrac{4}{2}=2 &&\Rightarrow C_L=2\cdot24\,C_{go}=48\,C_{go}\ \checkmark
\end{aligned}
$$
**Ritardo:** $T_p=t_{p0}\sum f=3\cdot4\,t_{p0}=12\cdot2.4\ \text{ps}=28.8\ \text{ps}$ (senza parassiti). Qui le taglie **crescono** (3×, 6×, 12×), a differenza dell'Es. 4 della prova, dove $h=1$ e i full-adder erano tutti uguali.

### Punto 2 — FA$_2$ bloccato a 8×
$C_{in,FA_2}=8\cdot2\,C_{go}=16\,C_{go}$ è ora un dato: il cammino si spezza.

- *Sotto-percorso 1* (invertitore 3× → FA$_1$, carico $=C_{in,FA_2}$):
$$G_1=1\cdot2=2,\quad H_1=\frac{16}{3},\quad F_1=\frac{32}{3}\approx10.67,\quad n_1=2,\quad f_1=\sqrt{F_1}\approx3.266$$
- *Sotto-percorso 2* (solo FA$_2$, taglia fissa): $f_2=g\,h=2\cdot\dfrac{48}{16}=6$.

$$
\begin{aligned}
C_{in,FA_1}&=f_1/g_{inv}\cdot3\,C_{go}=3.266\cdot3\,C_{go}\approx9.80\,C_{go} \Rightarrow \text{size}\approx4.9\times\\
\text{controllo: } f_{FA_1}&=2\cdot\frac{16}{9.80}=3.266\ \checkmark\\
T_p&=t_{p0}\,(2\cdot3.266+6)=12.53\,t_{p0}=30.1\ \text{ps}
\end{aligned}
$$
Rispetto ai $28.8\ \text{ps}$ del caso libero: $+1.3\ \text{ps}$ ($+4.4\,\%$). Il vincolo non può far migliorare il ritardo, perché toglie un grado di libertà all'ottimizzazione.

### Punto 3 — filo + buffer
Il **buffer è una catena di due inverter** (non invertente; così è disegnato in [[Lez009-clock.pdf#page=11]]): non è un blocco unico, ciascun inverter è uno **stadio con $g=1$**. Il percorso è

$$\text{inv }3\times\ \to\ \text{FA}_1\ \to\ \text{filo}\ \to\ \underbrace{\text{INV}_a\to\text{INV}_b}_{\text{buffer}}\ \to\ \text{FA}_2\ \to\ C_L$$

Il filo (resistivo) interrompe la continuità elettrica, quindi il cammino si **spezza in due** e si ottimizza ciascuna parte con i propri $G_k$, $H_k$, $n_k$:

1. **primo tratto** (inv 3× → FA$_1$): il carico di FA$_1$ è la capacità del filo più quella d'ingresso del buffer, cioè del suo **primo inverter**, $C_w+C_{in,a}$. Il ritardo dell'ultimo stadio si calcola con Elmore (modello a π, $R_{driver}=R$ di FA$_1$): il termine $R_{driver}\,(C_w+C_{in,a})$ è il solito $g\,h\,t_{p0}$, a cui si aggiunge quello del filo, $R_w\,(C_w/2+C_{in,a})$, come nell'Es. 3;
2. **secondo tratto** (INV$_a$ → INV$_b$ → FA$_2$ → $C_L$): **i due inverter del buffer contano come stadi**, quindi

$$n_2=3,\qquad G_2=1\cdot1\cdot2=2,\qquad H_2=\frac{C_L}{C_{in,a}},\qquad f_2=(G_2H_2)^{1/3}$$

Il legame fra i due tratti è $C_{in,a}$, la capacità d'ingresso del buffer. Se il buffer è una **cella data**, $C_{in,a}$ è noto e i due tratti si disaccoppiano. Se la taglia è libera, un $C_{in,a}$ maggiore velocizza il secondo tratto ma carica di più il filo e FA$_1$: si minimizza il ritardo totale rispetto a $C_{in,a}$.

*Esempio numerico 🧩 (la traccia non dà $C_{in,a}$; si assume $C_{in,a}=12\,C_{go}$):* $H_2=48/12=4$, $F_2=2\cdot4=8$, $f_2=\sqrt[3]{8}=2$, $T_2=3\cdot2\cdot2.4\ \text{ps}=14.4\ \text{ps}$.

🧩 Gli effort per stadio sono uguali solo **dentro** ciascun sotto-percorso; il ritardo totale è la somma del primo tratto (con il filo) e del secondo.

### Punto 4 — percorso multiplo
Con le taglie del punto 1, l'invertitore 1× aggiunge $C_{go}$ al carico di FA$_1$ (che ha $C_{in,FA_2}=24\,C_{go}$ come carico):
$$\Delta f_{FA_1}=g\,\frac{C_{go}}{C_{in,FA_1}}=2\cdot\frac{1}{12}=\tfrac16\ \Rightarrow\ \Delta T_p=\tfrac16\cdot2.4\ \text{ps}=0.4\ \text{ps}\ \Rightarrow\ T_p=29.2\ \text{ps}$$
**Non vale più la produttoria**: $H$ non è più $C_L/C_{in}$ del solo cammino principale, perché parte della corrente di FA$_1$ va nel ramo; per riottimizzare si ragiona sul **percorso critico** (Lez005, sezione sulle diramazioni, [[Lez005-effort.pdf#page=33]]). Il ritardo del cammino secondario va confrontato con quello della rete di full-adder: se lo supera, il percorso critico è lui.

**Ipotesi:** $g_{C_{in}}=2$ costante, fili trascurabili salvo dove indicato, taglie libere salvo il punto 2.

---

## Soluzione 5 — Ripetitori

> 📄 Fonte: condizione $\tfrac12R_TC_T>2R_{driver}C_L$ e $K^*=\sqrt{R_TC_T/(2R_dC_L)}$ → [[ripasso-porte-ritardi-memorie-interconnessioni]] §22 (derivazione sulle slide di Lez008 sui ripetitori); stesso metodo dell'Es. 5 di [[prima-prova-intercorso]].

Dati comuni:
$$
\begin{aligned}
r&=\frac{R_\square}{W}=2\ \Omega/\mu\text{m}, & c&=0.2\ \text{fF/}\mu\text{m}\\
R_{DR}&=\frac{R_o}{10}=1\ \text{k}\Omega, & C_L&=8\,C_{go}=8\cdot0.25=2\ \text{fF}\\
2\,R_{DR}\,C_L&=2\cdot1\ \text{k}\Omega\cdot2\ \text{fF}=4\ \text{ps}
\end{aligned}
$$

### Punto 1 — $L_1=300\ \mu\text{m}$
$$
\begin{aligned}
R_T&=2\cdot300=600\ \Omega, & C_T&=0.2\cdot300=60\ \text{fF}\\
R_TC_T&=600\ \Omega\cdot60\ \text{fF}=36\ \text{ps} & \tfrac12R_TC_T&=18\ \text{ps}
\end{aligned}
$$
$18\ \text{ps}>4\ \text{ps}\Rightarrow$ **conviene**. Numero ottimo:
$$K^*=\sqrt{\frac{R_TC_T}{2R_{DR}C_L}}=\sqrt{\frac{36\ \text{ps}}{4\ \text{ps}}}=\sqrt9=3$$
**Sanity check:** il margine (18 ps contro 4 ps) è ampio, in linea con $K^*>1$.

### Punto 2 — $L_1=150\ \mu\text{m}$ (caso base)
$$R_T=300\ \Omega,\quad C_T=30\ \text{fF},\quad R_TC_T=9\ \text{ps},\quad \tfrac12R_TC_T=4.5\ \text{ps}$$
$4.5\ \text{ps}>4\ \text{ps}\Rightarrow$ **conviene, ma per poco** (margine $0.5\ \text{ps}$).

### Punto 3 — con la diramazione
La diramazione ha $R_b=2\cdot10=20\ \Omega\ll R_{DR}$ (2 %): resistenza trascurabile. La sua **capacità** è $C_b=c\,L_2+C_{in,1\times}=0.2\cdot10+0.25=2.25\ \text{fF}$ e sta **solo in fondo alla linea**: i ripetitori restano uguali al driver (ingresso $C_L=2\ \text{fF}$), quindi $C_b$ **non** si somma a $C_L$ nel termine $K\,R_{DR}C_L$.

🧩 Elmore stadio per stadio (carico $C_L$ per ogni stadio, $C_L+C_b$ per l'ultimo; $\sum C_{next}=K\,C_L+C_b$):
$$\tau(K)=R_{DR}C_T+R_TC_L+K\,R_{DR}C_L+\frac{R_TC_T}{2K}+R_{DR}C_b+\frac{R_TC_b}{K}=32.85+2K+\frac{5.175}{K}\ \text{ps}$$
($R_{DR}C_T=30$, $R_TC_L=0.6$, $R_{DR}C_b=2.25$; $\tfrac{R_TC_T}{2}+R_TC_b=4.5+0.675$, in ps). $\tau(1)=40.0\ \text{ps}$ (era $37.1$), $\tau(2)=39.4\ \text{ps}$. La diramazione **alza il ritardo**, ma il ripetitore conviene **di più**:
$$\tau(1)-\tau(2)=\frac{R_TC_T}{4}+\frac{R_TC_b}{2}-R_{DR}C_L=2.25+0.34-2=0.59\ \text{ps}\quad(\text{caso base: }0.25\ \text{ps})$$
Il termine $R_TC_b/2$ è positivo perché con un ripetitore a metà l'ultimo tratto ha resistenza $R_T/2$ davanti a $C_b$ invece di $R_T$.

> ❓ **Non è nelle slide.** [[Lez008-interconnessioni.pdf#page=57]]–[[Lez008-interconnessioni.pdf#page=59]] danno solo il caso con carico finale uguale all'ingresso dei ripetitori; i termini $R_{DR}C_b+R_TC_b/K$ sono una mia derivazione (🧩). Se all'esame si applica il criterio delle slide sostituendo $C_L$ con $C_L+C_b$, si ha $2R_{DR}C_{L,tot}=2\cdot1\ \text{k}\Omega\cdot4.25\ \text{fF}=8.5\ \text{ps}>4.5\ \text{ps}$, cioè «non conviene più» (soglia $L^*=206\ \mu\text{m}$): attribuisce però $C_b$ a **ogni** ripetitore. Da confermare col docente quale ragionamento si aspetta.

### Punto 4 — lunghezza critica
$$
\begin{aligned}
\tfrac12\,(rL^*)(cL^*)&=2R_{DR}C_L && \text{condizione di pareggio}\\
L^{*2}&=\frac{4R_{DR}C_L}{r\,c}=\frac{8\ \text{ps}}{0.4\ \text{fs/}\mu\text{m}^2}=20\,000\ \mu\text{m}^2 && rc=2\cdot0.2=0.4\ \Omega\,\text{fF/}\mu\text{m}^2\\
L^*&\approx141\ \mu\text{m}
\end{aligned}
$$
Per $L_1>141\ \mu\text{m}$ i ripetitori convengono nel caso base (coerente con il punto 2: 150 µm conviene, di poco). 🧩 Con la diramazione la soglia $\tau(1)=\tau(2)$ è $\tfrac{rc}{4}L^2+\tfrac{rC_b}{2}L=R_{DR}C_L$, cioè $0.1\,L^2+2.25\,L-2000=0$ (in fs) $\Rightarrow L^*=\tfrac{-2.25+\sqrt{2.25^2+800}}{0.2}\approx131\ \mu\text{m}$: la diramazione **abbassa** la soglia, da $141$ a $131\ \mu\text{m}$, e a 150 µm i ripetitori convengono in entrambi i casi (coerente con il punto 3).

**Ipotesi:** linea singola distribuita, ripetitori uguali al driver, $R_T$ confrontabile con $R_{DR}$ ($600\ \Omega$ contro $1000\ \Omega$ al punto 1); la condizione $\tfrac12R_TC_T>2R_{DR}C_L$ si usa come criterio di convenienza, non dà il ritardo esatto.

---

## Cosa ricordare

1. **Porta complessa:** cammino peggiore in serie → larghezza × numero di MOS in serie; in parallelo caso peggiore $k=1$; $g$ = somma delle larghezze dei gate dell'ingresso diviso $3W_o$.
2. **Cammino:** $t_p=t_{p0}\sum g_ih_i$; cella $k\times$ ha $C_{in}=k\,g\,C_{go}$; un carico aggiuntivo $\Delta C$ su uno stadio aumenta $f$ di $g\,\Delta C/C_{in}$.
3. **Fili:** $R=rL$, $C=cL$, π, trascura le $R\lesssim20\,\%$ di $R_{driver}$; Elmore con resistenza in comune; domanda inversa = equazione di secondo grado in $L$.
4. **Ottimo:** $F=GH$, $f=F^{1/n}$ con $n$ = stadi senza il carico; cella bloccata o buffer → si spezza il cammino; diramazioni → cammino critico.
5. **Ripetitori:** $\tfrac12R_TC_T>2R_{driver}C_L$; $K^*=\sqrt{R_TC_T/(2R_dC_L)}$; una capacità in più sul carico può far cambiare la decisione.

_Aggiornato: 2026-11-06 — creata la pagina con i cinque pseudoesercizi e le soluzioni_
