---
tipo: ripasso
argomenti: [porta CMOS, ritardo di propagazione, modello switch-level, FO4, electrical effort, logical effort, dimensionamento ottimo, latch, flip-flop, interconnessioni, Elmore, ripetitori, crosstalk, scaling, potenza e glitch]
fonti: ["Lez003-MOS.pdf", "Lez004-Richiami CMOS.pdf", "Lez005-effort.pdf", "lezione5_appunti_a_mano.pdf", "Lezione4.pdf", "Lez006-latch-registri.pdf", "Lez008-interconnessioni.pdf", "Lez002-TecnicheDiProgetto.pdf", "Appunti Architetture Digitali e Testabilita.pdf"]
---

# Ripasso — Porte logiche, ritardi, effort, latch e flip-flop, interconnessioni e disturbi

Questo ripasso raccoglie in un unico percorso tutto ciò che i PDF di `raw/` dicono su come si calcola e si riduce il **ritardo** di un circuito digitale CMOS: dalla singola porta, al cammino di porte, agli elementi di memoria che lo delimitano, fino ai fili che collegano le porte e ai disturbi che si scambiano.

Le sezioni seguono l'ordine logico del ragionamento. Nel titolo di ogni sezione c'è il PDF da cui viene. Gli appunti a mano sono segnati con ✍️ (da verificare).

| Blocco | PDF |
|---|---|
| Porta CMOS e ritardo | Lez004, Lez003 (α-power, temperatura, leakage), Lezione4.pdf ✍️ |
| Electrical e logical effort | Lez005, lezione5_appunti_a_mano.pdf ✍️, Lezione4.pdf ✍️ |
| Latch e flip-flop | Lez006 (slide e appunti a mano ✍️) |
| Interconnessioni e disturbi | Lez008 (slide e annotazioni a mano ✍️), Lez002 |
| Potenza e glitch | Lezione4.pdf ✍️, Appunti Architetture Digitali e Testabilità ✍️, Lez003 |

**Argomenti aggiunti a contorno**, perché senza di loro i temi richiesti restano incompleti:
- il **modello α-power** del MOS, da cui nasce la resistenza equivalente;
- la **capacità di gate**, che è il carico di ogni porta;
- **temperatura** e **corrente di OFF**;
- il **full-adder** e il **ripple-carry**, l'esempio guida del logical effort;
- la **metastabilità**;
- il **clock skew** e la distribuzione del clock;
- la stima dei fili in sintesi (**wireload model**, **sintesi fisica**);
- la **potenza dinamica** e i **glitch**, che dipendono dagli stessi ritardi.

---

## 1. La porta logica CMOS (Lez004 pp. 2–3)

Una porta CMOS ha due reti:
- una **rete di pull-up** fatta di **PMOS**, che porta l'uscita a **1**;
- una **rete di pull-down** fatta di **NMOS**, che porta l'uscita a **0**.

**Per ogni combinazione degli ingressi conduce una sola delle due reti**, e l'altra è interdetta. Questo garantisce due cose:
- l'uscita vale esattamente $V_{DD}$ oppure 0;
- la potenza statica è minima, perché non c'è mai un cammino diretto fra alimentazione e massa.

Ogni ingresso pilota **sia** la rete di pull-up **sia** quella di pull-down: per questo un ingresso «vede» il gate di un NMOS e il gate di un PMOS.

![[lez004-cmos-p2-porta-cmos-pun-pdn.png]]
*Lez004 p.2: rete di pull-up e rete di pull-down.*

**L'invertitore** è il caso più semplice: un PMOS come pull-up e un NMOS come pull-down. I livelli logici sono $V_{OH} = V_{DD}$ e $V_{OL} = 0$, **qualunque siano le dimensioni** dei transistori. Lo studio di una porta complessa si riconduce sempre a quello di un **invertitore equivalente**.

![[lez004-cmos-p3-inverter.png]]
*Lez004 p.3: l'invertitore CMOS.*

### Porte complesse (Lez004 pp. 23–24)
In CMOS si realizzano bene le funzioni **AND-OR-INVERT** e **OR-AND-INVERT**. Lo schema si ricava per ispezione della funzione:

| | AND | OR |
|---|---|---|
| **Pull-down** (NMOS) | serie | parallelo |
| **Pull-up** (PMOS) | parallelo | serie |

Si procede finché ogni blocco è comandato da un solo segnale, cioè è un solo transistore. Esempio: $Y = \overline{A + BCD}$ ha come pull-down l'NMOS A in parallelo alla serie B–C–D, e come pull-up il PMOS A in serie al parallelo B ‖ C ‖ D.

![[lez004-cmos-p24-porta-complessa-esempio.png]]
*Lez004 p.24: costruzione della porta complessa.*

---

## 2. Il transistore visto dal ritardo (Lez003 pp. 5–6, 24–28)

Per stimare il ritardo servono due cose del MOS: **quanta corrente** eroga e **quanta capacità** offre al circuito che lo pilota.

### La capacità di gate (Lez003 p.6)
Gate, ossido e canale formano un condensatore a facce piane e parallele:
$$C_G = \varepsilon_{ox}\,\frac{WL}{t_{ox}} = WL\,C'_{ox},\qquad C'_{ox} = \frac{\varepsilon_{ox}}{t_{ox}}$$
- $C'_{ox}$ è la capacità per unità di area: dipende solo dalla tecnologia.
- $WL$ dipende dal progetto.

### $L$ minima, $W$ libera (Lez003 p.5, Lez004 p.14)
- In CMOS **tutti i MOS hanno la $L$ minima** della tecnologia. Ridurre $L$ ha solo effetti positivi: diminuisce la resistenza del driver, diminuisce la capacità di gate offerta al fan-out, diminuisce l'area.
- **$W$ è l'unico grado di libertà** del progettista, ed è un compromesso:
  - aumentando $W$ la resistenza del driver diminuisce;
  - ma aumentano la capacità offerta alla porta a monte e l'ingombro.

### La corrente: il modello α-power (Lez003 pp. 24–28)
È il modello empirico che descrive i dispositivi a canale corto:
$$I_{sat} = B\,(V_{GS}-V_T)^{\alpha}\,(1+\lambda V_{DS}),\qquad V_{DS,sat} = D\,(V_{GS}-V_T)^{\alpha/2}$$
- $1 \le \alpha \le 2$, e $\alpha \to 1$ al diminuire di $L$ (velocità dei portatori saturata);
- con $\alpha = 2$, $B = K/2$, $D = 1$ si ritrova il modello del primo ordine;
- il termine $(1+\lambda V_{DS})$ descrive la crescita della corrente in saturazione, dovuta soprattutto al DIBL;
- **$B$ è proporzionale a $W/L$**, quindi, con $L$ fissa, **a $W$**.

Il PMOS usa le stesse equazioni con $V_{SG}$, $V_{SD}$ e $|V_{TP}|$ al posto di $V_{GS}$, $V_{DS}$ e $V_T$ (Lez003 pp. 31–32).

---

## 3. Il ritardo di propagazione (Lez004 pp. 4–7)

### La definizione (Lez004 p.4)
- Il livello di riferimento è $(V_{OH}+V_{OL})/2$, cioè **$V_{DD}/2$** in CMOS.
- Il ritardo va dall'istante in cui **l'ingresso** attraversa $V_{DD}/2$ all'istante in cui **l'uscita** raggiunge lo stesso livello.
- La porta risponde con ritardi diversi alle due commutazioni dell'uscita:
  - $t_{pLH}$: uscita da 0 a 1;
  - $t_{pHL}$: uscita da 1 a 0;
  - si definisce $t_p = (t_{pLH} + t_{pHL})/2$.

![[lez004-cmos-p4-ritardo-definizioni.png]]
*Lez004 p.4: le due definizioni sulle forme d'onda.*

### Cosa succede durante la commutazione (Lez004 p.5)
- **Uscita 0 → 1:** la capacità d'uscita si **carica attraverso il PMOS**; l'NMOS è interdetto.
- **Uscita 1 → 0:** la capacità si **scarica attraverso l'NMOS**; il PMOS è interdetto.

![[lez004-cmos-p5-carica-scarica.png]]
*Lez004 p.5: carica attraverso il PMOS, scarica attraverso l'NMOS.*

### Stima a corrente costante (Lez004 pp. 6–7)
Si suppone che il MOS acceso resti **in saturazione** per tutta la commutazione e si trascura $(1+\lambda V_{SD})$. La corrente è allora **costante**:
$$I_P = B_P\,(V_{DD}-|V_{TP}|)^{\alpha_P}$$

Con corrente costante, $i = C\,dv/dt$ diventa $I_P = C\,\Delta V/\Delta T$, e quindi $\Delta T = C\,\Delta V/I_P$. Con $\Delta V = V_{DD}/2$:
$$t_{pLH} \simeq C\,\frac{V_{DD}/2}{B_P\,(V_{DD}-|V_{TP}|)^{\alpha_P}},\qquad t_{pHL} \simeq C\,\frac{V_{DD}/2}{B_N\,(V_{DD}-V_{TN})^{\alpha_N}}$$

**Il ritardo è proporzionale alla capacità di carico e inversamente proporzionale alla corrente del transistore.** Tutto ciò che segue è una conseguenza di questa frase.

✍️ Lezione4.pdf p.1: «durante la scarica il MOS resta in saturazione per la maggior parte» della commutazione; per avere $t_{pLH} = t_{pHL}$ bisogna aumentare $I_{sat}$ del PMOS aumentandone $W$, perché le lacune sono meno mobili.

---

## 4. Il modello switch-level (Lez004 pp. 8–12)

### Il MOS come resistenza (Lez004 pp. 8–9)
Ogni MOS si tratta come **un interruttore in serie a una resistenza equivalente** ($R_N$ o $R_P$). Nella carica la tensione d'uscita segue la legge RC:
$$v_O(t) = V_{DD}\left(1 - e^{-t/(R_PC)}\right)$$
Imponendo $v_O = V_{DD}/2$:
$$t_{pLH} = R_PC\,\ln 2 = 0.69\,R_PC,\qquad t_{pHL} = 0.69\,R_NC$$

