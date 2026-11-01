---
tipo: esame
titolo: "Ripasso — porte logiche, ritardi, effort, latch e flip-flop, interconnessioni e disturbi"
fonti_raw: ["Lez003-MOS.pdf", "Lez004-Richiami CMOS.pdf", "Lez005-effort.pdf", "lezione5_appunti_a_mano.pdf", "Lezione4.pdf", "Lez006-latch-registri.pdf", "Lez008-interconnessioni.pdf", "Lez002-TecnicheDiProgetto.pdf", "Appunti Architetture Digitali e Testabilita.pdf"]
---

# Ripasso — porte logiche, ritardi, effort, latch e flip-flop, interconnessioni e disturbi

> Tutto il contenuto viene dai PDF in `raw/`. Ogni sezione indica nel titolo da quale PDF e da quali pagine viene (numero di pagina del PDF: nella Lez008 è più alto del numero di slide, perché il PDF contiene pagine di appunti). Le parti tratte da **appunti a mano** sono segnate ✍️: possono contenere errori di trascrizione.
>
> Il filo che lega gli argomenti è uno solo: **quanto tempo impiega un segnale ad andare da un registro al successivo**. Questo tempo dipende da:
> - le porte attraversate (parti 1–3);
> - i fili che le collegano (parte 5);
> - i disturbi fra fili vicini (parte 6);
> - i registri ai due estremi (parte 4).

## Indice

