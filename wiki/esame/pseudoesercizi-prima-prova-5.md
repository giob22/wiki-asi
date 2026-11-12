---
tipo: esercizio
argomento: quinta serie di pseudoesercizi sul modello della prima prova intercorso, un po' più difficile ma della stessa lunghezza (porte a cinque ingressi e forma espansa contro fattorizzata, cammino con variazioni sulla porta finale, albero di Elmore a due giunti con trappola sul criterio del 20 %, dimensionamento ottimo con taglie bloccate, ripetitori con soglie e filo a resistenza dimezzata) più una domanda di teoria su leakage, FinFET, high-k e low-k
difficoltà: alta
---

# Pseudoesercizi sul modello della prima prova intercorso — serie 5

Quinta serie, **nel formato delle prime tre**: cinque esercizi, uno per ciascuna tipologia A–E di [[prima-prova-intercorso]], più **una domanda di teoria** (Es. 6) sul transistore MOS. La **lunghezza è quella della prova** (5 esercizi da 5–7 punti, uno solo di teoria), ma ogni esercizio è **un po' più difficile** delle serie [[pseudoesercizi-prima-prova]], [[pseudoesercizi-prima-prova-2]], [[pseudoesercizi-prima-prova-3]] e [[pseudoesercizi-prima-prova-4]]: porte a **cinque ingressi**, un albero di interconnessioni con **due giunti**, taglie bloccate, e almeno una **trappola** per esercizio. Come nella prova **gli Es. 2 e 3 riusano le porte progettate nell'Es. 1**. Prima le **tracce** (da svolgere senza guardare), poi le **soluzioni** con i passaggi. Le domande con ⇄ sono di **ragionamento inverso**.

> 🧩 Esercizi e numeri sono inventati da me sul modello della prova: **non vengono da un PDF del corso**. Le formule sono quelle del corso, con il link accanto a ogni uso. Tutti i risultati numerici sono stati ricalcolati con uno script.

**Convenzioni** (quelle della prova, rapporto $I_{sat,n}/I_{sat,p}=2$):