![[lez004-cmos-p9-rc-carica.png]]
*Lez004 p.9: carica della capacità attraverso $R_P$.*

### La resistenza equivalente (Lez004 pp. 10–11)
Confrontando $t_p = 0.69\,RC$ con la stima a corrente costante del §3:
$$R_P \simeq \frac{V_{DD}}{1.4\,B_P\,(V_{DD}-|V_{TP}|)^{\alpha_P}} = \frac{V_{DD}}{1.4\,I_{satp}},\qquad R_N \simeq \frac{V_{DD}}{1.4\,I_{satn}}$$

Le resistenze sono **inversamente proporzionali a $B$**, quindi **inversamente proporzionali a $W/L$**. Per stimare i ritardi basta trattare i MOS come resistenze, e le resistenze si scalano con $W$.

✍️ Appunti Lez005 p.1: $(V_{DD}/2)/I_{sat}$ ha le dimensioni di una resistenza; «non ho bisogno di conoscere $R$», perché con il metodo a effort basta il ritardo intrinseco della tecnologia (§8).

### L'invertitore simmetrico (Lez004 p.12)
- Conviene avere $t_{pLH} \approx t_{pHL}$, cioè **$R_P \approx R_N$**.
- Le lacune hanno mobilità minore degli elettroni, quindi il PMOS deve avere un $W/L$ maggiore: **$(W/L)_P \approx 2\,(W/L)_N$**.
- Il fattore dipende dalla tecnologia; **nel corso si usa 2**.
- L'**invertitore simmetrico ad area minima** (NMOS $W_o$, PMOS $2W_o$) è la **porta di riferimento** per tutto il metodo a effort.

> ⚠️ La slide scrive «$(W/L)_P \approx 2\,(W/L)_P$»: è $2\,(W/L)_N$.

---

## 5. Il carico di una porta (Lez004 pp. 13–15)

La capacità di carico del **driver** ha due parti:
- **$C_W$**: la capacità delle **interconnessioni** che partono dal driver. Dipende dalla lunghezza dei collegamenti e dai livelli di metal usati;
- **$C_G$**: la capacità dei **gate pilotati** (il fan-out):
$$C_G = \sum_i W_iL_iC'_{ox}$$
con la somma estesa a tutti i MOS pilotati.

![[lez004-cmos-p13-capacita-carico.png]]
*Lez004 p.13: $C_W$ e $C_G$.*

✍️ Lezione4.pdf p.1: la capacità sul terminale d'uscita dipende sia dalla capacità di gate sia dall'interconnessione stessa, e le due si sommano.

**Versioni della stessa porta (Lez004 p.15).** Di ogni porta esistono più dimensioni:

| Invertitore | NMOS | PMOS |
|---|---|---|
| 1x | $W_o$ | $2W_o$ |
| 2x | $2W_o$ | $4W_o$ |
| 5x | $5W_o$ | $10W_o$ |

Una versione grande pilota bene carichi elevati; una piccola offre poca capacità alla logica a monte. Uno stadio $k$x ha resistenza $R/k$ e capacità d'ingresso $k$ volte maggiore.

---

## 6. L'esempio numerico e il FO4 (Lez004 pp. 16–21)

### I dati (Lez004 p.16)
Tecnologia ipotetica: $L_{min}$ = 32 nm, $V_{DD}$ = 1 V, $W_o$ = 64 nm. Un NMOS con $W/L$ = 64/32 nm ha $I_{satn}$ = 100 µA; il PMOS è largo il doppio per avere la stessa corrente.
$$R_N = \frac{V_{DD}}{1.4\,I_{satn}} = \frac{1\ \text{V}}{1.4\times100\ \mu\text{A}} = 7.1\ \text{k}\Omega,\qquad R_P \simeq R_N$$

La capacità di gate di un NMOS 64/32 nm è $C_{G,N}$ = 0.12 fF. La capacità d'ingresso dell'invertitore conta NMOS e PMOS (largo il doppio):
$$C_{go} = 3\,C_{G,N} = 0.36\ \text{fF}$$

### Carico di 4 fF (Lez004 p.17)
$$t_{pHL} \simeq t_{pLH} \simeq 0.69 \times 7.1\ \text{k}\Omega \times 4\ \text{fF} \simeq 19.6\ \text{ps}$$

### Il FO4 (Lez004 pp. 18–19)
Il **FO4** è il ritardo di un invertitore che pilota **4 invertitori identici**. Si usa come misura sintetica della velocità di una tecnologia.
$$C_L = 4\,C_{go} = 1.44\ \text{fF},\qquad FO4 \simeq 0.69 \times 7.1\ \text{k}\Omega \times 1.44\ \text{fF} \simeq 7.1\ \text{ps}$$

- **Il FO4 non dipende da $W_o$.** Allargando tutti i dispositivi, $R_N$ diminuisce ma $C_L$ aumenta dello stesso fattore: il ritardo resta uguale. È un **parametro caratteristico della tecnologia**.
- Nelle tecnologie attuali il ritardo di una porta è **di una decina di ps**.

✍️ Lez008 p.52: il periodo di clock dei microprocessori ad alte prestazioni corrisponde tipicamente a **15–20 FO4**. Il FO4 caratterizza la velocità di un nodo tecnologico **senza** considerare le interconnessioni.

![[lez004-cmos-p18-fo4.png]]
*Lez004 p.18: un invertitore che pilota quattro invertitori uguali.*

### Due stadi con interconnessioni (Lez004 pp. 20–21)
Un invertitore 1x pilota un invertitore 3x. I fili valgono $C_1$ = 4 fF all'uscita del primo stadio e $C_2$ = 12 fF all'uscita del secondo.
- **Stadio 1:** $C_{L1} = C_1 + 3C_{go} = 5.05$ fF (il conto esatto dà 5.08), $R_1$ = 7.1 kΩ, quindi $t_{p1}$ = 24.7 ps.
- **Stadio 2:** $C_{L2}$ = 12 fF, $R_2 = 7.1/3 = 2.37$ kΩ, quindi $t_{p2}$ = 19.6 ps.

![[lez004-cmos-p20-esempio-due-stadi.png]]
*Lez004 p.20: i due stadi con i carichi.*

**La simulazione contraddice il calcolo:** il secondo stadio è **più lento** del primo. Il secondo stadio è pilotato da un segnale **non ideale**, con tempi di salita e discesa non trascurabili, e questo aumenta sensibilmente il ritardo.

![[lez004-cmos-p21-simulazione-due-stadi.png]]
*Lez004 p.21: la simulazione dei due stadi.*

### Tempi di salita e discesa (Lez004 p.22)
- $t_{FALL}$: tempo per passare dal **90 %** al **10 %** del valore massimo.
- $t_{RISE}$: tempo per passare dal **10 %** al **90 %**.

Nei tool questo effetto entra nella caratterizzazione delle celle. La tabella dei ritardi di una cella standard NAND3 ha la forma $t_p = t_0 + k_C\,C + k_T\,T$, con $C$ capacità di carico e $T$ tempo di salita/discesa dell'ingresso (Lez002 p.34).

---

## 7. Dimensionare le porte complesse (Lez004 pp. 25–28)

Obiettivo: una porta con la **stessa resistenza equivalente $R$** dell'invertitore di riferimento, **nel caso peggiore**. In ogni rete, il cammino conduttivo con **più transistori in serie** deve avere resistenza $R$.

Esempio $Y = \overline{A + B + CD}$:
- **pull-down:** il cammino peggiore è la serie C–D, quindi C e D valgono $R/2$ ciascuno; A e B, da soli, valgono $R$;
- **pull-up:** ci sono due cammini con tre PMOS in serie (A-B-C e A-B-D), quindi ogni PMOS vale $R/3$.

Poi si passa alle larghezze: $R \propto 1/W$, e un PMOS deve essere il doppio di un NMOS per avere la stessa resistenza.

| MOS | Resistenza | $W$ (gate 1x) |
|---|---|---|
| NMOS A, B | $R$ | $W_o$ |
| NMOS C, D | $R/2$ | $2W_o$ |
| PMOS A, B, C, D | $R/3$ | $6W_o$ |

Le versioni 2x e 4x si ottengono moltiplicando tutte le $W$ per 2 e per 4.

![[lez004-cmos-p27-dimensionamento-w.png]]
*Lez004 p.27: resistenze e larghezze della gate 1x.*

**Regole pratiche:**
- in un **parallelo**, nel caso peggiore conduce un solo transistore: ognuno va dimensionato come se fosse solo;
- se un transistore sta su più cammini, conta quello con **più** transistori in serie.

---

## 8. Electrical effort (Lez005 pp. 2–5)

Il metodo **electrical & logical effort** serve a due cose:
- stimare con semplicità il ritardo di un **cammino** di porte in cascata;
- trovare il **dimensionamento ottimo** delle porte del cammino, quello che minimizza il ritardo complessivo.

### Il ritardo intrinseco e l'electrical effort (Lez005 pp. 3–4)
Per l'invertitore simmetrico con NMOS minimo, con resistenza $R_o$ e capacità d'ingresso $C_{go} = 3\,C'_{ox}W_oL$:
$$t_p = 0.69\,R_oC_L = 0.69\,R_oC_{go}\,\frac{C_L}{C_{go}} = t_{p0}\,h$$

| Grandezza | Definizione | Da cosa dipende |
|---|---|---|
| **Ritardo intrinseco** $t_{p0} = 0.69\,R_oC_{go}$ | il ritardo di un invertitore che pilota un invertitore identico, senza fili | **solo dalla tecnologia**; non dipende da $W_o$; $t_{p0} = FO4/4$ |
| **Electrical effort** $h = C_L/C_{in}$ | il rapporto fra la capacità di carico e la capacità d'ingresso della porta | dal **carico** e dal **dimensionamento** |

Con i numeri della Lez004: $t_{p0} = FO4/4 = 1.8$ ps.

![[lez005-effort-p4-tp0-fo4.png]]
*Lez005 p.4: $t_{p0}$ e $h$.*

