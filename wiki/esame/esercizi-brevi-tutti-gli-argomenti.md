---
tipo: esercizio
argomento: sedici esercizi brevi (3-5 minuti) su tutti gli argomenti del corso, con molte domande inverse e di ragionamento; un vero o falso finale
difficoltà: media
---

# Esercizi brevi su tutti gli argomenti — domande dirette e inverse

Sedici esercizi **brevi** (3–6 minuti ciascuno, un'ora in tutto) che passano per **tutte le lezioni**: costi e resa, flusso di progetto, MOS, porte CMOS, logical effort, fili e ripetitori, latch e flip-flop, Verilog e FSM, clock e timing. Ogni esercizio ha 2–4 punti. I punti segnati con **⇄** sono **inversi**: la soluzione di solito è nota e si chiede di risalire a un dato, a un limite o a una causa. Prima le **tracce**, poi le **soluzioni** con i passaggi.

> 🧩 Esercizi, numeri e figure sono inventati da me sul modello della prima prova ([[prima-prova-intercorso]]): **non vengono da un PDF del corso**. Le formule sono quelle del corso, con il link alla pagina accanto a ogni uso. Tutti i risultati numerici sono stati ricalcolati con uno script.

**Convenzioni** (quelle del corso, come nelle serie [[pseudoesercizi-prima-prova]], [[pseudoesercizi-prima-prova-2]], [[pseudoesercizi-prima-prova-3]] e nel [[pseudoesercizio-mix-15-minuti]]):

- rapporto $I_{sat,n}/I_{sat,p}=2$: invertitore di riferimento con NMOS $W_o$ e PMOS $2W_o$; $C_0=0.1\ \text{fF}$ è la capacità di un MOS di larghezza $W_o$, quindi $C_{go}=3\,C_0=0.3\ \text{fF}$ → [[Lez005-effort.pdf#page=3]], [[Lez005-effort.pdf#page=7]];
- $t_p=0.69\,RC$ e $R=V_{DD}/(1.4\,I_{sat})$, con $R\propto1/W$ → [[Lez004-Richiami CMOS.pdf#page=9]], [[Lez004-Richiami CMOS.pdf#page=10]];
- cella «$k\times$»: $C_{in}=k\,g\,C_{go}$, resistenza $R_o/k$; $t_{p0}=0.69\,R_oC_{go}$ → [[Lez005-effort.pdf#page=7]];
- fili: $R=r\,L$, $C=c\,L$, modello a π → [[Lez008-interconnessioni.pdf#page=33]].

| # | Argomento | Lezione | Tempo |
|---|---|---|---|
| 1 | Costi: quando conviene l'ASIC | 1 | 3 min |
| 2 | Resa e area del chip | 1 | 3 min |
| 3 | Channel routing: densità contro vincoli | 2 | 4 min |
| 4 | α-power law | 3 | 4 min |
| 5 | Sottosoglia e leakage | 3 | 3 min |
| 6 | Resistenza equivalente, ritardo, FO4 | 4 | 3 min |
| 7 | Dal logical effort alla porta | 4–5 | 3 min |
| 8 | Cammino: dal ritardo al carico | 5 | 4 min |
| 9 | Filo e ripetitori | 8 | 4 min |
| 10 | Crosstalk e scaling | 8 | 3 min |
| 11 | Latch o flip-flop? | 6 | 4 min |
| 12 | Assegnamenti bloccanti e non bloccanti | 7 | 3 min |
| 13 | FSM: Moore e Mealy | 7 | 5 min |
| 14 | Setup, hold, skew, jitter, pipeline | 14 | 5 min |
| 15 | Skew nell'albero di clock | 13 | 4 min |
| 16 | Vero o falso, dodici affermazioni | tutte | 6 min |

---

# Parte 1 — Tracce

## Esercizio 1 — Quando conviene l'ASIC (Lezione 1)

Due modi di realizzare lo stesso sistema: **FPGA** con costi fissi $C_F=20\ \text{k€}$ e costo variabile $C_V=60\ €$/pezzo; **ASIC cell-based** con $C_F=2.4\ \text{M€}$ e $C_V=4\ €$/pezzo.

1. Calcola il costo per chip $C_1$ delle due soluzioni per $N=10^4$ e per $N=10^6$ pezzi.
2. ⇄ A quale volume $N^*$ le due soluzioni costano uguale? Sopra quel volume quale conviene e perché?
3. ⇄ Il volume previsto è $N=10^4$ e si vuole che l'ASIC non costi più della FPGA. Quanto deve valere al massimo il suo $C_F$, a parità di $C_V$? Che tecnica del corso ha costi fissi di quest'ordine?

## Esercizio 2 — Resa e area del chip (Lezione 1)

Un processo ha $D=0.5\ \text{cm}^{-2}$ difetti per unità di area, con resa $Y\approx e^{-AD}$ e costo di processo $C_{processo}\approx C_{wafer}\,\dfrac{A}{A_W}\,e^{AD}$.

1. Calcola la resa di un chip da $A=1\ \text{cm}^2$ e di uno da $A=2\ \text{cm}^2$.
2. Di quanto aumenta il costo di processo per chip raddoppiando l'area? Perché non è un fattore 2?
3. ⇄ Quale area massima garantisce una resa di almeno l'80 %? ⇄ Su un chip da $1.4\ \text{cm}^2$ si misura una resa del 50 %: quanto vale $D$, ed è un valore plausibile?

## Esercizio 3 — Channel routing: densità contro vincoli (Lezione 2)

Un canale ha 8 colonne. I terminali sono:

| Colonna | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| **sopra** | A | B | C | – | A | D | C | E |
| **sotto** | – | A | B | C | D | E | – | – |

1. Scrivi l'intervallo di ogni net e la **densità** massima del canale (quante tracce servono *almeno*).
2. Costruisci il grafo dei vincoli verticali e applica il left-edge: quante tracce servono davvero?
3. ⇄ Le net B (colonne 2–3) e D (colonne 5–6) hanno intervalli disgiunti: possono stare sulla stessa traccia? Giustifica.
4. ⇄ Si aggiunge una colonna 9 con la net E **sopra** e la net D **sotto**. Cosa succede al left-edge e come si risolve?

## Esercizio 4 — α-power law (Lezione 3)

NMOS da $45\ \text{nm}$: $V_T=0.36\ \text{V}$, $\alpha=1.16$, $D=0.5$; si trascura $\lambda$. Alimentazione $V_{DD}=1\ \text{V}$.

1. Calcola $V_{DS,sat}$ a $V_{GS}=1\ \text{V}$ e confrontala con $V_{GS}-V_T$. Cosa significa il risultato?
2. Calcola il rapporto $I_{sat}(V_{GS}=1\ \text{V})/I_{sat}(V_{GS}=0.7\ \text{V})$ con $\alpha=1.16$ e con il modello del primo ordine ($\alpha=2$).
3. ⇄ A $V_{GS}=1\ \text{V}$ il transistore da $W=450\ \text{nm}$ eroga $I_0$. Quale $W$ serve per $2.5\,I_0$ (stesso $L$)? ⇄ A $W$ fissata, quale $V_{GS}$ dimezza la corrente? Confronta con $\alpha=2$.

## Esercizio 5 — Sottosoglia e leakage (Lezione 3)

Un MOS ha $n=1.5$, $V_{th}=26\ \text{mV}$ a temperatura ambiente e $V_T=0.30\ \text{V}$.

1. Calcola la subthreshold slope $S$ e il rapporto $I_{D0}/I_{OFF}$.
2. ⇄ Con $V_T=0.35\ \text{V}$ si vuole $I_{D0}/I_{OFF}\ge10^4$: quanto deve valere al massimo $S$ e quanto $n$?
3. ⇄ Di quanto aumenta $I_{OFF}$ se la soglia viene abbassata di $100\ \text{mV}$ (stesso $S$)?
4. La temperatura sale da $300\ \text{K}$ a $360\ \text{K}$. Considerando **solo** la crescita di $V_{th}$ (soglia e $I_{D0}$ costanti), come cambia $I_{D0}/I_{OFF}$? Il valore reale sarà migliore o peggiore?

## Esercizio 6 — Resistenza equivalente, ritardo, FO4 (Lezione 4)

$V_{DD}=1.05\ \text{V}$; l'NMOS dell'invertitore 1× (larghezza $W_o$) ha $I_{sat,n}=75\ \mu\text{A}$; $C_{go}=0.3\ \text{fF}$.

1. Calcola $R_o$, il $t_{p0}=0.69\,R_oC_{go}$ e il **FO4** dell'invertitore 1×.
2. ⇄ Un invertitore 1× ha un carico incognito e si misura $t_{pHL}=20.7\ \text{ps}$. Quanto vale il carico, in fF e in $C_{go}$? Che taglia serve per dimezzare il ritardo?
3. Cosa succede al FO4 se tutti gli invertitori sono 3×? ⇄ Se per effetto della temperatura $I_{sat}$ cala del 10 %, di quanto cambia il FO4?

## Esercizio 7 — Dal logical effort alla porta (Lezioni 4 e 5)

Si usano porte 1× con $C_{go}=0.3\ \text{fF}$ e rapporto NMOS/PMOS pari a 2.

1. Dimensiona NOR2, NAND3 e AOI22 ($y=\overline{AB+CD}$) sul cammino peggiore e calcola $C_{in}$ e $g$ di ogni ingresso.
2. ⇄ Un ingresso di una porta 1× presenta $C_{in}=0.5\ \text{fF}$. Si può concludere che è una NOR2? Che informazione manca?
3. ⇄ Un ingresso della AOI22 non deve presentare più di $1.2\ \text{fF}$. Quale taglia massima è ammessa e quali sono le larghezze dei MOS?

## Esercizio 8 — Cammino: dal ritardo al carico (Lezione 5)

Il cammino è: invertitore 1× → NAND2 → invertitore → carico $C_L$. Si trascurano le capacità parassite e i fili; $t_{p0}=2.07\ \text{ps}$; si entra dall'ingresso della NAND2 con $g=4/3$.

1. ⇄ Con il dimensionamento ottimo il cammino ha ritardo $T=15\,t_{p0}$. Quanto vale $C_L$? Quali sono le taglie della NAND2 e dell'invertitore finale?
2. ⇄ Se invece $C_L=40\ \text{fF}$, quanto vale il ritardo ottimo in ps?
3. ⇄ Si vuole $T\le12\,t_{p0}$: quale carico massimo si può pilotare?

## Esercizio 9 — Filo e ripetitori (Lezione 8)

Un invertitore 8× ($R_d=1.25\ \text{k}\Omega$) pilota con un filo di $L=300\ \mu\text{m}$ un altro invertitore 8× ($C_L=2.4\ \text{fF}$). Per il filo $r=2\ \Omega/\mu\text{m}$ e $c=0.2\ \text{fF}/\mu\text{m}$. Eventuali ripetitori sono invertitori 8× uguali al driver.

1. Calcola $\tau$ senza ripetitori e il rapporto $a=\tfrac12R_TC_T/(R_dC_L)$. Il ripetitore conviene?
2. Calcola $K^*$ e $\tau(K)$ per $K=1,2,3,4$. Quanti ripetitori inserisci?
3. ⇄ Da quale lunghezza $L$ il primo ripetitore comincia a convenire? ⇄ Da quale $L$ conviene passare a $K=3$ tratti?

## Esercizio 10 — Crosstalk e scaling (Lezione 8)

1. Un nodo vittima **flottante** ha $C_Y=45\ \text{fF}$ e un'accoppiamento $C_{XY}=5\ \text{fF}$ con l'aggressore, che commuta di $\Delta V_X=1\ \text{V}$. Quanto vale $\Delta V_Y$? ⇄ Se il disturbo tollerato è $60\ \text{mV}$, quanto può valere al massimo $C_{XY}$?
2. Una linea pilotata ha $r=C_C/C_G=0.4$. Quali sono il ritardo minimo e massimo in funzione di $t_{p0}$? ⇄ Se il ritardo massimo non può superare $2\,t_{p0}$, quanto può valere al massimo $r$?
3. Scaling con fattore $x=1.4$ e interconnessioni globali allungate di $y=2$: quanto valgono $RC$ delle linee locali, intermedie e globali? ⇄ Se con $x=2$ il prodotto $RC$ globale è salito di un fattore 16, quanto vale $y$?

## Esercizio 11 — Latch o flip-flop? (Lezione 6)

I segnali $CK$ (periodo $10\ \text{ns}$, alto negli intervalli $[0,5)$, $[10,15)$, $[20,25)$) e $D$ (alto negli intervalli $[2,7)$ e $[9,17)$, basso altrove) pilotano un **D-latch trasparente a $CK=1$** e un **flip-flop attivo sul fronte di salita**. Si trascura il ritardo clock-to-q.

1. Dai i valori delle due uscite agli istanti $t=1,\ 4,\ 8,\ 12,\ 18,\ 22\ \text{ns}$.
2. ⇄ L'impulso basso di $D$ fra $7$ e $9\ \text{ns}$ si vede su qualche uscita? E se lo stesso impulso cadesse fra $12$ e $14\ \text{ns}$?
3. Un flip-flop master-slave a porte di trasmissione ha $t_i=15\ \text{ps}$ e $t_m=20\ \text{ps}$. Calcola $t_s$, $t_q$, $t_h$ e $t_s+t_q$. ⇄ Un altro ha $t_s=100\ \text{ps}$ e $t_q=60\ \text{ps}$: ricava $t_i$ e $t_m$.

## Esercizio 12 — Assegnamenti bloccanti e non bloccanti (Lezione 7)

```
always @(posedge clk) begin   // versione NB
  a <= d;  b <= a;  c <= b;
end
```
Tutte le variabili partono da 0. Prima di ciascuno dei cinque fronti di salita $d$ vale rispettivamente $1,0,1,1,0$.

1. Scrivi $a,b,c$ dopo ciascun fronte.
2. Cosa cambia se le tre istruzioni usano `=` (bloccante)? Quanti flip-flop si sintetizzano nei due casi?
3. ⇄ Con la versione `<=` si osserva $c=0,0,1,0,1$ dopo i fronti 1–5. Cosa si può dire di $d$ e cosa non si può dire?

## Esercizio 13 — FSM: Moore e Mealy (Lezione 7)

Un riconoscitore di sequenza ha un ingresso $x$ e un'uscita $z$, con $z=1$ quando gli ultimi tre bit sono $101$ (le occorrenze possono sovrapporsi). Ingresso, un bit per ciclo di clock: $x=1,0,1,0,1,1,0,1,0,1$.

1. Disegna gli stati della versione **Moore** e di quella **Mealy**. Quanti flip-flop servono con codifica binaria e con one-hot?
2. ⇄ Calcola $z$ ciclo per ciclo nelle due versioni.
3. ⇄ Una FSM dà $z=1$ nello stesso ciclo in cui arriva l'ultimo $1$ di $101$. È una Moore o una Mealy? Cosa comporta per latenza e glitch?
4. ⇄ Un registro di stato one-hot ha 5 flip-flop: quanti stati validi e non validi ha? Quanti flip-flop servono per 5 stati in binario e quanti codici restano inutilizzati?

## Esercizio 14 — Setup, hold, skew, jitter, pipeline (Lezione 14)

Registri con $t_q=40\ \text{ps}$, $t_s=30\ \text{ps}$, $t_h=25\ \text{ps}$; logica con $t_{c,max}=420\ \text{ps}$ e $t_{c,min}=15\ \text{ps}$.

1. Senza skew né jitter: periodo minimo e frequenza massima; il vincolo di hold è rispettato?
2. Con skew $\Delta=15\ \text{ps}$ e jitter $T_J=5\ \text{ps}$ (nel verso sfavorevole a ciascun vincolo): nuovo periodo minimo e verifica dell'hold.
3. ⇄ Senza jitter, quale skew massimo tollera l'hold? Con $T_J=5\ \text{ps}$?
4. ⇄ Si vuole $f=2.2\ \text{GHz}$ con $\Delta=15\ \text{ps}$ e $T_J=5\ \text{ps}$: quale $t_{c,max}$ massimo è ammesso?
5. Si spezza la logica da 420 ps in tre stadi bilanciati con due registri. ⇄ Quanti stadi servono per $T\le250\ \text{ps}$? Qual è il costo del pipelining?

## Esercizio 15 — Skew nell'albero di clock (Lezione 13)

Inverter di riferimento: $t_o=1.8\ \text{ps}$, $C_{go}=0.36\ \text{fF}$; ogni stadio ha ritardo $t_o\,C_{carico}/C_{ingresso}$ e le resistenze dei fili sono trascurate. Dal punto $P$ partono due rami, ognuno con un solo inverter: il ramo 1 ha un inverter **10X** con carico $140\ \text{fF}$ (flip-flop più filo); il ramo 2 un inverter **8X** con carico $130\ \text{fF}$.

1. Calcola il ritardo dei due rami e lo skew.
2. ⇄ Quale taglia dovrebbe avere l'inverter del ramo 2 per skew nullo? Quanto vale lo skew con la taglia intera più vicina (9X e 10X)?
3. Skew da fili: $\Delta=0.69\,[C_{Lb}R''+C''R''/2-C_{La}R'-C'R'/2]$ con $R'=100\ \Omega$, $C'=8\ \text{fF}$, $C_{La}=128\ \text{fF}$, $C_{Lb}=256\ \text{fF}$, $C''=90\ \text{fF}$. Calcola $\Delta$ con $R''=45\ \Omega$. ⇄ Quale $R''$ lo annulla?

## Esercizio 16 — Vero o falso (tutte le lezioni)

Dì se le affermazioni sono vere o false e motiva in una riga.

1. Una FPGA ha costi variabili più bassi di un ASIC cell-based.
2. Se le specifiche non sono rispettate, risalire al livello RTL costa più sforzo ma può dare più miglioramento che risalire al layout.
3. Il wireload model dà la stessa capacità a due net con fan-out 1, anche se una è molto più lunga dell'altra.
4. Con $\alpha<2$ raddoppiare $V_{GS}-V_T$ moltiplica la corrente per meno di 4.
5. Il FO4 di un invertitore dipende dalla larghezza $W_o$ scelta.
6. Il logical effort $g$ di un ingresso dipende dalla taglia della porta.
7. In un master-slave a porte di trasmissione $t_h=0$, e il ritardo complessivo del registro è $t_s+t_q$.
8. Nel latch SRAM, per scrivere, il PMOS di pull-up deve essere debole rispetto alla serie degli NMOS.
9. Un `always @*` con un `if` senza `else` descrive logica puramente combinatoria.
10. Una FSM di Mealy ha meno stati ma è meno robusta ai glitch di una di Moore.
11. Nella distribuzione a griglia lo skew sistematico è basso, ma si paga un livello di metal e molta potenza.
12. Il vincolo di hold dipende dal periodo del clock e si recupera rallentando il clock.

---

# Parte 2 — Soluzioni

## Soluzione 1 — Quando conviene l'ASIC

> 📄 Fonte: $C_1=C_F/N+C_V$ → [[Lez001-introduzione.pdf#page=27]]; confronto di tecniche e volumi → [[Lez001-introduzione.pdf#page=62]].

### Punto 1 — costo per chip
$$
\begin{aligned}
C_{1,FPGA}(10^4)&=\frac{20\,000}{10^4}+60=2+60=62\ € && \text{costi fissi poco ripartiti}\\
C_{1,ASIC}(10^4)&=\frac{2.4\cdot10^6}{10^4}+4=240+4=244\ €\\
C_{1,FPGA}(10^6)&=0.02+60=60.02\ €, & C_{1,ASIC}(10^6)&=2.4+4=6.40\ €
\end{aligned}
$$
A $10^4$ pezzi vince la FPGA (62 € contro 244 €), a $10^6$ vince l'ASIC (6.4 € contro 60 €).

### Punto 2 — volume di pareggio ⇄
$$
\begin{aligned}
\frac{C_{F,F}}{N^*}+C_{V,F}&=\frac{C_{F,A}}{N^*}+C_{V,A} && \text{uguaglio i due costi per chip}\\
C_{V,F}-C_{V,A}&=\frac{C_{F,A}-C_{F,F}}{N^*} && \text{porto i fissi a destra}\\
N^*&=\frac{2.4\cdot10^6-2\cdot10^4}{60-4}=\frac{2.38\cdot10^6}{56}=42\,500\ \text{pezzi}
\end{aligned}
$$
Sopra $42\,500$ pezzi conviene l'ASIC: il suo $C_V$ è più basso e i costi fissi si ripartiscono su molti chip; sotto conviene la FPGA, che ha costi fissi bassi.

### Punto 3 — costo fisso massimo dell'ASIC ⇄
Dallo stesso pareggio a $N=10^4$ (tutto in €):
$$C_{F,A}^{max}=C_{F,F}+N\,(C_{V,F}-C_{V,A})=20\,000+10^4\cdot56=580\,000\ €$$
Con $C_F=580\ \text{k€}$ si ha $580\,000/10^4+4=62\ €$, uguale alla FPGA ✓. Sono costi fissi **quattro volte più bassi** di quelli dell'ASIC cell-based: è l'ordine di grandezza di uno **structured ASIC**, che paga solo le maschere dei pochi livelli di metal → [[Lez001-introduzione.pdf#page=59]].

**Sanity check:** $N^*=42\,500$ è maggiore di $10^4$, coerente con il fatto che a $10^4$ pezzi la FPGA vince.

## Soluzione 2 — Resa e area del chip

> 📄 Fonte: $Y\approx e^{-AD}$ → [[Lez001-introduzione.pdf#page=35]]; $C_{processo}\approx C_{wafer}(A/A_W)e^{AD}$ → [[Lez001-introduzione.pdf#page=37]].

### Punto 1 — resa
$$Y(1\ \text{cm}^2)=e^{-0.5\cdot1}=0.607,\qquad Y(2\ \text{cm}^2)=e^{-0.5\cdot2}=e^{-1}=0.368$$
$A\,D$ è il numero medio di difetti per chip: 0.5 e 1.

### Punto 2 — costo di processo
$$
\frac{C(2)}{C(1)}=\frac{2\,e^{0.5\cdot2}}{1\cdot e^{0.5\cdot1}}=2\,e^{0.5}=2\cdot1.649=3.30
$$
Il costo **non** raddoppia ma sale di $3.3$ volte: l'area compare **due volte**, nel fattore $A$ (un chip grande ne fa stare meno sul wafer) e nell'esponenziale $e^{AD}$ (più probabilità di contenere un difetto).

### Punto 3 — le due domande inverse ⇄
$$
\begin{aligned}
e^{-AD}&\ge0.8 \;\Rightarrow\; A\le\frac{-\ln0.8}{D}=\frac{0.223}{0.5}=0.446\ \text{cm}^2 && \text{area massima}\\
e^{-1.4\,D}&=0.5 \;\Rightarrow\; D=\frac{\ln2}{1.4}=\frac{0.693}{1.4}=0.495\ \text{cm}^{-2} && \text{difettosità misurata}
\end{aligned}
$$
$0.495\ \text{cm}^{-2}$ rientra nell'intervallo tipico $0.3$–$1.0\ \text{cm}^{-2}$ di [[Lez001-introduzione.pdf#page=35]]: plausibile.

**Ipotesi:** $Y\approx e^{-AD}$ è una prima approssimazione; $n_C\approx A_W/A$ trascura i chip persi sul bordo del wafer.

## Soluzione 3 — Channel routing: densità contro vincoli

> 📄 Fonte: intervalli, grafo dei vincoli verticali e left-edge → [[Lez002-TecnicheDiProgetto.pdf#page=46]]–[[Lez002-TecnicheDiProgetto.pdf#page=57]]; dogleg → [[Lez002-TecnicheDiProgetto.pdf#page=58]], [[Lez002-TecnicheDiProgetto.pdf#page=59]].

### Punto 1 — intervalli e densità
Una net occupa le colonne dal suo pin più a sinistra a quello più a destra:

| Net | A | B | C | D | E |
|---|---|---|---|---|---|
| Pin (colonne) | 1, 2, 5 | 2, 3 | 3, 4, 7 | 5, 6 | 6, 8 |
| Intervallo | 1–5 | 2–3 | 3–7 | 5–6 | 6–8 |

Numero di intervalli che coprono ogni colonna: $1,2,3,2,3,3,2,1$. La **densità** è $3$ (colonne 3, 5 e 6): servono **almeno 3 tracce**, perché tre fili sovrapposti non possono condividere una traccia.

### Punto 2 — grafo dei vincoli e left-edge
Una colonna con la net $X$ sopra e la net $Y$ sotto impone $X\to Y$ ($X$ su una traccia più alta):
- colonna 2: B sopra, A sotto, quindi **B → A**;
- colonna 3: C sopra, B sotto, quindi **C → B**;
- colonna 5: A sopra, D sotto, quindi **A → D**;
- colonna 6: D sopra, E sotto, quindi **D → E**.

Le colonne 1, 4, 7, 8 hanno un solo pin e non danno vincoli. Il grafo è la catena $C\to B\to A\to D\to E$. Il left-edge riempie le tracce dall'alto, ogni volta con le net senza archi entranti:
- traccia 1: solo **C** è libera;
- traccia 2: tolta C, si libera **B**;
- traccia 3: **A**; traccia 4: **D**; traccia 5: **E**.

Servono **5 tracce**, più della densità (3): le net sono in catena e nessuna coppia consecutiva può dividere una traccia.

### Punto 3 — B e D sulla stessa traccia? ⇄
**No.** I loro intervalli (2–3 e 5–6) sono disgiunti, ma il vincolo è **transitivo**: da $B\to A$ e $A\to D$ segue che $B$ sta sopra $A$ e $A$ sopra $D$, quindi $B$ è sopra $D$ di almeno due tracce. L'assenza di sovrapposizione è condizione **necessaria** per dividere una traccia, non sufficiente.

### Punto 4 — colonna 9 con E sopra e D sotto ⇄
Si aggiunge l'arco **E → D**, ma c'è già **D → E** (colonna 6): il grafo ha il **ciclo** $D\to E\to D$. Il left-edge con una sola traccia per net fallisce, perché D dovrebbe stare sopra *e* sotto E. Si risolve con il **dogleg**: una delle due net (per esempio D) usa **due tracce**, collegate da un tratto verticale in una colonna libera; così D sta sopra E nella parte sinistra e sotto E nella colonna 9.

**Ipotesi:** solo due layer di metal, un tratto verticale per pin, nessun altro vincolo di regole di progetto.

## Soluzione 4 — α-power law

> 📄 Fonte: $I_{sat}=B(V_{GS}-V_T)^\alpha(1+\lambda V_{DS})$ e $V_{DS,sat}=D(V_{GS}-V_T)^{\alpha/2}$ → [[Lez003-MOS.pdf#page=26]]; parametri del fit a 45 nm → [[Lez003-MOS.pdf#page=27]]; $B\propto W$ → [[Lez003-MOS.pdf#page=28]].

### Punto 1 — $V_{DS,sat}$
$$
\begin{aligned}
V_{GS}-V_T&=1-0.36=0.64\ \text{V}\\
V_{DS,sat}&=D\,(V_{GS}-V_T)^{\alpha/2}=0.5\cdot0.64^{0.58}=0.5\cdot0.772=0.386\ \text{V} && 0.64^{0.58}=e^{0.58\ln0.64}
\end{aligned}
$$
$0.386\ \text{V}<0.64\ \text{V}$: il MOS entra in **saturazione prima** di $V_{GS}-V_T$ (saturazione anticipata, saturazione della velocità). Con il primo ordine ($\alpha=2$, $D=1$) sarebbe $V_{DS,sat}=0.64\ \text{V}$.

### Punto 2 — rapporto di correnti
$$
\begin{aligned}
\frac{I_{sat}(1)}{I_{sat}(0.7)}&=\left(\frac{1-0.36}{0.7-0.36}\right)^{\alpha}=\left(\frac{0.64}{0.34}\right)^{\alpha}=1.882^{\alpha} && B\text{ e } \lambda\text{ si semplificano}\\
\alpha=1.16:&\quad1.882^{1.16}=2.08, \qquad\alpha=2:\quad1.882^{2}=3.54
\end{aligned}
$$
Con $\alpha<2$ la corrente cresce **meno** con la tensione di gate (mobilità che cala, velocità saturata): il primo ordine sovrastima il guadagno di corrente.

### Punto 3 — domande inverse ⇄
**Larghezza.** $B\propto W/L$ con $L$ minima uguale per tutti, quindi $I\propto W$:
$$W=2.5\cdot450\ \text{nm}=1125\ \text{nm}$$
**Tensione per dimezzare la corrente.** Si impone $\left(\dfrac{V_{GS}-V_T}{0.64}\right)^\alpha=\dfrac12$:
$$
\begin{aligned}
V_{GS}-V_T&=0.64\cdot0.5^{1/\alpha}\\
\alpha=1.16:&\quad0.64\cdot0.5^{0.862}=0.64\cdot0.550=0.352\ \text{V}\ \Rightarrow\ V_{GS}=0.712\ \text{V}\\
\alpha=2:&\quad0.64\cdot0.5^{0.5}=0.64\cdot0.707=0.453\ \text{V}\ \Rightarrow\ V_{GS}=0.813\ \text{V}
\end{aligned}
$$
Per dimezzare la corrente con $\alpha=1.16$ bisogna scendere di $288\ \text{mV}$ (contro $187\ \text{mV}$ del primo ordine): la corrente è meno sensibile a $V_{GS}$.

**Ipotesi:** $\lambda$ trascurato (il fattore $1+\lambda V_{DS}$ si semplifica nei rapporti); $V_{DD}=1\ \text{V}$ è un dato mio.

## Soluzione 5 — Sottosoglia e leakage

> 📄 Fonte: $S=nV_{th}\ln10$ → [[Lez003-MOS.pdf#page=43]]; $I_{D0}/I_{OFF}=10^{V_T/S}$ → [[Lez003-MOS.pdf#page=45]]; $I_{OFF}$ e temperatura → [[Lez003-MOS.pdf#page=47]].

### Punto 1
$$
\begin{aligned}
S&=nV_{th}\ln10=1.5\cdot26\ \text{mV}\cdot2.303=89.8\ \text{mV}\approx90\ \text{mV} && (60\,n\ \text{mV})\\
\frac{I_{D0}}{I_{OFF}}&=10^{V_T/S}=10^{0.30/0.0898}=10^{3.34}\approx2.2\cdot10^{3}
\end{aligned}
$$

### Punto 2 — ⇄
$$
\begin{aligned}
10^{V_T/S}&\ge10^4\;\Rightarrow\;\frac{V_T}{S}\ge4\;\Rightarrow\;S\le\frac{0.35\ \text{V}}{4}=87.5\ \text{mV}\\
n&=\frac{S}{V_{th}\ln10}\le\frac{87.5}{26\cdot2.303}=1.46
\end{aligned}
$$
Serve un processo con $n\le1.46$, migliore di quello standard ($n\approx1.7$).

### Punto 3 — ⇄
$I_{OFF}=I_{D0}\,10^{-V_T/S}$ cresce di
$$10^{\Delta V_T/S}=10^{0.1/0.0898}=10^{1.11}\approx13$$
Abbassare la soglia di $100\ \text{mV}$ moltiplica il leakage per $\approx13$ (circa $\times10$ per ogni $S$ di soglia persa).

### Punto 4
$V_{th}\propto T$: da $300$ a $360\ \text{K}$ è $\times1.2$, quindi $V_{th}=31.2\ \text{mV}$ e $S=107.8\ \text{mV}$:
$$\frac{I_{D0}}{I_{OFF}}=10^{0.30/0.1078}=10^{2.78}\approx6.1\cdot10^2\quad(\text{da }2.2\cdot10^3:\ \div3.6)$$
Il valore reale è **peggiore**: la soglia $V_T$ cala con la temperatura e fa crescere ancora $I_{OFF}$ ([[Lez003-MOS.pdf#page=47]]).

## Soluzione 6 — Resistenza equivalente, ritardo, FO4

> 📄 Fonte: $R=V_{DD}/(1.4\,I_{sat})$ → [[Lez004-Richiami CMOS.pdf#page=10]]; $t_p=0.69\,RC$ → [[Lez004-Richiami CMOS.pdf#page=9]]; FO4 → [[Lez004-Richiami CMOS.pdf#page=18]], [[Lez004-Richiami CMOS.pdf#page=19]].

### Punto 1
$$
\begin{aligned}
R_o&=\frac{V_{DD}}{1.4\,I_{sat,n}}=\frac{1.05\ \text{V}}{1.4\cdot75\ \mu\text{A}}=\frac{1.05}{105\cdot10^{-6}}=10\ \text{k}\Omega\\
t_{p0}&=0.69\,R_oC_{go}=0.69\cdot10\ \text{k}\Omega\cdot0.3\ \text{fF}=2.07\ \text{ps} && 1\ \text{k}\Omega\cdot1\ \text{fF}=1\ \text{ps}\\
FO4&=0.69\,R_o\cdot4C_{go}=4\,t_{p0}=8.28\ \text{ps}
\end{aligned}
$$

### Punto 2 — ⇄
$$
\begin{aligned}
C&=\frac{t_{pHL}}{0.69\,R_o}=\frac{20.7\ \text{ps}}{0.69\cdot10\ \text{k}\Omega}=3.0\ \text{fF}=10\,C_{go}\\
R_o/k&=5\ \text{k}\Omega\;\Rightarrow\;k=2 && \text{dimezzare il ritardo a } C \text{ fisso: } R \text{ dimezzata}
\end{aligned}
$$
Raddoppiare la taglia dimezza $R$ ma **raddoppia la capacità d'ingresso** vista dallo stadio a monte: il guadagno è per la porta, non per il cammino.

### Punto 3
Con invertitori 3× ognuno ha $R_o/3$ e pilota quattro invertitori 3× ($4\cdot3C_{go}$):
$$FO4=0.69\cdot\frac{R_o}{3}\cdot12\,C_{go}=0.69\,R_o\cdot4C_{go}=8.28\ \text{ps}$$
Il FO4 **non dipende da $W_o$** (né dalla taglia): $R$ scala come $1/k$ e $C$ come $k$. ⇄ Con $I_{sat}\to0.9\,I_{sat}$ si ha $R_o\to R_o/0.9=11.1\ \text{k}\Omega$ e $FO4=8.28/0.9=9.2\ \text{ps}$ ($+11\,\%$): il FO4 dipende dalla tecnologia e dalle condizioni ([[Lez003-MOS.pdf#page=33]]).

## Soluzione 7 — Dal logical effort alla porta

> 📄 Fonte: dimensionamento sul cammino in serie più lungo → [[Lez004-Richiami CMOS.pdf#page=25]]; $g=C_{in}/C_{go}$ → [[Lez005-effort.pdf#page=7]]; tabella dei $g$ → [[Lez005-effort.pdf#page=8]].

### Punto 1 — tre porte
$C_{go}=3\,C_0=0.3\ \text{fF}$; la capacità d'ingresso si ottiene sommando i MOS pilotati dall'ingresso (in unità di $W_o$ per $C_0=0.1\ \text{fF}$):

| Porta | NMOS | PMOS | $C_{in}$ | $g$ |
|---|---|---|---|---|
| NOR2 | 2 in parallelo, $W_o$ | 2 in serie: $2\cdot2W_o=4W_o$ | $(1+4)\,C_0=0.5\ \text{fF}$ | $5/3$ |
| NAND3 | 3 in serie: $3W_o$ | 3 in parallelo, $2W_o$ | $(3+2)\,C_0=0.5\ \text{fF}$ | $5/3$ |
| AOI22 | due serie da 2: $2W_o$ | $(A\parallel B)$ in serie con $(C\parallel D)$: cammino da 2, $4W_o$ | $(2+4)\,C_0=0.6\ \text{fF}$ | $2$ |

### Punto 2 — ⇄
**No.** $g=0.5/0.3=5/3$ è quello di una NOR2, ma anche di un ingresso di una **NAND3** (tabella del corso). $g$ descrive la rete vista da quell'ingresso, non identifica la porta: serve almeno il **numero di ingressi** o la funzione (con 2 ingressi: NOR2; con 3 ingressi: NAND3).

### Punto 3 — ⇄
$$C_{in}=k\,g\,C_{go}=k\cdot2\cdot0.3\ \text{fF}=0.6\,k\ \text{fF}\le1.2\ \text{fF}\;\Rightarrow\;k\le2$$
Taglia massima **2×**: NMOS $4W_o$ e PMOS $8W_o$ (le larghezze della 1× moltiplicate per 2).

## Soluzione 8 — Cammino: dal ritardo al carico

> 📄 Fonte: $F=GH$ → [[Lez005-effort.pdf#page=22]]; $f_{opt}=F^{1/N}$ e $T=N\,F^{1/N}t_{p0}$ → [[Lez005-effort.pdf#page=24]], [[Lez005-effort.pdf#page=25]]; $h=f/g$ → [[Lez005-effort.pdf#page=7]].

### Punto 1 — ⇄
$N=3$, $G=1\cdot\frac43\cdot1=\frac43$.
$$
\begin{aligned}
T&=N\,f\,t_{p0}=15\,t_{p0}\;\Rightarrow\;f=5\\
F&=f^N=5^3=125\\
H&=\frac{F}{G}=\frac{125}{4/3}=93.75\;\Rightarrow\;C_L=H\,C_{in,1}=93.75\cdot0.3=28.1\ \text{fF}
\end{aligned}
$$
Taglie, da $h=f/g$ e $C_{in}$ dello stadio successivo $=h\cdot C_{in}$ dello stadio:
$$
\begin{aligned}
h_1&=\frac51=5\;\Rightarrow\;C_{in,NAND}=5\,C_{go}=1.5\ \text{fF}\;\Rightarrow\;\text{taglia }\frac{5}{4/3}=3.75\times\\
h_2&=\frac{5}{4/3}=3.75\;\Rightarrow\;C_{in,inv}=3.75\cdot5\,C_{go}=18.75\,C_{go}\;\Rightarrow\;\text{taglia }18.75\times\\
h_3&=5\;\Rightarrow\;C_L=5\cdot18.75\,C_{go}=93.75\,C_{go}=28.1\ \text{fF}\ \checkmark
\end{aligned}
$$

### Punto 2 — ⇄
$$
\begin{aligned}
H&=\frac{40}{0.3}=133.3,\quad F=G\,H=\frac43\cdot133.3=177.8\\
f&=177.8^{1/3}=5.62,\quad T=3\cdot5.62\cdot2.07\ \text{ps}=16.87\cdot2.07=34.9\ \text{ps}
\end{aligned}
$$

### Punto 3 — ⇄
$$
\begin{aligned}
T\le12\,t_{p0}&\Rightarrow f\le4\Rightarrow F\le64\\
H&\le\frac{64}{4/3}=48\;\Rightarrow\;C_L\le48\cdot0.3=14.4\ \text{fF}
\end{aligned}
$$

**Sanity check:** il ritardo cresce come $F^{1/3}$: $C_L$ da $14.4$ a $28.1$ a $40\ \text{fF}$ porta $f$ da $4$ a $5$ a $5.62$.
**Ipotesi:** capacità parassite e fili trascurati; $g=4/3$ per l'ingresso della NAND2 usato.

## Soluzione 9 — Filo e ripetitori

> 📄 Fonte: $\tau_{eq}$ del filo fra due porte → [[Lez008-interconnessioni.pdf#page=33]]; condizione $\tfrac12R_TC_T>2R_dC_L$ → [[Lez008-interconnessioni.pdf#page=57]]; $\tau(K)$ e $K^*$ → [[Lez008-interconnessioni.pdf#page=58]], [[Lez008-interconnessioni.pdf#page=59]].

### Punto 1 — senza ripetitori
$$
\begin{aligned}
R_T&=2\cdot300=600\ \Omega,\quad C_T=0.2\cdot300=60\ \text{fF},\quad R_dC_L=1.25\ \text{k}\Omega\cdot2.4\ \text{fF}=3\ \text{ps}\\
\tau&=R_dC_L+R_dC_T+R_TC_L+\tfrac12R_TC_T=3+75+1.44+18=97.44\ \text{ps}\\
a&=\frac{\tfrac12R_TC_T}{R_dC_L}=\frac{18}{3}=6>2\quad\Rightarrow\ \text{il ripetitore conviene}
\end{aligned}
$$

### Punto 2 — numero di ripetitori
$K^*=\sqrt{R_TC_T/(2R_dC_L)}=\sqrt{36/6}=2.45$. Con $\tau(K)=R_dC_T+R_TC_L+K\,R_dC_L+\tfrac{R_TC_T}{2K}=76.44+3K+\tfrac{18}{K}$ ps:

| $K$ | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| $\tau$ [ps] | 97.44 | **91.44** | **91.44** | 92.94 |

$\tau(2)=\tau(3)$: succede perché $a=6=K(K+1)$ per $K=2$, la soglia esatta di [[Lez008-interconnessioni.pdf#page=57]]. Si sceglie $K=2$, cioè **un solo ripetitore**: stesso ritardo con meno area e potenza. Il ritardo scende del 6 %.

### Punto 3 — soglie in lunghezza ⇄
$\tfrac12R_TC_T=\tfrac12\,r\,c\,L^2=\tfrac12\cdot0.4\ \text{fs}/\mu\text{m}^2\cdot L^2=0.2\,L^2$ fs (con $r\,c=2\ \Omega/\mu\text{m}\cdot0.2\ \text{fF}/\mu\text{m}=0.4\ \text{fs}/\mu\text{m}^2$):
$$
\begin{aligned}
a>2&\;\Rightarrow\;0.2\,L^2>2\cdot3000\ \text{fs}\;\Rightarrow\;L>\sqrt{30\,000}=173\ \mu\text{m}\\
a>K(K+1)=6&\;\Rightarrow\;0.2\,L^2>6\cdot3000\ \text{fs}\;\Rightarrow\;L>\sqrt{90\,000}=300\ \mu\text{m}
\end{aligned}
$$
Il primo ripetitore conviene oltre $173\ \mu\text{m}$; il passaggio a 3 tratti conviene **oltre $300\ \mu\text{m}$**: a $L=300\ \mu\text{m}$ siamo esattamente sul pareggio, ritrovato nel punto 2.

**Ipotesi:** ripetitori uguali al driver; linea distribuita singola; $R_d$ costante.

## Soluzione 10 — Crosstalk e scaling

> 📄 Fonte: partitore capacitivo della vittima flottante → [[Lez008-interconnessioni.pdf#page=66]]; fattore di ritardo $1+k\,r$ → [[Lez008-interconnessioni.pdf#page=77]]; tabella di scaling → [[Lez008-interconnessioni.pdf#page=83]].

### Punto 1 — vittima flottante
$$\Delta V_Y=\frac{C_{XY}}{C_Y+C_{XY}}\,\Delta V_X=\frac{5}{45+5}\cdot1\ \text{V}=0.10\ \text{V}$$
⇄ Per $\Delta V_Y\le60\ \text{mV}$:
$$\frac{C_{XY}}{45+C_{XY}}\le0.06\;\Rightarrow\;C_{XY}\le\frac{0.06}{0.94}\cdot45=2.87\ \text{fF}$$
L'effetto sulla vittima flottante è **irreversibile**: per questo le logiche dinamiche si evitano nelle celle standard.

### Punto 2 — ritardo con vicine
$t_p=t_{p0}\,(1+k\,r)$ con $0\le k\le4$:
$$t_{p,min}=t_{p0},\qquad t_{p,max}=t_{p0}(1+4\cdot0.4)=2.6\,t_{p0}$$
⇄ $1+4r\le2\Rightarrow r\le0.25$. Il caso peggiore è quello con **entrambe** le vicine in verso opposto, perché $C_C$ conta due volte per ciascuna.

### Punto 3 — scaling
Con $x=1.4$, $y=2$ ($RC$ relativo alla situazione non scalata):
$$RC_{loc}=1,\qquad RC_{int}=x^2=1.96,\qquad RC_{glob}=x^2y^2=1.96\cdot4=7.84$$
⇄ $x^2y^2=16$ con $x=2$: $4\,y^2=16\Rightarrow y=2$. Lo scaling accelera le porte ma rallenta i fili globali: è il motivo di rame, low-k e scaling selettivo ([[Lez008-interconnessioni.pdf#page=84]]).

## Soluzione 11 — Latch o flip-flop?

> 📄 Fonte: latch (livello) e flip-flop (fronte) → [[Lez006-latch-registri.pdf#page=8]], [[Lez006-latch-registri.pdf#page=10]]; $t_s=3t_i+t_m$, $t_q=t_i+t_m$, $t_h=0$ → [[Lez006-latch-registri.pdf#page=18]]–[[Lez006-latch-registri.pdf#page=21]].

### Punto 1 — le due uscite
Latch: segue $D$ quando $CK=1$, mantiene quando $CK=0$. Flip-flop: campiona $D$ ai fronti di salita ($t=0,10,20$: $D=0,1,0$).

| $t$ (ns) | $CK$ | $D$ | $Q_{latch}$ | $Q_{FF}$ |
|---|---|---|---|---|
| 1 | 1 | 0 | 0 (segue) | 0 |
| 4 | 1 | 1 | 1 (segue) | 0 |
| 8 | 0 | 0 | 1 (memorizza) | 0 |
| 12 | 1 | 1 | 1 (segue) | 1 (campionato a 10) |
| 18 | 0 | 0 | 1 (memorizza) | 1 |
| 22 | 1 | 0 | 0 (segue) | 0 (campionato a 20) |

### Punto 2 — l'impulso basso di $D$ ⇄
Fra $7$ e $9\ \text{ns}$ $CK=0$: il latch memorizza e il flip-flop non campiona, quindi **nessuna uscita lo vede**. Fra $12$ e $14\ \text{ns}$ $CK=1$: il latch è trasparente e **lo propaga su $Q$**, il flip-flop (campiona solo a $10$ e $20$) no. È la differenza fra sensibilità al livello e al fronte.

### Punto 3 — master-slave
$$
\begin{aligned}
t_s&=3t_i+t_m=3\cdot15+20=65\ \text{ps}, & t_q&=t_i+t_m=15+20=35\ \text{ps}\\
t_h&=0, & t_s+t_q&=100\ \text{ps}
\end{aligned}
$$
⇄ Dal secondo registro:
$$
\begin{aligned}
t_s-t_q&=(3t_i+t_m)-(t_i+t_m)=2t_i=40\ \text{ps}\;\Rightarrow\;t_i=20\ \text{ps}\\
t_m&=t_q-t_i=60-20=40\ \text{ps}
\end{aligned}
$$
Verifica: $t_s=3\cdot20+40=100\ \text{ps}$ ✓. Poiché $t_q>t_h=0$, due registri in cascata (registro a scorrimento) funzionano senza problemi di hold.

## Soluzione 12 — Assegnamenti bloccanti e non bloccanti

> 📄 Fonte: `=` contro `<=`, registro a scorrimento → [[Lez007_Verilog02.pdf#page=19]]–[[Lez007_Verilog02.pdf#page=25]]; le quattro code di eventi → [[Lez007_Verilog02.pdf#page=26]].

### Punto 1 — versione `<=`
Con `<=` i tre lati destri vengono letti **prima** degli aggiornamenti, quindi ad ogni fronte $a\leftarrow d$, $b\leftarrow a$ (vecchio), $c\leftarrow b$ (vecchio):

| Dopo il fronte | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| $d$ prima del fronte | 1 | 0 | 1 | 1 | 0 |
| $a$ | 1 | 0 | 1 | 1 | 0 |
| $b$ | 0 | 1 | 0 | 1 | 1 |
| $c$ | 0 | 0 | 1 | 0 | 1 |

Sono **tre flip-flop in cascata**: $c$ è $d$ ritardato di tre cicli ($c_k=d_{k-2}$ perché $c$ campiona $b$ che ha $a$ che ha $d$: il primo valore di $d$ arriva in $c$ dopo il fronte 3).

### Punto 2 — versione `=`
Con `=` ogni istruzione vede il valore **appena aggiornato**: $a=d$, poi $b=a=d$, poi $c=b=d$.

| Dopo il fronte | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| $a=b=c$ | 1 | 0 | 1 | 1 | 0 |

Si sintetizza **un solo flip-flop** (su $c$; $a$ e $b$ sono semplici fili con lo stesso valore). Per descrivere circuiti si usa sempre `<=`.

### Punto 3 — ⇄
Con `<=` e tre stadi: $c_3=d_1=1$, $c_4=d_2=0$, $c_5=d_3=1$. Quindi si ricava **$d_1=1,\ d_2=0,\ d_3=1$**. I valori $c_1=c_2=0$ vengono dallo stato iniziale ($a=b=c=0$), quindi **non dicono nulla** su $d$; $d_4$ e $d_5$ **non sono determinabili** dalle prime cinque osservazioni di $c$ (compariranno in $c_6,c_7$).

**Ipotesi:** stato iniziale a zero; ingresso stabile al momento del fronte (niente race).

## Soluzione 13 — FSM: Moore e Mealy

> 📄 Fonte: Moore e Mealy, grafo e tabella → [[Lez007_Verilog05.pdf#page=4]]–[[Lez007_Verilog05.pdf#page=7]]; confronto → [[Lez007_Verilog05.pdf#page=8]], [[Lez007_Verilog05.pdf#page=9]]; codifiche → [[Lez007_Verilog05.pdf#page=15]], [[Lez007_Verilog05.pdf#page=16]].

### Punto 1 — gli stati
Lo stato ricorda il **suffisso utile** dei bit già visti.

**Moore** (4 stati, uscita nello stato):

| Stato | Significato | $z$ | con $x=0$ | con $x=1$ |
|---|---|---|---|---|
| S0 | nessun suffisso utile | 0 | S0 | S1 |
| S1 | visto «1» | 0 | S2 | S1 |
| S2 | visto «10» | 0 | S0 | S3 |
| S3 | visto «101» | **1** | S2 | S1 |

**Mealy** (3 stati, uscita sull'arco): come S0, S1, S2 della Moore, ma da S2 con $x=1$ si va in S1 con $z=1$ (S3 non serve).

Flip-flop: binaria $\lceil\log_2S\rceil$, one-hot $S$:

| | Moore | Mealy |
|---|---|---|
| Stati | 4 | 3 |
| FF binaria | 2 | 2 (un codice inutilizzato) |
| FF one-hot | 4 | 3 |

### Punto 2 — le uscite ⇄
Ciclo per ciclo (Mealy: $z$ dipende da stato **e** ingresso nello stesso ciclo; Moore: $z$ dipende dallo stato presente, che riflette i bit già campionati):

| Ciclo | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| $x$ | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 1 | 0 | 1 |
| Stato Mealy | S0 | S1 | S2 | S1 | S2 | S1 | S1 | S2 | S1 | S2 |
| $z$ Mealy | 0 | 0 | **1** | 0 | **1** | 0 | 0 | **1** | 0 | **1** |
| Stato Moore | S0 | S1 | S2 | S3 | S2 | S3 | S1 | S2 | S3 | S2 |
| $z$ Moore | 0 | 0 | 0 | **1** | 0 | **1** | 0 | 0 | **1** | 0 |

La Mealy segnala **nello stesso ciclo** in cui arriva l'ultimo bit (cicli 3, 5, 8, 10); la Moore **un ciclo dopo** (cicli 4, 6, 9; la quarta occorrenza sarebbe al ciclo 11).

### Punto 3 — ⇄
$z=1$ nel ciclo in cui arriva l'ultimo $1$ significa che $z$ dipende **combinatoriamente dall'ingresso**: è una **Mealy**. Vantaggi: meno stati e **latenza minore** (nessun ciclo di attesa). Svantaggio: l'uscita segue direttamente gli ingressi, che sono meno stabili dei flip-flop, quindi **più glitch** e meno robustezza; due Mealy collegate possono formare un anello combinatorio ([[Lez007_Verilog05.pdf#page=13]]). Rimedio: registro sulle uscite.

### Punto 4 — ⇄
One-hot con 5 FF: **5 stati validi** (un solo bit a 1), $2^5-5=27$ **non validi**. Binaria con 5 stati: $\lceil\log_2 5\rceil=3$ FF, $2^3=8$ codici, **3 inutilizzati**. L'one-hot costa più FF ma ha transizioni semplici (si spegne un bit e se ne accende un altro) e logica più semplice.

**Ipotesi:** FSM sincrone con un solo clock; ingresso campionato sul fronte.

## Soluzione 14 — Setup, hold, skew, jitter, pipeline

> 📄 Fonte: $T\ge t_q+t_{c,max}+t_s$ e $t_q+t_{c,min}\ge t_h$ → [[Lez010-timing.pdf#page=10]], [[Lez010-timing.pdf#page=11]]; skew e jitter → [[Lez010-timing.pdf#page=42]]–[[Lez010-timing.pdf#page=44]]; pipelining → [[Lez010-timing.pdf#page=14]]–[[Lez010-timing.pdf#page=16]].

### Punto 1 — caso ideale
$$
\begin{aligned}
T_{min}&=t_q+t_{c,max}+t_s=40+420+30=490\ \text{ps}, & f_{max}&=\frac{1}{490\ \text{ps}}=2.04\ \text{GHz}\\
t_q+t_{c,min}&=40+15=55\ \text{ps}\ge t_h=25\ \text{ps} && \text{hold ok, margine }30\ \text{ps}
\end{aligned}
$$

### Punto 2 — con skew e jitter
$$
\begin{aligned}
T&>t_q+t_{c,max}+t_s+\Delta+2T_J=490+15+10=515\ \text{ps}\;\Rightarrow\;f_{max}=1.94\ \text{GHz}\\
t_q+t_{c,min}&=55\ \text{ps}>t_h+2T_J+\Delta=25+10+15=50\ \text{ps} && \text{hold ancora ok, margine }5\ \text{ps}
\end{aligned}
$$
Skew e jitter sono costati $25\ \text{ps}$ di periodo ($5\,\%$) e hanno ridotto il margine di hold da $30$ a $5\ \text{ps}$.

### Punto 3 — skew massimo per l'hold ⇄
$$
\begin{aligned}
T_J=0:&\quad\Delta<t_q+t_{c,min}-t_h=55-25=30\ \text{ps}\\
T_J=5\ \text{ps}:&\quad\Delta<55-25-2\cdot5=20\ \text{ps}
\end{aligned}
$$
Il jitter **mangia** margine di hold: $2T_J=10\ \text{ps}$ di skew tollerabile in meno.

### Punto 4 — $t_{c,max}$ per $f=2.2\ \text{GHz}$ ⇄
$$
\begin{aligned}
T&=\frac1{2.2\ \text{GHz}}=454.5\ \text{ps}\\
t_{c,max}&\le T-t_q-t_s-\Delta-2T_J=454.5-40-30-15-10=359.5\ \text{ps}
\end{aligned}
$$
La logica deve scendere da $420$ a $\le359.5\ \text{ps}$ ($-14\,\%$).

### Punto 5 — pipeline
Tre stadi con ritardi $150/140/130\ \text{ps}$ (somma $420$): il massimo è $150$.
$$T_{pipe}=t_q+t_s+\max t_{c,max,i}=40+30+150=220\ \text{ps}\;\Rightarrow\;4.55\ \text{GHz}$$
cioè $490/220=2.2$ volte più veloce.

⇄ Per $T\le250\ \text{ps}$ con $N$ stadi bilanciati: $70+420/N\le250\Rightarrow N\ge420/180=2.33\Rightarrow N=3$. Il **costo** è la **latenza** (il primo dato esce dopo tre cicli; poi uno a ogni ciclo), i registri aggiunti (area e potenza) e il vantaggio dipende dal bilanciamento. Non si scende mai sotto $t_q+t_s=70\ \text{ps}$ ([[Lez010-timing.pdf#page=16]]).

**Ipotesi:** $\Delta$ preso nel verso sfavorevole a ciascun vincolo, come nelle formule di p. 42–44; i ritardi $t_q,t_s,t_h$ costanti.

## Soluzione 15 — Skew nell'albero di clock

> 📄 Fonte: $t_{stadio}=t_o\,h$ e skew di un albero → [[Lez009-clock.pdf#page=15]]–[[Lez009-clock.pdf#page=17]]; skew dovuto ai fili → [[Lez009-clock.pdf#page=20]]–[[Lez009-clock.pdf#page=22]].

### Punto 1 — i due rami
$$
\begin{aligned}
t_1&=t_o\cdot\frac{140\ \text{fF}}{10\cdot0.36\ \text{fF}}=1.8\cdot38.9=70.0\ \text{ps}\\
t_2&=t_o\cdot\frac{130\ \text{fF}}{8\cdot0.36\ \text{fF}}=1.8\cdot45.1=81.25\ \text{ps}\\
\Delta&=t_2-t_1=11.25\ \text{ps}
\end{aligned}
$$

### Punto 2 — taglia per skew nullo ⇄
$$
\begin{aligned}
t_o\frac{130}{X\cdot0.36}&=70\;\Rightarrow\;X=\frac{1.8\cdot130}{0.36\cdot70}=9.29\\
X=9:&\quad t_2=\frac{1.8\cdot130}{9\cdot0.36}=72.2\ \text{ps},\ \Delta=+2.2\ \text{ps}\\
X=10:&\quad t_2=\frac{1.8\cdot130}{10\cdot0.36}=65.0\ \text{ps},\ \Delta=-5.0\ \text{ps}
\end{aligned}
$$
Si sceglie **9X**: skew $2.2\ \text{ps}$. Una taglia intera non annulla lo skew; si può affinare cambiando anche gli stadi precedenti o i fili, come nell'esempio di [[Lez009-clock.pdf#page=17]].

### Punto 3 — skew dai fili
$R$ in kΩ e $C$ in fF danno ps:
$$
\begin{aligned}
\Delta&=0.69\,(C_{Lb}R''+C''\tfrac{R''}2-C_{La}R'-C'\tfrac{R'}2)\\
&=0.69\,(256\cdot0.045+90\cdot0.0225-128\cdot0.100-8\cdot0.050)\\
&=0.69\,(11.52+2.025-12.8-0.4)=0.69\cdot0.345=0.24\ \text{ps}
\end{aligned}
$$
⇄ Lo skew si annulla quando $R''\,(C_{Lb}+C''/2)=C_{La}R'+C'R'/2$:
$$R''=\frac{128\cdot0.1+8\cdot0.05}{256+45}=\frac{13.2}{301}=0.0439\ \text{k}\Omega=43.9\ \Omega$$
Vicina ai $45\ \Omega$ del dimensionamento a $200\ \text{nm}$ ([[Lez009-clock.pdf#page=22]]): allargare la linea fino al punto giusto azzera quasi lo skew.

**Ipotesi:** nel punto 3 $C''$ viene tenuta a $90\ \text{fF}$ (la capacità di una linea più larga cambierebbe lievemente).

## Soluzione 16 — Vero o falso

1. **Falso.** La FPGA ha costi **fissi** bassi e costi **variabili** alti (fino a qualche migliaio di € per pezzo nelle più grandi); l'ASIC ha costi fissi altissimi e variabili bassi → [[Lez001-introduzione.pdf#page=63]].
2. **Vero.** Più in alto si risale, più si può cambiare e più si guadagna, ma più costa: dal layout (sforzo ridotto, miglioramento limitato) al gate, all'RTL (sforzo e miglioramento massimi) → [[Lez002-TecnicheDiProgetto.pdf#page=17]].
3. **Vero.** Il wireload model conosce solo fan-out e area del blocco, non la posizione → [[Lez002-TecnicheDiProgetto.pdf#page=27]].
4. **Vero.** $I\propto(V_{GS}-V_T)^\alpha$: con $\alpha=1.16$ raddoppiando si moltiplica per $2^{1.16}=2.23<4$ → [[Lez003-MOS.pdf#page=26]].
5. **Falso.** Se tutte le taglie crescono di $k$, $R$ cala di $k$ e $C$ cresce di $k$: il prodotto non cambia. Il FO4 è un parametro della **tecnologia** → [[Lez004-Richiami CMOS.pdf#page=19]].
6. **Falso.** $g=C_{in}/C_{go}$ è calcolato con la porta 1×: dipende dalla **funzione** e dal **singolo ingresso**, non dalla taglia ($C_{in}=k\,g\,C_{go}$) → [[Lez005-effort.pdf#page=7]].
7. **Vero.** $t_h=0$ (l'invertitore d'ingresso «fa da guardia» e T1 si chiude sul fronte) e il ritardo complessivo è $t_s+t_q$, non trascurabile → [[Lez006-latch-registri.pdf#page=21]].
8. **Vero.** Si scrive vincendo il pull-up: logica **a rapporto**, con PMOS debole rispetto alla serie di NMOS, a costo di rallentare il circuito → [[Lez006-latch-registri.pdf#page=30]].
9. **Falso.** Un `if` senza `else` non assegna l'uscita in tutti i casi: il simulatore mantiene il valore e la sintesi inserisce un **latch** → [[Lez007_Verilog03.pdf#page=4]].
10. **Vero.** La Mealy richiede meno stati e ha latenza minore, ma le uscite seguono gli ingressi, quindi più glitch → [[Lez007_Verilog05.pdf#page=8]], [[Lez007_Verilog05.pdf#page=9]].
11. **Vero.** La griglia riduce lo skew sistematico, ma costa un livello di metal dedicato, alta capacità (potenza) e skew fra i punti vicini e lontani dai driver → [[Lez009-clock.pdf#page=25]], [[Lez009-clock.pdf#page=31]].
12. **Falso.** Il vincolo di hold $t_q+t_{c,min}\ge t_h$ **non dipende dal periodo**: rallentare il clock non lo recupera; va risolto cambiando il circuito (ritardi, skew) → [[Lez010-timing.pdf#page=12]].

## Cosa ricordare

1. **Costi:** $C_1=C_F/N+C_V$; pareggio $N^*=\Delta C_F/\Delta C_V$; $Y=e^{-AD}$ e costo $\propto A\,e^{AD}$.
2. **Routing:** densità = minimo di tracce; i vincoli verticali sono **transitivi** e possono richiedere di più; un ciclo nel grafo richiede il dogleg.
3. **MOS:** $V_{DS,sat}<V_{GS}-V_T$ per $\alpha<2$; $I\propto W$; $S=nV_{th}\ln10$ e $I_{D0}/I_{OFF}=10^{V_T/S}$.
4. **Porte:** $R=V_{DD}/(1.4I_{sat})$, $t_p=0.69RC$, FO4 indipendente da $W_o$; $g$ non identifica la porta; $C_{in}=k\,g\,C_{go}$.
5. **Cammino:** $T=N\,F^{1/N}t_{p0}$ si inverte per ricavare $F$, $H$, $C_L$ e le taglie.
6. **Fili:** $\tau(K)$, $K^*$, un ripetitore se $a>2$, passo a $K+1$ se $a>K(K+1)$; crosstalk e scaling sono rapporti, non valori assoluti.
7. **Registri:** latch = livello, flip-flop = fronte; $t_s=3t_i+t_m$, $t_q=t_i+t_m$, $t_h=0$.
8. **Verilog/FSM:** `<=` per i circuiti; Mealy meno stati e più glitch; binaria $\lceil\log_2S\rceil$ FF, one-hot $S$ FF.
9. **Timing:** $T>t_q+t_{c,max}+t_s+\Delta+2T_J$ e $t_q+t_{c,min}>t_h+2T_J+\Delta$; hold indipendente da $T$; pipeline = latenza.
10. **Clock:** $t=t_o\,h$ per ramo, skew = differenza; allargare la linea riduce $R$ e quindi lo skew da fili.

_Aggiornato: 2026-11-11 — creata la serie di esercizi brevi su tutti gli argomenti_