- invertitore di riferimento: NMOS $W_o$, PMOS $2W_o$, resistenza $R_o=10\ \text{k}\Omega$; capacità di un MOS di larghezza $W_o$: $C_0=0.1\ \text{fF}$, quindi $C_{go}=3\,C_0=0.3\ \text{fF}$ e $t_{p0}=0.69\,R_oC_{go}=2.07\ \text{ps}$ → [[Lez005-effort.pdf#page=3]], [[Lez005-effort.pdf#page=4]];
- una cella «$k\times$» ha $C_{in}=k\,g\,C_{go}$ e resistenza di uscita $R_o/k$ → [[Lez005-effort.pdf#page=7]];
- $t_p=t_{p0}\sum f_i$ con $f_i=g_ih_i$, capacità parassite interne trascurate → [[Lez005-effort.pdf#page=15]];
- fili: $r=R_\square/W$, $R=r\,L$, $C=c\,L$, modello a π, $R$ trascurabile se $\lesssim20\,\%$ di $R_{driver}$ → [[ripasso-porte-ritardi-memorie-interconnessioni]] §20.

| # | Tipologia | Cosa c'è di più difficile |
|---|---|---|
| 1 | A — porte complesse | due porte **duali** a 5 ingressi con $g$ diversi; forma espansa (16 MOS, $g=20/3$) contro fattorizzata (8 MOS, $g=2$); inverse sulla taglia e dai $g$ alla funzione |
| 2 | B — ritardo di un cammino | usa le porte dell'Es. 1; l'ultimo stadio non dipende da $g$ ma **lo stadio prima lo paga**; minimo a termini uguali; carico massimo |
| 3 | C — rete ramificata, Elmore | **due giunti**, tre uscite, una sola resistenza mantenuta; **errore fino al 17 %**; inversa sulla taglia del driver con la **trappola del criterio del 20 %** |
| 4 | D — dimensionamento ottimo | cammino a quattro stadi con tre celle diverse, taglia bloccata, ramo extra, filo con minimizzazione numerica; $C_L$ massimo a taglie fisse o riottimizzate |
| 5 | E — ripetitori | $K=5$ tratti; soglie in lunghezza; **linea a resistenza dimezzata**; diramazione in fondo; $L$ massimo con e senza ripetitori |
| 6 | Teoria | leakage sottosoglia, FinFET, high-$k$ e low-$k$ |

---

# Parte 1 — Tracce

## Esercizio 1 — Porte complesse (tipologia A)

Disegnare gli schemi a transistor delle porte

$$y_1=\overline{A_1B_1+C_1D_1+E_1},\qquad y_2=\overline{(A_2+B_2)\,(C_2+D_2)\,E_2},\qquad y_3=\overline{A_3C_3+B_3C_3+A_3D_3+B_3D_3}$$

in CMOS completo, con tempi di propagazione simmetrici (nel **caso peggiore**, resistenza equivalente uguale a quella dell'invertitore di riferimento). $C_0=0.1\ \text{fF}$.

1. Indica la larghezza di ogni MOS in funzione di $W_o$ e disegna le reti di pull-down e pull-up di $y_1$ e $y_2$.
2. Calcola il logical effort $g$ di ogni ingresso di $y_1$ e di $y_2$ e la capacità d'ingresso in fF. Perché $y_1$ e $y_2$, che sono **duali**, non hanno gli stessi $g$?
3. Dimensiona $y_3$ **come scritta** (numero di MOS, larghezze, $g$ degli ingressi). Poi riscrivila in forma **fattorizzata**, ridisegnala a parole e confronta numero di MOS e $g$.
4. ⇄ L'ingresso $A_2$ non può presentare più di $1.4\ \text{fF}$: qual è la taglia massima $k$ di $y_2$ e quali sono le larghezze dei MOS?
5. ⇄ Una porta a cinque ingressi ha $g=7/3$ per quattro ingressi e $g=5/3$ per il quinto. Di quale porta si tratta? Perché non può essere una NAND5 o una NOR5?

## Esercizio 2 — Ritardo di un cammino (tipologia B)

Utilizzando le porte dell'Es. 1 si analizzi il cammino che va da $X$ a $C_L=40\,C_{go}$, trascurando i fili. Il segnale attraversa nell'ordine: un invertitore **6×**; la porta $y_1$ **3×** (ingresso $E_1$); la porta $y_2$ **2×** (ingresso $A_2$); la porta $y_3$ **4×** (ingresso $C_3$, nella forma **fattorizzata** del punto 3 dell'Es. 1). $t_{p0}=2.07\ \text{ps}$.

1. Calcola il ritardo del cammino, il contributo di ogni stadio e indica lo stadio più lento.
2. ⇄ Quanto vale al massimo $C_L$ perché il ritardo resti $\le45\ \text{ps}$?
3. ⇄ Variando **solo** la taglia di $y_2$ (le altre restano), quale valore la minimizza? Di quanto migliora il ritardo?
4. **(a)** Sull'uscita di $y_1$ si collega anche un invertitore **3×**. **(b)** Sull'uscita di $y_2$ c'è un filo corto ($R$ trascurabile) di capacità $4.5\ \text{fF}$. Quanto cambia il ritardo con (a), con (b) e con entrambi?
5. $y_3$ viene realizzata nella forma **data** (non fattorizzata), sempre **4×** e sempre dall'ingresso $C_3$. Come cambia il ritardo? Quale stadio paga la differenza, e perché?

## Esercizio 3 — Rete di interconnessioni con due giunti (tipologia C)

La porta $y_2$ **8×** ($R_o=10\ \text{k}\Omega$) pilota un filo $L_1$ che arriva a un giunto $J_1$. Da $J_1$ partono il tratto $L_2$, verso un invertitore **4×** (uscita $A$), e il tratto $L_3$, che arriva a un secondo giunto $J_2$. Da $J_2$ partono $L_4$, verso l'ingresso $E_1$ della porta $y_1$ **2×** (uscita $B$), e $L_5$, verso un invertitore **2×** (uscita $C$). Dati: $R_\square=0.1\ \Omega/\square$, $W=50\ \text{nm}$, $c=0.2\ \text{fF}/\mu\text{m}$, $C_{go}=0.3\ \text{fF}$, $L_1=90\ \mu\text{m}$, $L_2=120\ \mu\text{m}$, $L_3=80\ \mu\text{m}$, $L_4=150\ \mu\text{m}$, $L_5=60\ \mu\text{m}$.

1. Calcola $R_i$ e $C_i$ dei cinque segmenti e le capacità d'ingresso dei tre carichi.
2. Quali resistenze si trascurano rispetto a quella del driver? (soglia 20 %)
3. Disegna il circuito equivalente a π con le sole resistenze mantenute e la capacità di ogni nodo.
4. Calcola con Elmore $\tau$ e $t_p$ per le tre uscite $A$, $B$, $C$. Quale uscita è più lenta?
5. Quanto sbagli, su ciascuna uscita, rispetto al calcolo senza trascurare nulla?
6. ⇄ Massimo $L_4$ per cui il ritardo fino a $B$ resta $\le100\ \text{ps}$ (stesse approssimazioni del punto 2).
7. ⇄ Quale taglia minima del driver porta il ritardo fino a $B$ sotto $80\ \text{ps}$? Attenzione a **cosa cambia nel punto 2** quando cambia il driver. Quanto vale poi l'errore rispetto al calcolo esatto?

## Esercizio 4 — Dimensionamento ottimo (tipologia D)

Il segnale attraversa un invertitore **7×** (taglia fissa), una NOR3, una NAND2 e un invertitore finale (taglie libere) e carica $C_L=2916\,C_{go}$. Si entra dagli ingressi con $g_{NOR3}=7/3$ e $g_{NAND2}=4/3$. $t_{p0}=2.07\ \text{ps}$.

1. Calcola $F$, $n$, $f_{opt}$, le taglie di NOR3, NAND2 e invertitore finale e il ritardo.
2. *Dimensionamento bloccato:* la NAND2 ha taglia fissata a **60×**. Spezza il cammino, ricalcola le taglie e il ritardo.
3. *Percorso multiplo:* all'uscita della NOR3 si collega anche una NAND2 **12×** (ramo fuori dal cammino). Con le taglie del punto 1, di quanto cambia il ritardo? Vale ancora la produttoria?
4. *Capacità di filo:* fra NAND2 e invertitore finale c'è un filo di capacità $C_w=60\,C_{go}$ (resistenza trascurabile). Scrivi $t_p/t_{p0}$ in funzione delle taglie e calcolalo con le taglie del punto 1 e con quelle ottime (numeriche).
5. ⇄ Qual è il massimo $C_L$ per cui il ritardo resta $\le45\ \text{ps}$, **(a)** riottimizzando le taglie, **(b)** con le taglie del punto 1? Perché sono diversi?

## Esercizio 5 — Convenienza dei ripetitori (tipologia E)

Un invertitore **16×** ($R_o=10\ \text{k}\Omega$) pilota con un filo di lunghezza $L$ un altro invertitore **16×**. Dati: $C_{go}=0.3\ \text{fF}$, $R_\square=0.15\ \Omega/\square$, $W=50\ \text{nm}$, $c=0.25\ \text{fF}/\mu\text{m}$. I ripetitori sono **invertitori 16×, uguali al driver**.

1. Per $L=450\ \mu\text{m}$ conviene inserire ripetitori? Quanti? Calcola $\tau$ senza e con ripetitori.
2. ⇄ Da quale $L$ conviene il primo ripetitore? E il secondo, il terzo, il quarto? Come cambiano le soglie se si usa un metallo con **resistenza dimezzata** (stessa capacità per unità di lunghezza)?
3. In fondo al filo c'è una diramazione di $12\ \mu\text{m}$ che porta a un invertitore **2×** (la sua resistenza è trascurabile). Come cambiano $\tau$ e il numero ottimo di ripetitori?
4. ⇄ Quanto può essere lungo il filo perché $\tau\le130\ \text{ps}$ **(a)** senza ripetitori, **(b)** con il numero ottimo di ripetitori (formula chiusa, $K$ continuo)?

## Esercizio 6 — Teoria: leakage, FinFET, high-$k$ e low-$k$

1. Scrivi la corrente di sottosoglia e definisci $S$, $I_{D0}$ e $I_{OFF}$. ⇄ Con $V_T=0.32\ \text{V}$ e $S=80\ \text{mV/dec}$ quanto vale $I_{D0}/I_{OFF}$? Quale $S$ serve per arrivare a $10^5$ e a quale $n$ corrisponde?
2. Perché in un FinFET la subthreshold slope si riduce rispetto al MOS planare? Cosa resta invariato?
3. Dove si usa un materiale **high-$k$** e dove uno **low-$k$**? Perché sono due scelte diverse e non contraddittorie?
4. Come dipende $I_{OFF}$ dalla temperatura? ⇄ Se $S=80\ \text{mV/dec}$ a $300\ \text{K}$, quanto vale a $380\ \text{K}$ e di quanto cresce $I_{OFF}$ a parità di $V_T$?

---

# Parte 2 — Soluzioni

## Soluzione 1 — Porte complesse

> 📄 Fonte: dimensionamento nel caso peggiore → [[Lez004-Richiami CMOS.pdf#page=25]]; $R\propto1/W$ → [[Lez004-Richiami CMOS.pdf#page=11]]; $g=C_{in}/C_{go}$ → [[Lez005-effort.pdf#page=7]]; fattorizzazione per ridurre $g$ → [[lez005-appunti-a-mano]] (p. 2); stesso metodo dell'Es. 1 di [[prima-prova-intercorso]].

**Regola:** ogni MOS si dimensiona sul **cammino in serie più lungo a cui appartiene**: NMOS $W_N=n\,W_o$, PMOS $W_P=n\cdot2W_o$. Poi $C_{in}=C_0\sum(W/W_o)$ e $g=C_{in}/C_{go}=\sum(W/W_o)/3$, dove la somma è estesa a **tutti i MOS pilotati dall'ingresso**.

### $y_1=\overline{A_1B_1+C_1D_1+E_1}$ (AOI221)
- **Pull-down:** $(A_1\text{ serie }B_1)\parallel(C_1\text{ serie }D_1)\parallel E_1$. $A_1,B_1,C_1,D_1$ stanno in cammini da 2 NMOS $\Rightarrow2W_o$; $E_1$ da solo $\Rightarrow W_o$.
- **Pull-up (duale):** $(A_1\parallel B_1)$ in serie a $(C_1\parallel D_1)$ in serie a $E_1$: **ogni** cammino attraversa 3 PMOS $\Rightarrow$ tutti $3\cdot2W_o=6W_o$.

$$
\begin{aligned}
g_{A_1}=g_{B_1}=g_{C_1}=g_{D_1}&=\frac{2+6}{3}=\frac83, & C_{in}&=8\,C_0=0.80\ \text{fF}\\
g_{E_1}&=\frac{1+6}{3}=\frac73, & C_{in}&=7\,C_0=0.70\ \text{fF}
\end{aligned}
$$

### $y_2=\overline{(A_2+B_2)(C_2+D_2)E_2}$ (OAI221)
- **Pull-down:** $(A_2\parallel B_2)$ in serie a $(C_2\parallel D_2)$ in serie a $E_2$: ogni cammino ha 3 NMOS $\Rightarrow$ tutti $3W_o$.
- **Pull-up:** $(A_2\text{ serie }B_2)\parallel(C_2\text{ serie }D_2)\parallel E_2$. $A_2,\dots,D_2$ in cammini da 2 PMOS $\Rightarrow2\cdot2W_o=4W_o$; $E_2$ da solo $\Rightarrow2W_o$.

$$
\begin{aligned}
g_{A_2}=g_{B_2}=g_{C_2}=g_{D_2}&=\frac{3+4}{3}=\frac73, & C_{in}&=7\,C_0=0.70\ \text{fF}\\
g_{E_2}&=\frac{3+2}{3}=\frac53, & C_{in}&=5\,C_0=0.50\ \text{fF}
\end{aligned}
$$

> 💡 Connessione: $y_1$ e $y_2$ sono **duali** ($y_2$ si ottiene scambiando serie e parallelo), ma con un PMOS di riferimento da $2W_o$ **non** hanno gli stessi $g$. Il pull-up pesa il doppio nella somma ($W_P=2n\,W_o$), quindi conta di più se è la rete con i cammini lunghi: in $y_1$ il pull-up ha cammini da 3 ($6W_o$) e il pull-down da 2; in $y_2$ avviene l'opposto. Per questo $g_{y_1}=8/3,\,7/3>g_{y_2}=7/3,\,5/3$: il **cammino lungo sul PMOS costa di più**.

### Punto 3 — $y_3$ come scritta e fattorizzata
**Come scritta**, $y_3=\overline{A_3C_3+B_3C_3+A_3D_3+B_3D_3}$ ha quattro prodotti da due variabili, e **ogni variabile compare due volte**.
- **Pull-down:** quattro rami in parallelo, ciascuno con 2 NMOS in serie $\Rightarrow$ 8 NMOS da $2W_o$.
- **Pull-up (duale):** $(A_3\parallel C_3)$, $(B_3\parallel C_3)$, $(A_3\parallel D_3)$, $(B_3\parallel D_3)$ **tutti in serie**: ogni cammino ha 4 PMOS $\Rightarrow$ 8 PMOS da $4\cdot2W_o=8W_o$.
- Ogni ingresso pilota 2 NMOS e 2 PMOS (es. $A_3$: nei prodotti $A_3C_3$ e $A_3D_3$):
$$g=\frac{2\cdot2+2\cdot8}{3}=\frac{20}{3},\qquad C_{in}=20\,C_0=2.0\ \text{fF}\quad\text{per ognuno dei quattro ingressi, 16 MOS in tutto}$$

**Fattorizzata:** $A_3C_3+B_3C_3+A_3D_3+B_3D_3=(A_3+B_3)\,C_3+(A_3+B_3)\,D_3=(A_3+B_3)(C_3+D_3)$, quindi $y_3=\overline{(A_3+B_3)(C_3+D_3)}$ (un OAI22, [[prima-prova-intercorso]], Es. 1).
- Pull-down $(A\parallel B)$ serie $(C\parallel D)$: cammini da 2 $\Rightarrow$ 4 NMOS da $2W_o$. Pull-up $(A\text{ serie }B)\parallel(C\text{ serie }D)$: cammini da 2 $\Rightarrow$ 4 PMOS da $4W_o$.
$$g=\frac{2+4}{3}=2,\qquad C_{in}=6\,C_0=0.60\ \text{fF},\quad 8\ \text{MOS in tutto}$$

**Confronto:** i MOS passano da 16 a 8 e la capacità d'ingresso da $2.0$ a $0.6\ \text{fF}$ ($3.3$ volte di meno). **Conviene sempre fattorizzare**, ancora di più quando una variabile compare molte volte: la forma espansa raddoppia i MOS pilotati da ogni ingresso **e** allunga di molto i cammini del pull-up (4 PMOS in serie invece di 2).

### Punto 4 — taglia massima ⇄
$$C_{in,A_2}=k\,g\,C_{go}=k\cdot\tfrac73\cdot0.3\ \text{fF}=0.7\,k\ \text{fF}\le1.4\ \text{fF}\;\Rightarrow\;k\le2$$
Taglia massima $2\times$: NMOS tutti $2\cdot3W_o=6W_o$, PMOS di $A_2,B_2,C_2,D_2$ $2\cdot4W_o=8W_o$, PMOS di $E_2$ $2\cdot2W_o=4W_o$. Il vincolo è sull'ingresso con $g$ maggiore; $E_2$ presenterebbe solo $0.5\cdot2=1.0\ \text{fF}$.

### Punto 5 — dai $g$ alla funzione ⇄
Con $g=7/3$ per quattro ingressi e $5/3$ per uno, le somme delle larghezze valgono $7W_o$ e $5W_o$. Sono i valori di **$y_2$** (OAI221): $A_2,\dots,D_2$ con NMOS $3W_o$ + PMOS $4W_o$, $E_2$ con NMOS $3W_o$ + PMOS $2W_o$.
- **NAND5**: 5 NMOS in serie ($5W_o$) e PMOS in parallelo ($2W_o$) $\Rightarrow g=7/3$ per **tutti e cinque** gli ingressi: nessuna porta simmetrica può avere un ingresso diverso dagli altri. **NOR5:** NMOS $W_o$ e PMOS $10W_o$ $\Rightarrow g=11/3$ per tutti.
- Il duale $y_1$ ha $(8/3,8/3,8/3,8/3,7/3)$, quindi **non** si confonde con $y_2$: i cinque valori identificano la funzione.

**Ipotesi:** $L$ minima per tutti, mobilità del PMOS pari a metà di quella dell'NMOS, nessuna capacità parassita interna.

---

## Soluzione 2 — Ritardo di un cammino

> 📄 Fonte: $t_p=t_{p0}\sum f_i$, $f_i=g_i\,C_{out,i}/C_{in,i}$ → [[Lez005-effort.pdf#page=15]]; $C_{in}=k\,g\,C_{go}$ → [[Lez005-effort.pdf#page=7]]; stesso schema dell'Es. 2 di [[prima-prova-intercorso]].

Capacità d'ingresso (in $C_{go}$): inv 6×: $6$; $y_1$ 3× ($E_1$, $g=7/3$): $3\cdot\tfrac73=7$; $y_2$ 2× ($A_2$, $g=7/3$): $2\cdot\tfrac73=\tfrac{14}3$; $y_3$ 4× ($C_3$, $g=2$): $4\cdot2=8$; carico $40$.

### Punto 1 — ritardo
$$
\begin{aligned}
f_{inv}&=1\cdot\frac{7}{6}=1.167, & f_{y_1}&=\frac73\cdot\frac{14/3}{7}=\frac{14}9=1.556\\
f_{y_2}&=\frac73\cdot\frac{8}{14/3}=4.000, & f_{y_3}&=2\cdot\frac{40}{8}=10.000\\
\sum f&=16.722, & t_p&=16.722\cdot2.07=34.6\ \text{ps}
\end{aligned}
$$
Contributi: $2.4,\ 3.2,\ 8.3,\ 20.7\ \text{ps}$. **Lo stadio più lento è $y_3$** (carico $40\,C_{go}$ su una porta con $C_{in}=8$: $h=5$ e $g=2$).

### Punto 2 — $C_L$ massimo ⇄
Gli stadi a monte non vedono $C_L$: $f_{inv}+f_{y_1}+f_{y_2}=1.167+1.556+4=6.722$. Ultimo stadio: $f_{y_3}=g\,C_L/C_{in}=C_L/k=C_L/4$ (in $C_{go}$).
$$6.722+\frac{C_L}{4\,C_{go}}\le\frac{45}{2.07}=21.739\;\Rightarrow\;\frac{C_L}{C_{go}}\le4\cdot15.017=60.07\;\Rightarrow\;C_L\le18.0\ \text{fF}$$
**Sanity check:** a $40\,C_{go}$ si ha $34.6\ \text{ps}<45$; il carico può salire di $50\,\%$ circa perché solo l'ultimo stadio lo sente.

### Punto 3 — taglia di $y_2$ ⇄
Con $x$ taglia di $y_2$ ($C_{in,y_2}=\tfrac73x$) i soli termini che cambiano sono quelli dello stadio $y_1$ e dello stadio $y_2$:
$$
\begin{aligned}
f_{y_1}&=\frac73\cdot\frac{7x/3}{7}=\frac{7x}9, & f_{y_2}&=\frac73\cdot\frac{8}{7x/3}=\frac8x\\
\frac{d}{dx}\Bigl(\frac{7x}9+\frac8x\Bigr)&=\frac79-\frac8{x^2}=0\;\Rightarrow\;x=\sqrt{\frac{72}{7}}=3.21
\end{aligned}
$$
Nel minimo i due termini sono uguali ($2.49$ ciascuno, somma $4.989$). Con $x=2$ la somma vale $1.556+4=5.556$:
$$\Delta t_p=(5.556-4.989)\cdot2.07=1.17\ \text{ps}\quad\Rightarrow\quad t_p=34.6-1.2=33.4\ \text{ps}$$
Guadagno piccolo, perché il minimo è **piatto**: con $x=3$ la somma vale già $5.000$. **Trappola:** ingrandire $y_2$ appesantisce $y_1$ e alleggerisce $y_3$; non conviene ingrandire senza limite.

### Punto 4 — variazioni (a), (b), entrambe
- **(a)** L'invertitore 3× ha $C_{in}=3\,C_{go}$ e si somma al carico di $y_1$: $f_{y_1}=\tfrac73\cdot\tfrac{14/3+3}{7}=\tfrac{23}9=2.556\ (+1.000)$, $\sum f=17.722$, $t_p=36.7\ \text{ps}$ ($+2.1\ \text{ps}$).
- **(b)** Il filo da $4.5\ \text{fF}=15\,C_{go}$ sta sull'uscita di $y_2$: $f_{y_2}=\tfrac73\cdot\tfrac{8+15}{14/3}=11.5\ (+7.5)$, $\sum f=24.222$, $t_p=50.1\ \text{ps}$ ($+15.5\ \text{ps}$).
- **(a)+(b)** Le due modifiche cadono su **stadi diversi**, quindi si sommano: $\sum f=16.722+1.000+7.5=25.222$, $t_p=52.2\ \text{ps}$ ($+17.6\ \text{ps}$).

Il filo pesa molto più dell'invertitore perché cade su uno stadio con $C_{in}$ piccolo ($14/3\,C_{go}$ pilota $23\,C_{go}$).

### Punto 5 — $y_3$ nella forma data
Con $y_3$ espansa $g=20/3$, quindi $C_{in,y_3}=4\cdot\tfrac{20}3=\tfrac{80}3=26.7\,C_{go}$ invece di $8$:
$$
\begin{aligned}
f_{y_3}&=\frac{20}3\cdot\frac{40}{80/3}=10 && \text{(invariato: } f_{y_3}=C_L/k\text{)}\\
f_{y_2}&=\frac73\cdot\frac{80/3}{14/3}=\frac{40}{3}=13.333\ (+9.333)\\
\sum f&=1.167+1.556+13.333+10=26.056,\qquad t_p=26.056\cdot2.07=53.9\ \text{ps}\ (+19.3\ \text{ps})
\end{aligned}
$$
**Il peggioramento lo paga lo stadio prima** ($y_2$), non $y_3$: l'effort dell'ultimo stadio vale $C_L/k$ **indipendentemente da $g$**, ma la porta più «pesante» carica di più chi la precede. Se la taglia fosse stata riottimizzata la perdita sarebbe minore (qui no: 4× fisso).

**Ipotesi:** $g$ costanti, parassite interne trascurate, ingresso $X$ ideale, fili senza resistenza.

---

## Soluzione 3 — Rete con due giunti

> 📄 Fonte: $\tau_i=\sum_kC_kR_{k,i}$ → [[Lez008-interconnessioni.pdf#page=28]]; più uscite → [[Lez008-interconnessioni.pdf#page=30]]; modello a π → [[Lez008-interconnessioni.pdf#page=33]]; criterio del 20 % ✍️ → [[Lez008-interconnessioni.pdf#page=38]]; stesso schema dell'Es. 3 di [[prima-prova-intercorso]].

### Punto 1 — $R_i$, $C_i$, carichi
$r=0.1/0.05=2\ \Omega/\mu\text{m}$.
$$
\begin{aligned}
R_1&=180\ \Omega, & C_1&=18\ \text{fF} & R_2&=240\ \Omega, & C_2&=24\ \text{fF}\\
R_3&=160\ \Omega, & C_3&=16\ \text{fF} & R_4&=300\ \Omega, & C_4&=30\ \text{fF}\\
R_5&=120\ \Omega, & C_5&=12\ \text{fF}
\end{aligned}
$$
Carichi: $C_A=4\,C_{go}=1.2\ \text{fF}$ (inv 4×); $C_B=2\cdot\tfrac73\cdot0.3=1.4\ \text{fF}$ ($y_1$ 2×, ingresso $E_1$); $C_C=2\,C_{go}=0.6\ \text{fF}$ (inv 2×). Driver: $R_{DR}=R_o/8=1.25\ \text{k}\Omega$.

### Punto 2 — resistenze trascurabili
$$\frac{R_1}{R_{DR}}=14.4\,\%,\quad\frac{R_2}{R_{DR}}=19.2\,\%,\quad\frac{R_3}{R_{DR}}=12.8\,\%,\quad\frac{R_4}{R_{DR}}=24.0\,\%,\quad\frac{R_5}{R_{DR}}=9.6\,\%$$
Si trascurano $R_1,R_2,R_3,R_5$ (anche $R_2$, che è sotto il 20 % ma **per poco**); si **mantiene solo $R_4$**.

### Punto 3 — equivalente a π
Senza $R_1,R_2,R_3,R_5$ il driver, $J_1$, $A$, $J_2$ e $C$ sono **lo stesso nodo** $X$; resta $R_4$ fra $X$ e $B$.

| Nodo | Capacità | Valore |
|---|---|---|
| $X$ (driver, $J_1$, $A$, $J_2$, $C$) | $C_1+C_2+C_3+C_5+C_4/2+C_A+C_C$ | $18+24+16+12+15+1.2+0.6=86.8\ \text{fF}$ |
| $B$ | $C_4/2+C_B$ | $15+1.4=16.4\ \text{fF}$ |

Somma $=103.2\ \text{fF}=\sum C_i+C_A+C_B+C_C$ ✓. Resistenze: $R_{DR}$ sorgente→$X$, $R_4$ $X\to B$.

### Punto 4 — Elmore
$$
\begin{aligned}
\tau_B&=R_{DR}\,C_{tot}+R_4\,C_B^{nodo}=1250\cdot103.2+300\cdot16.4=129.0+4.9=133.9\ \text{ps} && 1\ \Omega\cdot1\ \text{fF}=1\ \text{fs}\\
t_{p,B}&\approx0.69\cdot133.9=92.4\ \text{ps}\\
\tau_A&=\tau_C=R_{DR}\,C_{tot}=129.0\ \text{ps}\;\Rightarrow\;t_{p,A}=t_{p,C}\approx89.0\ \text{ps} && A,C\equiv X
\end{aligned}
$$
**$B$ è l'uscita più lenta** ($R_4$ pesa $4.9\ \text{ps}$ su $\tau$).

### Punto 5 — errore 🧩
Senza trascurare nulla i nodi sono: $D$ ($C_1/2=9$), $J_1$ ($9+12+8=29$), $A$ ($12+1.2=13.2$), $J_2$ ($8+15+6=29$), $B$ ($16.4$), $C$ ($6+0.6=6.6$ fF); somma $103.2$ ✓. A valle di $R_1$: $29+13.2+29+16.4+6.6=94.2\ \text{fF}$; a valle di $R_3$: $29+16.4+6.6=52.0$.
$$
\begin{aligned}
\tau_A^{es}&=1250\cdot103.2+R_1\cdot94.2+R_2\cdot13.2=129.00+16.96+3.17=149.1\ \text{ps}\\
\tau_B^{es}&=129.00+16.96+R_3\cdot52.0+R_4\cdot16.4=129.00+16.96+8.32+4.92=159.2\ \text{ps}\\
\tau_C^{es}&=129.00+16.96+8.32+R_5\cdot6.6=129.00+16.96+8.32+0.79=155.1\ \text{ps}
\end{aligned}
$$
Errori (per difetto): $A$: $\tfrac{149.1-129.0}{149.1}=13.5\,\%$; $B$: $\tfrac{159.2-133.9}{159.2}=15.9\,\%$; $C$: $\tfrac{155.1-129.0}{155.1}=16.8\,\%$. **Il criterio del 20 % sulla singola resistenza non limita l'errore su $\tau$:** ogni resistenza trascurata è piccola, ma tutte tengono a monte una grande capacità e **gli errori si sommano** (qui $R_1$ da sola vale $17.0\ \text{ps}$ su $\tau_B$).

### Punto 6 — $L_4$ massimo ⇄
Parte fissa della capacità: $C_1+C_2+C_3+C_5+C_A+C_B+C_C=18+24+16+12+1.2+1.4+0.6=73.2\ \text{fF}$; il filo $L_4$ aggiunge $0.2L_4$ al nodo $X$ per il polo del driver e mette $R_4=2L_4$ sul nodo $B$ con capacità $0.1L_4+1.4$:
$$
\begin{aligned}
\tau_B(L_4)&=1250\,(73.2+0.2L_4)+2L_4\,(0.1L_4+1.4)\\
&=0.2\,L_4^2+(250+2.8)\,L_4+91\,500\ \text{fs}
\end{aligned}
$$
(controllo $L_4=150$: $4500+37\,920+91\,500=133\,920\ \text{fs}$ ✓). Vincolo $\tau\le100/0.69=144.9\ \text{ps}=144\,928\ \text{fs}$:
$$
0.2L_4^2+252.8L_4-53\,428=0\;\Rightarrow\;L_4=\frac{-252.8+\sqrt{252.8^2+4\cdot0.2\cdot53\,428}}{0.4}\approx184\ \mu\text{m}
$$
**Sanity check:** a $150\ \mu\text{m}$ si ha $92.4\ \text{ps}$; mancano $7.6\ \text{ps}$ di $t_p$, cioè $11\ \text{ps}$ di $\tau$; con pendenza $\approx252.8+0.4\cdot167\approx320\ \text{fs/}\mu\text{m}$ si guadagnano $\approx34\ \mu\text{m}$ ✓. A $184\ \mu\text{m}$ $R_4=369\ \Omega=29.5\,\%$: l'ipotesi «$R_4$ mantenuta» resta valida.

### Punto 7 — taglia minima del driver ⇄ 🧩
Il driver cambia il rapporto $R_i/R_{DR}$, quindi **cambia anche l'insieme delle resistenze da trascurare**. Con $t_{p,B}\le80\ \text{ps}\Rightarrow\tau\le115.9\ \text{ps}$:

| $k$ | $R_{DR}$ | $R_i/R_{DR}>20\,\%$ (da mantenere) | $t_{p,B}$ approssimato | $t_{p,B}$ esatto |
|---|---|---|---|---|
| 8 | $1250\ \Omega$ | $R_4$ | $92.4\ \text{ps}$ | $109.8\ \text{ps}$ |
| 9 | $1111\ \Omega$ | $R_2$ (21.6 %), $R_4$ | $82.5\ \text{ps}$ | $100.0\ \text{ps}$ |
| **10** | $1000\ \Omega$ | $R_2$ (24 %), $R_4$ | $\mathbf{74.6\ \text{ps}}$ | $92.0\ \text{ps}$ |
| 11 | $909\ \Omega$ | $R_2$, $R_4$ | $68.1\ \text{ps}$ | $85.6\ \text{ps}$ |

Con la stima del punto 2 il primo $k$ che rispetta $80\ \text{ps}$ è **$k=10\times$** ($R_1$ è al $18\,\%$ e si trascura ancora). **Trappola:** sul calcolo **esatto** $k=10$ dà $92.0\ \text{ps}$, cioè il vincolo **non** è rispettato: l'errore dell'approssimazione è $\tfrac{92.0-74.6}{92.0}=18.9\,\%$ e servirebbe $k\ge13$ (esatto $75.6\ \text{ps}$). Moralità: con una rete a due giunti il criterio del 20 % è **troppo ottimista**; per un vincolo stretto si fa il calcolo senza trascurare nulla. ([[Lez008-interconnessioni.pdf#page=38]] ✍️ lo presenta come criterio pratico, non come limite d'errore.) Inoltre un driver più grande carica di più lo stadio a monte (qui non modellato).

**Ipotesi:** Elmore a un polo, modello a π per ogni tratto, nessun accoppiamento, ingresso a gradino.

---

## Soluzione 4 — Dimensionamento ottimo

> 📄 Fonte: $F=GH$ → [[Lez005-effort.pdf#page=22]]; $f_{opt}=F^{1/n}$ → [[Lez005-effort.pdf#page=24]]; $H\ne C_{out}/C_{in}$ con fili e diramazioni → [[Lez005-effort.pdf#page=35]], [[Lez005-effort.pdf#page=37]]; sotto-percorsi e percorsi multipli → [[prima-prova-intercorso]] (Es. 4).

### Punto 1 — caso base
$$
\begin{aligned}
G&=1\cdot\tfrac73\cdot\tfrac43\cdot1=\tfrac{28}9, & H&=\frac{2916\,C_{go}}{7\,C_{go}}=\frac{2916}{7}\\
F&=G\,H=\tfrac{28}9\cdot\tfrac{2916}7=1296 & n&=4 \ (\text{inv, NOR3, NAND2, inv})\\
f_{opt}&=1296^{1/4}=6
\end{aligned}
$$
Taglie (da $h=f/g$, partendo dall'invertitore 7× con $C_{in}=7\,C_{go}$):
$$
\begin{aligned}
h_1&=6\Rightarrow C_{in,NOR3}=6\cdot7=42\,C_{go}\Rightarrow\text{taglia }42/\tfrac73=18\times\\
h_2&=\tfrac{6}{7/3}=\tfrac{18}7\Rightarrow C_{in,NAND2}=\tfrac{18}7\cdot42=108\,C_{go}\Rightarrow\text{taglia }108/\tfrac43=81\times\\
h_3&=\tfrac{6}{4/3}=4.5\Rightarrow C_{in,inv}=4.5\cdot108=486\,C_{go}\Rightarrow\text{taglia }486\times\\
h_4&=6\Rightarrow C_L=6\cdot486=2916\,C_{go}\ \checkmark
\end{aligned}
$$
**Ritardo:** $T_p=4\cdot6\cdot t_{p0}=24\cdot2.07=49.7\ \text{ps}$.

### Punto 2 — NAND2 bloccata a 60×
$C_{in,NAND2}=60\cdot\tfrac43=80\,C_{go}$ è un dato: il cammino si spezza.
- *Sotto-percorso 1* (inv 7× → NOR3, carico $80\,C_{go}$): $F_1=\tfrac73\cdot\tfrac{80}7=26.67$, $n_1=2$, $f_1=\sqrt{26.67}=5.164$.
- *Sotto-percorso 2* (NAND2 → inv, carico $2916\,C_{go}$): $F_2=\tfrac43\cdot\tfrac{2916}{80}=48.6$, $n_2=2$, $f_2=\sqrt{48.6}=6.971$.

$$
\begin{aligned}
C_{in,NOR3}&=f_1\cdot7=36.1\,C_{go}\Rightarrow\text{taglia }15.5\times, & C_{in,inv}&=\frac{f_2\cdot80}{4/3}=418\,C_{go}\Rightarrow418\times\\
T_p&=t_{p0}\,(2\cdot5.164+2\cdot6.971)=24.27\,t_{p0}=50.2\ \text{ps}
\end{aligned}
$$
Rispetto ai $49.7\ \text{ps}$: $+0.56\ \text{ps}$ ($+1.1\,\%$). Il vincolo toglie un grado di libertà, quindi non può migliorare. Gli effort sono uguali **solo dentro** ogni sotto-percorso.

### Punto 3 — percorso multiplo
La NAND2 12× aggiunge $12\cdot\tfrac43=16\,C_{go}$ all'uscita della NOR3 (con le taglie del punto 1 il carico era $C_{in,NAND2}=108$):
$$f'_{NOR3}=\tfrac73\cdot\frac{108+16}{42}=6.889\ (+0.889)\;\Rightarrow\;\Delta T_p=0.889\cdot2.07=1.84\ \text{ps},\quad T_p=51.5\ \text{ps}$$
**Non vale più la produttoria**: il ramo è fuori dal cammino, $H\ne C_L/C_{in}$ e gli effort ottimi non sono più uguali; per riottimizzare si scrive il ritardo con il carico in più e lo si minimizza numericamente ([[Lez005-effort.pdf#page=33]]).

### Punto 4 — filo $C_w=60\,C_{go}$
Con $x_2,x_3,x_4$ taglie di NOR3, NAND2, inv finale: $C_{in,NOR3}=\tfrac73x_2$, $C_{in,NAND2}=\tfrac43x_3$, $C_{in,inv}=x_4$:
$$
\begin{aligned}
f_{inv}&=\frac{\tfrac73x_2}{7}=\frac{x_2}3,\quad f_{NOR3}=\tfrac73\cdot\frac{\tfrac43x_3}{\tfrac73x_2}=\frac{4x_3}{3x_2},\quad f_{NAND2}=\tfrac43\cdot\frac{x_4+60}{\tfrac43x_3}=\frac{x_4+60}{x_3},\quad f_{inv2}=\frac{2916}{x_4}\\
\frac{t_p}{t_{p0}}&=\frac{x_2}3+\frac{4x_3}{3x_2}+\frac{x_4+60}{x_3}+\frac{2916}{x_4}
\end{aligned}
$$
- *Taglie del punto 1* ($18,\ 81,\ 486$): $6+6+\tfrac{546}{81}+6=24.74\Rightarrow t_p=51.2\ \text{ps}$ ($+1.5\ \text{ps}$).
- *Ottimo numerico* (🧩 minimizzazione con una semplice ricerca; il corso usa `fminsearch`): $x_2\approx19.1$, $x_3\approx85.9$, $x_4\approx515$, effort $6.36,\ 6.00,\ 6.70,\ 5.66$, somma $24.72\Rightarrow t_p=51.2\ \text{ps}$.

Il guadagno rispetto alle taglie del punto 1 è di soli $0.05\ \text{ps}$ (minimo molto piatto), ma **gli effort non sono più uguali**: lo stadio che pilota il filo ha l'effort più alto, quello finale il più basso.

### Punto 5 — $C_L$ massimo ⇄
**(a) Riottimizzando.** $T_p=4\,F^{1/4}t_{p0}\le45\ \text{ps}$:
$$
\begin{aligned}
F^{1/4}&\le\frac{45}{4\cdot2.07}=5.435\Rightarrow F\le872.4\\
F&=\tfrac{28}9\cdot\frac{C_L}{7\,C_{go}}=\frac49\frac{C_L}{C_{go}}\Rightarrow\frac{C_L}{C_{go}}\le\frac{9\cdot872.4}{4}=1963\Rightarrow C_L\le589\ \text{fF}
\end{aligned}
$$
**(b) Taglie del punto 1** (ottime solo per $2916\,C_{go}$): i primi tre stadi non vedono $C_L$ ($6+6+6=18$), il quarto sì:
$$18+\frac{C_L}{486\,C_{go}}\le\frac{45}{2.07}=21.74\;\Rightarrow\;\frac{C_L}{C_{go}}\le1817\Rightarrow C_L\le545\ \text{fF}$$
**Perché sono diversi:** con le taglie fisse un carico diverso si «sente» solo sull'ultimo stadio, mentre riottimizzando lo si ridistribuisce su tutti ($f=F^{1/4}$ uguale per tutti), quindi $1963>1817$. **Sanity check:** a $2916\,C_{go}$ il ritardo è $49.7>45$, serve un carico minore ✓.

**Ipotesi:** $g$ costanti, parassite trascurate, fili senza resistenza al punto 4.

---

## Soluzione 5 — Ripetitori

> 📄 Fonte: $\tau(K)=R_{DR}C_T+R_TC_L+K\,R_{DR}C_L+\tfrac{R_TC_T}{2K}$ → [[Lez008-interconnessioni.pdf#page=58]]; $K^*$ e ritardo lineare in $L$ → [[Lez008-interconnessioni.pdf#page=59]]; condizione $a>2$ → [[Lez008-interconnessioni.pdf#page=57]]; diramazione in fondo → ❓ i termini $R_{DR}C_b$ e $R_TC_b/K$ non sono nelle slide (vedi [[pseudoesercizi-prima-prova-2]], Soluzione 5, punto 3).

Dati: $r=0.15/0.05=3\ \Omega/\mu\text{m}$, $c=0.25\ \text{fF/}\mu\text{m}$, $R_{DR}=R_o/16=625\ \Omega$, $C_L=16\cdot0.3=4.8\ \text{fF}$:
$$R_{DR}C_L=625\ \Omega\cdot4.8\ \text{fF}=3\ \text{ps},\qquad a=\frac{\tfrac12R_TC_T}{R_{DR}C_L}=\frac{\tfrac12\,rc\,L^2}{3000\ \text{fs}}=\frac{0.375\,L^2}{3000}=\frac{L^2}{8000}$$
(unità: $\Omega\cdot\text{fF}=\text{fs}$; $\tfrac12rc=0.375\ \text{fs}/\mu\text{m}^2$). Il primo ripetitore conviene se $a>2$.

### Punto 1 — $L=450\ \mu\text{m}$
$$
\begin{aligned}
R_T&=3\cdot450=1350\ \Omega, & C_T&=0.25\cdot450=112.5\ \text{fF}, & R_TC_T&=151.9\ \text{ps}\\
\tau(1)&=R_{DR}C_L+R_{DR}C_T+R_TC_L+\tfrac12R_TC_T=3+70.3+6.5+75.9=155.7\ \text{ps}\\
a&=\frac{75.9}{3}=25.3>2\quad\Rightarrow\ \text{conviene}, & K^*&=\sqrt{\frac{151.9}{2\cdot3}}=5.03
\end{aligned}
$$
$\tau(K)=76.8+3K+\tfrac{75.9}{K}\ \text{ps}$ (con $R_{DR}C_T+R_TC_L=70.3+6.5=76.8$):

| $K$ | 1 | 2 | 3 | 4 | **5** | 6 |
|---|---|---|---|---|---|---|
| $\tau$ [ps] | 155.73 | 120.76 | 111.11 | 107.78 | **106.98** | 107.45 |

Scelta: $K=5$, cioè **4 ripetitori**; $\tau$ scende da $155.7$ a $107.0\ \text{ps}$ ($-31\,\%$). **Sanity check:** $a=25.3>20=4\cdot5$ e $<30=5\cdot6$, quindi si passa a 5 tratti e non oltre ✓.

### Punto 2 — soglie in $L$ ⇄
Il passaggio da $K$ a $K+1$ tratti conviene se $a>K(K+1)$ ([[Lez008-interconnessioni.pdf#page=57]]):
$$\frac{L^2}{8000}>K(K+1)\ \Rightarrow\ L_K=\sqrt{8000\,K(K+1)}$$

| Ripetitori | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| $L>$ | $126\ \mu\text{m}$ | $219\ \mu\text{m}$ | $310\ \mu\text{m}$ | $400\ \mu\text{m}$ |

(a $450\ \mu\text{m}$: 4 ripetitori ✓).

**Resistenza dimezzata** ($r=1.5\ \Omega/\mu\text{m}$, $c$ invariata): $rc$ si dimezza, quindi $a=\tfrac{L^2}{16\,000}$ e $L_K=\sqrt{16\,000\,K(K+1)}=\sqrt2\cdot$ (vecchio valore): $179,\ 310,\ 438,\ 566\ \mu\text{m}$. 🧩 Un metallo migliore sposta in avanti la convenienza dei ripetitori di un fattore $\sqrt2$, perché $a\propto rc$ e $L_K\propto1/\sqrt{rc}$. ($R_{DR}C_L$ non cambia.)

### Punto 3 — diramazione in fondo
$C_b=c\cdot12\ \mu\text{m}+C_{in,2\times}=3+0.6=3.6\ \text{fF}$, con resistenza trascurabile. Sta **solo in fondo** alla linea, quindi $\tau(K)$ guadagna $R_{DR}C_b+\tfrac{R_TC_b}{K}$ ([[Lez008-interconnessioni.pdf#page=58]] con $C_L\to C_L+C_b$ solo sull'ultimo tratto):
$$\tau(K)=76.8+3K+\frac{75.9}{K}+2.25+\frac{4.86}{K}\ \text{ps}$$

| $K$ | 1 | 2 | 3 | 4 | **5** | 6 |
|---|---|---|---|---|---|---|
| $\tau$ [ps] | 162.84 | 125.44 | 114.97 | 111.24 | **110.20** | 110.51 |

$K=5$ resta ottimo; $\tau$ sale di $3.2\ \text{ps}$ con 4 ripetitori e di $7.1\ \text{ps}$ senza: il guadagno dei ripetitori **cresce** da $48.7$ a $52.6\ \text{ps}$. La diramazione appesantisce soprattutto la linea non ripetuta.

### Punto 4 — $L$ massimo per $\tau\le130\ \text{ps}$ ⇄
**(a) Senza ripetitori.** $\tau(L)=R_{DR}C_L+(R_{DR}c+r\,C_L)\,L+\tfrac12rc\,L^2$ con $R_{DR}c=156.25\ \text{fs/}\mu\text{m}$ e $rC_L=14.4\ \text{fs/}\mu\text{m}$:
$$
\begin{aligned}
0.375\,L^2+170.65\,L+3000&\le130\,000\ \text{fs}\\
L&\le\frac{-170.65+\sqrt{170.65^2+4\cdot0.375\cdot127\,000}}{0.75}=\frac{-170.65+468.6}{0.75}\approx397\ \mu\text{m}
\end{aligned}
$$
**(b) Con $K^*$ ripetitori** (forma chiusa, $K$ continuo): $\tau^*=R_{DR}C_T+R_TC_L+\sqrt{2R_{DR}C_L\,R_TC_T}$, tutto **lineare** in $L$:
$$\tau^*=(156.25+14.4)\,L+\sqrt{2\cdot3000\cdot0.75}\,L=(170.65+67.08)\,L=237.7\ \text{fs/}\mu\text{m}\cdot L\le130\,000\ \Rightarrow\ L\le547\ \mu\text{m}$$
Con i ripetitori la lunghezza raggiungibile passa da $397$ a $547\ \mu\text{m}$ ($+38\,\%$). **Trappola:** la formula (b) usa $K^*$ reale; con $K$ intero il risultato differisce di poco (punto 1: $106.98$ contro $\tau^*=237.7\cdot0.45=106.97\ \text{ps}$).

**Ipotesi:** ripetitori uguali al driver; linea singola distribuita; ricevitore uguale ai ripetitori.

---

## Soluzione 6 — Teoria: leakage, FinFET, high-$k$ e low-$k$

1. **Corrente sottosoglia** → [[Lez003-MOS.pdf#page=39]]: $I_D\approx I_{D0}\,e^{(V_{GS}-V_T)/(nV_{th})}\bigl(1-e^{-V_{DS}/V_{th}}\bigr)$, con $V_{th}=kT/q\approx26\ \text{mV}$ a $300\ \text{K}$. $I_{D0}$ è la corrente a $V_{GS}=V_T$ con $V_{DS}\gg V_{th}$ (un **parametro di scala**, non una corrente inversa); $I_{OFF}=I_{D0}\,e^{-V_T/(nV_{th})}$ è la corrente a $V_{GS}=0$. La **subthreshold slope** $S$ è la variazione di $V_{GS}$ che cambia la corrente di un fattore 10: $S=nV_{th}\ln10\approx60\,n\ \text{mV/dec}$ → [[Lez003-MOS.pdf#page=43]]. Combinando: $I_{D0}/I_{OFF}=10^{V_T/S}$ → [[Lez003-MOS.pdf#page=45]], [[Lez003-MOS.pdf#page=46]].
   ⇄ $V_T/S=0.32/0.08=4\Rightarrow I_{D0}/I_{OFF}=10^4$. Per $10^5$: $S=V_T/5=0.32/5=64\ \text{mV/dec}$, cioè $n=64/59.5=1.08$ (con $nV_{th}\ln10=59.5\,n\ \text{mV}$ a $300\ \text{K}$): praticamente al **limite fisico** $n=1$ ($S\approx60\ \text{mV/dec}$).
2. **FinFET.** Le slide dicono che i dispositivi UTB/FinFET migliorano il **controllo del gate** sulla corrente e riducono leakage e subthreshold slope → [[Lez003-MOS.pdf#page=50]], [[Lez003-MOS.pdf#page=52]]; nel FinFET il gate avvolge la pinna su **tre lati** → [[Lez003-MOS.pdf#page=53]], [[Lez003-MOS.pdf#page=54]]. 🧩 Perché: $n=1+C_d/C_{ox}$ è il partitore fra la capacità dell'ossido e quella dello strato svuotato; nella pinna sottile e completamente svuotata $C_d$ è piccola, quindi $n\to1$ e $S\to60\ \text{mV/dec}$; inoltre il gate scherma il canale dal drain e il DIBL diminuisce. *(La formula di $n$ è una fonte esterna alle slide.)* **Resta invariato:** la dipendenza esponenziale da $V_{GS}$ e il **limite fisico** $S\ge60\ \text{mV/dec}$ (a $300\ \text{K}$): il FinFET si avvicina al limite, non lo supera.
3. **High-$k$ nel gate, low-$k$ fra i fili.** L'ossido di gate ha $K_p\propto\varepsilon_{ox}/t_{ox}$: per più corrente si riduce $t_{ox}$, ma aumenta il **tunneling** e con esso la corrente di gate $I_3$ → [[Lez003-MOS.pdf#page=37]]; con un ossido **ad alta costante dielettrica** si aumenta $K_p$ **senza** ridurre $t_{ox}$. Fra i fili serve il contrario: $C=\varepsilon WL/t$ va **ridotta** per abbassare $RC$, perché lo scaling rallenta i fili globali ($RC\propto x^2y^2$) → [[Lez008-interconnessioni.pdf#page=83]], [[Lez008-interconnessioni.pdf#page=84]]. Le due scelte non si contraddicono: **il gate vuole molta capacità** (accoppiamento), **il filo vuole poca capacità** (ritardo).
4. **Temperatura.** $I_{OFF}=I_{D0}e^{-V_T/(nV_{th})}$ **cresce esponenzialmente** con $T$: $V_{th}\propto T$ rende l'esponente meno negativo e $V_T$ cala con la temperatura → [[Lez003-MOS.pdf#page=47]]. ⇄ $S\propto T$: $S(380\ \text{K})=80\cdot\tfrac{380}{300}=101\ \text{mV/dec}$; a $V_T=0.32\ \text{V}$ costante $I_{OFF}\propto10^{-V_T/S}$:
$$\frac{I_{OFF}(380)}{I_{OFF}(300)}=10^{\,0.32/0.080-0.32/0.1013}=10^{\,4-3.159}=10^{0.841}\approx6.9$$
Quasi **7 volte** di più; poiché anche $V_T$ cala, nella realtà la crescita è ancora maggiore (il calcolo è un **limite inferiore**).

---

## Cosa ricordare

1. **Porta complessa:** ogni MOS prende la larghezza del suo cammino in serie più lungo; $g=\sum(W/W_o)/3$ sui MOS pilotati; il cammino lungo sul PMOS costa il doppio (duali con $g$ diversi); espansa $g=20/3$, fattorizzata $g=2$.
2. **Cammino:** $t_p=t_{p0}\sum f$; l'ultimo stadio vale $C_L/k$, **non dipende da $g$**, ma lo stadio prima paga il $C_{in}$ della porta; minimo a termini uguali; ramo extra e fili si sommano al carico dello stadio che li pilota.
3. **Elmore:** $R_{DR}C_{tot}$ domina; con più giunti gli errori delle resistenze trascurate **si sommano** (fino al 17 %); se cambia il driver cambia **cosa si trascura**; per vincoli stretti si calcola senza approssimare.
4. **Ottimo:** $F=GH$, $f=F^{1/n}$; sotto-percorsi per celle bloccate; con fili e rami non vale la produttoria; a $C_L$ diverso le taglie fisse perdono rispetto alle riottimizzate.
5. **Ripetitori:** $a=\tfrac12R_TC_T/(R_{DR}C_L)$; soglie $a>K(K+1)$, $L_K=\sqrt{K(K+1)R_{DR}C_L\cdot2/(rc)}$; metallo con $r$ metà → soglie $\times\sqrt2$; con $K^*$ $\tau$ è lineare in $L$.
6. **Teoria:** $I_{D0}/I_{OFF}=10^{V_T/S}$, $S=nV_{th}\ln10\ge60\ \text{mV/dec}$; FinFET: $n\to1$ per il controllo del gate; high-$k$ nel gate (tunneling), low-$k$ fra i fili (ritardo); $I_{OFF}$ cresce esponenzialmente con $T$.

_Aggiornato: 2026-11-12 — creata la serie 5 degli pseudoesercizi (formato delle prime serie, un po' più difficile) con la domanda di teoria sul leakage_