### Ingrandire la porta (Lez005 p.5)
Se tutti i transistori si allargano di un fattore $x$, la resistenza diventa $R_o/x$ e la capacità d'ingresso $x\,C_{go}$:
$$t_p = 0.69\,\frac{R_o}{x}\,C_L = 0.69\,R_oC_{go}\,\frac{C_L}{x\,C_{go}} = t_{p0}\,h$$

La formula resta la stessa: $t_{p0}$ non cambia, mentre **$h$ diminuisce** al crescere di $x$.

✍️ Appunti Lez005 p.1: se il carico è $N$ invertitori, $t_p = t_{p0}\,N$; se invece si ingrandisce il driver di $N$, il ritardo diminuisce di $N$. Esempio: la catena ×1, ×2, ×4 che pilota $8C_{go}$ ha $h = 2$ per ogni stadio, quindi $t_p = t_{p0}(2+2+2)$; con $t_{p0}$ = 1 ps fa 6 ps.

---

## 9. Logical effort (Lez005 pp. 6–8)

### La NAND2 (Lez005 pp. 6–7)
La NAND2 è dimensionata con la **stessa resistenza dell'invertitore minimo**: NMOS in serie da $2W_o$, PMOS in parallelo da $2W_o$. Ogni ingresso pilota un NMOS e un PMOS:
$$C_{g,nand} = (2W_oL + 2W_oL)\,C'_{ox} = 4W_oL\,C'_{ox} = \tfrac43\,C_{go}$$

Il ritardo diventa:
$$t_p = 0.69\,R_{eq}C_L = \underbrace{0.69\,R_{eq}C_{go}}_{t_{p0}}\cdot\underbrace{\frac{C_{g,nand}}{C_{go}}}_{g}\cdot\underbrace{\frac{C_L}{C_{g,nand}}}_{h}$$

> 🧮 $$t_p = t_{p0}\cdot g\cdot h = t_{p0}\cdot f,\qquad f = g\,h$$

| Grandezza | Significato | Da cosa dipende |
|---|---|---|
| $t_{p0}$ | ritardo intrinseco | solo dalla tecnologia |
| $h$ | electrical effort, $C_L/C_{in}$ della porta | dimensionamento e carico |
| **$g$** | **logical effort** | **solo dalla funzione logica** |
| $f = g\,h$ | effort totale dello stadio | — |

**Definizione:** il logical effort è il rapporto fra la **capacità d'ingresso della porta** e la **capacità d'ingresso di un invertitore con la stessa resistenza equivalente**. Dice quanto una porta è «peggiore» di un invertitore nel pilotare un carico, perché a parità di corrente offre più capacità a monte.

✍️ Appunti Lez005 p.1: l'electrical effort «non è più uscita fratto ingresso» dell'invertitore. È il carico diviso per la capacità d'ingresso **della porta**.

### La tabella (Lez005 p.8)

| Porta | INV | NAND2 | NAND3 | NOR2 | NOR3 |
|---|---|---|---|---|---|
| $g$ | 1 | 4/3 | 5/3 | 5/3 | 7/3 |

Le NOR costano più delle NAND perché hanno i **PMOS in serie**: per tenere la resistenza del pull-up uguale a quella dell'invertitore, i PMOS vanno allargati molto (NOR2: PMOS $4W_o$, NMOS $W_o$).

### Come si calcola $g$ per un ingresso qualsiasi (appunti Lez005 p.2 ✍️)
Si dimensiona la porta come l'invertitore di riferimento, si sommano le larghezze dei transistori collegati a quell'ingresso e si divide per $3W_o$.

Esempio: $Y = \overline{ABC + DE}$.
- Pull-down: serie A–B–C con NMOS $3W_o$, in parallelo alla serie D–E con NMOS $2W_o$.
- Pull-up: due PMOS in serie, quindi $4W_o$ ciascuno.
- $g_A = g_B = g_C = (3+4)/3 = 7/3$; $g_D = g_E = (2+4)/3 = 2$.

**Proprietà di $g$:**
- **non dipende dal dimensionamento**: se la porta diventa 3x, triplicano sia la sua capacità d'ingresso sia quella dell'invertitore con cui si confronta;
- è una **caratteristica di ogni singolo ingresso**. In progetto si può ridurre il $g$ di un segnale critico. Esempio: in $\overline{AB + AC}$ si mette **A in evidenza**, $\overline{A(B+C)}$; così A pilota un solo transistore per rete invece di due.

### I limiti (Lez005 pp. 11–12)
I risultati sono molto approssimati, perché:
- si suppone che gli ingressi **cambino istantaneamente**, mentre i tempi di salita e discesa non sono trascurabili;
- si trascurano le **capacità parassite interne** alle porte, quelle delle diffusioni di source e drain.

✍️ Appunti Lez005 p.1: si trascurano anche le **interconnessioni** (§15–§16).

### Esempi a una porta (Lez005 pp. 9–10)
Con $t_{p0}$ = 1.8 ps e $C_{go}$ = 0.36 fF:
- **NAND2 1x** che pilota un invertitore 3x e un filo di 2 fF: $C_{L1} = 3C_{go} + 2 = 3.1$ fF, $t_{p1} = 1.8 \cdot \frac43 \cdot \frac{3.1}{0.48} = 15$ ps. L'invertitore 3x che pilota 8 fF: $t_{p2} = 1.8 \cdot \frac{8}{1.1} = 13$ ps.
- Con una **NOR2 3x** al posto dell'invertitore: $C_{L1} = 3\cdot\frac53C_{go} + 2 = 3.8$ fF, quindi $t_{p1}$ = 18 ps. La NOR2 3x ha la stessa resistenza dell'invertitore 3x, quindi $t_{p2}$ = 13 ps. Il cambio rallenta lo stadio **a monte**, perché la NOR offre più capacità.

---

## 10. Logical effort del full-adder (Lez004 pp. 29–36, Lez005 pp. 13–14)

### Il full-adder (Lez004 pp. 29–30)
Ingressi $a$, $b$, $c$; uscite riporto $C_{out}$ (peso 2) e somma $s$ (peso 1).
$$C_{out} = ab + ac + bc = c\,(a+b) + ab,\qquad S = \overline{C_{out}}\,(a+b+c) + abc$$
- $C_{out}$ si realizza con una porta AND-OR-INVERT seguita da un invertitore.
- $s$ è lo XOR dei tre ingressi, difficile da realizzare in CMOS: si esprime usando $C_{out}$.

### Celle ottimizzate (Lez004 pp. 31–34)
- **Cella del riporto:** nello schema di partenza c'è una rete di PMOS che conduce solo con A = 0 e B = 0; in quel caso il parallelo dei PMOS A e B è comunque acceso, e si può collegare la serie direttamente all'alimentazione. Risultato: reti identiche, **al massimo 2 transistori in serie** (prima erano 3). Dimensionamento minimo: NMOS $2W_o$, PMOS $4W_o$.
- **Cella della somma:** stessa idea con A, B, C tutti a 0. **Al massimo 3 in serie** (prima erano 4). Rami con 2 transistori: NMOS $2W_o$, PMOS $4W_o$; serie A–B–C: NMOS $3W_o$, PMOS $6W_o$.

![[lez004-cmos-p32-cout-ottimizzato.png]]
*Lez004 p.32: la cella del riporto ottimizzata.*

### Il logical effort delle celle (Lez005 pp. 13–14)

| Cella | $g_A$ | $g_B$ | $g_C$ | $g_{\overline{C_{out}}}$ |
|---|---|---|---|---|
| carry | 12/3 = 4 | 12/3 = 4 | 6/3 = **2** | — |
| sum | 15/3 = 5 | 15/3 = 5 | 15/3 = 5 | 6/3 = 2 |

Nella cella carry **l'ingresso C è privilegiato**: ha il logical effort minimo.

✍️ Appunti Lez005 p.1 e Lezione4.pdf p.5: il cammino $C_{in} \to C_{out}$ è il **percorso critico** del full-adder, e conviene metterlo «vicino all'uscita». Il riporto di ogni colonna dipende dal risultato precedente, quindi è il segnale con più ritardo, quello da avvantaggiare. Si diminuisce la capacità d'ingresso per $C_{in}$; esprimendo $S$ in funzione di $C_{out}$ si usano meno transistori e si rallenta $S$, ma $S$ non è il segnale critico.

![[lez005-effort-p13-g-cella-carry.png]]
*Lez005 p.13: il logical effort della cella carry.*

---

## 11. Il ritardo di un cammino (Lez005 p.15)

Il ritardo di un cammino è la somma degli effort degli stadi:
$$t_p = t_{p0}\sum_i g_i\,h_i = t_{p0}\sum_i f_i$$

**Esempio:** INV 1x → NAND3 1x → NOR2 1x → INV 1x, con carico $C_L = 5C_{go}$.

| Stadio | $g$ | $h$ | $f$ |
|---|---|---|---|
| INV | 1 | 5/3 | 5/3 |
| NAND3 | 5/3 | (5/3)/(5/3) = 1 | 5/3 |
| NOR2 | 5/3 | 1/(5/3) = 3/5 | 1 |
| INV | 1 | 5 | 5 |

$$t_p = t_{p0}\left(\tfrac53 + \tfrac53 + 1 + 5\right) = \tfrac{28}{3}\,t_{p0} = 9.33\,t_{p0}$$

![[lez005-effort-p15-ritardo-cammino.png]]
*Lez005 p.15: il cammino e gli effort degli stadi.*

✍️ Appunti Lez005 p.2, «possibile esercizio all'intercorso»: INV 1x → NAND2 3x → NOR2 3x → INV 3x, con carico $20C_{go}$. Le capacità d'ingresso sono $C_{go}$, $4C_{go}$, $5C_{go}$, $3C_{go}$:
$$t_p = t_{p0}\left(1\cdot4 + \tfrac43\cdot\tfrac54 + \tfrac53\cdot\tfrac35 + \tfrac{20}{3}\right) = \tfrac{40}{3}\,t_{p0}$$

---

## 12. Il dimensionamento ottimo (Lez005 pp. 16–26)

