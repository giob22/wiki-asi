---
tipo: lezione
file_raw: "Lez004-Richiami CMOS.pdf"
lezione: 4
pagine: "1-36"
---

# Lezione 4 — Richiami sulle logiche CMOS

> PDF: [[Lez004-Richiami CMOS.pdf]]. Il numero stampato sulle slide coincide con la pagina del PDF.

La lezione richiama la porta CMOS e insegna a stimarne il **ritardo**:
- con il modello α-power della [[lez003-mos|Lezione 3]], supponendo una corrente costante;
- con il **modello switch-level**, in cui ogni MOS è una resistenza.

Poi applica queste stime a un esempio numerico completo, introduce il FO4 e passa alle porte complesse: come si costruiscono, come si dimensionano, e il caso del full-adder.

---

## 1. La porta CMOS e l'invertitore (pp. 2–3)

### La porta CMOS (p.2)
Una porta CMOS ha due reti:
- una **rete di pull-up** fatta di **PMOS**, che si attiva quando l'uscita deve andare a **1**: collega l'uscita all'alimentazione;
- una **rete di pull-down** fatta di **NMOS**, che si attiva quando l'uscita deve andare a **0**: collega l'uscita a massa.

**Per ogni combinazione degli ingressi conduce una e una sola delle due reti**, mentre l'altra è interdetta. Questo garantisce due cose:
- l'uscita vale esattamente **$V_{DD}$ oppure 0**;
- la **potenza statica è minima**, perché non c'è mai un cammino diretto fra alimentazione e massa.

**Ogni segnale d'ingresso pilota sia la rete di pull-up sia quella di pull-down.**

![[lez004-cmos-p2-porta-cmos-pun-pdn.png]]
*p.2: la porta CMOS con rete di pull-up e rete di pull-down.*

### L'invertitore (p.3)
- Nell'invertitore il pull-up è **un solo PMOS** e il pull-down **un solo NMOS**.
- I livelli logici sono **$V_{OH} = V_{DD}$** e **$V_{OL} = 0$**, qualunque siano le dimensioni dei dispositivi.
- Lo studio di una porta complessa si può **ricondurre a quello di un invertitore equivalente**: per questo l'invertitore è il riferimento di tutta la lezione.

![[lez004-cmos-p3-inverter.png]]
*p.3: l'invertitore CMOS.*

---

## 2. Il ritardo di propagazione (pp. 4–7)

### Definizione (p.4)
Il ritardo si misura su un diagramma temporale che mostra ingresso e uscita durante una commutazione.
- Si fissa un **livello di riferimento** pari a $(V_{OH}+V_{OL})/2$, cioè **$V_{DD}/2$** in CMOS.
- Il **ritardo di propagazione** va dall'istante in cui **l'ingresso** attraversa il riferimento all'istante in cui **l'uscita** raggiunge lo stesso livello.
- Una porta risponde con ritardi diversi a seconda della commutazione dell'uscita. Si definiscono:
  - **$t_{pLH}$**: uscita da 0 a 1;
  - **$t_{pHL}$**: uscita da 1 a 0;

  e il ritardo medio:

> 🧮 $$t_p = \frac{t_{pLH} + t_{pHL}}{2}$$

![[lez004-cmos-p4-ritardo-definizioni.png]]
*p.4: $t_{pHL}$ e $t_{pLH}$ misurati a $V_{DD}/2$.*

### Carica e scarica (p.5)
- **Uscita da 0 a 1:** la capacità d'uscita si **carica attraverso il PMOS**; l'NMOS è interdetto.
- **Uscita da 1 a 0:** la capacità si **scarica attraverso l'NMOS**; il PMOS è interdetto.

![[lez004-cmos-p5-carica-scarica.png]]
*p.5: carica attraverso il PMOS e scarica attraverso l'NMOS.*

### Stima con corrente costante (pp. 6–7)
Si stima il ritardo supponendo che il MOS in conduzione resti **in saturazione** durante tutta la carica (o scarica). Per $t_{pLH}$, con il modello α-power del PMOS ($V_{SG} = V_{DD}$):
$$I_P = I_{satp} = B_P\,(V_{DD}-|V_{TP}|)^{\alpha_P}\,(1+\lambda V_{SD})$$

