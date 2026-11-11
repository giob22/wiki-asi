---
tipo: esercizio
argomento: quarta serie di pseudoesercizi sul modello della prima prova intercorso (cinque esercizi A-E con molte domande inverse e di ragionamento) più tre blocchi di teoria affine (porte ed effort, interconnessioni e ripetitori, latch/registri e timing)
difficoltà: media
---

# Pseudoesercizi sul modello della prima prova intercorso — serie 4

Quarta serie, **nel formato dell'intercorso**: cinque esercizi, uno per ciascuna tipologia A–E di [[prima-prova-intercorso]] (porta complessa, ritardo di un cammino, rete di interconnessioni con Elmore, dimensionamento ottimo, ripetitori), con **dati e porte nuovi** rispetto alle serie [[pseudoesercizi-prima-prova]], [[pseudoesercizi-prima-prova-2]] e [[pseudoesercizi-prima-prova-3]]. Come nella prova **gli Es. 2 e 3 riusano le porte progettate nell'Es. 1**. Le domande sono **brevi** e molte sono di **ragionamento inverso** (segnate ⇄). In fondo, tre blocchi di **teoria** (Es. 6–8) sugli argomenti vicini alla prova: porte e logical effort, interconnessioni e ripetitori, latch/flip-flop e timing. Prima le **tracce**, poi le **soluzioni** con i passaggi.

> 🧩 Esercizi e numeri sono inventati da me sul modello della prova: **non vengono da un PDF del corso**. Le formule sono quelle del corso, con il link accanto a ogni uso. Tutti i risultati numerici sono stati ricalcolati con uno script.

**Convenzioni** (quelle della prova e delle serie 1–2, rapporto $I_{sat,n}/I_{sat,p}=2$):