### Il problema (Lez005 pp. 16–17)
Nel cammino del §11 l'invertitore d'ingresso resta minimo, mentre NAND3, NOR2 e invertitore d'uscita hanno fattori di sizing $X_2$, $X_3$, $X_4$:
$$t_p = t_{p0}\left[\tfrac53X_2 + \tfrac53\,\frac{X_3}{X_2} + \frac{X_4}{X_3} + \frac{5}{X_4}\right]$$
Minimizzare questa **somma** direttamente non è semplice. Il **prodotto** degli effort, invece, si calcola facilmente.

### Effort complessivi (Lez005 pp. 18–22)

| Grandezza | Formula | Nell'esempio |
|---|---|---|
| Logical effort complessivo | $G = \prod g_i$ | $1\cdot\frac53\cdot\frac53\cdot1 = \frac{25}{9}$ |
| Electrical effort complessivo | $H = \prod h_i = C_{out}/C_{in}$ | $5C_{go}/C_{go} = 5$ |
| Effort complessivo | $F = \prod f_i = G\,H$ | $\frac{125}{9}$ |

**$G$, $H$ e $F$ non dipendono dal dimensionamento.** In $H$ i fattori $X_i$ si semplificano: ogni porta compare una volta al numeratore (come carico dello stadio prima) e una volta al denominatore (come ingresso del proprio stadio).

![[lez005-effort-p22-F-GH.png]]
*Lez005 p.22: l'effort complessivo $F = GH$.*

### Somma minima a prodotto fissato (Lez005 pp. 23–24)
Il problema diventa: minimizzare $f_1 + f_2 + \dots + f_n$ sapendo che $f_1 f_2 \cdots f_n = F$ è costante. La slide lo risolve per tre numeri $x$, $y$, $z$ con $xyz = K$: annullando le derivate parziali si trova $x = y = z = K^{1/3}$.

**L'ottimo si ha quando tutti gli effort sono uguali.**

> 🧮 $$f_{opt} = F^{1/N},\qquad t_{p,min} = N\,F^{1/N}\,t_{p0}$$

### Il risultato sull'esempio (Lez005 pp. 25–26)
$$f_i = \left(\tfrac{125}{9}\right)^{1/4} = 1.93,\qquad t_p = 4\times1.93\,t_{p0} = 7.72\,t_{p0}$$
contro $9.33\,t_{p0}$ con tutte le porte 1x (la slide di p.25 scrive 9.93: è un refuso).

Dalle $f_i$ si ricavano i fattori di sizing, da un estremo all'altro:
- $f_1 = \frac53X_2 = 1.93$, quindi $X_2 = 1.16$;
- $f_2 = \frac53\,X_3/X_2 = 1.93$, quindi $X_3 = 1.34$;
- $f_3 = X_4/X_3 = 1.93$, quindi $X_4 = 2.59$;
- verifica: $f_4 = 5/X_4 = 1.93$.

**Con il dimensionamento ottimo tutti gli stadi hanno lo stesso ritardo.**

✍️ Appunti Lez005 p.2: la produttoria delle $h$ è indipendente dal dimensionamento; si minimizza la somma delle $f$ sfruttando la produttoria nota.

---

## 13. Esempio guida: l'addizionatore ripple-carry (Lez005 pp. 27–32)

- Per sommare due numeri di $n$ bit, il metodo più semplice e più lento propaga il riporto da una cifra all'altra: **$n$ full-adder in cascata**.
- Il ritardo complessivo è **$n$ volte il ritardo $C_{in} \to C_{out}$** di un full-adder. Si dimensionano quindi in modo ottimo la cella carry ($X_c$) e il suo invertitore ($X_i$).

Si trascurano fili e cella somma. La catena è una ripetizione di due stadi: cella carry ($g = 2$) e invertitore ($g = 1$).
- La cella carry pilota l'invertitore: $h_{carry} = X_i/(2X_c)$, quindi $f_{carry} = X_i/X_c$.
- L'invertitore pilota l'ingresso C della cella successiva, che vale $2C_{go}X_c$: $h_{inv} = 2X_c/X_i$, quindi $f_{inv} = 2X_c/X_i$.
- Per ogni coppia di stadi $G = 2$, $H = 1$, $F = 2$.

> 🧮 $$f_{opt} = \sqrt2,\qquad X_i = \sqrt2\,X_c,\qquad T_{min} = 2\sqrt2\,t_{p0}\ \text{per bit}$$

**L'invertitore deve essere $\sqrt2$ volte più grande della cella carry**: conta solo il rapporto fra i due.

![[lez005-effort-p31-carry-h-g-f.png]]
*Lez005 p.31: gli effort della cella carry e dell'invertitore.*

---

## 14. Cammini con diramazioni e capacità aggiuntive (Lez005 pp. 33–40)

### Quando $H = C_{out}/C_{in}$ non vale (Lez005 pp. 33–35)
Le formule $F = G\,C_{out}/C_{in}$ e $f_i = F^{1/n}$ valgono solo se lungo il cammino ci sono **solo i gate** del cammino stesso. **Non valgono** se il cammino ha **diramazioni** o **capacità aggiuntive**, come i fili.

Esempio: nel cammino del §11 si aggiunge un filo di $3C_{go}$ all'uscita della NAND3 e uno di $2C_{go}$ all'uscita della NOR2:
$$H = \tfrac53X_2 \cdot \frac{\frac53X_3 + 3}{\frac53X_2} \cdot \frac{X_4 + 2}{\frac53X_3} \cdot \frac{5}{X_4} \neq 5$$
Le $X_i$ non si semplificano più: $H$ e $F$ dipendono dal dimensionamento.

![[lez005-effort-p34-capacita-interconnessioni.png]]
*Lez005 p.34: il cammino con le capacità dei fili.*

### Soluzione numerica (Lez005 pp. 36–37)
Si minimizza numericamente:
$$\frac{t_p}{t_{p0}} = \tfrac53X_2 + \frac{\frac53X_3 + 3}{X_2} + \frac{X_4 + 2}{X_3} + \frac{5}{X_4}$$
Con `fminsearch` di MATLAB: $X_2 = 2.117$, $X_3 = 2.682$, $X_4 = 3.662$; $f_1 = 3.53$, $f_2 = 3.53$, $f_3 = 2.11$, $f_4 = 1.37$. **All'ottimo gli effort non sono più tutti uguali.**

### Reconvergent fanout (Lez005 pp. 38–40)
Quando più cammini si diramano e poi si ricongiungono, il ritardo da minimizzare usa il **massimo** dei rami in parallelo, perché la porta che li riunisce commuta con il segnale più lento:
$$f_1 + \max(f_2, f_3) + f_4 + f_5$$
Nell'esempio della slide l'ottimo è $d_{opt} = 16.45\,t_{p0}$.

![[lez005-effort-p38-reconvergent-fanout.png]]
*Lez005 p.38: il circuito con diramazione e ricongiungimento.*

✍️ Lez008 p.2 (annotazioni a mano): con i fili la capacità d'uscita diventa $C_{out} = C_{g,size} + C_{interconnessione}$. L'electrical effort $C_{out}/C_{in}$ «è vero se il filo è ideale»; se il filo ha un effetto capacitivo, va considerato. Il filo aggiunge capacità **e** resistenze parassite: è il tema dei §15–§17.

---

## 15. Latch e flip-flop (Lez006 pp. 2–13)

### Perché servono (appunti Lez006 p.2 ✍️)
Lo schema tipico di un circuito sincrono è **REG 1 → logica combinatoria → REG 2**, con lo stesso clock sui due registri. L'uscita di un registro è indipendente dagli ingressi, tranne nell'istante di campionamento, che è fissato dal clock.

### D-latch (Lez006 pp. 7–8)
- Ingressi D e ck, uscita Q. **È sensibile al livello del clock.**
- Con il clock attivo (per esempio ck = 1) **Q segue D**: è la **trasparenza**.
- Con il clock non attivo D non modifica Q: è la **memorizzazione** dell'ultimo valore acquisito.
- Esistono latch trasparenti sul livello alto e sul livello basso.

![[lez006-latch-p8-d-latch-timing.png]]
*Lez006 p.8: latch trasparente sul livello alto.*

### Flip-flop (Lez006 pp. 9–10)
- È **sensibile al fronte** del clock: memorizza D sul fronte di salita (o di discesa).
- **Un flip-flop non è mai trasparente.**

### Il bistabile e la metastabilità (appunti Lez006 p.3 ✍️)
Due invertitori in anello formano un **bistabile**, con due stati stabili (0 e 1) e un **terzo stato instabile**. Graficamente: la caratteristica dei due invertitori in cascata incontra la retta $V_o = V_i$ in tre punti. Nel punto intermedio la curva è molto ripida, quindi un piccolo disturbo fa il giro dell'anello, torna amplificato, e il circuito scivola verso 0 o verso 1. Se il circuito si ferma lì è **metastabile**: l'uscita non è né 0 né 1, cosa che non ha senso in logica digitale.

### Latch dinamico e latch statico (appunti Lez006 p.3 ✍️, Lez006 p.11)
- **Latch dinamico:** porta di trasmissione seguita da una capacità. In memorizzazione il nodo Q è **flottante**, nessun driver lo tiene, e può scaricarsi per le correnti di leakage. È il principio delle DRAM, ma non è robusto.
- **Latch statico:** usa il bistabile e **taglia la retroazione** quando si scrive. A porte di trasmissione:
  - **trasparenza:** la porta d'ingresso conduce, quella di retroazione è aperta;
  - **memorizzazione:** la porta d'ingresso è aperta e quella di retroazione chiude l'anello dei due invertitori.

![[lez006-latch-p11-latch-statico.png]]
*Lez006 p.11: le due configurazioni del latch statico.*

### Il flip-flop master-slave (Lez006 pp. 12–13)
Due latch in cascata, trasparenti sui **livelli opposti** del clock.
- **ck = 0:** il master segue D, lo slave tiene Q.
- **Fronte di salita:** il master si chiude e congela D; lo slave diventa trasparente e lo porta su Q.
- **ck = 1:** il master è chiuso, le variazioni di D non arrivano a Q.

Non esiste mai un cammino trasparente da D a Q: l'uscita cambia solo sul fronte.

![[lez006-latch-p13-master-slave-tg.png]]
*Lez006 p.13: il master-slave a porte di trasmissione (T1 e T2 nel master, T3 e T4 nello slave).*