Trascurando per semplicità il termine $(1+\lambda V_{SD})$, **la corrente è costante**:
$$I_P \approx B_P\,(V_{DD}-|V_{TP}|)^{\alpha_P} = \text{cost.}$$

Dalla legge del condensatore, $i = C\,dv/dt$: con corrente costante la tensione cresce **linearmente** nel tempo, e la derivata si può sostituire con il rapporto incrementale:
$$I_P = C\,\frac{\Delta V}{\Delta T}\quad\Rightarrow\quad \Delta T = C\,\frac{\Delta V}{I_P}$$

Il ritardo è il tempo per salire di $\Delta V = V_{DD}/2$. Lo stesso ragionamento vale per la scarica attraverso l'NMOS:

> 🧮 $$t_{pLH} \simeq C\,\frac{V_{DD}/2}{B_P\,(V_{DD}-|V_{TP}|)^{\alpha_P}},\qquad t_{pHL} \simeq C\,\frac{V_{DD}/2}{B_N\,(V_{DD}-V_{TN})^{\alpha_N}}$$

---

## 3. Il modello switch-level (pp. 8–12)

### Il MOS come resistenza (p.8)
Lo studio dei ritardi si semplifica molto considerando ogni MOS come la **serie di una resistenza equivalente e di un interruttore**: $R_N$ per l'NMOS, $R_P$ per il PMOS. Quando il MOS conduce l'interruttore è chiuso, e resta solo la resistenza.

![[lez004-cmos-p8-switch-level.png]]
*p.8: il MOS come interruttore con resistenza in serie.*

### Il ritardo nel modello (p.9)
Nella transizione basso → alto la capacità $C$ si carica attraverso $R_P$. È un circuito RC, e la tensione d'uscita segue l'esponenziale:
$$v_O(t) = V_{DD}\left(1 - e^{-t/(R_PC)}\right)$$

Il ritardo è l'istante in cui l'uscita arriva a metà:
$$v_O(t_{pLH}) = \frac{V_{DD}}{2}\ \Rightarrow\ 1 - e^{-t_{pLH}/(R_PC)} = \frac12\ \Rightarrow\ e^{-t_{pLH}/(R_PC)} = \frac12\ \Rightarrow\ t_{pLH} = R_PC\,\ln 2$$

Con $\ln 2 \approx 0.69$, e lo stesso per la scarica attraverso $R_N$:

> 🧮 $$t_{pLH} = 0.69\,R_PC,\qquad t_{pHL} = 0.69\,R_NC$$

![[lez004-cmos-p9-rc-carica.png]]
*p.9: la carica del condensatore attraverso $R_P$.*

### Quanto valgono le resistenze (pp. 10–11)
Si confrontano le due stime dello stesso ritardo: quella RC ($t_{pLH} = 0.69\,R_PC$) e quella a corrente costante (sezione 2). Ricavando $R_P$:
$$R_P = \frac{t_{pLH}}{0.69\,C} \simeq \frac{1}{0.69\,C}\cdot C\,\frac{V_{DD}/2}{B_P(V_{DD}-|V_{TP}|)^{\alpha_P}} = \frac{V_{DD}}{1.4\,B_P(V_{DD}-|V_{TP}|)^{\alpha_P}}$$
(il 1.4 viene da $2 \times 0.69$). Lo stesso per l'NMOS:

> 🧮 $$R_P \simeq \frac{V_{DD}}{1.4\,I_{satp}},\qquad R_N \simeq \frac{V_{DD}}{1.4\,I_{satn}}$$

Le $R$ sono **inversamente proporzionali a $B$**, quindi **inversamente proporzionali a $W/L$**: un MOS largo il doppio ha resistenza dimezzata.

**In conclusione (p.11):** per stimare i ritardi i MOS si trattano come **resistenze**, con valori inversamente proporzionali al loro $W/L$.

### L'invertitore simmetrico (p.12)
- Conviene che $t_{pLH}$ e $t_{pHL}$ siano simili, quindi serve **$R_P \approx R_N$**.
- Le **lacune hanno mobilità minore** degli elettroni: a parità di dimensioni un PMOS conduce meno di un NMOS. Per avere la stessa resistenza il PMOS deve avere un $W/L$ **maggiore**:
$$R_P \approx R_N \iff (W/L)_P \approx 2\,(W/L)_N$$
- Il fattore dipende dalla tecnologia. **Nel corso si usa 2.**