1. [Porta CMOS e ritardo di propagazione](#1-porta-cmos-e-ritardo-di-propagazione)
2. [Porte complesse e dimensionamento](#2-porte-complesse-e-dimensionamento)
3. [Electrical e logical effort](#3-electrical-e-logical-effort)
4. [Latch e flip-flop](#4-latch-e-flip-flop)
5. [Interconnessioni e ritardo](#5-interconnessioni-e-ritardo)
6. [Disturbi: crosstalk, glitch, problemi del clock](#6-disturbi-crosstalk-glitch-problemi-del-clock)
7. [Formulario](#7-formulario)
8. [Domande di ripasso](#8-domande-di-ripasso)

---

## 1. Porta CMOS e ritardo di propagazione

### 1.1 La porta CMOS e l'invertitore (Lez004 pp. 2–3)

Una porta CMOS ha due reti:
- una **rete di pull-up** di **PMOS**, che porta l'uscita a 1;
- una **rete di pull-down** di **NMOS**, che porta l'uscita a 0.

**Per ogni combinazione degli ingressi conduce una sola delle due reti.** Questo garantisce:
- uscita esattamente $V_{DD}$ oppure 0;
- potenza statica minima.

Ogni ingresso pilota **entrambe** le reti.

**Invertitore:** un PMOS di pull-up e un NMOS di pull-down. I livelli logici sono $V_{OH} = V_{DD}$ e $V_{OL} = 0$, qualunque siano le dimensioni dei MOS. Lo studio di una porta complessa si riconduce a quello di un **invertitore equivalente**.

![[lez004-cmos-p2-porta-cmos-pun-pdn.png]]

### 1.2 Definizione del ritardo (Lez004 p.4)

- Livello di riferimento: $(V_{OH}+V_{OL})/2 = V_{DD}/2$.
- Il ritardo va dall'istante in cui l'**ingresso** attraversa $V_{DD}/2$ all'istante in cui l'**uscita** lo attraversa.
- Le due commutazioni dell'uscita hanno ritardi diversi:
  - $t_{pLH}$: uscita da 0 a 1;
  - $t_{pHL}$: uscita da 1 a 0.

$$t_p = \frac{t_{pLH} + t_{pHL}}{2}$$

![[lez004-cmos-p4-ritardo-definizioni.png]]

### 1.3 Stima a corrente costante (Lez004 pp. 5–7; modello del MOS da Lez003 pp. 24–28)

- **$t_{pLH}$:** la capacità d'uscita si **carica attraverso il PMOS**, mentre l'NMOS è spento.
- **$t_{pHL}$:** si **scarica attraverso l'NMOS**, mentre il PMOS è spento.

Si suppone che il MOS acceso resti **in saturazione** per tutta la commutazione. Con il modello α-power della Lez003, trascurando $(1+\lambda V_{SD})$, la corrente è costante:
$$I_P = B_P\,(V_{DD}-|V_{TP}|)^{\alpha_P} = \text{cost.}$$

Dalla legge del condensatore $i = C\,dv/dt$, con corrente costante l'uscita varia linearmente. Sostituendo la derivata con il rapporto incrementale, $I_P = C\,\Delta V/\Delta T$, quindi $\Delta T = C\,\Delta V/I_P$, con $\Delta V = V_{DD}/2$:

$$t_{pLH} \simeq C\,\frac{V_{DD}/2}{B_P\,(V_{DD}-|V_{TP}|)^{\alpha_P}},\qquad t_{pHL} \simeq C\,\frac{V_{DD}/2}{B_N\,(V_{DD}-V_{TN})^{\alpha_N}}$$

Da dove viene la corrente (Lez003):
- **$B$ è proporzionale a $W$**, perché $L$ è sempre la minima della tecnologia (Lez003 p.28);
- **$\alpha$ è fra 1 e 2**, e si avvicina a 1 nei dispositivi a canale corto per la saturazione della velocità (Lez003 p.26).

![[lez004-cmos-p5-carica-scarica.png]]

### 1.4 Il modello switch-level (Lez004 pp. 8–11)

Ogni MOS si vede come **un interruttore in serie a una resistenza equivalente** ($R_N$ o $R_P$).

Nella salita la capacità si carica attraverso $R_P$:
$$v_O(t) = V_{DD}\left(1 - e^{-t/(R_PC)}\right)$$

Imponendo $v_O = V_{DD}/2$ si ha $e^{-t/R_PC} = 1/2$, quindi $t_{pLH} = R_PC\ln 2$:

> 🧮 $$t_{pLH} = 0.69\,R_P\,C,\qquad t_{pHL} = 0.69\,R_N\,C$$

Uguagliando queste espressioni alla stima a corrente costante si ricava la resistenza equivalente:

> 🧮 $$R_P = \frac{t_{pLH}}{0.69\,C} \simeq \frac{V_{DD}}{1.4\,B_P\,(V_{DD}-|V_{TP}|)^{\alpha_P}} = \frac{V_{DD}}{1.4\,I_{satp}},\qquad R_N \simeq \frac{V_{DD}}{1.4\,I_{satn}}$$

**Le $R$ sono inversamente proporzionali a $B$, quindi inversamente proporzionali a $W/L$.** Per stimare i ritardi i MOS si possono trattare come **resistenze** che diminuiscono quando il MOS si allarga.

![[lez004-cmos-p9-rc-carica.png]]

### 1.5 Invertitore simmetrico (Lez004 p.12)

- Conviene avere $t_{pLH} \simeq t_{pHL}$, quindi **$R_P \approx R_N$**.
- Le **lacune hanno mobilità minore** degli elettroni, quindi il PMOS deve essere più largo:

$$R_P \approx R_N \iff (W/L)_P \approx 2\,(W/L)_N$$

Il fattore dipende dalla tecnologia; **nel corso si usa 2**. La slide scrive per refuso «$2(W/L)_P$».

### 1.6 Capacità di carico (Lez004 p.13)

Il carico di una porta (il **driver**) ha due parti:
- **$C_W$**, la capacità delle **interconnessioni**: dipende dalla lunghezza dei fili, dai livelli di metal, ecc. (parte 5);
- **$C_G$**, la capacità dei **gate pilotati** (il fan-out):

$$C_G = \sum_i W_i L_i C'_{ox}$$

La somma si estende a tutti i MOS pilotati dal driver. $C'_{ox} = \varepsilon_{ox}/t_{ox}$ è la capacità di gate per unità di area (Lez003 p.6).

![[lez004-cmos-p13-capacita-carico.png]]

### 1.7 Dimensionamento dei dispositivi (Lez004 pp. 14–15)

- **$L$** si sceglie **minima**. Ha solo effetti positivi:
  - riduce la $R$ del driver;
  - riduce la $C_G$ offerta al fan-out;
  - riduce l'area.
- **$W$** è il **grado di libertà**, in un compromesso:
  - aumentando $W$ la resistenza del driver diminuisce;
  - ma aumenta la capacità offerta alla porta a monte, e aumenta l'area.
- Della stessa porta esistono versioni **1x, 2x, 5x…**:
  - quelle grandi servono a pilotare carichi elevati;
  - quelle piccole a presentare poca capacità.

  Per esempio l'invertitore 1x ha NMOS $W_o$ e PMOS $2W_o$; il 5x ha $5W_o$ e $10W_o$.

![[lez004-cmos-p15-invertitori-1x-2x-5x.png]]

### 1.8 Esempio numerico e FO4 (Lez004 pp. 16–20)

**Dati:** $L_{min}$ = 32 nm, $V_{DD}$ = 1 V, $W_o$ = 64 nm. L'NMOS 64/32 nm ha $I_{satn}$ = 100 µA; il PMOS è largo il doppio per dare la stessa corrente; $C_{G,N}$ = 0.12 fF.

1. **Resistenza dell'invertitore 1x:**
   $$R_N = \frac{V_{DD}}{1.4\,I_{satn}} = \frac{1\ \text{V}}{1.4 \times 100\ \mu\text{A}} = 7.1\ \text{k}\Omega,\qquad R_P \simeq R_N$$
2. **Capacità d'ingresso:** il PMOS è largo il doppio, quindi $C_{go} = 3\,C_{G,N} = 0.36$ fF.
3. **Carico di 4 fF:** $t_p \simeq 0.69 \times 7.1\ \text{k}\Omega \times 4\ \text{fF} \simeq 19.6$ ps.
4. **FO4**, il ritardo di un invertitore che pilota **4 invertitori identici**:
   $$C_L = 4\,C_{go} = 1.44\ \text{fF},\qquad FO4 \simeq 0.69 \times 7.1\ \text{k}\Omega \times 1.44\ \text{fF} \simeq 7.1\ \text{ps}$$
   - **Il FO4 non dipende da $W_o$:** ingrandendo tutto, $R$ diminuisce e $C_L$ aumenta dello stesso fattore. È un **parametro della tecnologia**.
   - Il ritardo di una porta, oggi, è di una decina di ps.
5. **Due stadi con fili** (p.20): un invertitore 1x pilota un 3x; i fili valgono 4 fF dopo il primo stadio e 12 fF dopo il secondo.
   - Stadio 1: $C_{L1} = 4 + 3 \times 0.36 = 5.05$ fF (il conto esatto dà 5.08), $t_{p1}$ = 24.7 ps.
   - Stadio 2: $R_2 = 7.1/3 = 2.37$ kΩ, $C_{L2}$ = 12 fF, $t_{p2}$ = 19.6 ps.

![[lez004-cmos-p20-esempio-due-stadi.png]]

### 1.9 Limiti della stima: tempi di salita e di discesa (Lez004 pp. 21–22; Lez002 p.34)

- La **simulazione** dell'esempio a due stadi mostra il secondo stadio **più lento** del primo, al contrario del calcolo.
- Il motivo: il secondo stadio è pilotato da un ingresso **non ideale**, con tempi di salita e discesa non trascurabili, e questo **aumenta sensibilmente il ritardo**.
- Definizioni:
  - **$t_{FALL}$:** tempo per passare dal 90 % al 10 % del valore massimo;
  - **$t_{RISE}$:** tempo per passare dal 10 % al 90 %.
- **Come lo considerano i tool (Lez002 p.34):** le librerie di celle danno il ritardo come $t_p = t_0 + k_C\,C + k_T\,T$, dove $C$ è la capacità di carico e $T$ il tempo di salita/discesa dell'ingresso. Il ritardo cresce sia con il carico sia con la lentezza dell'ingresso.

![[lez004-cmos-p21-simulazione-due-stadi.png]]

### 1.10 La temperatura (Lez003 p.33)

Quando la temperatura aumenta ci sono due effetti opposti sulla corrente, quindi sulla velocità:
- **mobilità e velocità dei portatori diminuiscono**: $I_{sat}$ diminuisce e le porte rallentano;
- **la soglia diminuisce**: $I_{sat}$ aumenta e le porte accelerano.

Se prevale il primo, il caso critico per la velocità è la **temperatura massima**; se prevale il secondo, la **minima**. **Nelle ultime generazioni tende a prevalere il secondo.**

---

## 2. Porte complesse e dimensionamento

### 2.1 Sintesi per ispezione (Lez004 pp. 23–24)

Si realizzano bene le funzioni **AND-OR-INVERT** e **OR-AND-INVERT**. Si procede fino a blocchi comandati da un solo segnale, cioè un solo MOS:

| | AND | OR |
|---|---|---|
| **Pull-down** (NMOS) | serie | parallelo |
| **Pull-up** (PMOS) | parallelo | serie |

Esempio: $Y = \overline{A + BCD}$.
- **Pull-down:** A in parallelo alla serie B–C–D.
- **Pull-up:** A in serie al parallelo B ‖ C ‖ D.

### 2.2 Dimensionamento sul cammino peggiore (Lez004 pp. 25–28)

**Obiettivo:** la porta deve avere la **stessa resistenza $R$** dell'invertitore di riferimento, cioè lo stesso ritardo. In ogni rete il **cammino con più MOS in serie** deve valere $R$.

Esempio: $Y = \overline{A + B + CD}$.

| MOS | Cammino peggiore | Resistenza | $W$ (gate 1x) |
|---|---|---|---|
| NMOS A, B | da soli | $R$ | $W_o$ |
| NMOS C, D | serie di 2 | $R/2$ | $2W_o$ |
| PMOS A, B, C, D | serie di 3 (A-B-C, A-B-D) | $R/3$ | $6W_o$ (il PMOS vale il doppio) |

Le versioni **2x** e **4x** si ottengono moltiplicando tutte le $W$.

![[lez004-cmos-p27-dimensionamento-w.png]]

### 2.3 Il full-adder (Lez004 pp. 29–36)

$$C_{out} = ab + ac + bc = c\,(a+b) + ab,\qquad S = \overline{C_{out}}\,(a+b+c) + abc$$

- $S$ è uno **XOR**, che non si realizza facilmente in CMOS: per questo si esprime usando $C_{out}$.
- **Cella del riporto:** dopo una semplificazione, pull-up e pull-down sono identici, con **al massimo 2 MOS in serie** (prima erano 3 PMOS). Il dimensionamento minimo è NMOS $2W_o$, PMOS $4W_o$.
- **Cella della somma:** al massimo **3 MOS in serie** (prima 4).
- Ognuna è seguita da un **invertitore** («AOI + inverter»).

![[lez004-cmos-p32-cout-ottimizzato.png]]

---

## 3. Electrical e logical effort

> A cosa serve (Lez005 p.2): stimare **in modo semplice** il ritardo di un cammino di più porte, e trovare il **dimensionamento** che lo **minimizza**. Il punto di partenza è il modello switch-level.

### 3.1 Electrical effort e ritardo intrinseco (Lez005 pp. 3–5; appunti Lez005 p.1)

- Riferimento: l'**invertitore simmetrico ad area minima** (NMOS $W_o$, PMOS $2W_o$), con resistenza $R_o$.
- La sua capacità d'ingresso è $C_{go} = 3\,C'_{ox}W_oL$. Il fattore 3 dipende solo dalla tecnologia, perché viene dal rapporto fra le correnti di NMOS e PMOS.

Moltiplicando e dividendo per $C_{go}$:
$$t_p = 0.69\,R_oC_L = 0.69\,R_oC_{go}\cdot\frac{C_L}{C_{go}}$$

> 🧮 $$t_{p0} = 0.69\,R_oC_{go},\qquad h = \frac{C_L}{C_{in}},\qquad t_p = t_{p0}\,h$$

- **$t_{p0}$, ritardo intrinseco:** il ritardo di un invertitore caricato da un invertitore identico, senza fili ($h = 1$). Dipende **solo dalla tecnologia**. Poiché il FO4 ha $h = 4$, si ha **$t_{p0} = FO4/4$**: con i dati della Lez004 vale 1.8 ps.
- **$h$, electrical effort:** carico diviso capacità d'ingresso della porta. **Dipende dal dimensionamento.**
- **Ingrandire di $x$:** $R_o \to R_o/x$ e $C_{in} = x\,C_{go}$. La formula resta $t_p = t_{p0}\,C_L/C_{in}$, e $h$ diminuisce. La porta diventa più veloce, ma carica di più chi la pilota.

✍️ Appunti: «non ho bisogno di conoscere $R$». Con il metodo a effort basta il ritardo intrinseco della tecnologia.

### 3.2 Logical effort (Lez005 pp. 6–8)

**NAND2 dimensionata come l'invertitore minimo**, cioè con $R_{eq} = R_o$:
- i 2 NMOS in serie hanno $R_o/2$ ciascuno, quindi $2W_o$;
- i 2 PMOS in parallelo: nel caso peggiore ne conduce uno solo, che deve valere $R_o$, quindi $2W_o$.

Un ingresso vede $2W_o + 2W_o = 4$ unità, contro le 3 dell'invertitore: $C_{g,nand} = \tfrac43 C_{go}$.

$$t_p = 0.69\,R_{eq}C_L = (0.69\,R_{eq}C_{go})\cdot\frac{C_{g,nand}}{C_{go}}\cdot\frac{C_L}{C_{g,nand}}$$

> 🧮 $$t_p = t_{p0}\cdot g\cdot h = t_{p0}\cdot f$$

**Il logical effort $g$** è il rapporto fra la capacità d'ingresso della porta e quella di un **invertitore con la stessa resistenza equivalente**. Dice quante volte la porta è «peggiore» di un invertitore nel pilotare un carico.

| Termine | Dipende da |
|---|---|
| $t_{p0}$ | solo la tecnologia |
| $g$ | solo la **funzione logica** |
| $h$ | il **dimensionamento** e il carico |

| Porta | INV | NAND2 | NAND3 | NOR2 | NOR3 |
|---|---|---|---|---|---|
| $g$ | 1 | 4/3 | 5/3 | 5/3 | 7/3 |

Come si calcola $g$: si somma la larghezza dei gate collegati all'ingresso e si divide per 3 (le unità dell'invertitore):
- NAND3: NMOS $3W_o$ + PMOS $2W_o$ = 5, quindi 5/3;
- NOR2: PMOS $4W_o$ + NMOS $W_o$ = 5, quindi 5/3;
- NOR3: PMOS $6W_o$ + NMOS $W_o$ = 7, quindi 7/3.

Le NOR hanno $g$ più alto perché i **PMOS in serie** devono essere molto larghi.

![[lez005-effort-p8-tabella-g.png]]

### 3.3 $g$ è una caratteristica di ogni ingresso (appunti Lez005 p.2; Lez005 pp. 13–14)

- **Porta $\overline{ABC + DE}$** (appunti):
  - A, B, C pilotano un NMOS $3W_o$ e un PMOS $4W_o$, quindi $g = 7/3$;
  - D, E pilotano un NMOS $2W_o$ e un PMOS $4W_o$, quindi $g = 2$.

  **$g$ non dipende dal dimensionamento:** in una versione 3x triplica anche la capacità dell'invertitore di confronto.
- **Il logical effort è una caratteristica del segnale**, e in progetto lo si può ridurre per un ingresso critico. Esempio: in $\overline{AB + AC}$ si mette A in evidenza, $\overline{A(B+C)}$, così A pilota un solo MOS per rete.
- **Celle del full-adder** (dimensionamento minimo):

  | Cella | $g_A$ | $g_B$ | $g_C$ | $g_{\overline{C_{out}}}$ |
  |---|---|---|---|---|
  | carry | 4 | 4 | **2** | — |
  | sum | 5 | 5 | 5 | 2 |

  **L'ingresso C è privilegiato.** È il riporto entrante, cioè il **percorso critico** $C_{in} \to C_{out}$; ✍️ negli appunti: «potremmo metterlo vicino all'uscita».

### 3.4 Esempi e limiti del metodo (Lez005 pp. 9–12; appunti Lez005 p.1)

- **Esempio 1:** una NAND2 1x pilota, attraverso un filo da 2 fF, un invertitore 3x, che pilota un filo da 8 fF.
  - $t_{p1} = 1.8 \times \tfrac43 \times \tfrac{3.1}{0.48} = 15$ ps;
  - $t_{p2} = 1.8 \times \tfrac{8}{1.1} = 13$ ps.
- **Esempio 2:** come il primo, ma il secondo stadio è una **NAND3 3x**.
  - Il suo $t_p$ resta 13 ps: il $g$ più alto è compensato dalla capacità d'ingresso più grande.
  - Lo stadio 1 però sale a 18 ps, perché pilota un carico maggiore.
- **Limiti** (le stime sono molto approssimate):
  - si suppone che gli ingressi cambino **istantaneamente**;
  - si trascurano le **capacità parassite interne** delle porte (diffusioni);
  - ✍️ si usa un **valore medio** del ritardo e si trascurano le **interconnessioni**.

![[lez005-effort-p12-capacita-interne.png]]

### 3.5 Ritardo di un cammino (Lez005 p.15)

> 🧮 $$t_p = t_{p0}\sum_i g_i\,h_i = t_{p0}\sum_i f_i$$

Per ogni stadio, $h$ è la capacità d'ingresso dello stadio successivo divisa per la propria.

**Esempio:** INV → NAND3 → NOR2 → INV, tutti 1x, carico $5C_{go}$:
$$f = \tfrac53,\ \tfrac53,\ 1,\ 5 \qquad\Rightarrow\qquad T_p = \tfrac{28}{3}\,t_{p0} = 9.33\,t_{p0}$$

✍️ Esempio degli appunti: catena di invertitori ×1, ×2, ×4 con carico $8C_{go}$. Ogni stadio ha $h = 2$, quindi $t_p = t_{p0}(2+2+2) = 6\,t_{p0}$.

### 3.6 Effort complessivo e dimensionamento ottimo (Lez005 pp. 16–26)

> 🧮 $$G = \prod_i g_i,\qquad H = \prod_i h_i = \frac{C_{out}}{C_{in}},\qquad F = \prod_i f_i = G\,H$$

- **Nessuno dei tre dipende dal dimensionamento.**
  - $G$ contiene solo le funzioni logiche.
  - In $H$ i fattori di sizing **si semplificano**: ognuno compare una volta come carico dello stadio precedente e una volta come capacità d'ingresso del proprio. Resta il carico finale diviso la capacità d'ingresso del cammino.
- **Il problema:** minimizzare $\sum f_i$ sapendo che $\prod f_i = F$ è fisso. La slide lo risolve con tre numeri:
  1. si minimizza $x + y + K/(xy)$;
  2. si annullano le derivate: $x^2y = K$ e $xy^2 = K$;
  3. quindi $x = y = z = K^{1/3}$.

  L'ottimo si ha con **tutti gli effort uguali**:

> 🧮 $$f_{opt} = F^{1/N},\qquad T_{p,min} = N\,F^{1/N}\,t_{p0}$$

- **Con il dimensionamento ottimo ogni stadio ha lo stesso effort, quindi lo stesso ritardo.**
- **Sull'esempio:**
  - $G = 25/9$, $H = 5$, $F = 125/9$;
  - $f_{opt} = (125/9)^{1/4} = 1.93$, quindi $T_p = 7.72\,t_{p0}$ contro 9.33. La slide di p.25 scrive per refuso «9.93»;
  - i fattori di sizing si ricavano a ritroso imponendo $f_i = 1.93$: $X_2 = 1.16$, $X_3 = 1.34$, $X_4 = 2.59$. Le porte crescono verso il carico grande.

✍️ Gli appunti ripetono la minimizzazione con tre effort ($F = f_1 + f_2 + f_3$ con $f_1f_2f_3 = K$) e arrivano a $f_1 = f_2 = f_3 = \sqrt[3]{K}$.

![[lez005-effort-p24-minimo-somma-prodotto.png]]

### 3.7 Applicazione: l'addizionatore ripple-carry (Lez005 pp. 27–32)

- $n$ full-adder in cascata: il riporto attraversa tutte le celle. **Il ritardo è $n$ volte il ritardo $c \to C_{out}$.**
- Per ogni bit si ripetono due stadi:
  - la cella carry, con fattore $X_c$ e $g = 2$ sull'ingresso C;
  - l'invertitore, con fattore $X_i$ e $g = 1$.
- Per un bit $G = 2$, $H = 1$, $F = 2$. Con 2 stadi:

> 🧮 $$f_{opt} = \sqrt2,\qquad T_{min} = 2\sqrt2\,t_{p0}\ \text{per bit},\qquad X_i = \sqrt2\,X_c$$

Conta solo il **rapporto** fra invertitore e cella. Si trascurano i fili e la cella sum.

![[lez005-effort-p31-carry-h-g-f.png]]

### 3.8 Quando $H = C_{out}/C_{in}$ non vale: fili e diramazioni (Lez005 pp. 33–40)

- Con **capacità dei fili** lungo il cammino, i fattori di sizing **non si semplificano più**. Per esempio, con fili di $3C_{go}$ e $2C_{go}$ dopo NAND3 e NOR2:
$$h_2 = \frac{\frac53C_{go}X_3 + 3C_{go}}{\frac53C_{go}X_2},\qquad h_3 = \frac{C_{go}X_4 + 2C_{go}}{\frac53C_{go}X_3}$$
  - $H$ e $F$ **dipendono dal dimensionamento**, e la scorciatoia $F^{1/N}$ non vale.
  - Si minimizza **numericamente** (`fminsearch` di MATLAB): $X_2 = 2.117$, $X_3 = 2.682$, $X_4 = 3.662$.
  - Gli effort all'ottimo **non sono più uguali**: 3.53, 3.53, 2.11, 1.37.
- **Reconvergent fanout:** quando due cammini si diramano e si ricongiungono, la porta a valle aspetta il **più lento**. Il ritardo da minimizzare diventa:
$$f_1 + \max(f_2, f_3) + f_4 + f_5$$
  Nell'esempio delle slide $d_{opt} = 16.45\,t_{p0}$.

✍️ Lo stesso concetto torna all'inizio della lezione sulle interconnessioni (Lez008, appunti p.2). Con un filo il carico diventa $C_{out} = C_{in,succ} + C_w$, e «$t_p = t_{p0}\,g\,h$ è vero se il filo è ideale». Se il filo ha un effetto capacitivo bisogna considerarlo, e se ha anche una resistenza bisogna usare i modelli della parte 5.

![[lez005-effort-p35-h-non-vale.png]]

---

## 4. Latch e flip-flop

### 4.1 Perché servono e differenza latch/flip-flop (Lez006 pp. 7–10; appunti p.2)

**Schema di un circuito sincrono:** REG 1 → logica combinatoria → REG 2, con lo stesso clock. Fra un campionamento e il successivo la logica ha il tempo di calcolare.

| | D-latch | Flip-flop (registro) |
|---|---|---|
| Sensibile al | **livello** del clock | **fronte** del clock |
| Clock attivo | **trasparenza**: Q segue D | — |
| Clock non attivo | **memorizzazione**: Q resta fermo | — |
| Trasparente? | sì, per metà periodo | **mai** |

Nei sistemi sequenziali si usano i flip-flop. Con un latch, durante la trasparenza un dato potrebbe attraversare più stadi nello stesso ciclo.

![[lez006-latch-p10-flip-flop-timing.png]]

### 4.2 Il bistabile e la metastabilità (appunti Lez006 p.3)

Due invertitori in anello hanno **due stati stabili** (0 e 1) e **uno instabile**.

**Analisi grafica:** si intersecano la caratteristica dei due invertitori in cascata e la retta $V_o = V_i$. Ci sono tre intersezioni:
- agli estremi la curva è piatta, quindi i disturbi si smorzano: sono gli stati **stabili**;
- nel punto centrale la pendenza è maggiore di 1, quindi un disturbo si amplifica.

Un circuito fermo nel punto centrale è **metastabile**: l'uscita non è né 0 né 1, e non si sa quanto tempo impiegherà a uscirne.

![[lez006-appunti-p3-bistabile.png]]

### 4.3 Latch dinamico e latch statico (appunti Lez006 p.3; Lez006 p.11)

- **Latch dinamico:** una porta di trasmissione seguita da una capacità.
  - Con CK = 0 il nodo Q è **flottante**: nessun driver lo tiene, e il dato è solo una carica.
  - È **poco robusto**: si può scaricare per leakage, ed è molto sensibile al **crosstalk** (parte 6.1).
- **Latch statico:** si usa il bistabile, **tagliando la retroazione** quando si scrive. Due porte di trasmissione (NMOS e PMOS in parallelo, comandati da ck e $\overline{ck}$) riconfigurano il circuito:
  - **trasparenza:** la porta d'ingresso conduce e la retroazione è aperta;
  - **memorizzazione:** la porta d'ingresso è aperta e la retroazione chiusa. I due invertitori formano un bistabile.

![[lez006-latch-p11-latch-statico.png]]

### 4.4 Il flip-flop master-slave (Lez006 pp. 12–13)

Si ottiene con **due latch in cascata**, trasparenti su **livelli opposti** del clock:
- **ck = 0:** il master segue D, lo slave tiene Q;
- **fronte di salita:** il master si chiude con il valore di D di quell'istante, e lo slave lo porta su Q;
- **ck = 1:** il master è chiuso, quindi D non arriva più a Q.

Non c'è mai un cammino trasparente da D a Q. Questa configurazione funziona **con qualunque latch**.

![[lez006-latch-p13-master-slave-tg.png]]

### 4.5 Parametri di timing (Lez006 pp. 14–16; appunti p.3)

| Parametro | Definizione | Tipo |
|---|---|---|
| **Setup $t_s$** | tempo minimo per cui D deve essere stabile **prima** del fronte | funzionamento corretto |
| **Hold $t_h$** | tempo minimo per cui D deve restare stabile **dopo** il fronte | funzionamento corretto |
| **Clock-to-q $t_q$** | ritardo con cui Q cambia **dopo** il fronte | prestazioni |

✍️ Appunti: se setup e hold non sono rispettati, il latch può finire nello stato **metastabile**.

![[lez006-latch-p16-clock-to-q.png]]

### 4.6 Stima per il master-slave a porte di trasmissione (Lez006 pp. 17–21; appunti p.4)

**Ipotesi:** tutti gli invertitori hanno lo stesso ritardo $t_i$, tutte le porte di trasmissione lo stesso ritardo $t_m$.

- **Setup:** prima del fronte, D deve avere lo stesso valore ai due capi della porta di retroazione del master. Deve quindi attraversare l'invertitore d'ingresso, la porta d'ingresso e i due invertitori dell'anello:
$$t_s = 3\,t_i + t_m$$
- **Clock-to-q:** sul fronte il dato attraversa la porta dello slave e un invertitore:
$$t_q = t_i + t_m$$
- **Hold:** sul fronte la porta d'ingresso si spegne, quindi non serve che D resti stabile dopo:
$$t_h = 0$$
  ✍️ L'invertitore d'ingresso «fa da guardia»: con il suo ritardo protegge da variazioni appena dopo il fronte.

**Conseguenze:**
- Il **ritardo complessivo** del flip-flop è **$t_s + t_q$**, e non è trascurabile, soprattutto il setup. In un ciclo il dato parte dal REG 1 dopo $t_q$, attraversa la logica e deve arrivare al REG 2 almeno $t_s$ prima del fronte successivo.
- **$t_q > t_h$ è favorevole:** si possono fare **registri a scorrimento** senza problemi. L'uscita del primo flip-flop cambia solo dopo $t_q$, quando il secondo ha già finito di campionare.

![[lez006-appunti-p4-ff-percorsi-ts-tq.png]]

### 4.7 Reset e caricamento condizionale (Lez006 pp. 22–26)

**Reset:**
- **sincrono:** agisce sul fronte successivo. Basta una porta logica davanti a D;
- **asincrono:** agisce subito, indipendentemente dal clock. Bisogna spezzare gli anelli interni e forzare i nodi: alcuni invertitori diventano **NOR** con il reset come secondo ingresso.

**Enable:**
- **clock gating** (un AND fra clock ed enable) è **pericoloso**:
  - il registro può campionare sulle commutazioni di en invece che sul clock;
  - la porta introduce un **ritardo sul clock** (*clock skew*).

  È però utile per ridurre la potenza;
- la soluzione robusta è un **multiplexer davanti a D**: con en = 0 il registro ricarica la propria uscita.

✍️ (Appunti Architetture Digitali e Testabilità p.3) Anche lo **scan flip-flop** usato per il test ha un **MUX 2:1 davanti a D**, comandato da Scan Enable. Il costo è un po' di area e un leggero aumento del setup.

![[lez006-latch-p26-enable-mux.png]]

### 4.8 Clock overlap e limiti dei flip-flop a porte di trasmissione (Lez006 pp. 27–28; appunti p.4)

- $\overline{ck}$ è generato da un invertitore, quindi è un po' in ritardo su ck: per un breve tempo i due segnali **si sovrappongono**.
  - **Overlap 1-1:** conducono tutti gli NMOS.
  - **Overlap 0-0:** conducono tutti i PMOS.

  Master e slave possono essere trasparenti insieme, e il dato attraversa tutto il flip-flop. L'overlap va minimizzato; ✍️ il rimedio è un flip-flop **true single phase** (TSPC), che usa un solo clock.
- **Limiti dei flip-flop a porte di trasmissione:**
  - setup elevato;
  - **carico capacitivo elevato sul clock**;
  - clock overlap.

![[lez006-latch-p27-clock-overlap.png]]

### 4.9 Altre architetture (Lez006 pp. 29–44)

| Architettura | Idea | Pro e contro |
|---|---|---|
| **Latch SRAM** (pp. 29–30) | bistabile più due reti di NMOS in serie (clk, D) che forzano un nodo a 0. La retroazione non si taglia, si **sovrasta** | **logica a rapporto**: il PMOS dell'invertitore deve essere debole rispetto alla serie di NMOS, e questo rallenta |
| Single-transistor-clocked (p.31) | un solo MOS di clock | con l'overlap fra D e $\overline D$ può diventare metastabile |
| **Latch SRAM duale** e **registro SRAM-based** (pp. 32–33) | latch trasparente per clk = 0; in master-slave con un latch normale | **TSPC**: nessun $\overline{ck}$, quindi nessun overlap |
| **SRIS** (pp. 34–37) | si stacca l'alimentazione al lato che si sta scrivendo | niente conflitto, **niente logica a rapporto** |
| **Sense-amplifier** (pp. 39–42) | precarica S = R = 1 con clk = 0; sul fronte decide una volta sola e si blocca; un latch SR a NAND memorizza | edge-triggered **senza** essere un master-slave; **setup molto piccolo**, molto veloce |
| **Latch impulsati** (pp. 43–44) | un solo latch, trasparente per un brevissimo impulso generato sul fronte | finestra lunga quanto 3 invertitori |

---

## 5. Interconnessioni e ritardo

### 5.1 Perché contano (Lez008 pp. 4–7)

- Negli schemi i collegamenti sono **ideali**. In realtà sono linee di **metal**, separate da ossido isolante e collegate fra livelli da **vie**. Oggi ci sono **oltre 10 livelli** di metal.
- Hanno **parametri parassiti**: capacità, resistenze, induttanze.
  - Le **induttanze** si possono quasi sempre **trascurare** nei circuiti digitali: i collegamenti sono così brevi che il loro effetto è ininfluente.
  - **L'effetto di R e C diventa sempre più rilevante con lo scaling.**

![[lez008-interconnessioni-p6-layers-intel-65nm.png]]

### 5.2 Capacità delle interconnessioni (Lez008 pp. 8–17)

- **Capacità verso un piano** (substrato o un altro metal). È un condensatore piano, con $L$ e $W$ scelte dal progettista e lo spessore del dielettrico $T$ fissato dalla tecnologia e dal livello di metal:
$$C_1 = \frac{\varepsilon WL}{T} = C'\,A$$
- **Effetto dei bordi.** Lo spessore $H$ della linea non è trascurabile, quindi c'è un contributo proporzionale al **perimetro**:
$$C_2 \approx 2WH + 2LH = p\,H \quad\Rightarrow\quad C_2 = C''\,p$$
- **Capacità totale.** $C'$ e $C''$ dipendono dal layer e da quello sottostante. Per $L \gg W$:

> 🧮 $$C = C'A + C''p = C'WL + 2C''(W+L) \approx (C'W + 2C'')\,L = c_L\,L$$

  $c_L$ è la **capacità per unità di lunghezza**.
- **Capacità fra linee adiacenti** sullo stesso layer:
$$C \approx C'''\,\frac{L}{d}$$
  Questa componente laterale è **spesso predominante**, soprattutto nei metal più alti (metal-7, metal-8).
- **Situazione reale:** la capacità fra due linee dipende anche dagli altri layer sopra e sotto, per cui due coppie con la stessa geometria possono avere capacità diverse. Il calcolo esatto è molto oneroso.
- **Estrazione basata su regole:**
  1. si **pre-caratterizza** la tecnologia su configurazioni rappresentative. È un calcolo lungo, ma si fa una sola volta;
  2. si mettono i valori in tabelle;
  3. delle **regole** estrapolano i casi intermedi;
  4. i programmi di estrazione usano tabelle e regole sulla geometria vera.

![[lez008-interconnessioni-p12-capacita-area-perimetro.png]]

![[lez008-interconnessioni-p13-capacita-laterale.png]]

### 5.3 Resistenza e vie (Lez008 pp. 18–20)

> 🧮 $$R = \rho\,\frac{L}{HW} = R_\square\,\frac{L}{W},\qquad R_\square = \frac{\rho}{H}\ [\Omega/\square]$$

- La **resistenza di strato** $R_\square$ è la resistenza di un quadrato del layer. Due conduttori con lo stesso $L/W$ hanno la stessa resistenza.
- Anche le **vie** hanno resistenza: spesso se ne mettono **più in parallelo** per ridurla.

### 5.4 Modelli e calcolo dei ritardi: Elmore delay (Lez008 pp. 21–30)

**I modelli**, dal più semplice al più preciso:
1. nessun parassita;
2. capacità concentrata;
3. R e C concentrate;
4. R e C distribuite: la linea si divide in segmenti, ognuno con la sua R e la sua C.

**Impostazione:**
- il driver si sostituisce con la sua resistenza switch-level, $R_1 = R_0 + R_n$;
- le capacità dei nodi tengono conto sia dei fili sia degli ingressi delle porte a valle.

Si ottiene un **albero RC**: tutti i nodi partono carichi, l'ingresso commuta, e si cerca il ritardo verso un nodo d'uscita. ✍️ Risolverlo in modo esatto richiede equazioni differenziali con tante variabili quante capacità: per questo si preferisce un modello semplificato.

**Elmore delay.** Si approssima la dinamica verso il nodo d'uscita $i$ con un solo circuito RC di costante di tempo:

> 🧮 $$\tau_i = \sum_k C_k\,R_{k,i},\qquad t_p \simeq 0.69\,\tau_i$$

- **$R_{k,i}$** è la **resistenza in comune** fra il cammino ingresso → nodo $i$ e il cammino ingresso → nodo $k$, con l'ingresso a massa.
- Vale $R_{k,j} = R_{j,k}$.

**Esempio delle slide:**
$$\tau_4 = C_1R_1 + C_2R_1 + C_3(R_1+R_3) + C_4(R_1+R_3+R_4) + C_5(R_1+R_3)$$
$$\tau_2 = C_1R_1 + C_2(R_1+R_2) + C_3R_1 + C_4R_1 + C_5R_1$$

La $\tau$ cambia a seconda del nodo d'uscita scelto.

![[lez008-interconnessioni-p28-elmore.png]]

### 5.5 Linea RC distribuita (Lez008 pp. 31–35)

Una linea di lunghezza $L$ pilotata da un generatore ideale e aperta in fondo dà il **ritardo intrinseco** della linea. Si divide in $n$ tratti $\Delta L$, ognuno con $r\Delta L$ e $c\Delta L$ ($r$, $c$ per unità di lunghezza):

$$\tau = (c\Delta L)(r\Delta L)\sum_{j=1}^{n} j = \frac{n(n+1)}{2}(c\Delta L)(r\Delta L) \approx \frac12\,(nc\Delta L)(nr\Delta L)$$

> 🧮 $$\tau \approx \frac12\,R_TC_T$$

dove $R_T$ e $C_T$ sono resistenza e capacità **totali** della linea.

**Due modelli equivalenti per l'Elmore delay:**
- **a T:** $R_T/2$, $C_T$, $R_T/2$;
- **a π:** $C_T/2$, $R_T$, $C_T/2$.

**Il ritardo intrinseco cresce con il quadrato della lunghezza.** Per $W$ fissata $C_T = (C'W + 2C'')L$ e $R_T = \rho L/W$, quindi:
$$R_TC_T = \rho\,(C' + 2C''/W)\,L^2$$

![[lez008-interconnessioni-p33-modelli-t-pi.png]]

### 5.6 Linea fra due porte (Lez008 pp. 36–41)

Un driver $R_{driver}$ pilota una linea ($R_T$, $C_T$, modello a π) caricata da $C_L$:

> 🧮 $$\tau_{eq} = \left(C_L + \frac{C_T}{2}\right)(R_{driver}+R_T) + \frac{C_T}{2}R_{driver} = C_LR_{driver} + C_LR_T + C_TR_{driver} + \frac{C_TR_T}{2}$$

Normalizzando rispetto a $R_{driver}C_L$:

> 🧮 $$\tau_{eq} = C_LR_{driver}\left(1 + \frac{C_T}{C_L} + \frac{R_T}{R_{driver}} + \frac12\,\frac{R_T}{R_{driver}}\,\frac{C_T}{C_L}\right)$$

| Termine | Significato |
|---|---|
| $1$ | ritardo con filo ideale |
| $C_T/C_L$ | il driver deve caricare anche la capacità della linea |
| $R_T/R_{driver}$ | **effetto resistivo sul carico a fine linea**: $C_L$ si carica attraverso $R_T$. **Indipendente dal driver** |
| $\frac12 R_TC_T/(R_{driver}C_L)$ | **ritardo intrinseco della linea**, $\frac12 R_TC_T$. Non si può eliminare in alcun modo: è indipendente dal circuito che si progetta |

I modelli più semplici sono casi particolari:
- senza parassiti: $\tau_{eq} = C_LR_{driver}$;
- con la sola capacità: $\tau_{eq} = C_LR_{driver}\,(1 + C_T/C_L)$.

✍️ Appunti: per decidere se $R_T$ e $C_T$ sono trascurabili si confrontano con $R_{driver}$ e $C_{out}$. Per trascurarli devono essere sotto circa il 20 %.

![[lez008-interconnessioni-p41-modelli-tau-eq.png]]

### 5.7 Esempi (Lez008 pp. 42–53)

Parametri comuni: $R_\square = 0.1\ \Omega/\square$, $c$ = 0.2 fF/µm, $C_{go}$ = 0.36 fF, $t_{p0}$ = 1.8 ps, $R_N$ = 7.1 kΩ.

**Esempio 1 — fili corti: basta la capacità.** INV 1x → filo 4 µm → NAND2 2x → filo 3 µm → INV 2x, con $W$ = 40 nm.
- Filo 1: $R = 0.1 \cdot 4000/40 = 10\ \Omega$, $C = 0.8$ fF.
- Filo 2: $R = 7.5\ \Omega$, $C = 0.6$ fF.
- Le $R$ sono **trascurabili** rispetto al driver (kΩ). Il filo entra nel metodo a effort come capacità in più nel carico:
$$t_{p1} = t_{p0}\,\frac{\frac83C_{go} + 0.8\ \text{fF}}{C_{go}} = 1.8 \cdot \frac{0.96 + 0.8}{0.36} = 8.8\ \text{ps}$$
$$t_{p2} = t_{p0}\cdot\tfrac43\cdot\frac{2C_{go} + 0.6\ \text{fF}}{2\cdot\frac43C_{go}} = 1.8 \cdot 1.33 \cdot \frac{0.72 + 0.6}{0.96} = 3.3\ \text{ps}$$

**Esempio 2 — fili lunghi: R confrontabile con il driver.** Una NAND 6x ($R = R_N/6 = 1200\ \Omega$) pilota due linee lunghe:
- orizzontale da 160 µm: 400 Ω, 32 fF, verso una NOR 2x (uscita Q);
- verticale da 120 µm: 300 Ω, 24 fF, verso un INV 2x (uscita S).

Con il modello a π e l'Elmore delay:
$$\tau_{Qin} = 17.2 \cdot 1.6 + 28 \cdot 1.2 + 12.7 \cdot 1.2 = 76.4\ \text{ps},\qquad t_{Qin} = 0.69\,\tau_{Qin} = 52.7\ \text{ps}$$
$$t_Q + t_{Qin} = 9.9 + 52.7 = 62.6\ \text{ps},\qquad t_S + t_{Sin} = 12.4 + 50.6 = 63\ \text{ps}$$

![[lez008-interconnessioni-p49-esempio2-ritardi.png]]

**Esempio 3 — linea lunga fra due invertitori 10x.** $L$ = 280 µm: $R_T$ = 700 Ω, $C_T$ = 56 fF, $R_{driver} = R_N/10 = 710\ \Omega$, $C_L = 10\,C_{go} = 3.6$ fF.
$$\tau_{eq} = 3.6 \cdot 0.71\left(1 + \frac{56}{3.6} + \frac{700}{710} + \frac12\,\frac{700}{710}\,\frac{56}{3.6}\right) = 64.4\ \text{ps},\qquad t_p = 44.5\ \text{ps}$$
- È **molto più del FO4** (7.1 ps).
- ✍️ Appunti: il FO4 caratterizza la velocità di una tecnologia **senza** i parassiti dei fili. Il periodo di clock dei microprocessori ad alte prestazioni vale tipicamente **15–20 FO4**: se un solo filo costa diversi FO4, la linea è un grave **collo di bottiglia**.
- **Linea 10 volte più lunga (2.8 mm):** $\tau_{eq}$ = 2.38 ns, $t_p$ = 1.65 ns. Usare invertitori più grandi aiuta, ma **non si scende mai sotto il ritardo intrinseco**, che è un **limite invalicabile**:
$$\tau_{intrinseco} = \tfrac12\,R_TC_T = 1.96\ \text{ns}$$

![[lez008-interconnessioni-p53-esempio3.png]]

### 5.8 Ripetitori (repeaters) (Lez008 pp. 54–61)

**L'idea:** il ritardo intrinseco cresce come $L^2$, quindi conviene **spezzare la linea con invertitori intermedi**. Ogni pezzo ha un ritardo più piccolo, ma si aggiungono i ritardi dei ripetitori. ✍️ Il ripetitore è un componente attivo: interrompe il cammino resistivo, quindi i ritardi dei pezzi si **sommano**.

**Conviene dimezzare la linea?** Si suppone il ripetitore uguale al driver.
$$\tau_{finale} = 2\,C_LR_{driver}\left(1 + \frac{C_T/2}{C_L} + \frac{R_T/2}{R_{driver}} + \frac12\,\frac{R_T/2}{R_{driver}}\,\frac{C_T/2}{C_L}\right)$$

Ponendo $a = \frac12\,\dfrac{R_T}{R_{driver}}\,\dfrac{C_T}{C_L}$, si confronta $\tau_{finale} \propto 2 + C_T/C_L + R_T/R_{driver} + a/2$ con $\tau_{iniziale} \propto 1 + C_T/C_L + R_T/R_{driver} + a$:
$$\tau_{finale} < \tau_{iniziale} \iff 2 + \frac a2 < 1 + a \iff a > 2 \iff \frac{R_TC_T}{2} > 2\,R_{driver}C_L$$

**Il ripetitore conviene se il ritardo intrinseco della linea è almeno il doppio del ritardo senza interconnessione.**

**$K$ ripetitori:**
$$\tau_{tot} = C_LR_{driver}\left[K + \frac{C_T}{C_L} + \frac{R_T}{R_{driver}} + \frac{1}{2K}\,\frac{R_T}{R_{driver}}\,\frac{C_T}{C_L}\right]$$

Imponendo $d\tau_{tot}/dK = 0$, cioè $1 - \frac{1}{2K^2}\frac{R_TC_T}{R_{driver}C_L} = 0$:

> 🧮 $$K^* = \sqrt{\frac12\,\frac{R_T}{R_{driver}}\,\frac{C_T}{C_L}},\qquad \tau^*_{tot} = C_LR_{driver}\left[\frac{C_T}{C_L} + \frac{R_T}{R_{driver}} + \sqrt{2\,\frac{R_T}{R_{driver}}\,\frac{C_T}{C_L}}\right]$$

**Con il numero ottimo di ripetitori il ritardo cresce linearmente con $L$:** il termine in $L^2$ ora è sotto radice.

**Esempi:**
- **280 µm:**
  - senza linea $t_{p0}$ = 1.8 ps; ritardo intrinseco $0.69 \cdot \frac12 R_TC_T$ = 13.5 ps ≫ $2t_{p0}$, quindi i ripetitori convengono;
  - $K^* = 2.8$, che si arrotonda a $K = 3$. ✍️ Si può anche scegliere direttamente l'intero più grande;
  - risultato: 38.9 ps contro 44.5 ps. **Il guadagno è poco rilevante.**
- **2.8 mm:** $K^* = 27.7$, quindi $K = 28$: risultato 389 ps contro 1.65 ns. **Il guadagno è significativo.**

![[lez008-interconnessioni-p59-repeaters-k-ottimo.png]]

### 5.9 Quale modello usare (Lez008 p.62)

- Usare il **modello più semplice** compatibile con la precisione richiesta.
- **Le C hanno un ruolo fondamentale** e quasi mai si possono trascurare.
- **Le R contano quando sono confrontabili con quella del driver**: interconnessioni globali.
- **Caso particolare, la distribuzione del clock:** qui le R sono **fondamentali**. Un ritardo sul clock, che sincronizza tutto il sistema, può causare **errori di timing** (parte 6.3).

### 5.10 Scaling delle interconnessioni (Lez008 pp. 79–88)

I dispositivi si riducono di un fattore $x > 1$. Le interconnessioni si dividono in tre classi:
- **locali:** collegano porte vicine, e si accorciano di $x$;
- **intermedie:** collegano sottosistemi diversi. Restano lunghe uguali, perché i circuiti diventano più complessi;
- **globali:** si **allungano** di un fattore $y$.

Considerando solo la capacità per unità di area:

| | Locali | Intermedie | Globali |
|---|---|---|---|
| $W$, $H$, $t$ | $1/x$ | $1/x$ | $1/x$ |
| $L$ | $1/x$ | 1 | $y$ |
| $R = \rho L/(WH)$ | $x$ | $x^2$ | $x^2y$ |
| $C = \varepsilon WL/t$ | $1/x$ | 1 | $y$ |
| **$RC$** | **1** | **$x^2$** | **$x^2y^2$** |

**Lo scaling rende più veloci le porte, ma può aumentare il ritardo dei fili, soprattutto di quelli globali.**

Rimedi:
- materiali con **resistenza di strato minore** (dall'alluminio al **rame**);
- isolanti con **costante dielettrica bassa** (*low-k*);
- **scaling selettivo:** non ridurre lo spessore $H$.

| Con $H$ invariato | Locali | Intermedie | Globali |
|---|---|---|---|
| $R$ | 1 | $x$ | $xy$ |
| $C$ | $1/x$ | 1 | $y$ |
| **$RC$** | **$1/x$** | **$x$** | **$xy^2$** |

Il ritardo diminuisce, soprattutto per le globali, ma:
- aumentano le **capacità di crosstalk**;
- le capacità perimetrali pesano di più.

Per questo $H$ resta costante **solo nei metal superiori** (metal5, metal6…), dedicati alle connessioni globali. Questi livelli hanno:
- resistenza di strato minore;
- capacità fra fili (crosstalk) maggiori;
- regole di progetto meno aggressive.

![[lez008-interconnessioni-p83-scaling-tabella.png]]

### 5.11 I fili nel flusso di progetto (Lez002 pp. 24–28)

- In sintesi il layout non esiste, quindi l'effetto dei fili si può solo **stimare**. Se dopo il place and route il timing non torna, servono altre iterazioni, fino alla **chiusura del timing**.
- **Wireload model:** stima la capacità di un filo dal **fan-out** e dall'**area del blocco**, usando statistiche di circuiti precedenti. Può sbagliare molto: due net con fan-out 1 ricevono la stessa capacità anche se una è molto più lunga.
- **Sintesi fisica e in-place optimization:** piazzamento di tentativo già in sintesi; durante il place and route si aggiungono buffer, si ridimensionano le celle, si risintetizzano le net critiche.

---

## 6. Disturbi: crosstalk, glitch, problemi del clock

### 6.1 Crosstalk e disturbi (Lez008 pp. 63–71)

**Crosstalk:** accoppiamento capacitivo fra due interconnessioni adiacenti. Dà due problemi:
1. **disturbi**: una transizione sulla linea **aggressore** provoca una commutazione spuria sulla linea **vittima**, che era ferma;
2. **ritardi modificati** dalle commutazioni simultanee delle linee vicine (6.2).

**Vittima flottante.** Succede quando la vittima fa parte di un **circuito dinamico** e in quel momento non è collegata a nessun driver: per esempio un latch dinamico in memorizzazione (4.3), con il dato tenuto dalla sola $C_Y$. Si forma un **partitore capacitivo**:

> 🧮 $$\Delta V_Y = \frac{C_{XY}}{C_Y + C_{XY}}\,\Delta V_X$$

✍️ Appunti: la carica che attraversa $C_{XY}$ è la stessa che arriva su $C_Y$, cioè $C_{XY}(\Delta V_X - \Delta V_Y) = C_Y\,\Delta V_Y$, da cui la formula.

- **Il livello logico della vittima è alterato in modo irreversibile.**
- Le logiche dinamiche sono **estremamente sensibili** al crosstalk e si **evitano nelle celle standard**: il routing automatico non permette di controllare con precisione il crosstalk sui nodi flottanti.

![[lez008-interconnessioni-p66-crosstalk-flottante.png]]

**Vittima pilotata.** Il driver della vittima, a regime, riporta il nodo al valore iniziale: **il disturbo è transitorio**. $R_X$ e $R_Y$ sono le resistenze di aggressore e vittima.
- L'**ampiezza** $\Delta V_Y$ cresce quanto più è **rapida** la commutazione dell'aggressore.
- L'ampiezza diminuisce quanto più è **piccola $R_Y$**, cioè quanto più è forte il driver della vittima.
- Il transitorio si estingue con costante di tempo
$$\tau_Y = R_Y\,(C_Y + C_{XY})$$

![[lez008-interconnessioni-p68-crosstalk-pilotato.png]]

**Come limitare il crosstalk:**
- **evitare le logiche dinamiche**, oppure tenere i nodi flottanti lontani dalle linee aggressori;
- **tempi di salita e discesa grandi**, che però peggiorano i ritardi;
- evitare linee **parallele, vicine, per lunghi tratti**;
- **linee o strati di schermo:** linee fra due fili, o strati fra due livelli, collegati a un potenziale costante (massa o alimentazione). Le capacità di crosstalk diventano capacità verso massa. Il prezzo è più area e più risorse di routing;
- **tecniche di cancellazione**, per esempio gli **staggered repeaters** (ripetitori sfalsati): ogni segmento della vittima vede sia un fronte di salita sia uno di discesa dell'aggressore. La cancellazione non è perfetta, per i ritardi lungo i segmenti, ma il crosstalk diminuisce.

![[lez008-interconnessioni-p70-schermatura.png]]

![[lez008-interconnessioni-p71-staggered-repeaters.png]]

### 6.2 Crosstalk e ritardi (Lez008 pp. 72–78)

Tre linee adiacenti, con capacità di crosstalk $C_C$ fra linee vicine e carico $C_G$ su ognuna. Si guarda la linea centrale, pilotata da una resistenza $R$, e si definisce:
$$t_{p0} = 0.69\,R\,C_G,\qquad r = \frac{C_C}{C_G}$$

| Le linee vicine… | Tensione su $C_C$ | Ritardo |
|---|---|---|
| commutano **nello stesso verso** | non varia, quindi nessuna corrente | $t_{p0}$ |
| sono **ferme** (una delle due) | varia come su $C_G$, quindi $C_C$ si somma | $t_{p0}(1+r)$ per quella linea |
| commutano **in verso opposto** (una delle due) | varia del **doppio**: da $-V_{DD}$ a $+V_{DD}$ | $t_{p0}(1+2r)$ per quella linea |

✍️ Appunti, bilancio delle cariche nel caso opposto: $Q = C_C \cdot 2V_{DD} + C_G V_{DD} = V_{DD}(2C_C + C_G)$, quindi $t_p = 0.69\,R\,(C_G + 2C_C) = t_{p0}(1+2r)$.

In generale $t_p = t_{p0}\,g$:

| bit $k-1$ | bit $k$ | bit $k+1$ | $g$ |
|---|---|---|---|
| ↑ | ↑ | ↑ | 1 |
| ↑ | ↑ | — | $1+r$ |
| ↑ | ↑ | ↓ | $1+2r$ |
| — | ↑ | — | $1+2r$ |
| — | ↑ | ↓ | $1+3r$ |
| ↓ | ↑ | ↓ | $1+4r$ |

- **Ritardo massimo** (caso peggiore): $t_p = t_{p0}(1+4r)$.
- **Ritardo minimo:** $t_p = t_{p0}$.

✍️ Appunti: il ritardo dipende **dinamicamente** dalle commutazioni delle linee vicine, quindi non si può calcolare in modo sistematico. Inoltre conterebbero anche i fili sopra e sotto.

![[lez008-interconnessioni-p77-crosstalk-tabella.png]]

### 6.3 Disturbi sul clock (Lez008 pp. 62 e 78; Lez006 pp. 25 e 27)

Il clock è il segnale più delicato:
- la sua rete è lunga e capacitiva, quindi la sua **resistenza** non si può trascurare (Lez008 p.62);
- ✍️ il **crosstalk** fra la linea del clock e le linee vicine **potrebbe provocare un ritardo sul clock** che invaliderebbe il funzionamento del circuito (Lez008, appunti p.78);
- il **clock gating** introduce **clock skew** (Lez006 p.25);
- il **clock overlap** fra ck e $\overline{ck}$ può rendere trasparenti insieme master e slave (Lez006 p.27);
- i flip-flop a porte di trasmissione mettono un **carico capacitivo elevato** sul clock (Lez006 p.28).

### 6.4 Glitch: commutazioni spurie dovute ai ritardi diversi (✍️ Lezione4.pdf p.4; ✍️ Appunti Architetture Digitali e Testabilità pp. 1–2)

> Solo appunti, non slide.

- Se i segnali arrivano a una porta attraverso **cammini con ritardi diversi**, l'uscita può **commutare più volte** prima di stabilizzarsi. Negli appunti, un'uscita Y passa da 0 a 1 e di nuovo a 0.
- **Problema aggiuntivo al ritardo:** ogni commutazione carica e scarica le capacità, quindi aumenta la **potenza dinamica**, $P_D = C\,f\,V_{DD}^2$.
- **Soluzione:** rendere uguali i ritardi dei vari percorsi. Due modi:
  - ritardare i segnali più veloci, ma il circuito diventa più lento;
  - **velocizzare il percorso critico**, ottimizzando i percorsi critici.
- Esempio: sommare più operandi con un **albero** di sommatori invece che con una **cascata**. Gli operandi arrivano bilanciati, quindi ci sono meno glitch, e il cammino critico cresce come $\log_2 N$ invece che come $N$.

---

## 7. Formulario

| Grandezza | Formula | Fonte |
|---|---|---|
| Ritardo medio | $t_p = (t_{pLH}+t_{pHL})/2$, misurato a $V_{DD}/2$ | Lez004 p.4 |
| Corrente costante | $t_{pLH} \simeq C\,\dfrac{V_{DD}/2}{B_P(V_{DD}-\lvert V_{TP}\rvert)^{\alpha_P}}$ | Lez004 p.6 |
| Switch-level | $t_p = 0.69\,RC$, $R = V_{DD}/(1.4\,I_{sat}) \propto L/W$ | Lez004 pp. 9–10 |
| Simmetrico | $(W/L)_P \approx 2\,(W/L)_N$ | Lez004 p.12 |
| Carico | $C_L = C_W + C_G$, $C_G = \sum W_iL_iC'_{ox}$ | Lez004 p.13 |
| FO4 | $0.69\,R_o\cdot4C_{go}$ (≈ 7.1 ps nell'esempio) | Lez004 p.19 |
| Effort di una porta | $t_p = t_{p0}\,g\,h$, $t_{p0} = 0.69\,R_oC_{go} = FO4/4$, $h = C_L/C_{in}$ | Lez005 pp. 3–7 |
| Logical effort | INV 1, NAND2 4/3, NAND3 5/3, NOR2 5/3, NOR3 7/3 | Lez005 p.8 |
| Cammino | $t_p = t_{p0}\sum f_i$; $G = \prod g_i$, $H = C_{out}/C_{in}$, $F = GH$ | Lez005 pp. 15–22 |
| Ottimo | $f_{opt} = F^{1/N}$, $T_{min} = N\,F^{1/N}t_{p0}$ | Lez005 p.24 |
| Ripple-carry | $X_i = \sqrt2\,X_c$, $2\sqrt2\,t_{p0}$ per bit | Lez005 p.32 |
| Master-slave | $t_s = 3t_i + t_m$, $t_q = t_i + t_m$, $t_h = 0$ | Lez006 p.21 |
| Capacità di un filo | $C = C'A + C''p \approx c_L\,L$; fra linee $C \approx C'''L/d$ | Lez008 pp. 10–13 |
| Resistenza di un filo | $R = R_\square L/W$ | Lez008 p.19 |
| Elmore | $\tau_i = \sum_k C_kR_{k,i}$, $t_p = 0.69\,\tau$ | Lez008 p.28 |
| Linea distribuita | $\tau \approx \frac12 R_TC_T \propto L^2$ | Lez008 pp. 32–35 |
| Linea fra porte | $\tau_{eq} = C_LR_d\left(1 + \frac{C_T}{C_L} + \frac{R_T}{R_d} + \frac12\frac{R_T}{R_d}\frac{C_T}{C_L}\right)$ | Lez008 p.36 |
| Ripetitori | conviene se $\frac12 R_TC_T > 2R_dC_L$; $K^* = \sqrt{\frac12\frac{R_T}{R_d}\frac{C_T}{C_L}}$ | Lez008 pp. 57–59 |
| Crosstalk, nodo flottante | $\Delta V_Y = \dfrac{C_{XY}}{C_Y + C_{XY}}\,\Delta V_X$ | Lez008 p.66 |
| Crosstalk, nodo pilotato | $\tau_Y = R_Y(C_Y + C_{XY})$ | Lez008 p.68 |
| Crosstalk e ritardo | $t_p = t_{p0}\,g$, $g \in [1,\ 1+4r]$, $r = C_C/C_G$ | Lez008 p.77 |

---

## 8. Domande di ripasso

**Ritardo e porte**
- Definire $t_p$; perché $t_{pLH} \neq t_{pHL}$; come si rende simmetrico un invertitore.
- Ricavare $t_p = 0.69\,RC$ e $R = V_{DD}/(1.4\,I_{sat})$.
- Perché $L$ minima e $W$ come compromesso; da cosa è fatto il carico.
- Cos'è il FO4 e perché non dipende dalle dimensioni.
- Perché un ingresso lento aumenta il ritardo; come la temperatura cambia la velocità.
- Dimensionare una porta complessa sul cammino peggiore.

**Effort**
- $t_p = t_{p0}gh$: da cosa dipende ciascun termine.
- Calcolare $g$ di NAND, NOR e di una porta complessa, ingresso per ingresso.
- Perché $G$, $H$, $F$ non dipendono dal dimensionamento; dimostrare che all'ottimo gli effort sono uguali.
- Dimensionare un cammino; il caso del ripple-carry.
- Perché con fili o diramazioni il metodo semplice non vale.
- Cosa trascura il metodo.

**Latch e flip-flop**
- Latch contro flip-flop; bistabile e metastabilità.
- Latch dinamico contro statico; master-slave.
- Setup, hold, clock-to-q del master-slave; il loro peso sul periodo di clock; perché $t_q > t_h$ è favorevole.
- Reset sincrono e asincrono; clock gating contro MUX; clock overlap e TSPC.
- SRAM a rapporto, SRIS, sense-amplifier, latch impulsati.

**Interconnessioni**
- Componenti della capacità di un filo; resistenza di strato; vie.
- Elmore delay su un albero RC; la linea distribuita e il fattore 1/2.
- Il significato dei quattro termini di $\tau_{eq}$; quando le R contano.
- Perché il ritardo di una linea cresce con $L^2$ e come i ripetitori lo rendono lineare; quando conviene un ripetitore; $K^*$.
- Scaling delle interconnessioni locali, intermedie, globali; rame, low-k, scaling selettivo.

**Disturbi**
- Crosstalk con vittima flottante e pilotata; perché le logiche dinamiche non si usano nelle celle standard.
- I rimedi al crosstalk.
- La tabella del ritardo con le linee adiacenti: da dove vengono $1+r$, $1+2r$, $1+4r$.
- I problemi del clock; i glitch e la potenza dinamica.

_Aggiornato: 2026-11-01 — creazione del ripasso su richiesta_