---

## 16. I tempi di un flip-flop (Lez006 pp. 14–21)

### Le tre metriche (Lez006 pp. 14–16)

| Parametro | Definizione |
|---|---|
| **Setup** $t_s$ | tempo minimo per cui D deve essere **stabile prima** del fronte |
| **Hold** $t_h$ | tempo minimo per cui D deve restare **stabile dopo** il fronte |
| **Clock-to-q** $t_q$ | ritardo con cui l'uscita **cambia dopo** il fronte |

✍️ Appunti Lez006 p.3: setup e hold caratterizzano il **funzionamento corretto**; se non si rispettano il latch può finire nello stato metastabile. $t_q$ è invece un **termine di prestazioni**.

![[lez006-latch-p16-clock-to-q.png]]
*Lez006 p.16: $t_s$, $t_h$ e $t_q$ attorno al fronte.*

### Stima per il master-slave (Lez006 pp. 17–21)
Ipotesi: tutti gli invertitori hanno ritardo $t_i$, tutte le porte di trasmissione $t_m$.
- **Setup (p.18):** prima del fronte il dato deve avere lo stesso valore ai due capi di T2, la retroazione del master: $t_s = 3\,t_i + t_m$.
- **Clock-to-q (p.19):** sul fronte il dato attraversa T3 e l'invertitore dello slave: $t_q = t_i + t_m$.
- **Hold (p.20):** sul fronte T1 si interdice, quindi il dato non deve restare stabile dopo: $t_h = 0$.

✍️ Appunti Lez006 p.4: l'invertitore d'ingresso «fa da guardia» per l'hold. Il suo ritardo permette di dire $t_h = 0$ e protegge da variazioni appena dopo il fronte.

**Conclusioni (p.21):**
- il **ritardo complessivo** del flip-flop è **$t_s + t_q$**, e non è affatto trascurabile, soprattutto per il setup. ✍️ Negli appunti (p.4) fra i due percorsi c'è il tempo a disposizione della logica combinatoria: il periodo deve contenere $t_q$, il ritardo della logica e $t_s$;
- **$t_q > t_h$** è una condizione favorevole: permette di realizzare registri a scorrimento senza difficoltà, perché il flip-flop a monte cambia la sua uscita solo dopo $t_q$, quando l'hold di quello a valle è già rispettato.

![[lez006-latch-p18-ms-setup-percorso.png]]
*Lez006 p.18: il percorso del setup.*

---

## 17. Reset, enable e problemi del clock (Lez006 pp. 22–28)

### Reset (Lez006 pp. 22–24)
- **Sincrono:** ha effetto sul **successivo fronte** del clock. Basta una porta davanti a D; non serve cambiare il flip-flop.
- **Asincrono:** porta Q = 0 **subito**, indipendentemente dal clock. Bisogna **spezzare gli anelli di retroazione** e portare i nodi interni ai valori che hanno con D = Q = 0. Si sostituiscono alcuni invertitori con porte **NOR** che hanno il reset come secondo ingresso.

### Caricamento condizionale (Lez006 pp. 25–26)
- **Clock gating** (AND fra clock ed enable): richiede particolare attenzione:
  - il registro può acquisire i dati sulle **commutazioni di en** invece che del clock;
  - la porta introduce un **ritardo sul clock** (*clock skew*), che può compromettere il funzionamento del sistema sequenziale;
  - è però utile per ridurre la potenza dissipata.
- **Soluzione robusta:** un **multiplexer davanti a D**, comandato da enable, che con enable = 0 riporta Q su D. Il clock non viene toccato.

### Clock overlap (Lez006 pp. 27–28)
Le porte di trasmissione usano ck e $\overline{ck}$, che non commutano esattamente insieme:
- **overlap 1-1:** tutti gli NMOS delle porte di trasmissione conducono insieme;
- **overlap 0-0:** tutti i PMOS conducono insieme.

Master e slave possono essere trasparenti contemporaneamente. L'overlap va **minimizzato**, e il flip-flop va simulato in tutte le condizioni operative. ✍️ Negli appunti (p.4) il rimedio è il flip-flop **true single phase**, con un solo clock.

![[lez006-latch-p27-clock-overlap.png]]
*Lez006 p.27: l'overlap fra ck e $\overline{ck}$.*

**Limiti dei flip-flop a porte di trasmissione (p.28):**
- tempo di setup elevato;
- carico capacitivo elevato sul clock;
- clock overlap.

---

## 18. Registri avanzati (Lez006 pp. 29–44)

| Architettura | Idea | Pregi e problemi |
|---|---|---|
| **Latch SRAM** (pp. 29–30) | bistabile più due reti di NMOS in serie (clk e D) che forzano un nodo a 0 | **dimensionamento a rapporto**: il PMOS dell'invertitore deve essere «debole» rispetto alla serie dei due NMOS. ✍️ Rendere deboli i pull-up rallenta il circuito |
| **SRAM single-transistor-clocked** (p.31) | un solo transistore di clock condiviso | durante l'overlap fra D e $\overline D$ il latch può diventare metastabile |
| **SRAM duale** (p.32) | trasparente per clk = 0 | gli NMOS degli invertitori devono essere deboli rispetto a due PMOS in serie, con $W/L$ molto elevati |
| **Registro SRAM-based** (p.33) | latch SRAM e latch duale in master-slave | non richiede di invertire il clock: **TSPC**, niente overlap |
| **Latch SRIS** (pp. 34–37) | rete di PMOS in serie all'alimentazione | **non è a rapporto**: in scrittura il lato da scrivere non è alimentato; in memorizzazione il PMOS di clock alimenta il bistabile. Registro in master-slave con un SRIS duale |
| **Logica embedded** (p.38) | un latch che incorpora una funzione (AND/NAND) | — |
| **Sense-amplifier** (pp. 39–42) | sense-amplifier più latch SR a NAND. clk = 0: precarica ($\bar S=\bar R=1$). Fronte 0 → 1: valutazione, una delle due uscite va a 0, poi ogni variazione di D è ignorata | edge-triggered **senza** essere due latch in cascata; **molto veloce**, setup molto piccolo; il clock-to-q si migliora cambiando il latch a NAND |
| **Latch impulsati** (pp. 43–44) | un solo latch, trasparente per un brevissimo impulso generato sul fronte | la finestra di trasparenza dura quanto il ritardo di **tre invertitori** |

![[lez006-latch-p41-sa-valutazione.png]]
*Lez006 p.41: la valutazione del registro sense-amplifier.*

---

## 19. Le interconnessioni: parametri parassiti (Lez008 pp. 1–18)

### Perché contano (Lez008 pp. 2–5)
- Negli schemi logici i collegamenti sono **ideali**. In realtà sono layer fisici con **resistenza e capacità parassite**, che possono influenzare significativamente le prestazioni.
- I collegamenti sono linee di **metal**, separate da strati di **ossido**; le **vie** collegano livelli diversi. Le tecnologie attuali hanno **oltre 10 livelli** di metal.

![[lez008-interconnessioni-p6-layers-intel-65nm.png]]
*Lez008 p.6: i livelli di interconnessione del processo Intel 65 nm.*

### Quali parassiti (Lez008 p.7)
- Capacità, resistenze e induttanze.
- **L'induttanza si può quasi sempre trascurare** nei circuiti digitali: le interconnessioni sono così brevi che il suo effetto è ininfluente. ✍️ (p.3) Dipende dallo spessore dei fili, quindi dentro il chip è trascurabile.
- **L'effetto di R e C diventa sempre più rilevante con lo scaling.**

### Capacità di una linea (Lez008 pp. 10–12)
Linea di lunghezza $L$, larghezza $W$, spessore $H$, a distanza $T$ dal piano sottostante (substrato o un altro metal). $W$ e $L$ le sceglie il progettista; $T$ dipende dalla tecnologia e dal livello di metal.
- **Capacità d'area**, come un condensatore piano: $C_1 = \varepsilon WL/T = C'A$.
- **Capacità di bordo**, perché lo spessore $H$ non è trascurabile: $C_2 \propto 2WH + 2LH = p\,H$ (Lez008 p.11), cioè è **proporzionale all'area delle facce laterali**, non uguale. Il fattore di proporzionalità è una costante di tecnologia $k$ (capacità per unità di area, F/µm²), quindi $C_2 = k\,H\,p = C''p$ con $C'' = kH$ (F/µm) e $p$ perimetro. $2WH + 2LH$ è un'area, non una capacità.
- **Totale:** $C = C'A + C''p$. $C'$ e $C''$ dipendono dal layer e da quello sottostante.
- Per $L \gg W$:
$$C = C'WL + 2C''(W+L) \approx (C'W + 2C'')\,L = C_L\,L$$
Si parla quindi di **capacità per unità di lunghezza**.

![[lez008-interconnessioni-p12-capacita-area-perimetro.png]]
*Lez008 p.12: capacità d'area e capacità di bordo.*

### Capacità fra linee adiacenti (Lez008 pp. 13–17)
- Due linee affiancate sullo stesso layer hanno una capacità **laterale**, proporzionale a $L/d$. Spesso è **la componente predominante**, specialmente per i livelli alti (metal 7, 8).
- In pratica la struttura è molto più complessa: la capacità fra due linee dipende anche dai layer sopra e sotto.
- Il calcolo esatto è molto oneroso, quindi si fa un'**estrazione basata su regole**:
  - si pre-caratterizza la tecnologia una sola volta, calcolando le capacità di alcune configurazioni rappresentative;
  - si memorizzano in tabelle;
  - delle regole permettono di estrapolare i valori per le geometrie reali.

![[lez008-interconnessioni-p13-capacita-laterale.png]]
*Lez008 p.13: la capacità fra linee adiacenti.*

### Resistenza (Lez008 pp. 19–20)
$$R = \rho\,\frac{L}{HW} = R_\square\,\frac{L}{W}$$
- $R_\square = \rho/H$ è la **resistenza di strato** (*sheet resistance*), in Ω per quadrato. Due conduttori con lo stesso rapporto $L/W$ hanno la stessa resistenza.
- Anche le **vie** hanno una resistenza: spesso se ne mettono **più in parallelo** per ridurla.