> ⚠️ La slide scrive «$(W/L)_P \approx 2\,(W/L)_P$»: è $2\,(W/L)_N$.

---

## 4. Capacità di carico e dimensionamento (pp. 13–15)

### La capacità di carico (p.13)
La capacità che una porta (il **driver**) deve caricare ha due parti:
- **$C_W$**: la capacità delle **interconnessioni** che partono dal driver. Dipende dalla lunghezza dei fili, dai livelli di metal usati, ecc.;
- **$C_G$**: la capacità dei **gate delle porte pilotate** dal driver (il fan-out):

> 🧮 $$C_G = \sum_i W_i L_i C'_{ox}$$

La somma si estende a **tutti i MOS** pilotati dal driver.

![[lez004-cmos-p13-capacita-carico.png]]
*p.13: il driver con il carico dei fili e quello delle porte pilotate.*

### Il dimensionamento (p.14)
- **$L$** si sceglie pari al **minimo** della tecnologia. Ha solo effetti positivi:
  - si riduce la $R$ del driver;
  - si riduce la $C_G$ offerta dal fan-out;
  - si riducono le dimensioni.
- **$W$** è il **grado di libertà**, in un compromesso fra resistenza, capacità e area. Aumentando $W$:
  - la $R$ del driver **diminuisce**: la porta è più veloce;
  - ma aumentano la $C_G$ offerta al circuito **a monte**, che rallenta chi pilota questa porta, e l'ingombro.

### Versioni della stessa porta (p.15)
Sia $W_o$ la minima $W$ usata. Della stessa porta esistono **più versioni**:

| Invertitore | NMOS | PMOS |
|---|---|---|
| 1x | $W_o$ | $2W_o$ |
| 2x | $2W_o$ | $4W_o$ |
| 5x | $5W_o$ | $10W_o$ |

La versione grande serve a **pilotare carichi elevati**; quella piccola a **offrire poca capacità** alla logica a monte.

![[lez004-cmos-p15-invertitori-1x-2x-5x.png]]
*p.15: invertitori 1x, 2x e 5x.*

---

## 5. Esempio numerico e FO4 (pp. 16–21)

### I dati (p.16)
Una tecnologia ipotetica:
- $L_{min}$ = 32 nm, $V_{DD}$ = 1 V;
- $W_o$ = 64 nm;
- un NMOS con $W/L$ = 64 nm / 32 nm ha $I_{satn}$ = 100 µA;
- il PMOS deve essere largo il doppio per avere la stessa corrente;
- il gate di un NMOS con $W/L$ = 64 nm / 32 nm ha capacità $C_{G,N}$ = 0.12 fF.

Resistenza dell'invertitore 1x:
$$R_N = \frac{V_{DD}}{1.4\,I_{satn}} = \frac{1\ \text{V}}{1.4 \times 100 \times 10^{-6}\ \text{A}} = 7.1\ \text{k}\Omega,\qquad R_P \simeq R_N$$

Capacità d'ingresso dell'invertitore 1x: l'ingresso pilota sia l'NMOS ($W_o$, capacità $C_{G,N}$) sia il PMOS ($2W_o$, capacità $2C_{G,N}$):
$$C_{go} = 3\,C_{G,N} = 0.36\ \text{fF}$$

![[lez004-cmos-p16-esempio-invertitore.png]]
*p.16: l'invertitore 1x dell'esempio.*

### Ritardo con un carico di 4 fF (p.17)
Poiché $R_P \simeq R_N$, i due ritardi sono uguali:
$$t_{pHL} \simeq t_{pLH} \simeq 0.69\,R_NC_L = 0.69 \times 7.1\ \text{k}\Omega \times 4\ \text{fF} \simeq 19.6\ \text{ps}$$

Per le unità: kΩ × fF = $10^3 \times 10^{-15}$ s = ps.

### Il FO4 (pp. 18–19)
Il **FO4** è il ritardo di un invertitore che ha come carico **4 invertitori identici** (fan-out 4). Si usa come misura sintetica della velocità di una tecnologia.

Il carico è $C_L = 4\,C_{go}$:
$$C_L = 4 \times 0.36\ \text{fF} = 1.44\ \text{fF},\qquad FO4 = t_p \simeq 0.69 \times 7.1\ \text{k}\Omega \times 1.44\ \text{fF} \simeq 7.1\ \text{ps}$$