- invertitore di riferimento: NMOS $W_o$, PMOS $2W_o$, resistenza $R_o=10\ \text{k}\Omega$; capacità di un MOS di larghezza $W_o$: $C_0=0.1\ \text{fF}$, quindi $C_{go}=3\,C_0=0.3\ \text{fF}$ e $t_{p0}=0.69\,R_oC_{go}=2.07\ \text{ps}$ → [[Lez005-effort.pdf#page=3]], [[Lez005-effort.pdf#page=4]];
- una cella «$k\times$» ha $C_{in}=k\,g\,C_{go}$ e resistenza di uscita $R_o/k$ → [[Lez005-effort.pdf#page=7]];
- $t_p=t_{p0}\sum f_i$ con $f_i=g_ih_i$, capacità parassite interne trascurate → [[Lez005-effort.pdf#page=15]];
- fili: $r=R_\square/W$, $R=r\,L$, $C=c\,L$, modello a π, $R$ trascurabile se $\lesssim20\,\%$ di $R_{driver}$ → [[ripasso-porte-ritardi-memorie-interconnessioni]] §20.

| # | Tipologia | Cosa c'è di nuovo |
|---|---|---|
| 1 | A — porte complesse | larghezze **diverse dentro la stessa rete**; variabile ripetuta e fattorizzazione; ordine dei MOS; inversa: dai $g$ alla funzione |
| 2 | B — ritardo di un cammino | usa le porte dell'Es. 1; inverse su $C_L$ e sulla taglia di una porta; ramo extra e filo corto |
| 3 | C — rete ramificata, Elmore | $R_2$ da mantenere, $R_1$ e $R_3$ da trascurare; errore dell'approssimazione; inverse su $L_2$ e sulla taglia del driver |
| 4 | D — dimensionamento ottimo | tre varianti: celle bloccate, ramo extra, filo con minimizzazione numerica; inversa su $C_L$ |
| 5 | E — ripetitori | il criterio non dipende dalla taglia; diramazione in fondo; inverse su $L$ massima |
| 6–8 | Teoria | porte ed effort; interconnessioni e ripetitori; latch, registri e timing |

---

# Parte 1 — Tracce

## Esercizio 1 — Porte complesse (tipologia A)

Disegnare gli schemi a transistor delle porte

$$y_1=\overline{(A_1+B_1)\cdot(C_1+D_1+E_1)},\qquad y_2=\overline{A_2\cdot B_2+C_2},\qquad y_3=\overline{A_3\cdot B_3+A_3\cdot C_3\cdot D_3}$$

in CMOS completo, con tempi di propagazione simmetrici (nel **caso peggiore**, resistenza equivalente uguale a quella dell'invertitore di riferimento). $C_0=0.1\ \text{fF}$.

1. Indica la larghezza di ogni MOS in funzione di $W_o$ e disegna le reti di pull-down e pull-up (per $y_3$ come scritta).
2. Calcola il logical effort $g$ di ogni ingresso e la capacità d'ingresso in fF.
3. Riscrivi $y_3$ in forma fattorizzata, ridisegnala e confronta $g_{A_3}$ e il numero di MOS.
4. ⇄ L'ingresso $C_1$ non può presentare più di $1.2\ \text{fF}$: qual è la taglia massima $k$ di $y_1$ e quali sono le larghezze dei MOS?
5. ⇄ Una porta a tre ingressi ha $g=2,\ 2,\ 5/3$. Di quale funzione si tratta? Perché non può essere una NAND3 o una NOR3?
6. In $y_1$ si vuole **privilegiare** l'ingresso $A_1$ (renderlo il più veloce): come si dispongono i MOS delle pile in serie? Perché?

## Esercizio 2 — Ritardo di un cammino (tipologia B)

Utilizzando le porte dell'Es. 1 si analizzi il cammino che va da $X$ a $C_L=30\,C_{go}$, trascurando i fili. Il segnale attraversa nell'ordine: un invertitore **8×**; la porta $y_2$ **3×** (ingresso $C_2$); la porta $y_1$ **2×** (ingresso $A_1$); la porta $y_3$ **4×** (ingresso $C_3$, nella forma data). $t_{p0}=2.07\ \text{ps}$.

1. Calcola il ritardo del cammino, il contributo di ogni stadio e indica lo stadio più lento.
2. ⇄ Quanto vale al massimo $C_L$ perché il ritardo resti $\le40\ \text{ps}$?
3. ⇄ Variando **solo** la taglia di $y_1$ (le altre restano), quale valore minimizza il ritardo? Di quanto migliora?
4. **(a)** Sull'uscita di $y_2$ si collega anche un invertitore **2×**. **(b)** Fra $y_1$ e $y_3$ c'è un filo corto ($R$ trascurabile) di capacità $3\ \text{fF}$. Quanto cambia il ritardo con (a), con (b) e con entrambi?

## Esercizio 3 — Rete di interconnessioni con diramazioni (tipologia C)

La porta $y_1$ **8×** ($R_o=10\ \text{k}\Omega$) pilota un filo $L_1$ che si divide in due rami: $L_2$ verso l'ingresso $C_3$ della porta $y_3$ **3×** (forma data dell'Es. 1) e $L_3$ verso un invertitore **2×**. Dati: $R_\square=0.1\ \Omega/\square$, $W=50\ \text{nm}$, $c=0.2\ \text{fF}/\mu\text{m}$, $C_{go}=0.3\ \text{fF}$, $L_1=60\ \mu\text{m}$, $L_2=180\ \mu\text{m}$, $L_3=50\ \mu\text{m}$.

1. Calcola $R_i$ e $C_i$ dei tre segmenti e le capacità d'ingresso dei due carichi.
2. Quali resistenze si trascurano rispetto a quella del driver? (soglia 20 %)
3. Disegna il circuito equivalente a π con le sole resistenze mantenute e la capacità di ogni nodo.
4. Calcola con Elmore $\tau$ e $t_p$ fino all'ingresso di $y_3$ e fino all'ingresso dell'invertitore. Quale uscita è più lenta?
5. Quanto sbagli, su ciascun ramo, rispetto al calcolo senza trascurare nulla?
6. ⇄ Massimo $L_2$ per cui il ritardo fino a $y_3$ resta $\le60\ \text{ps}$ (stesse approssimazioni).
7. ⇄ Con $L_2=180\ \mu\text{m}$, quale taglia minima del driver porta il ritardo fino a $y_3$ sotto $50\ \text{ps}$?

## Esercizio 4 — Dimensionamento ottimo (tipologia D)

Il segnale attraversa un invertitore **4×** (taglia fissa), una NAND3, una NOR2 e un invertitore finale (taglie libere) e carica $C_L=900\,C_{go}$. Si entra dagli ingressi con $g_{NAND3}=5/3$ e $g_{NOR2}=5/3$. $t_{p0}=2.07\ \text{ps}$.

1. Calcola $F$, $n$, $f_{opt}$, le taglie di NAND3, NOR2 e invertitore finale e il ritardo.
2. *Dimensionamento bloccato:* la NOR2 ha taglia fissata a **24×**. Spezza il cammino, ricalcola le taglie e il ritardo.
3. *Percorso multiplo:* all'uscita della NAND3 si collega anche un invertitore **6×** (ramo fuori dal cammino). Con le taglie del punto 1, di quanto cambia il ritardo? Vale ancora la produttoria?
4. *Capacità di filo:* fra NOR2 e invertitore finale c'è un filo di capacità $C_w=30\,C_{go}$ (resistenza trascurabile). Scrivi $t_p/t_{p0}$ in funzione delle taglie e calcolalo con le taglie del punto 1 e con quelle ottime (numeriche).
5. ⇄ Qual è il massimo $C_L$ per cui il ritardo resta $\le36\ \text{ps}$, **(a)** riottimizzando le taglie, **(b)** con le taglie del punto 1? Perché sono diversi?

## Esercizio 5 — Convenienza dei ripetitori (tipologia E)

Un invertitore **10×** ($R_o=10\ \text{k}\Omega$) pilota con un filo di lunghezza $L$ un altro invertitore **10×**. Dati: $C_{go}=0.3\ \text{fF}$, $R_\square=0.1\ \Omega/\square$, $W=40\ \text{nm}$, $c=0.2\ \text{fF}/\mu\text{m}$. I ripetitori sono **invertitori 10×, uguali al driver**.

1. Per $L=500\ \mu\text{m}$ conviene inserire ripetitori? Quanti? Calcola $\tau$ senza e con ripetitori.
2. ⇄ Da quale $L$ conviene il primo ripetitore? E il secondo, il terzo, il quarto? Cambierebbero se driver e ricevitore fossero entrambi **20×**? E $\tau$ senza ripetitori?
3. In fondo al filo c'è una diramazione di $10\ \mu\text{m}$ che porta a un invertitore **1×** (la sua resistenza è trascurabile). Come cambiano $\tau$ e il numero ottimo di ripetitori?
4. ⇄ Quanto può essere lungo il filo perché $\tau\le140\ \text{ps}$ **(a)** senza ripetitori, **(b)** con il numero ottimo di ripetitori (formula chiusa, $K$ continuo)?

## Esercizio 6 — Teoria: porte, effort, percorsi multipli

1. Perché in una porta CMOS non conducono mai insieme pull-up e pull-down? Come si dimensiona una porta complessa?
2. Cosa significa che $g$ è una caratteristica del **segnale**? Come lo si riduce per un segnale critico? Ha senso dire «$g$ della porta»?
3. Quali ipotesi semplificative fa il metodo dell'effort e quali sono i suoi limiti?
4. Quando $H=C_{out}/C_{in}$ non vale? Cosa succede agli effort all'ottimo? Perché serve una minimizzazione numerica?
5. Cosa cambia in un cammino con **percorsi multipli** che si ricongiungono? Cosa è il glitching e come si limita?

## Esercizio 7 — Teoria: interconnessioni e ripetitori

1. Quali parassiti hanno i fili e quali si trascurano? Da cosa dipendono $R$ e $C$ di un filo?
2. Definisci il ritardo di Elmore; cos'è la «resistenza in comune»; perché il modello a π; quando si trascura $R_T$.
3. Perché il ritardo intrinseco di un filo cresce come $L^2$? Come cambia con i ripetitori?
4. Spiega il crosstalk con vittima flottante e con vittima pilotata; come cambia il ritardo di una linea con le vicine che commutano? Quali rimedi esistono? ⇄ Con $C_{XY}=4\ \text{fF}$, $C_Y=36\ \text{fF}$ e $\Delta V_X=1\ \text{V}$ quanto vale $\Delta V_Y$? Con $r=C_C/C_G=0.3$, quanto vale il ritardo massimo?
5. Come scalano $R$, $C$ e $RC$ per i fili locali, intermedi e globali? ⇄ Con $x=1.5$ il prodotto $RC$ globale è salito di un fattore 9: quanto vale $y$?
6. Cos'è il wireload model e quali sono i suoi limiti?

## Esercizio 8 — Teoria: latch, flip-flop e timing

1. Differenza fra latch e flip-flop; perché il bistabile ha tre punti di equilibrio e uno è metastabile.
2. Ricava $t_s$, $t_q$, $t_h$ del master-slave a porte di trasmissione. ⇄ Un flip-flop ha $t_s=110\ \text{ps}$ e $t_q=70\ \text{ps}$: quanto valgono $t_i$ e $t_m$?
3. Latch SRAM: perché è «a rapporto»? Cosa fa il SRIS per evitarlo?
4. Reset sincrono e asincrono; come si realizza l'enable e perché il clock gating richiede attenzione; cos'è il clock overlap.
5. Scrivi i vincoli di setup e di hold con skew e jitter. ⇄ Con $t_q=70$, $t_{c,min}=10$, $t_h=30\ \text{ps}$ e $T_J=0$, quale skew massimo tollera l'hold? Perché rallentare il clock non lo recupera?

---

# Parte 2 — Soluzioni

## Soluzione 1 — Porte complesse

> 📄 Fonte: dimensionamento nel caso peggiore → [[Lez004-Richiami CMOS.pdf#page=25]]; $R\propto1/W$ → [[Lez004-Richiami CMOS.pdf#page=11]]; $g=C_{in}/C_{go}$ → [[Lez005-effort.pdf#page=7]]; $g$ come caratteristica del segnale e fattorizzazione $\overline{AB+AC}\to\overline{A(B+C)}$ → [[lez005-appunti-a-mano]] (p. 2); stesso metodo dell'Es. 1 di [[prima-prova-intercorso]].

**Regola:** ogni MOS si dimensiona sul **cammino in serie più lungo a cui appartiene** (non sul massimo della rete): NMOS $W_N=n\,W_o$, PMOS $W_P=n\cdot2W_o$. Poi $C_{in}=C_0\sum(W/W_o)$ e $g=C_{in}/C_{go}=\sum(W/W_o)/3$.

### $y_1=\overline{(A_1+B_1)(C_1+D_1+E_1)}$
- **Pull-down:** $(A_1\parallel B_1)$ in serie a $(C_1\parallel D_1\parallel E_1)$: ogni cammino ha 2 NMOS $\Rightarrow$ tutti $2W_o$.
- **Pull-up (duale):** $(A_1\text{ serie }B_1)$ in parallelo a $(C_1\text{ serie }D_1\text{ serie }E_1)$. $A_1,B_1$ stanno in cammini da **2** PMOS $\Rightarrow2\cdot2W_o=4W_o$; $C_1,D_1,E_1$ in un cammino da **3** $\Rightarrow3\cdot2W_o=6W_o$.

$$
\begin{aligned}
g_{A_1}=g_{B_1}&=\frac{2+4}{3}=2, & C_{in}&=6\,C_0=0.60\ \text{fF}\\
g_{C_1}=g_{D_1}=g_{E_1}&=\frac{2+6}{3}=\frac83, & C_{in}&=8\,C_0=0.80\ \text{fF}
\end{aligned}
$$
Nello stesso pull-up i PMOS hanno **larghezze diverse**: il cammino da tre MOS penalizza $C_1,D_1,E_1$.

### $y_2=\overline{A_2B_2+C_2}$
- **Pull-down:** $(A_2\text{ serie }B_2)\parallel C_2$: $A_2,B_2$ in un cammino da 2 $\Rightarrow2W_o$; $C_2$ da solo $\Rightarrow W_o$.
- **Pull-up:** $(A_2\parallel B_2)$ in serie a $C_2$: ogni cammino ha 2 PMOS $\Rightarrow$ tutti $4W_o$.

$$g_{A_2}=g_{B_2}=\frac{2+4}{3}=2\ (0.60\ \text{fF}),\qquad g_{C_2}=\frac{1+4}{3}=\frac53\ (0.50\ \text{fF})$$

### $y_3=\overline{A_3B_3+A_3C_3D_3}$ (come scritta)
- **Pull-down:** $(A_3\text{–}B_3)\parallel(A_3\text{–}C_3\text{–}D_3)$: **due** NMOS per $A_3$. Nel cammino da 2: $A_3,B_3$ a $2W_o$; nel cammino da 3: $A_3,C_3,D_3$ a $3W_o$.
- **Pull-up:** $(A_3\parallel B_3)$ in serie a $(A_3\parallel C_3\parallel D_3)$: due PMOS per $A_3$; ogni cammino ha 2 PMOS $\Rightarrow$ tutti $4W_o$.

$$
\begin{aligned}
g_{A_3}&=\frac{(2+3)+(4+4)}{3}=\frac{13}{3}\ (1.30\ \text{fF}) && A_3\text{ pilota 4 MOS}\\
g_{B_3}&=\frac{2+4}{3}=2\ (0.60\ \text{fF}), & g_{C_3}=g_{D_3}&=\frac{3+4}{3}=\frac73\ (0.70\ \text{fF})
\end{aligned}
$$

### Punto 3 — fattorizzazione
$A_3B_3+A_3C_3D_3=A_3\,(B_3+C_3D_3)$, quindi $y_3=\overline{A_3\,(B_3+C_3D_3)}$.
- **Pull-down:** $A_3$ in serie a $\bigl(B_3\parallel(C_3\text{ serie }D_3)\bigr)$: cammini $A_3B_3$ (2) e $A_3C_3D_3$ (3): $A_3,C_3,D_3$ a $3W_o$; $B_3$ a $2W_o$.
- **Pull-up:** $A_3\parallel\bigl(B_3\text{ serie }(C_3\parallel D_3)\bigr)$: $A_3$ da solo $\Rightarrow2W_o$; $B_3,C_3,D_3$ in cammini da 2 $\Rightarrow4W_o$.

$$g_{A_3}=\frac{3+2}{3}=\frac53,\qquad g_{B_3}=\frac{2+4}{3}=2,\qquad g_{C_3}=g_{D_3}=\frac{3+4}{3}=\frac73$$
$g_{A_3}$ scende da $13/3$ a $5/3$ e i MOS da 10 a 8: **conviene fattorizzare**, soprattutto se $A_3$ è il segnale critico. I $g$ di $B_3$, $C_3$, $D_3$ non cambiano.

### Punto 4 — taglia massima ⇄
$$C_{in,C_1}=k\,g\,C_{go}=k\cdot\tfrac83\cdot0.3\ \text{fF}=0.8\,k\ \text{fF}\le1.2\ \text{fF}\;\Rightarrow\;k\le1.5$$
Taglia massima $1.5\times$: NMOS $3W_o$ (tutti), PMOS $6W_o$ ($A_1,B_1$) e $9W_o$ ($C_1,D_1,E_1$). Il vincolo è sull'ingresso **peggiore** ($g$ massimo); $A_1$ e $B_1$ presenterebbero solo $0.9\ \text{fF}$.

### Punto 5 — dai $g$ alla funzione ⇄
Due ingressi con $g=2$ e uno con $5/3$. Con rapporto 2 l'ingresso con $g=5/3$ ha $(W_N+W_P)=5\,W_o$: ad esempio NMOS $W_o$ e PMOS $4W_o$ (un NMOS da solo e PMOS in un cammino da 2) oppure NMOS $3W_o$ e PMOS $2W_o$ (NAND3). Gli altri due, con $g=2$, hanno $W_N+W_P=6\,W_o$. Fra le porte AOI/OAI a tre ingressi quella con $(2,2,5/3)$ è **$\overline{A\,B+C}$** (AOI21): $A,B$ con NMOS $2W_o$ e PMOS $4W_o$, $C$ con NMOS $W_o$ e PMOS $4W_o$ (è $y_2$).
- **NAND3** ha $g=5/3$ per **tutti e tre** gli ingressi; **NOR3** ha $g=7/3$ per tutti: nessuna dà due ingressi diversi.
- La stessa funzione con ingressi scambiati, $\overline{(A+B)C}$ (OAI21), dà $g=(2,2,4/3)$: i tre valori identificano la funzione, non solo il numero di ingressi.

### Punto 6 — privilegiare $A_1$ 🧩
Nella pila del pull-down i due gruppi $(A_1\parallel B_1)$ e $(C_1\parallel D_1\parallel E_1)$ sono **in serie**: si pone il gruppo di $A_1$ **vicino all'uscita** e quello di $C_1,D_1,E_1$ vicino a massa (e, nel pull-up, il ramo $A_1B_1$ vicino all'uscita nel suo cammino). Così, quando $A_1$ commuta per ultimo, i nodi interni della pila sono già carichi o scarichi e deve muoversi solo la capacità d'uscita; se invece $A_1$ fosse vicino a massa, dovrebbe scaricare anche le capacità dei nodi interni. È la risposta ragionata alla domanda «come collego i MOS per privilegiare un ingresso» dell'Es. 1 di [[prima-prova-intercorso]] (lettura ❓ da confermare col docente).

**Ipotesi:** $L$ minima per tutti, capacità parassite interne trascurate.

---

## Soluzione 2 — Ritardo di un cammino

> 📄 Fonte: $t_p=t_{p0}\,g\,h$ → [[Lez005-effort.pdf#page=7]]; somma sugli stadi → [[Lez005-effort.pdf#page=15]]; carico aggiuntivo e fili corti → [[Lez005-effort.pdf#page=9]].

### Capacità d'ingresso (in unità di $C_{go}$)
$$C_{in,inv}=8,\quad C_{in,y_2}=3\cdot\tfrac53=5,\quad C_{in,y_1}=2\cdot2=4,\quad C_{in,y_3}=4\cdot\tfrac73=\tfrac{28}3,\quad C_L=30$$

### Punto 1 — ritardo
$$
\begin{aligned}
f_{inv}&=1\cdot\frac{5}{8}=0.625 && \text{carico}=C_{in,y_2}\\
f_{y_2}&=\tfrac53\cdot\frac{4}{5}=\tfrac43=1.333 && \text{carico}=C_{in,y_1}\\
f_{y_1}&=2\cdot\frac{28/3}{4}=\tfrac{14}3=4.667 && \text{carico}=C_{in,y_3}\\
f_{y_3}&=\tfrac73\cdot\frac{30}{28/3}=7.5 && \text{carico}=C_L\\[4pt]
\sum f&=14.125\ \Rightarrow\ t_p=2.07\ \text{ps}\cdot14.125=29.2\ \text{ps}
\end{aligned}
$$
Contributi: $1.29,\ 2.76,\ 9.66,\ 15.52\ \text{ps}$. **Lo stadio più lento è $y_3$**: l'ultimo stadio vale sempre $f=C_L/k=30/4=7.5$, qualunque sia $g$.

### Punto 2 — carico massimo ⇄
$C_L$ entra solo in $f_{y_3}=C_L/4$:
$$
\begin{aligned}
\frac{40}{2.07}&=19.32\ \text{(somma massima di } f)\\
0.625+1.333+4.667+\frac{C_L}{4\,C_{go}}&\le19.32\;\Rightarrow\;\frac{C_L}{C_{go}}\le4\cdot12.70=50.8\ \Rightarrow\ C_L\le15.2\ \text{fF}
\end{aligned}
$$

### Punto 3 — taglia ottima di $y_1$ ⇄
Con taglia $x$ di $y_1$: $C_{in,y_1}=2x$; cambiano solo $f_{y_2}$ e $f_{y_1}$:
$$
\begin{aligned}
f_{y_2}+f_{y_1}&=\tfrac53\cdot\frac{2x}{5}+2\cdot\frac{28/3}{2x}=\frac{2x}{3}+\frac{28}{3x} && \text{somma da minimizzare}\\
\frac{d}{dx}:&\quad\frac23-\frac{28}{3x^2}=0\;\Rightarrow\;x^2=14\;\Rightarrow\;x=3.74\\
\text{minimo}&=2\sqrt{\tfrac23\cdot\tfrac{28}3}=4.99
\end{aligned}
$$
Rispetto a $x=2$ ($1.333+4.667=6.00$) si risparmiano $1.01\,t_{p0}=2.1\ \text{ps}$. **Sanity check:** per due stadi consecutivi $a\,x+b/x$ ha minimo quando i due termini sono uguali: $\frac{2x}{3}=\frac{28}{3x}=2.49$ ✓ (è lo stesso principio di $f_{opt}$).

### Punto 4 — ramo extra e filo
**(a)** L'invertitore 2× aggiunge $C_{in}=2\,C_{go}$ al carico di $y_2$:
$$f'_{y_2}=\tfrac53\cdot\frac{4+2}{5}=2.0\ (+0.667)\;\Rightarrow\;\Delta t_p=0.667\cdot2.07=1.4\ \text{ps}$$
**(b)** Il filo da $3\ \text{fF}=10\,C_{go}$ si somma al carico di $y_1$:
$$f'_{y_1}=2\cdot\frac{28/3+10}{4}=9.667\ (+5.0)\;\Rightarrow\;\Delta t_p=5.0\cdot2.07=10.4\ \text{ps}$$
**Entrambe:** $\Delta f=0.667+5.0=5.667\Rightarrow t_p=29.2+11.7=41.0\ \text{ps}$ (+40 %). Gli effetti si sommano perché agiscono su stadi diversi.

**Ipotesi:** commutazione istantanea degli ingressi, capacità parassite interne trascurate, filo con resistenza trascurabile.

---

## Soluzione 3 — Rete con diramazioni

> 📄 Fonte: Elmore $\tau_i=\sum_kC_kR_{k,i}$, $t_p\approx0.69\,\tau_i$ → [[Lez008-interconnessioni.pdf#page=28]]; modello a π → [[Lez008-interconnessioni.pdf#page=33]]; soglia 20 % ✍️ → [[ripasso-porte-ritardi-memorie-interconnessioni]] §20; metodo della Soluzione 3 di [[pseudoesercizi-prima-prova-3]].

### Punto 1 — $R_i$, $C_i$, carichi
$r=0.1/0.05=2\ \Omega/\mu\text{m}$.
$$
\begin{aligned}
R_1&=2\cdot60=120\ \Omega, & C_1&=0.2\cdot60=12\ \text{fF}\\
R_2&=2\cdot180=360\ \Omega, & C_2&=0.2\cdot180=36\ \text{fF}\\
R_3&=2\cdot50=100\ \Omega, & C_3&=0.2\cdot50=10\ \text{fF}
\end{aligned}
$$
Carichi: $C_A=C_{in,C_3}=3\cdot g_{C_3}\cdot C_{go}=3\cdot\tfrac73\cdot0.3=2.1\ \text{fF}$ (porta $y_3$ 3×); $C_B=2\,C_{go}=0.6\ \text{fF}$ (invertitore 2×, $g=1$). Driver: $R_{DR}=R_o/8=1.25\ \text{k}\Omega$.

### Punto 2 — resistenze trascurabili
$$\frac{R_1}{R_{DR}}=\frac{120}{1250}=9.6\,\%,\quad\frac{R_2}{R_{DR}}=28.8\,\%,\quad\frac{R_3}{R_{DR}}=8\,\%$$
Si trascurano $R_1$ ($<20\,\%$) e $R_3$; si mantiene $R_2$.

### Punto 3 — equivalente a π
Senza $R_1$ e $R_3$ driver, giunto $J$ e ingresso $B$ sono **lo stesso nodo** $X$.

| Nodo | Capacità | Valore |
|---|---|---|
| $X$ (driver, $J$, $B$) | $C_1+C_2/2+C_3+C_B$ | $12+18+10+0.6=40.6\ \text{fF}$ |
| $A$ | $C_2/2+C_A$ | $18+2.1=20.1\ \text{fF}$ |

Somma $=60.7\ \text{fF}=C_1+C_2+C_3+C_A+C_B$ ✓. Resistenze: $R_{DR}$ sorgente→$X$, $R_2$ $X\to A$.

### Punto 4 — Elmore
$$
\begin{aligned}
\tau_A&=R_{DR}\,C_{tot}+R_2\,C_A^{nodo}=1250\cdot60.7+360\cdot20.1=75.9+7.2=83.1\ \text{ps} && 1\ \Omega\cdot1\ \text{fF}=1\ \text{fs}\\
t_{p,A}&\approx0.69\cdot83.1=57.3\ \text{ps}\\
\tau_B&=R_{DR}\,C_{tot}=75.9\ \text{ps}\;\Rightarrow\;t_{p,B}\approx52.4\ \text{ps} && B\equiv X
\end{aligned}
$$
**L'uscita $A$ (ingresso di $y_3$) è la più lenta** (ramo lungo, $R_2$ conta $7.2\ \text{ps}$).

### Punto 5 — errore 🧩
Senza trascurare nulla, nodi: $D$ ($C_1/2=6$), $J$ ($6+18+5=29$), $A$ ($20.1$), $B$ ($C_3/2+C_B=5.6$); a valle di $R_1$ ci sono $J,A,B$: $29+20.1+5.6=54.7\ \text{fF}$.
$$
\begin{aligned}
\tau_A^{esatto}&=75.9+R_1\cdot54.7+R_2\cdot20.1=75.9+6.6+7.2=89.7\ \text{ps}\\
\tau_B^{esatto}&=75.9+6.6+R_3\cdot5.6=75.9+6.6+0.6=83.0\ \text{ps}
\end{aligned}
$$
Errori: $A$: $\dfrac{89.7-83.1}{89.7}=7.3\,\%$; $B$: $\dfrac{83.0-75.9}{83.0}=8.6\,\%$, entrambi **per difetto**. Il criterio del 20 % sulla sola resistenza non limita l'errore su $\tau$ perché tutta la capacità dei rami sta a valle di $R_1$.

### Punto 6 — $L_2$ massimo ⇄
Con $R_2=2L_2$ [Ω], $C_2=0.2L_2$ [fF] e parte fissa $C_1+C_3+C_A+C_B=12+10+2.1+0.6=24.7\ \text{fF}$:
$$
\begin{aligned}
\tau_A(L_2)&=1250\,(24.7+0.2L_2)+2L_2\,(0.1L_2+2.1)\\
&=0.2\,L_2^2+(250+4.2)\,L_2+30\,875\ \text{fs} && 1250\cdot0.2=250;\ 2\cdot2.1=4.2
\end{aligned}
$$
(controllo $L_2=180$: $6480+45\,756+30\,875=83\,111\ \text{fs}=83.1\ \text{ps}$ ✓). Vincolo $\tau\le60/0.69=86.96\ \text{ps}=86\,957\ \text{fs}$:
$$
0.2L_2^2+254.2L_2-56\,082=0\;\Rightarrow\;L_2=\frac{-254.2+\sqrt{254.2^2+4\cdot0.2\cdot56\,082}}{0.4}\approx192\ \mu\text{m}
$$
**Sanity check:** a $180\ \mu\text{m}$ si ha $t_p=57.3\ \text{ps}$: mancano $2.7\ \text{ps}$ di $t_p$, cioè $3.8\ \text{ps}=3840\ \text{fs}$ di $\tau$; con pendenza $\approx254+0.4\cdot186\approx329\ \text{fs/}\mu\text{m}$ si guadagnano $\approx12\ \mu\text{m}$ ✓. A $192\ \mu\text{m}$ $R_2=384\ \Omega=31\,\%$ di $R_{DR}$: l'ipotesi «$R_2$ mantenuta» resta valida.

### Punto 7 — taglia minima del driver ⇄
$\tau\le50/0.69=72.46\ \text{ps}$ con $R_2C_A^{nodo}=7.24\ \text{ps}$ indipendente dal driver:
$$
R_{DR}\le\frac{72.46-7.24}{60.7\ \text{fF}}=1.075\ \text{k}\Omega\;\Rightarrow\;k=\frac{R_o}{R_{DR}}\ge\frac{10}{1.075}=9.3\;\Rightarrow\;k=10\times
$$
Con $10\times$ ($R_{DR}=1\ \text{k}\Omega$): $\tau=60.7+7.2=67.9\ \text{ps}$, $t_p=46.9\ \text{ps}$ ✓ ($R_1/R_{DR}=12\,\%$: trascuro ancora). **Trappola:** una taglia maggiore alleggerisce il filo ma carica di più lo stadio **a monte** (qui non modellato).

**Ipotesi:** Elmore a un polo, $R_1$ e $R_3$ trascurate al punto 2 (e nei punti 6–7), nessun accoppiamento.

---

## Soluzione 4 — Dimensionamento ottimo

> 📄 Fonte: $F=GH$ → [[Lez005-effort.pdf#page=22]]; $f_{opt}=F^{1/n}$ → [[Lez005-effort.pdf#page=24]]; $H\ne C_{out}/C_{in}$ con fili e diramazioni → [[Lez005-effort.pdf#page=35]], [[Lez005-effort.pdf#page=37]]; sotto-percorsi e percorsi multipli → [[prima-prova-intercorso]] (Es. 4).

### Punto 1 — caso base
$$
\begin{aligned}
G&=1\cdot\tfrac53\cdot\tfrac53\cdot1=\tfrac{25}9, & H&=\frac{900\,C_{go}}{4\,C_{go}}=225\\
F&=G\,H=\tfrac{25}9\cdot225=625 & n&=4 \ (\text{inv, NAND3, NOR2, inv})\\
f_{opt}&=625^{1/4}=5
\end{aligned}
$$
Taglie (da $h=f/g$):
$$
\begin{aligned}
h_1&=5\Rightarrow C_{in,NAND3}=5\cdot4=20\,C_{go}\Rightarrow\text{taglia }20/\tfrac53=12\times\\
h_2&=\tfrac{5}{5/3}=3\Rightarrow C_{in,NOR2}=3\cdot20=60\,C_{go}\Rightarrow\text{taglia }60/\tfrac53=36\times\\
h_3&=3\Rightarrow C_{in,inv}=3\cdot60=180\,C_{go}\Rightarrow\text{taglia }180\times\\
h_4&=5\Rightarrow C_L=5\cdot180=900\,C_{go}\ \checkmark
\end{aligned}
$$
**Ritardo:** $T_p=4\cdot5\cdot t_{p0}=20\cdot2.07=41.4\ \text{ps}$.

### Punto 2 — NOR2 bloccata a 24×
$C_{in,NOR2}=24\cdot\tfrac53=40\,C_{go}$ è un dato: il cammino si spezza.
- *Sotto-percorso 1* (inv 4× → NAND3, carico $40\,C_{go}$): $F_1=\tfrac53\cdot\tfrac{40}4=16.67$, $n_1=2$, $f_1=\sqrt{16.67}=4.08$.
- *Sotto-percorso 2* (NOR2 → inv, carico $900\,C_{go}$): $F_2=\tfrac53\cdot\tfrac{900}{40}=37.5$, $n_2=2$, $f_2=\sqrt{37.5}=6.12$.

$$
\begin{aligned}
C_{in,NAND3}&=f_1\cdot4=16.3\,C_{go}\Rightarrow\text{taglia }9.8\times, & C_{in,inv}&=\frac{f_2\cdot40}{5/3}=147\,C_{go}\Rightarrow147\times\\
T_p&=t_{p0}\,(2\cdot4.08+2\cdot6.12)=20.41\,t_{p0}=42.3\ \text{ps}
\end{aligned}
$$
Rispetto ai $41.4\ \text{ps}$: $+0.85\ \text{ps}$ ($+2\,\%$). Il vincolo toglie un grado di libertà, quindi non può migliorare. Gli effort sono uguali **solo dentro** ogni sotto-percorso.

### Punto 3 — percorso multiplo
Con le taglie del punto 1 l'invertitore 6× aggiunge $6\,C_{go}$ al carico della NAND3 ($C_{in,NOR2}=60$):
$$f'_{NAND3}=\tfrac53\cdot\frac{60+6}{20}=5.5\ (+0.5)\;\Rightarrow\;\Delta T_p=0.5\cdot2.07=1.0\ \text{ps},\quad T_p=42.4\ \text{ps}$$
**Non vale più la produttoria**: il ramo è fuori dal cammino, $H\ne C_L/C_{in}$ e gli effort ottimi non sono più uguali; per riottimizzare si scrive il ritardo con il carico in più e lo si minimizza numericamente ([[Lez005-effort.pdf#page=33]]).

### Punto 4 — filo $C_w=30\,C_{go}$
Con $x_2,x_3,x_4$ taglie di NAND3, NOR2, inv finale: $C_{in,NAND3}=\tfrac53x_2$, $C_{in,NOR2}=\tfrac53x_3$:
$$
\begin{aligned}
f_{inv}&=\frac{\tfrac53x_2}{4},\quad f_{NAND3}=\tfrac53\cdot\frac{\tfrac53x_3}{\tfrac53x_2}=\frac{5x_3}{3x_2},\quad f_{NOR2}=\tfrac53\cdot\frac{x_4+30}{\tfrac53x_3}=\frac{x_4+30}{x_3},\quad f_{inv2}=\frac{900}{x_4}\\
\frac{t_p}{t_{p0}}&=\frac{5x_2}{12}+\frac{5x_3}{3x_2}+\frac{x_4+30}{x_3}+\frac{900}{x_4}
\end{aligned}
$$
- *Taglie del punto 1* ($12,\ 36,\ 180$): $5+5+\tfrac{210}{36}+5=20.83\Rightarrow t_p=43.1\ \text{ps}$ ($+1.7\ \text{ps}$).
- *Ottimo numerico* (🧩 minimizzazione con una semplice ricerca; il corso usa `fminsearch`): $x_2\approx12.9$, $x_3\approx41.6$, $x_4\approx193$, effort $5.37,\ 5.37,\ 5.37,\ 4.65$, somma $20.77\Rightarrow t_p=43.0\ \text{ps}$.

Il guadagno rispetto alle taglie del punto 1 è di soli $0.12\ \text{ps}$, ma **gli effort non sono più uguali**: i tre stadi a monte del filo sono più alti dell'ultimo.

### Punto 5 — $C_L$ massimo ⇄
**(a) Riottimizzando.** $T_p=4\,F^{1/4}t_{p0}\le36\ \text{ps}$:
$$
\begin{aligned}
F^{1/4}&\le\frac{36}{4\cdot2.07}=4.348\Rightarrow F\le357.3\\
F&=\tfrac{25}9\cdot\frac{C_L}{4\,C_{go}}\Rightarrow\frac{C_L}{C_{go}}\le\frac{357.3\cdot4\cdot9}{25}=514.6\Rightarrow C_L\le154\ \text{fF}
\end{aligned}
$$
**(b) Taglie del punto 1** (ottime solo per $900\,C_{go}$): i primi tre stadi non vedono $C_L$ ($5+5+5=15$), il quarto sì:
$$15+\frac{C_L}{180\,C_{go}}\le\frac{36}{2.07}=17.39\;\Rightarrow\;\frac{C_L}{C_{go}}\le430\Rightarrow C_L\le129\ \text{fF}$$
**Perché sono diversi:** con le taglie fisse un carico minore si «sente» solo sull'ultimo stadio, mentre riottimizzando lo si ridistribuisce su tutti ($f=F^{1/4}$ uguale per tutti), quindi $514.6>430$. **Sanity check:** a $900\,C_{go}$ il ritardo è $41.4>36$, serve un carico minore ✓.

**Ipotesi:** $g$ costanti, parassite trascurate, fili senza resistenza al punto 4.

---

## Soluzione 5 — Ripetitori

> 📄 Fonte: $\tau(K)=R_{DR}C_T+R_TC_L+K\,R_{DR}C_L+\tfrac{R_TC_T}{2K}$ → [[Lez008-interconnessioni.pdf#page=58]]; $K^*$ e ritardo lineare in $L$ → [[Lez008-interconnessioni.pdf#page=59]]; condizione $a>2$ → [[Lez008-interconnessioni.pdf#page=57]]; diramazione in fondo → ❓ i termini $R_{DR}C_b$ e $R_TC_b/K$ non sono nelle slide (vedi [[pseudoesercizi-prima-prova-2]], Soluzione 5, punto 3).

Dati: $r=0.1/0.04=2.5\ \Omega/\mu\text{m}$, $c=0.2\ \text{fF/}\mu\text{m}$, $R_{DR}=R_o/10=1\ \text{k}\Omega$, $C_L=10\cdot0.3=3\ \text{fF}$:
$$R_{DR}C_L=1000\ \Omega\cdot3\ \text{fF}=3\ \text{ps},\qquad a=\frac{\tfrac12R_TC_T}{R_{DR}C_L}=\frac{\tfrac12\,rc\,L^2}{3000\ \text{fs}}=\frac{0.25\,L^2}{3000}=\frac{L^2}{12\,000}$$
(unità: $\Omega\cdot\text{fF}=\text{fs}$; $\tfrac12rc=0.25\ \text{fs}/\mu\text{m}^2$). Il primo ripetitore conviene se $a>2$.

### Punto 1 — $L=500\ \mu\text{m}$
$$
\begin{aligned}
R_T&=2.5\cdot500=1250\ \Omega, & C_T&=0.2\cdot500=100\ \text{fF}, & R_TC_T&=125\ \text{ps}\\
\tau(1)&=R_{DR}C_L+R_{DR}C_T+R_TC_L+\tfrac12R_TC_T=3+100+3.75+62.5=169.25\ \text{ps}\\
a&=\frac{62.5}{3}=20.8>2\quad\Rightarrow\ \text{conviene}, & K^*&=\sqrt{\frac{125}{2\cdot3}}=4.56
\end{aligned}
$$
$\tau(K)=103.75+3K+\tfrac{62.5}{K}\ \text{ps}$:

| $K$ | 1 | 2 | 3 | 4 | **5** | 6 |
|---|---|---|---|---|---|---|
| $\tau$ [ps] | 169.25 | 141.00 | 133.58 | 131.38 | **131.25** | 132.17 |

Scelta: $K=5$, cioè **4 ripetitori**; $\tau$ scende da $169.3$ a $131.3\ \text{ps}$ ($-22\,\%$). **Sanity check:** $a=20.8>20=4\cdot5$ e $<30$, quindi si passa a 5 tratti e non oltre ✓.

### Punto 2 — soglie in $L$ ⇄
Il passaggio da $K$ a $K+1$ tratti conviene se $a>K(K+1)$ ([[Lez008-interconnessioni.pdf#page=57]]):
$$\frac{L^2}{12\,000}>K(K+1)\ \Rightarrow\ L_K=\sqrt{12\,000\,K(K+1)}$$

| Ripetitori | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| $L>$ | $155\ \mu\text{m}$ | $268\ \mu\text{m}$ | $379\ \mu\text{m}$ | $490\ \mu\text{m}$ |

(a $500\ \mu\text{m}$: 4 ripetitori ✓). **Con driver e ricevitore 20×:** $R_{DR}=500\ \Omega$ e $C_L=6\ \text{fF}$, quindi $R_{DR}C_L=3\ \text{ps}$ **invariato** (la taglia si semplifica quando driver e ricevitore sono uguali): **le soglie non cambiano**. Cambia invece $\tau$: $\tau(1)=3+50+7.5+62.5=123.0\ \text{ps}$ (contro $169.3$), perché $R_{DR}C_T$ si dimezza. 🧩 Un driver più grande non sposta la convenienza dei ripetitori, ma accorcia il filo da «percorrere».

### Punto 3 — diramazione in fondo
$C_b=c\cdot10\ \mu\text{m}+C_{in,1\times}=2+0.3=2.3\ \text{fF}$, con resistenza trascurabile. Sta **solo in fondo** alla linea, quindi $\tau(K)$ guadagna $R_{DR}C_b+\tfrac{R_TC_b}{K}$ ([[Lez008-interconnessioni.pdf#page=58]] con $C_L\to C_L+C_b$ solo sull'ultimo tratto):
$$\tau(K)=103.75+3K+\frac{62.5}{K}+2.3+\frac{2.875}{K}\ \text{ps}$$

| $K$ | 1 | 2 | 3 | 4 | **5** | 6 |
|---|---|---|---|---|---|---|
| $\tau$ [ps] | 174.43 | 144.74 | 136.84 | 134.39 | **134.13** | 134.95 |

$K=5$ resta ottimo; $\tau$ sale di $2.9\ \text{ps}$ con 4 ripetitori e di $5.2\ \text{ps}$ senza: il guadagno dei ripetitori **cresce** da $38.0$ a $40.3\ \text{ps}$. La diramazione appesantisce soprattutto la linea non ripetuta.

### Punto 4 — $L$ massimo per $\tau\le140\ \text{ps}$ ⇄
**(a) Senza ripetitori.** $\tau(L)=R_{DR}C_L+(R_{DR}c+r\,C_L)\,L+\tfrac12rc\,L^2$ con $R_{DR}c=200\ \text{fs/}\mu\text{m}$ e $rC_L=7.5\ \text{fs/}\mu\text{m}$:
$$
\begin{aligned}
0.25\,L^2+207.5\,L+3000&\le140\,000\ \text{fs}\\
L&\le\frac{-207.5+\sqrt{207.5^2+4\cdot0.25\cdot137\,000}}{0.5}=\frac{-207.5+424.3}{0.5}\approx434\ \mu\text{m}
\end{aligned}
$$
**(b) Con $K^*$ ripetitori** (forma chiusa, $K$ continuo): $\tau^*=R_{DR}C_T+R_TC_L+\sqrt{2R_{DR}C_L\,R_TC_T}$, tutto **lineare** in $L$:
$$\tau^*=(200+7.5)\,L+\sqrt{2\cdot3000\cdot0.5}\,L=(207.5+54.8)\,L=262.3\ \text{fs/}\mu\text{m}\cdot L\le140\,000\ \Rightarrow\ L\le534\ \mu\text{m}$$
Con i ripetitori la lunghezza raggiungibile passa da $434$ a $534\ \mu\text{m}$ (+23 %): il guadagno vero si vede su linee molto più lunghe, dove $\tau$ cresce come $L$ invece che come $L^2$.

**Ipotesi:** ripetitori uguali al driver; linea singola distribuita; con $K$ intero $\tau$ differisce da $\tau^*$ di poco (punto 1: $131.25$ contro $131.14\ \text{ps}$).

---

## Soluzione 6 — Teoria: porte, effort, percorsi multipli

1. **Una rete alla volta.** Le due reti sono **duali**: per ogni combinazione degli ingressi o conduce il pull-up o il pull-down, mai entrambe (salvo durante la commutazione), quindi non c'è corrente statica e l'uscita vale $V_{DD}$ o 0. Dimensionamento: si impone che nel **caso peggiore** (cammino con più MOS in serie) la resistenza valga $R_o$ dell'invertitore; $R\propto1/W$, quindi $n$ MOS in serie hanno larghezza $n$ volte maggiore (PMOS partendo da $2W_o$) → [[Lez004-Richiami CMOS.pdf#page=25]]–[[Lez004-Richiami CMOS.pdf#page=28]].
2. **$g$ del segnale.** Ogni ingresso pilota MOS diversi, quindi ha la sua capacità $C_{in}$ e il suo $g=C_{in}/C_{go}$; non ha senso un solo $g$ per la porta (nella NAND2 e nella NOR2 sono uguali solo per simmetria; in $y_1$ valgono $2$ e $8/3$). Per ridurre il $g$ di un segnale critico si **fattorizza**: $\overline{AB+AC}\to\overline{A(B+C)}$, così $A$ pilota un solo MOS per rete → [[lez005-appunti-a-mano]] (p. 2). $g$ non dipende dalla taglia ($C_{in}=k\,g\,C_{go}$) → [[Lez005-effort.pdf#page=7]].
3. **Ipotesi e limiti.** Gli ingressi cambiano **istantaneamente** (in realtà hanno tempi di salita/discesa non trascurabili, che allungano il ritardo) e si trascurano le **capacità parassite interne** (diffusioni di source e drain) → [[Lez005-effort.pdf#page=11]], [[Lez005-effort.pdf#page=12]]. Per questo i risultati sono approssimati; lo stesso vale per il fatto che il $g$ è calcolato sul solo caso peggiore.
4. **$H\ne C_{out}/C_{in}$** quando ci sono **diramazioni** o **capacità di filo**: al numeratore compaiono termini che non si semplificano con le taglie, quindi $H$ e $F$ dipendono dal dimensionamento e non vale $f_{opt}=F^{1/n}$. Si scrive $t_p/t_{p0}$ in funzione delle taglie e lo si minimizza numericamente (MATLAB `fminsearch`): **gli effort all'ottimo non sono più uguali** → [[Lez005-effort.pdf#page=34]]–[[Lez005-effort.pdf#page=37]].
5. **Percorsi multipli.** Con rami che si ricongiungono (*reconvergent fanout*) l'uscita commuta quando arriva il segnale **più lento**: il ritardo è $f_1+\max(f_2,f_3)+f_4+f_5$ e non vale la produttoria → [[Lez005-effort.pdf#page=38]]–[[Lez005-effort.pdf#page=40]]. **Glitching** ✍️: se i segnali arrivano a una porta con ritardi diversi l'uscita commuta più volte prima di assestarsi, sprecando potenza dinamica; si limita **bilanciando i ritardi** dei cammini (rallentando i rami veloci o velocizzando il critico). Nella prova ✍️: se il ramo parallelo è più lento della rete principale «si è sbagliato qualcosa»; se ha lo stesso ritardo, meno glitching → [[prima-prova-intercorso]] (Es. 4, variante 3).

## Soluzione 7 — Teoria: interconnessioni e ripetitori

1. **Parassiti.** Capacità, resistenze e induttanze; l'induttanza si trascura (fili brevi). $C=C'A+C''p\approx(C'W+2C'')L$ (area e bordo; fra linee adiacenti c'è anche la capacità laterale $\propto L/d$, spesso predominante nei livelli alti); $R=R_\square\,L/W$ con $R_\square=\rho/H$ → [[Lez008-interconnessioni.pdf#page=12]], [[Lez008-interconnessioni.pdf#page=19]].
2. **Elmore.** $\tau_i=\sum_kC_kR_{k,i}$, $t_p\approx0.69\,\tau_i$, con $R_{k,i}$ la **resistenza in comune** fra il cammino da $i$ a massa e quello da $k$ a massa (ingresso a massa). Il modello a π mette $R$ al centro e $C/2$ agli estremi: le capacità cadono sui nodi dei carichi senza nodi interni. $R_T$ si trascura se $\lesssim20\,\%$ di $R_{DR}$ (e analogamente $C_T$ rispetto a $C_L$), criterio pratico e non un bound → [[Lez008-interconnessioni.pdf#page=28]], [[Lez008-interconnessioni.pdf#page=33]].
3. **$\propto L^2$.** Per una linea distribuita $\tau\approx\tfrac12R_TC_T$ con $R_T\propto L$ e $C_T\propto L$ → $\propto L^2$ (**ritardo intrinseco**, non eliminabile). Con $K^*=\sqrt{R_TC_T/(2R_{DR}C_L)}$ ripetitori ogni termine di $\tau^*$ è lineare ($\sqrt{R_TC_T}\propto L$): il ritardo cresce **linearmente** con $L$. Il ripetitore, essendo attivo, interrompe il cammino resistivo e rende indipendenti i tratti → [[Lez008-interconnessioni.pdf#page=57]]–[[Lez008-interconnessioni.pdf#page=59]].
4. **Crosstalk.** Accoppiamento capacitivo aggressore→vittima. *Flottante* (circuiti dinamici): $\Delta V_Y=\tfrac{C_{XY}}{C_Y+C_{XY}}\Delta V_X$, **irreversibile**; *pilotata*: disturbo transitorio con $\tau_Y=R_Y(C_Y+C_{XY})$, tanto minore quanto più piccola $R_Y$ → [[Lez008-interconnessioni.pdf#page=66]], [[Lez008-interconnessioni.pdf#page=68]]. Ritardo: $t_p=t_{p0}(1+k\,r)$, $r=C_C/C_G$, con $k=0$ (vicine nello stesso verso) fino a $4$ (opposte) → [[Lez008-interconnessioni.pdf#page=77]]. Rimedi: evitare logiche dinamiche, fronti più lenti, linee non parallele a lungo, linee o strati di schermo, ripetitori sfalsati. ⇄ $\Delta V_Y=\tfrac{4}{36+4}\cdot1=0.10\ \text{V}$; $t_{p,max}=t_{p0}(1+4\cdot0.3)=2.2\,t_{p0}$.
5. **Scaling** ($W,H,t$ ridotti di $x$, lunghezze $1/x$, $1$, $y$ per locali, intermedie, globali): $RC=1,\ x^2,\ x^2y^2$ → [[Lez008-interconnessioni.pdf#page=83]]. ⇄ $x^2y^2=9$ con $x=1.5$: $2.25\,y^2=9\Rightarrow y=2$. Rimedi: rame, isolanti low-$k$, scaling selettivo (spessore $H$ costante nei livelli alti) → [[Lez008-interconnessioni.pdf#page=84]].
6. **Wireload model.** Stima la capacità di un filo dalla coppia (fan-out, area del blocco) con tabelle euristiche; non conosce la **posizione** dei carichi, quindi due net con fan-out 1 ricevono la stessa capacità anche se una è molto più lunga → [[Lez002-TecnicheDiProgetto.pdf#page=26]], [[Lez002-TecnicheDiProgetto.pdf#page=27]].

## Soluzione 8 — Teoria: latch, flip-flop e timing

1. **Latch e flip-flop.** Il latch è sensibile al **livello** (trasparente per $ck=1$, memorizza per $ck=0$); il flip-flop è sensibile al **fronte** e non è mai trasparente → [[Lez006-latch-registri.pdf#page=8]], [[Lez006-latch-registri.pdf#page=10]]. Due invertitori in anello hanno tre intersezioni fra la curva di trasferimento e la retta $V_o=V_i$: due stabili (0, 1) e una instabile, dove il guadagno $>1$ amplifica i disturbi; lì il circuito è **metastabile** e non si sa quando ne uscirà (appunti p. 3 ✍️).
2. **Master-slave.** Con inverter di ritardo $t_i$ e porte di trasmissione di ritardo $t_m$: $t_s=3t_i+t_m$ (il dato deve avere lo stesso valore ai capi della porta di retroazione del master), $t_q=t_i+t_m$ (attraversa T3 e un invertitore), $t_h=0$ (all'apertura del fronte T1 si chiude e l'inverter d'ingresso fa da «guardia») → [[Lez006-latch-registri.pdf#page=18]]–[[Lez006-latch-registri.pdf#page=21]].
   ⇄ $t_s-t_q=2t_i=40\ \text{ps}\Rightarrow t_i=20\ \text{ps}$; $t_m=t_q-t_i=50\ \text{ps}$ (verifica $t_s=60+50=110$ ✓); $t_s+t_q=180\ \text{ps}$ è il ritardo complessivo del registro.
3. **Latch SRAM.** Per scrivere, la serie degli NMOS (clk e $D$) deve **vincere** sul PMOS di pull-up che tiene il nodo: logica **a rapporto**, il PMOS deve essere debole rispetto agli NMOS, e questo **rallenta** il circuito. Il **SRIS** (SRAM Ratio Insensitive) aggiunge una rete di PMOS in serie all'alimentazione che **stacca il pull-up** del lato da scrivere, eliminando il conflitto → [[Lez006-latch-registri.pdf#page=30]], [[Lez006-latch-registri.pdf#page=34]]–[[Lez006-latch-registri.pdf#page=36]].
4. **Reset, enable, overlap.** *Sincrono:* una porta davanti a $D$ forza 0, effetto al fronte successivo; *asincrono:* azzera $Q$ subito, richiede di cambiare la struttura (invertitori sostituiti da NOR con reset) → [[Lez006-latch-registri.pdf#page=22]]–[[Lez006-latch-registri.pdf#page=24]]. *Enable:* multiplexer davanti a $D$ (con $en=0$ il registro riceve $Q$) è semplice e robusto; il **clock gating** (AND fra clock ed enable) può far campionare alle commutazioni di $en$ e introduce uno skew, ma riduce la potenza → [[Lez006-latch-registri.pdf#page=25]], [[Lez006-latch-registri.pdf#page=26]]. *Overlap:* $ck$ e $\overline{ck}$ (ritardato dall'invertitore) si sovrappongono (1-1 o 0-0) e master e slave possono essere trasparenti insieme; rimedio: **TSPC** (un solo clock) → [[Lez006-latch-registri.pdf#page=27]].
5. **Timing.** $T>t_q+t_{c,max}+t_s+\Delta+2T_J$ e $t_q+t_{c,min}>t_h+2T_J+\Delta$ → [[Lez010-timing.pdf#page=44]] (senza skew né jitter: $T\ge t_q+t_{c,max}+t_s$, $t_q+t_{c,min}\ge t_h$, p. 10–11). ⇄ $\Delta<t_q+t_{c,min}-t_h=70+10-30=50\ \text{ps}$. L'hold **non dipende da $T$**: rallentare il clock non aiuta, bisogna aumentare i ritardi minimi o ridurre lo skew (con skew positivo il setup migliora ma l'hold peggiora: $t_q\to t_q-\Delta$) → [[Lez010-timing.pdf#page=12]], [[Lez010-timing.pdf#page=37]].

---

## Cosa ricordare

1. **Porta complessa:** ogni MOS prende la larghezza del suo cammino in serie più lungo (anche diversa dentro la stessa rete); $g=\sum(W/W_o)/3$; fattorizzando si riduce il $g$ del segnale critico; privilegiare = vicino all'uscita.
2. **Cammino:** $t_p=t_{p0}\sum f$, $f=g\,C_{carico}/C_{in}$; l'ultimo stadio vale $C_L/k$; per due stadi vicini il minimo è a termini uguali; ramo extra e fili si sommano al carico dello stadio che li pilota.
3. **Elmore:** $R_{DR}\,C_{tot}$ domina; si tengono solo le $R$ non trascurabili; l'errore può superare il 7 %; inverse su $L_2$ (parabola) e sulla taglia del driver (lineare in $R_{DR}$).
4. **Ottimo:** $F=GH$, $f=F^{1/n}$; sotto-percorsi per celle bloccate; con fili e rami non vale la produttoria; a $C_L$ ridotto le taglie fisse perdono rispetto alle riottimizzate.
5. **Ripetitori:** $a=\tfrac12R_TC_T/(R_{DR}C_L)$; soglie $a>K(K+1)$; con driver e ricevitore uguali $R_{DR}C_L=t_{p0}/0.69$ **non dipende dalla taglia**; con $K^*$ $\tau$ è lineare in $L$.
6. **Teoria:** limiti dell'effort, glitching e bilanciamento; crosstalk e scaling in rapporti; master-slave $t_s=3t_i+t_m$, $t_q=t_i+t_m$, $t_h=0$; hold indipendente da $T$.

_Aggiornato: 2026-11-11 — creata la serie 4 degli pseudoesercizi (formato intercorso) con i tre blocchi di teoria_