![[lez008-interconnessioni-p19-resistenza-sheet.png]]
*Lez008 p.19: la resistenza di strato.*

### Stimare i fili prima del layout (Lez002 pp. 24–28)
I parassiti si conoscono solo a layout fatto, ma servirebbero già in sintesi. Se dopo il place and route le prestazioni non bastano, servono altre iterazioni fino alla **chiusura del timing**.
- **Wireload model:** la capacità di un filo si stima in funzione del **fan-out** e dell'**area del blocco**, da statistiche su circuiti precedenti. È solo indicativo: due net con fan-out 1 ricevono la stessa capacità anche se una è molto più lunga.
- **Sintesi fisica:** già in sintesi si fa un place and route di tentativo; poi l'**in-place optimization** modifica le net critiche aggiungendo buffer, cambiando le dimensioni delle celle o risintetizzando.

---

## 20. Modelli e calcolo del ritardo dei fili (Lez008 pp. 21–41)

### I modelli (Lez008 pp. 22–24)
Si può rappresentare un filo come:
- ideale, senza parassiti;
- capacità concentrata;
- R e C concentrate;
- R e C distribuite.

Il filo si divide in segmenti, e per ogni segmento si calcolano R e C. Si vuole il ritardo fra l'ingresso del driver e gli ingressi del fan-out. Il driver si rappresenta con la sua resistenza switch-level $R_n$; ogni capacità di nodo include anche gli ingressi delle porte collegate. ✍️ (p.24) Risolvere il circuito esatto è un problema differenziale con tante variabili quante capacità, quindi si preferisce un modello semplificato.

![[lez008-interconnessioni-p22-modelli.png]]
*Lez008 p.22: i modelli del filo.*

### L'Elmore delay (Lez008 pp. 25–27)
Si approssima la dinamica verso un nodo d'uscita come quella di un **semplice circuito RC**, con una sola costante di tempo:
$$\tau_i = \sum_k C_k\,R_{k,i},\qquad t_{p,i} \approx 0.69\,\tau_i$$
- $R_{k,i}$ è la **resistenza in comune** fra il cammino dal nodo d'uscita $i$ a massa e il cammino dal nodo $k$ a massa (con il nodo d'ingresso a massa);
- $R_{k,i} = R_{i,k}$.

Esempio della slide (rete ad albero, uscita nel nodo 4):
$$\tau_4 = C_1R_1 + C_2R_1 + C_3(R_1+R_3) + C_4(R_1+R_3+R_4) + C_5(R_1+R_3)$$
Per un'altra uscita (il nodo 2) la costante cambia:
$$\tau_2 = C_1R_1 + C_2(R_1+R_2) + C_3R_1 + C_4R_1 + C_5R_1$$

![[lez008-interconnessioni-p28-elmore.png]]
*Lez008 p.28: l'Elmore delay.*

### La linea distribuita (Lez008 pp. 28–32)
Una linea di lunghezza $L$, pilotata da un generatore ideale e aperta all'altro estremo, si divide in $n$ segmenti con resistenza $r\Delta L$ e capacità $c\Delta L$. Applicando Elmore all'ultimo nodo:
$$\tau = \sum_{j=1}^{n} c\Delta L\;j\,r\Delta L = \frac{n(n+1)}{2}\,rc\,\Delta L^2 \approx \frac12\,R_TC_T$$
con $R_T$ e $C_T$ resistenza e capacità **totali** della linea. È il **ritardo intrinseco** della linea.

Si può sostituire la linea con un **modello a T** o a **π**, equivalenti per Elmore (p.30).

![[lez008-interconnessioni-p33-modelli-t-pi.png]]
*Lez008 p.33: modelli a T e a π.*