- **Il FO4 non dipende da $W_o$.** Se si ingrandiscono tutti i dispositivi di un fattore, $R_N$ diminuisce di quel fattore ma $C_L$ aumenta dello stesso fattore: il prodotto $R_NC_L$ non cambia. **Il FO4 è un parametro caratteristico della tecnologia.**
- Nelle tecnologie attuali il ritardo di una porta è **molto piccolo**: una decina di ps.

![[lez004-cmos-p18-fo4.png]]
*p.18: un invertitore che pilota quattro invertitori uguali.*

### Due stadi con interconnessioni (p.20)
Un invertitore 1x pilota un invertitore **3x** (NMOS $3W_o$, PMOS $6W_o$). I fili hanno capacità $C_1$ = 4 fF all'uscita del primo stadio e $C_2$ = 12 fF all'uscita del secondo.

**Stadio 1.** Il carico è il filo più l'ingresso del 3x, che vale $3\,C_{go}$:
$$C_{L1} = C_1 + 3 \times 0.36\ \text{fF} = 5.05\ \text{fF},\qquad R_1 = 7.1\ \text{k}\Omega,\qquad t_{p1} = 0.69\,R_1C_{L1} = 24.7\ \text{ps}$$

**Stadio 2.** Il carico è solo il filo; il 3x ha resistenza tre volte minore:
$$C_{L2} = 12\ \text{fF},\qquad R_2 = \frac{7.1\ \text{k}\Omega}{3} = 2.37\ \text{k}\Omega,\qquad t_{p2} = 0.69\,R_2C_{L2} = 19.6\ \text{ps}$$

> ⚠️ $4 + 3 \times 0.36 = 5.08$ fF, non 5.05: con il valore corretto $t_{p1} \approx 24.9$ ps. La differenza è trascurabile.

![[lez004-cmos-p20-esempio-due-stadi.png]]
*p.20: i due stadi con i carichi $C_{L1}$ e $C_{L2}$.*

### La simulazione smentisce il calcolo (p.21)
- La simulazione mostra il **secondo stadio più lento del primo**, al contrario del calcolo.
- Il motivo: il secondo stadio è pilotato da un segnale **non ideale**, con tempi di salita e discesa non trascurabili. Il calcolo suppone invece un ingresso che cambia istantaneamente. Un ingresso lento **aumenta sensibilmente il ritardo**.
- Più avanti si vedrà come i tool di analisi dei ritardi tengono conto di questo effetto (è il termine in $T$ della tabella della NAND3 nella [[lez002-tecniche-di-progetto|Lezione 2]]).

![[lez004-cmos-p21-simulazione-due-stadi.png]]
*p.21: la simulazione dei due stadi.*

### Tempi di salita e discesa (p.22)
- **Tempo di discesa $t_{FALL}$:** il tempo che il segnale impiega a passare dal **90 %** al **10 %** del valore massimo.
- **Tempo di salita $t_{RISE}$:** il tempo per passare dal **10 %** al **90 %**.

![[lez004-cmos-p22-tempi-salita-discesa.png]]
*p.22: $t_{FALL}$ e $t_{RISE}$.*

---

## 6. Porte CMOS complesse (pp. 23–24)

### Le regole (p.23)
In CMOS si realizzano in modo efficace porte che calcolano funzioni **AND-OR-INVERT** o **OR-AND-INVERT**. Lo schema si ricava **per ispezione della funzione**:

| | Operatore AND | Operatore OR |
|---|---|---|
| **Pull-down** (NMOS) | **serie** di due sottoreti | **parallelo** di due sottoreti |
| **Pull-up** (PMOS) | **parallelo** di due sottoreti | **serie** di due sottoreti |

Si procede **iterativamente** fino a blocchi comandati da **un solo segnale**, che diventano un singolo NMOS (o PMOS).

Perché funziona: il pull-down deve condurre quando la funzione dentro la negazione vale 1. Due MOS **in serie** conducono solo se sono accesi **entrambi** (AND); due **in parallelo** conducono se ne è acceso **almeno uno** (OR). Il pull-up deve fare l'opposto, e i PMOS si accendono con l'ingresso a 0: per questo serie e parallelo si scambiano.