**Il ritardo cresce con il quadrato della lunghezza (p.32).** A $W$ fissata:
- $C_T = (C'W + 2C'')\,L$;
- $R_T = \rho L/W$;
- quindi $R_TC_T = \rho\,(C' + 2C''/W)\,L^2$.

### Un filo fra due porte (Lez008 pp. 33–36)
Driver con resistenza $R_{driver}$, linea ($R_T$, $C_T$) a π, carico $C_L$:

> 🧮 $$\tau_{eq} = C_LR_{driver} + C_LR_T + C_TR_{driver} + \frac{C_TR_T}{2} = C_LR_{driver}\left(1 + \frac{C_T}{C_L} + \frac{R_T}{R_{driver}} + \frac12\,\frac{R_T}{R_{driver}}\,\frac{C_T}{C_L}\right)$$

| Termine | Significato |
|---|---|
| $C_LR_{driver}$ | il ritardo **senza** filo |
| $C_TR_{driver}$ | il filo come **sola capacità** in più |
| $C_LR_T$ | **effetto resistivo** della linea sul carico a fine linea, indipendente dal driver |
| $\frac12R_TC_T$ | **ritardo intrinseco** della linea, indipendente dal driver |

✍️ (p.33) Il ritardo intrinseco è un termine che non si può eliminare in alcun modo: non dipende dal circuito che si sta progettando. ✍️ (p.38) Per considerare trascurabili $R_T$ e $C_T$ rispetto a $R_{driver}$ e $C_L$, i rapporti devono essere inferiori al **20 %**.

![[lez008-interconnessioni-p36-linea-fra-gates.png]]
*Lez008 p.36: il filo fra due porte e il circuito equivalente.*

![[lez008-interconnessioni-p41-modelli-tau-eq.png]]
*Lez008 p.41: i modelli e il significato dei termini di $\tau_{eq}$.*

---

## 21. Esempi numerici con i fili (Lez008 pp. 42–53)

Parametri comuni: $R_\square$ = 0.1 Ω/□, $W$ = 40 nm, capacità 0.2 fF/µm; $C_{go}$ = 0.36 fF, $t_{p0}$ = 1.8 ps, $R_N$ = 7.1 kΩ.

### Esempio 1: fili corti (Lez008 pp. 42–44)
- Prima linea, 4 µm: $R = 0.1 \times 4/0.04 = 10$ Ω, $C = 0.8$ fF.
- Seconda linea, 3 µm: $R = 7.5$ Ω, $C = 0.6$ fF.
- La resistenza della linea è **trascurabile** rispetto a quella del driver: basta la sola capacità.

Ritardi con il metodo a effort, aggiungendo il filo al carico:
- invertitore 1x che pilota una NAND 2x ($2\cdot\frac43C_{go}$) e il filo: $t_{p1} = 1.8\cdot(0.96 + 0.8)/0.36 = 8.8$ ps;
- NAND 2x che pilota un invertitore 2x ($2C_{go}$) e il filo: $t_{p2} = 1.8\cdot\frac43\cdot(0.72 + 0.6)/0.96 = 3.3$ ps.

### Esempio 2: fili lunghi (Lez008 pp. 45–50)
Una NAND 6x pilota due linee che partono dalla sua uscita:
- una orizzontale di 160 µm verso una NOR 2x, la cui uscita Q ha un carico $C_A$ = 4 fF;
- una verticale di 120 µm verso un invertitore 2x, la cui uscita S ha un carico $C_B$ = 5 fF.
- Linea da 160 µm: $R = 400$ Ω, $C = 32$ fF. Linea da 120 µm: $R = 300$ Ω, $C = 24$ fF.
- Driver: $R_{6x} = R_N/6 \approx 1200$ Ω. Carichi: $C_{Qin} = 2C_{go}\cdot\frac53 = 1.2$ fF, $C_{Sin} = 2C_{go} = 0.72$ fF.
- Qui la resistenza delle linee è **confrontabile** con quella del driver: si usano i modelli a π e l'Elmore delay.

| Uscita | Fino all'ingresso della porta | Porta finale | Totale |
|---|---|---|---|
| Q | $t_{Qin}$ = 52.7 ps | $t_Q$ = 9.9 ps | **62.6 ps** |
| S | $t_{Sin}$ = 50.6 ps | $t_S$ = 12.4 ps | **63 ps** |

Il filo pesa molto più delle porte.

![[lez008-interconnessioni-p49-esempio2-ritardi.png]]
*Lez008 p.49: i ritardi dell'esempio 2.*

### Esempio 3: una linea lunga fra due invertitori 10x (Lez008 pp. 51–53)
Linea di 280 µm: $R_T = 700$ Ω, $C_T = 56$ fF. $R_{driver} = R_N/10 = 710$ Ω, $C_L = 10C_{go} = 3.6$ fF.
$$\tau_{eq} = 3.6\ \text{fF} \times 710\ \Omega\left(1 + \frac{56}{3.6} + \frac{700}{710} + \frac12\cdot\frac{700}{710}\cdot\frac{56}{3.6}\right) = 64.4\ \text{ps},\qquad t_p = 0.69\,\tau_{eq} = 44.5\ \text{ps}$$

- È **molto maggiore del FO4** (7.1 ps). ✍️ (p.52) Se il solo filo introduce un ritardo di diversi FO4, è un grave collo di bottiglia, visto che un periodo di clock vale 15–20 FO4.
- Con una linea **10 volte più lunga** (2.8 mm, fra due punti lontani del chip): $\tau_{eq} = 2.38$ ns, $t_p = 1.65$ ns.
- Si potrebbero usare invertitori più grandi, ma il ritardo **non scende mai sotto il ritardo intrinseco** della linea, $\frac12R_TC_T = 1.96$ ns: è un **limite invalicabile**.

---

## 22. I ripetitori (Lez008 pp. 54–62)

### L'idea (Lez008 p.54)
Il ritardo intrinseco cresce con il **quadrato** della lunghezza. Conviene allora **spezzare la linea** con invertitori intermedi, i **ripetitori**: il ritardo della linea diminuisce, ma si aggiungono i ritardi dei ripetitori.

✍️ (p.56) Il ripetitore è un componente **attivo**: interrompe il percorso resistivo continuo, quindi i driver sono indipendenti e il ritardo totale è la somma dei ritardi dei tratti.

### Dimezzare la linea (Lez008 pp. 55–57)
Con un ripetitore a metà (uguale al driver), il ritardo è quello di due stadi uguali con mezza linea ciascuno. Il confronto dà:
$$\tau_{finale} - \tau_{iniziale} = R_{driver}C_L - \frac{R_TC_T}{4}$$

**Il ripetitore conviene se il ritardo intrinseco della linea è almeno il doppio del ritardo senza interconnessione**, cioè se $\frac12R_TC_T > 2\,R_{driver}C_L$.

![[lez008-interconnessioni-p57-repeater-dimezzare.png]]
*Lez008 p.57: la condizione di convenienza.*

### $K$ ripetitori (Lez008 pp. 58–59)
Dividendo la linea in $K$ parti uguali:
$$\tau_{tot} = K\left[R_{driver}\left(\frac{C_T}{K} + C_L\right) + \frac{R_T}{K}\left(C_L + \frac{C_T}{2K}\right)\right] = R_{driver}C_T + R_TC_L + K\,R_{driver}C_L + \frac{R_TC_T}{2K}$$

Ponendo $d\tau_{tot}/dK = 0$:

> 🧮 $$K^* = \sqrt{\frac{R_TC_T}{2\,R_{driver}C_L}},\qquad \tau^*_{tot} = R_{driver}C_T + R_TC_L + 2\sqrt{\frac{R_{driver}C_L\,R_TC_T}{2}}$$

**Con il numero ottimo di ripetitori il ritardo cresce linearmente con $L$**: $R_TC_T$ è sotto radice, e gli altri termini sono già lineari.

![[lez008-interconnessioni-p59-repeaters-k-ottimo.png]]
*Lez008 p.59: il numero ottimo di ripetitori.*

### Gli esempi (Lez008 pp. 60–61)

| Linea | Senza ripetitori | Ritardo intrinseco | $K^*$ | Con ripetitori |
|---|---|---|---|---|
| 280 µm | 44.5 ps | $0.69\cdot\frac12R_TC_T$ = 13.5 ps ≫ $2t_{p0}$ (3.6 ps) | 2.8 → 3 | **38.9 ps**: riduzione poco rilevante |
| 2.8 mm | 1.65 ns | — | 27.7 → 28 | **389 ps**: riduzione significativa |

Il ritardo senza linea è $t_{p0}$ = 1.8 ps, perché un invertitore 10x pilota un invertitore 10x.

### Osservazioni (Lez008 p.62)
- Usare il **modello più semplice** compatibile con la precisione richiesta.
- **Le capacità hanno un ruolo fondamentale** e quasi mai si possono trascurare.
- **Le resistenze contano** quando sono confrontabili con quella del driver: le **interconnessioni globali**.
- **Caso particolare: la distribuzione del clock.** Qui le resistenze sono fondamentali, perché un ritardo sul clock, che sincronizza tutto il sistema, può causare errori di timing (§17).

---

## 23. Disturbi: il crosstalk (Lez008 pp. 63–78)

Il **crosstalk** è dovuto all'**accoppiamento capacitivo** fra due interconnessioni adiacenti. Ha due effetti:
1. **disturbi** (commutazioni spurie): una transizione sulla linea **aggressore** provoca una commutazione spuria sulla linea **vittima**, che era ferma;
2. **variazione dei ritardi**: i ritardi su una linea cambiano se le linee vicine commutano insieme.

![[lez008-interconnessioni-p64-crosstalk.png]]
*Lez008 p.64: aggressore e vittima.*

### Vittima flottante (Lez008 pp. 65–66)
Il nodo vittima è **flottante** quando non è collegato attivamente a nessuna sorgente di tensione, né all'alimentazione né a massa. Succede nei **circuiti dinamici**: il livello logico è mantenuto solo dalla capacità del nodo. Esempio: un **latch dinamico** con clock in memorizzazione, con il dato salvato su $C_Y$ (lo stesso latch dinamico del §15).

Una commutazione $\Delta V_X$ dell'aggressore si ripartisce su un **partitore capacitivo**:
$$\Delta V_Y = \frac{C_{XY}}{C_Y + C_{XY}}\,\Delta V_X$$

**Il livello logico della vittima viene alterato in modo irreversibile.** Le logiche dinamiche sono molto sensibili al crosstalk, e per questo **si evitano nelle strutture a celle standard**: il routing automatico non permette di controllare con precisione il crosstalk sui nodi flottanti.

![[lez008-interconnessioni-p66-crosstalk-flottante.png]]
*Lez008 p.66: il partitore capacitivo sul nodo flottante.*

### Vittima pilotata (Lez008 pp. 67–68)
Se la vittima è pilotata da una porta, il driver **riporta il nodo** al suo valore: il disturbo è **transitorio**. Con $R_X$ e $R_Y$ resistenze equivalenti di aggressore e vittima:
- l'ampiezza del disturbo $\Delta V_Y$ è tanto maggiore quanto **più rapida** è la commutazione dell'aggressore;
- è tanto minore quanto **più piccola è $R_Y$**;
- il transitorio si estingue con costante di tempo $\tau_Y = R_Y\,(C_Y + C_{XY})$.

![[lez008-interconnessioni-p68-crosstalk-pilotato.png]]
*Lez008 p.68: la vittima pilotata.*

### Come limitarlo (Lez008 pp. 69–71)
- **Evitare le logiche dinamiche**; se ci sono, proteggere i nodi flottanti dal passaggio di linee aggressori.
- Rendere i **tempi di salita e discesa** più grandi possibile; questo però **peggiora i ritardi**.
- Evitare che due linee corrano **parallele e vicine** per lunghi tratti.
- Usare **linee o strati di schermo**: fra due linee adiacenti, o fra due linee sovrapposte, si inserisce una linea (o uno strato) a potenziale costante, massa o alimentazione. Le capacità di crosstalk diventano **capacità verso massa**. Il prezzo è più area e più risorse di routing.
- Usare tecniche di **cancellazione**, come gli **staggered repeaters**: con ripetitori sfalsati, ogni segmento della vittima vede sia un fronte di salita sia uno di discesa dell'aggressore. La cancellazione non è perfetta, per i ritardi lungo i segmenti, ma il crosstalk diminuisce.

![[lez008-interconnessioni-p70-schermatura.png]]
*Lez008 p.70: linee e strati di schermo.*

![[lez008-interconnessioni-p71-staggered-repeaters.png]]
*Lez008 p.71: i ripetitori sfalsati.*

### Crosstalk e ritardi (Lez008 pp. 72–77)
Tre linee adiacenti; ognuna ha la capacità $C_G$ del fan-out, e fra linee vicine c'è la capacità di crosstalk $C_C$. Si guarda la linea centrale, pilotata da una resistenza $R$, e si definisce $r = C_C/C_G$.

| Linea vicina | Tensione ai capi di $C_C$ | Effetto |
|---|---|---|
| commuta **nello stesso verso** | nulla | $C_C$ **non conta** |
| **ferma** | varia come quella di $C_G$ | $C_C$ si **somma** a $C_G$ |
| commuta **in verso opposto** | varia del **doppio** | $C_C$ conta **due volte** |

Per esempio:
- entrambe le vicine nello stesso verso: $t_p = 0.69\,RC_G = t_{p0}$;
- una vicina ferma: $t_p = 0.69\,R\,(C_C + C_G) = t_{p0}\,(1+r)$;
- una vicina opposta: $t_p = 0.69\,R\,(2C_C + C_G) = t_{p0}\,(1+2r)$.

✍️ (p.76) Nel caso opposto la tensione su $C_C$ varia di $V_{DD} - (-V_{DD}) = 2V_{DD}$, quindi la carica da fornire è $Q = V_{DD}\,(2C_C + C_G)$.

**In generale** $t_p = t_{p0}\,g$, con:

| bit $k-1$ | bit $k$ | bit $k+1$ | $g$ |
|---|---|---|---|
| ↑ | ↑ | ↑ | 1 |
| ↑ | ↑ | — | $1+r$ |
| ↑ | ↑ | ↓ | $1+2r$ |
| — | ↑ | — | $1+2r$ |
| — | ↑ | ↓ | $1+3r$ |
| ↓ | ↑ | ↓ | $1+4r$ |

- Per il **ritardo massimo** si usa il caso peggiore, $t_p = t_{p0}\,(1+4r)$.
- Per il **ritardo minimo**, $t_p = t_{p0}$.

✍️ (p.77) Il ritardo dipende dinamicamente dalle commutazioni delle linee vicine, quindi non si può calcolare in modo sistematico; e si stanno considerando solo le linee di lato, non quelle sopra e sotto. ✍️ (p.78) Il crosstalk potrebbe provocare un ritardo sul clock che invaliderebbe la funzionalità del circuito.

![[lez008-interconnessioni-p77-crosstalk-tabella.png]]
*Lez008 p.77: il fattore di ritardo in funzione delle commutazioni vicine.*

---

## 24. Lo scaling delle interconnessioni (Lez008 pp. 79–88)

Con lo scaling le dimensioni si riducono di un fattore $x > 1$. Le interconnessioni si dividono in tre classi:
- **locali:** collegano porte vicine; la loro lunghezza si riduce di $x$;
- **intermedie:** collegano sottosistemi diversi; per l'aumento di complessità la loro lunghezza **resta costante**;
- **globali:** la loro lunghezza **cresce** di un fattore $y$.

Considerando solo la capacità per unità di area (Lez008 p.83), con $W$, $H$, $t$ ridotti di $x$:

| | Locali | Intermedie | Globali |
|---|---|---|---|
| $W$, $H$, $t$ | $1/x$ | $1/x$ | $1/x$ |
| $L$ | $1/x$ | 1 | $y$ |
| $R = \rho L/(WH)$ | $x$ | $x^2$ | $x^2y$ |
| $C = \varepsilon WL/t$ | $1/x$ | 1 | $y$ |
| **$RC$** | **1** | **$x^2$** | **$x^2y^2$** |

**Lo scaling rende più veloci le porte, ma può aumentare il ritardo dei fili**, soprattutto di quelli globali (p.84). I rimedi:
- materiali con **resistenza di strato minore**: dall'alluminio al **rame**;
- isolanti con **costante dielettrica ridotta** (*low-k*);
- **scaling selettivo.**

### Non ridurre lo spessore $H$ (Lez008 pp. 85–87)

| | Locali | Intermedie | Globali |
|---|---|---|---|
| $R$ | 1 | $x$ | $xy$ |
| $C$ | $1/x$ | 1 | $y$ |
| **$RC$** | **$1/x$** | **$x$** | **$xy^2$** |

Il ritardo diminuisce, soprattutto per le linee globali, ma ci sono effetti negativi:
- aumentano le **capacità di crosstalk**, perché le linee sono più alte e più vicine;
- le **capacità perimetrali** pesano di più.

**Scaling selettivo:** $H$ si mantiene costante solo per i **livelli di metal superiori** (per esempio metal 5 e 6), dedicati alle interconnessioni globali. Questi livelli hanno:
- **resistenza di strato minore**;
- **maggiori capacità di crosstalk**;
- regole di progetto meno aggressive su dimensioni e distanze minime.

![[lez008-interconnessioni-p87-scaling-selettivo.png]]
*Lez008 p.87: lo scaling selettivo.*

---

## 25. Potenza, glitch e temperatura: perché i ritardi contano anche per i consumi

### Potenza statica e dinamica (Appunti Testabilità p.1 ✍️, Lez003 pp. 42, 47)
| Potenza | Relazione | Da cosa dipende |
|---|---|---|
| **Statica** | $P_{stat} = I_{leak}\cdot V_{DD}$ | dalle correnti di perdita, quindi dal **numero di porte** |
| **Dinamica** | $P_{dyn} = \alpha\,C_L\,V_{DD}^2\,f$ | dal **numero di commutazioni** dei nodi (fattore di attività $\alpha$) |

- La corrente di OFF di un MOS spento, $I_{OFF}$, provoca una dissipazione statica **non trascurabile** (Lez003 p.42).
- Con la temperatura $I_{OFF}$ cresce **esponenzialmente**: la tensione termica è proporzionale alla temperatura e la soglia diminuisce (Lez003 p.47).

### Temperatura e ritardo (Lez003 p.33)
Quando la temperatura aumenta:
1. **mobilità e velocità** dei portatori diminuiscono: la corrente di saturazione **diminuisce**, quindi il ritardo aumenta;
2. la **soglia** diminuisce: la corrente **aumenta**, quindi il ritardo diminuisce.

- Se prevale il primo effetto, il caso critico per la velocità è la **temperatura massima**; se prevale il secondo, la **minima**.
- Nelle ultime generazioni tende a prevalere il secondo.
- Per questo le celle si caratterizzano in più condizioni: nella tabella NAND3 della Lez002 (p.34) i ritardi a 1.2 V e 125 °C sono circa tre volte quelli a 1.6 V e −40 °C.

### I glitch (Lezione4.pdf p.4 ✍️, Appunti Testabilità pp. 1–2 ✍️)
- Se i segnali arrivano a una porta lungo cammini con **ritardi diversi**, l'uscita può **commutare più volte** prima di stabilizzarsi: sono transizioni spurie, i **glitch**.
- Ogni commutazione carica e scarica le capacità, quindi i glitch fanno **dissipare potenza dinamica** inutilmente: è un problema che si aggiunge al ritardo.
- **La soluzione è avere ritardi uguali su tutti i percorsi**: rallentare i segnali più veloci oppure velocizzare il percorso critico, ottimizzandolo.
- Esempio degli appunti (filtro FIR): sommare i prodotti con una **cascata lineare** di sommatori dà ritardi sbilanciati e glitch, con un cammino critico che cresce come $O(N)$. Un **albero di sommatori** bilancia i tempi di arrivo, elimina i glitch e riduce il cammino critico a $O(\log_2 N)$.
- **Cammino critico:** è il percorso combinatorio più lungo fra due registri, $t_{crit} = \max\left(\sum t_{delay}\right)$. Un $t_{crit}$ minore permette una frequenza di clock più alta.

---

## 26. Formulario

| Formula | Dove |
|---|---|
| $C_G = WL\,C'_{ox}$, $C'_{ox} = \varepsilon_{ox}/t_{ox}$ | Lez003 p.6 |
| $I_{sat} = B(V_{GS}-V_T)^\alpha(1+\lambda V_{DS})$, $B \propto W$ | Lez003 pp. 26–28 |
| $t_p = (t_{pLH}+t_{pHL})/2$, misurato a $V_{DD}/2$ | Lez004 p.4 |
| $t_{pLH} \simeq C\,(V_{DD}/2)/[B_P(V_{DD}-\lvert V_{TP}\rvert)^{\alpha_P}]$ | Lez004 p.6 |
| $t_p = 0.69\,RC$, $R = V_{DD}/(1.4\,I_{sat})$ | Lez004 pp. 9–10 |
| $(W/L)_P \approx 2(W/L)_N$ | Lez004 p.12 |
| $C_L = C_W + \sum W_iL_iC'_{ox}$ | Lez004 p.13 |
| $FO4 = 0.69\,R\cdot4C_{go}$; $t_{p0} = 0.69\,R_oC_{go} = FO4/4$ | Lez004 p.19, Lez005 p.4 |
| $t_p = t_{p0}\,g\,h$, $h = C_L/C_{in}$, $g = C_{in}/C_{inv}$ | Lez005 p.7 |
| $g$: INV 1, NAND2 4/3, NAND3 5/3, NOR2 5/3, NOR3 7/3 | Lez005 p.8 |
| $G = \prod g_i$, $H = C_{out}/C_{in}$, $F = GH$ | Lez005 pp. 18–22 |
| $f_{opt} = F^{1/N}$, $t_{p,min} = N F^{1/N} t_{p0}$ | Lez005 pp. 23–25 |
| Ripple-carry: $X_i = \sqrt2X_c$, $T_{min} = 2\sqrt2\,t_{p0}$ per bit | Lez005 pp. 31–32 |
| Master-slave: $t_s = 3t_i + t_m$, $t_q = t_i + t_m$, $t_h = 0$ | Lez006 p.21 |
| $C \approx (C'W + 2C'')L$; $R = R_\square L/W$ | Lez008 pp. 12, 19 |
| Elmore: $\tau_i = \sum_k C_kR_{k,i}$, $t_p \approx 0.69\,\tau$ | Lez008 p.27 |
| Linea distribuita: $\tau \approx \frac12 R_TC_T \propto L^2$ | Lez008 pp. 29–32 |
| $\tau_{eq} = C_LR_d + C_LR_T + C_TR_d + \frac12C_TR_T$ | Lez008 p.33 |
| Un ripetitore conviene se $\frac12R_TC_T > 2R_dC_L$ | Lez008 p.57 |
| $K^* = \sqrt{R_TC_T/(2R_dC_L)}$ | Lez008 p.59 |
| Crosstalk flottante: $\Delta V_Y = \frac{C_{XY}}{C_Y+C_{XY}}\Delta V_X$; pilotato: $\tau_Y = R_Y(C_Y+C_{XY})$ | Lez008 pp. 66–68 |
| Crosstalk e ritardi: $t_p = t_{p0}(1 + k\,r)$, $r = C_C/C_G$, $0 \le k \le 4$ | Lez008 p.77 |
| Scaling: $RC$ locali 1, intermedie $x^2$, globali $x^2y^2$ | Lez008 p.83 |
| $P_{stat} = I_{leak}V_{DD}$; $P_{dyn} = \alpha C_LV_{DD}^2f$ | Appunti Testabilità ✍️ |

---

## 27. Domande di verifica

**Porte e ritardo**
1. Perché in una porta CMOS conduce una sola rete alla volta? Cosa garantisce?
2. Definire $t_{pLH}$, $t_{pHL}$ e $t_p$. Ricavare la stima a corrente costante.
3. Da dove viene $t_p = 0.69\,RC$? Come si ricava $R = V_{DD}/(1.4\,I_{sat})$, e perché $R \propto 1/W$?
4. Perché il PMOS dell'invertitore simmetrico è largo il doppio?
5. Cos'è il FO4 e perché non dipende da $W_o$?
6. Perché nell'esempio a due stadi la simulazione dà il secondo stadio più lento del calcolo?
7. Dimensionare una porta complessa sul cammino peggiore.

**Effort**

8. Definire $t_{p0}$, $h$, $g$; quali dipendono dalla tecnologia, dal dimensionamento, dalla funzione?
9. Calcolare il logical effort di un ingresso di una porta complessa. Perché $g$ è una caratteristica del singolo segnale?
10. Perché $G$, $H$ e $F$ non dipendono dal dimensionamento? Perché all'ottimo gli effort sono uguali?
11. Dimensionare in modo ottimo un cammino; dimensionare la cella carry del ripple-carry.
12. Perché con fili o diramazioni $H \neq C_{out}/C_{in}$? Cosa cambia nel reconvergent fanout?
13. Quali sono i limiti del metodo a effort?

**Latch e flip-flop**

14. Latch e flip-flop; bistabile e metastabilità; latch dinamico e statico.
15. Master-slave: come funziona; ricavare $t_s$, $t_q$, $t_h$; perché $t_q > t_h$ è favorevole.
16. Reset sincrono e asincrono; clock gating e i suoi rischi; clock overlap.
17. Latch SRAM e logica a rapporto; SRIS; sense-amplifier; latch impulsati.

**Interconnessioni e disturbi**

18. Capacità d'area, di bordo e laterale; resistenza di strato; perché si trascura l'induttanza.
19. Elmore delay: definizione e calcolo su una rete ad albero.
20. Perché il ritardo intrinseco di una linea cresce con $L^2$? Significato dei quattro termini di $\tau_{eq}$.
21. Quando conviene un ripetitore? Numero ottimo e andamento del ritardo con $L$.
22. Crosstalk con vittima flottante e pilotata; come limitarlo; effetto sui ritardi (da $t_{p0}$ a $t_{p0}(1+4r)$).
23. Scaling di fili locali, intermedi e globali; rame, low-k, scaling selettivo.
24. Perché la distribuzione del clock è un caso critico per le resistenze dei fili?
25. Potenza statica e dinamica; perché i glitch consumano e come si evitano.

_Aggiornato: 2026-11-01 — ripasso riscritto dai PDF di `raw/` (Lez003–Lez006, Lez008, Lez002 e appunti a mano)_