### Esempio (p.24)
$Y = \overline{A + BCD}$:
- **pull-down:** l'OR fra A e $BCD$ diventa un **parallelo**: NMOS A in parallelo alla **serie** B–C–D;
- **pull-up:** l'OR diventa una **serie**: PMOS A in serie al **parallelo** B ‖ C ‖ D.

![[lez004-cmos-p24-porta-complessa-esempio.png]]
*p.24: la costruzione della porta passo per passo.*

---

## 7. Dimensionamento delle porte complesse (pp. 25–28)

Si vuole una porta con una **resistenza equivalente $R$** data, uguale a quella dell'invertitore di riferimento. Si guarda il **caso peggiore**: in ogni rete, il cammino conduttivo con **più MOS in serie** deve avere resistenza $R$.

Esempio: $Y = \overline{A + B + CD}$.

**Pull-down (p.25):**
- il cammino con più dispositivi in serie passa per i MOS comandati da **C e D**. Ognuno deve avere **$R/2$**, così la serie dà $R$;
- gli NMOS comandati da **A e B** sono da soli nel loro cammino, quindi hanno resistenza **$R$**;
- così la resistenza del pull-down, nel caso peggiore, vale $R$.

**Pull-up (p.26):**
- ci sono due cammini con **tre PMOS in serie**: A-B-C e A-B-D;
- ogni PMOS deve avere **$R/3$**.

**Dalle resistenze alle larghezze (p.27):**
- $R$ è **inversamente proporzionale a $W$**: per avere $R/n$ serve una $W$ $n$ volte più grande;
- un PMOS deve essere circa **il doppio** di un NMOS per avere la stessa resistenza.

| MOS | Resistenza | $W$ (gate 1x) |
|---|---|---|
| NMOS A, B | $R$ | $W_o$ |
| NMOS C, D | $R/2$ | $2W_o$ |
| PMOS A, B, C, D | $R/3$ | $3 \times 2W_o = 6W_o$ |

**Versioni 2x e 4x (p.28):** si moltiplicano tutte le larghezze per 2 o per 4.

![[lez004-cmos-p27-dimensionamento-w.png]]
*p.27: le resistenze e le larghezze della gate 1x.*

![[lez004-cmos-p28-gate-1x-2x-4x.png]]
*p.28: gate 1x, 2x e 4x.*

---

## 8. Il full-adder (pp. 29–36)

### Che cos'è (p.29)
- L'**addizionatore elementare** (*full-adder*) si usa molto spesso nei circuiti aritmetici: sommatori, moltiplicatori, ecc.
- Ha tre ingressi, $a$, $b$, $c$, e due uscite: **$C_{out}$** (riporto) e **$s$** (somma).
- Le uscite rappresentano **in binario la somma dei tre ingressi**: $s$ ha peso 1, $C_{out}$ ha peso 2.
- Esempio: con $c = 1$, $b = 0$, $a = 1$ la somma è 2, che in binario è 10. Quindi $C_{out} = 1$ e $s = 0$.

| $c$ | $b$ | $a$ | $C_{out}$ | $s$ |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 | 1 |
| 0 | 1 | 0 | 0 | 1 |
| 0 | 1 | 1 | 1 | 0 |
| 1 | 0 | 0 | 0 | 1 |
| 1 | 0 | 1 | 1 | 0 |
| 1 | 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 1 | 1 |

![[lez004-cmos-p29-full-adder-tabella.png]]
*p.29: simbolo e tabella di verità.*

### Le funzioni logiche (p.30)
- $C_{out} = 1$ quando **almeno due** ingressi valgono 1:

> 🧮 $$C_{out} = ab + ac + bc = c\,(a+b) + ab$$

- $s = 1$ quando un **numero dispari** di ingressi vale 1: è lo **XOR** dei tre ingressi.
$$S = a\,\overline b\,\overline c + \overline a\,b\,\overline c + \overline a\,\overline b\,c + a\,b\,c$$

- $C_{out}$ si realizza bene con una porta **AND-OR-INVERT seguita da un invertitore**.
- Lo XOR invece **non si realizza facilmente** in CMOS. Conviene esprimere $s$ **usando $C_{out}$**:

> 🧮 $$S = \overline{C_{out}}\,(a+b+c) + a\,b\,c$$

Perché è giusta: $\overline{C_{out}} = 1$ quando **al più un** ingresso vale 1. Moltiplicato per $(a+b+c)$, che esclude il caso «nessun 1», dà il caso «**esattamente un** 1». Il termine $abc$ aggiunge il caso «**tre** 1». Sono proprio i casi dispari.

### La cella del riporto (pp. 31–32)
**Lo schema di partenza (p.31):** applicando le regole a $\overline{C_{out}} = \overline{c(a+b)+ab}$:
- pull-down: [A in serie a B] in parallelo a [C in serie a (A ‖ B)];
- pull-up: [A ‖ B] in serie a [C in parallelo a (A in serie a B)]. Il cammino peggiore ha **tre PMOS in serie**.

**La semplificazione:**
- nel pull-up c'è una rete (la serie A–B, evidenziata) che conduce solo quando **A = 0 e B = 0**;
- in quella condizione anche il parallelo dei due PMOS comandati da A e B è sicuramente acceso;
- si può quindi collegare la serie A–B **direttamente all'alimentazione**, saltando il parallelo: la funzione non cambia.

![[lez004-cmos-p31-cout-originale.png]]
*p.31: lo schema di partenza, con la rete evidenziata.*

**Lo schema ottimizzato (p.32):**
- pull-up e pull-down sono **identici** (stessa topologia);
- c'è **al massimo due dispositivi in serie**, mentre lo schema di partenza ne aveva tre;
- dimensionamento minimo: con 2 MOS in serie ogni MOS ha $R/2$, quindi **NMOS $2W_o$** e **PMOS $4W_o$**.

![[lez004-cmos-p32-cout-ottimizzato.png]]
*p.32: la cella del riporto ottimizzata.*

### La cella della somma (pp. 33–34)
**Lo schema di partenza (p.33):** applicando le regole a $\overline S = \overline{\overline{C_{out}}(a+b+c)+abc}$, il pull-up ha nel cammino peggiore **quattro PMOS in serie**.

**La semplificazione:** la rete evidenziata (la serie C–B–A) conduce solo quando **A, B e C sono 0**. In quel caso il parallelo dei PMOS comandati da A, B, C è **sempre acceso**, quindi la serie si collega direttamente all'alimentazione.

**Lo schema ottimizzato (p.34):**
- pull-up e pull-down **identici**;
- **al massimo tre dispositivi in serie**, invece di quattro;
- dimensionamento minimo:
  - rami con 2 MOS in serie ($\overline{C_{out}}$ e il parallelo A ‖ B ‖ C): NMOS $2W_o$, PMOS $4W_o$;
  - serie A–B–C, con 3 MOS: NMOS $3W_o$, PMOS $6W_o$.

![[lez004-cmos-p33-somma-originale.png]]
*p.33: lo schema di partenza della somma.*

![[lez004-cmos-p34-somma-ottimizzata.png]]
*p.34: la cella della somma ottimizzata.*

### Lo schema completo (pp. 35–36)
Il full-adder è «**AOI + inverter**» due volte:
- una porta complessa calcola $\overline{C_{out}}$ da $a$, $b$, $c$, e un invertitore dà $C_{out}$;
- una seconda porta complessa calcola $\overline S$ da $a$, $b$, $c$ e $\overline{C_{out}}$, e un invertitore dà $S$.

![[lez004-cmos-p35-full-adder-porte.png]]
*p.35: lo schema a porte.*

![[lez004-cmos-p36-full-adder-blocchi.png]]
*p.36: la rappresentazione semplificata a blocchi.*

---

## Domande da esame

- Struttura della porta CMOS; perché conduce una sola rete alla volta.
- Definizione del ritardo di propagazione; stima a corrente costante.
- Modello switch-level: $t_p = 0.69\,RC$; ricavare $R = V_{DD}/(1.4\,I_{sat})$; $R \propto L/W$.
- Invertitore simmetrico; capacità di carico; scelta di $L$ e $W$.
- Esempio numerico, FO4 e perché non dipende da $W_o$; effetto degli ingressi lenti.
- Sintesi di una porta complessa per ispezione; dimensionamento sul cammino peggiore.
- Full-adder: funzioni, perché si scrive $S$ con $C_{out}$, semplificazione e dimensionamento delle due celle.

_Aggiornato: 2026-10-10 — file unico per il PDF_
