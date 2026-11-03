---
tipo: lezione
file_raw: "Lez009-clock.pdf"
lezione: 13
pagine: "1-43"
---

# Lezione 13 — Distribuzione del clock

> PDF: [[Lez009-clock.pdf]]. I numeri di pagina sono quelli del PDF. Le slide sono numerate sul piè di pagina e coincidono con il PDF fino alla p.7; poi la p.9 è la slide 8 e da p.11 in poi il PDF è «slide + 2», perché le pp. 8 e 10 sono pagine di appunti a mano (la p.8 è una pagina a quadretti vuota). Le annotazioni a mano sulle slide sono marcate ✍️ e vanno verificate.

Il clock deve arrivare a **tutti i registri del chip nello stesso istante**. La lezione spiega perché non ci arriva (lo **skew**), quali sono le sue componenti e come lo si riduce con la **struttura della distribuzione**:
- l'**albero ad hoc**, con buffer distribuiti e dimensionati dal place & route;
- la **griglia**, la **dorsale** e l'**albero ad H**, usati dai processori ad alte prestazioni;
- le **distribuzioni ibride**, che combinano dorsale e griglia.

Due esempi numerici completi: lo skew di un albero di inverter e lo skew dovuto alla resistenza dei fili.

---

## 1. Il clock skew e le sue componenti (pp. 2–6)

Il **clock skew** è la **differenza dei tempi di arrivo del fronte del clock a due registri**, posti in due punti diversi del chip (p.2).

Si distinguono tre componenti:

| Componente | Origine | Si può eliminare? |
|---|---|---|
| **Sistematica** | **differenti ritardi** nelle interconnessioni e nei buffer che distribuiscono il clock, **in condizioni nominali** (p.3) | **Sì, in fase di progetto**: è facile da prevedere in simulazione e si controbilancia con un opportuno dimensionamento di buffer e interconnessioni |
| **Casuale** | **variazioni di processo**, che alterano in modo casuale i parametri del circuito rispetto al valore nominale: dimensioni delle linee, dimensioni dei MOS, tensioni di soglia, spessore dell'ossido di gate, ecc. (p.4) | **No**: si può **stimare** (angoli di processo, simulazione Montecarlo), ma non eliminare |
| **Di drift** | **variazioni di temperatura**, che avvengono su una scala di tempi **molto maggiore** del periodo del clock (p.5) | **No**: dipende dal funzionamento |

![[lez009-clock-p2-skew-componenti.png]]
*p.2: le tre componenti dello skew, con gli appunti a mano.*

✍️ Appunti di p.2:
- sistematica → «nota in fase di progetto ⇒ posso gestirla»;
- casuale e drift sono due fenomeni: il primo dovuto alla **fabbricazione del chip** («tolleranze nel processo produttivo»), il secondo legato al fatto che i flip-flop **variano nel tempo**, con esempi come stress di tensione e temperatura (scrittura poco leggibile).

**Come la componente casuale viene contrastata (p.4).**
- Si usano tecniche di **distribuzione del clock** che riducono l'impatto della componente casuale (sezioni 8–11).
- Nei processori più avanzati la si combatte anche con **elementi a ritardo programmabile**: si parla di **adaptive delay compensation** o **active deskew**.

**Perché la temperatura crea skew (p.5).** Per due motivi:
- la temperatura può influenzare **in modo diverso** i ritardi delle interconnessioni e quelli dei buffer: questo **sbilancia i ritardi** sulla distribuzione del clock;
- sul chip ci possono essere **zone a temperatura diversa**, con conseguente disuniformità dei ritardi.

**Quanto pesa (p.6).**
- Nei processori attuali **fino al 20% del periodo del clock** è dovuto a skew e jitter.
- La componente principale dello skew, oltre a quella sistematica, è **casuale** ed è dovuta al **mismatch dei dispositivi**.

---

## 2. La distribuzione del clock: le strategie (p.7)

La *clock distribution* **ha lo scopo di minimizzare lo skew**. La scelta dipende da cosa si vuole ottenere:

| Caso | Cosa si considera | Struttura adottata |
|---|---|---|
| **Sottosistemi** o **ASIC a celle standard** | solo la **componente deterministica** dello skew | **albero «ad hoc»** |
| **Processori** in cui serve il **massimo delle prestazioni** e si vuole contrastare anche la **componente casuale** | tutte le componenti | **distribuzione a griglia**, **distribuzione ad albero** |

![[lez009-clock-p7-strategie-distribuzione.png]]
*p.7: le strategie di distribuzione.*

✍️ Appunti di p.7:
- l'albero ad hoc «è realizzato su uno specifico circuito, per uno specifico sistema» e risulta «fissato nel tempo»;
- «noi vogliamo realizzare una struttura di distribuzione» **robusta per costruzione** (per i processori ad alte prestazioni).

---

## 3. Albero ad hoc: perché non basta una linea (pp. 8–10)

La p.8 è una pagina a quadretti vuota. La p.10 è una pagina di appunti a mano, che introduce il problema (✍️):
- nel chip c'è un **PLL** che genera il clock veloce (**CLK-FAST**) a partire dal clock lento (**CLK-SLOW**) che **prende dall'esterno del chip**;
- il clock veloce **va distribuito a tutti i flip-flop**;
- poi comincia l'elenco «Problematiche», che prosegue sulla slide della p.9.

![[lez009-clock-p10-appunti-chip-pll.png]]
*p.10 ✍️: il chip con microprocessore, memoria e PLL; il clock lento arriva dall'esterno, quello veloce va distribuito ai flip-flop.*

**La domanda della slide (p.9):** *perché non possiamo collegare la linea di clock come una qualsiasi altra interconnessione?* La figura mostra tre file di celle con i flip-flop (in grigio) collegati da una linea di clock che si dirama, con tratti orizzontali blu e verticali rossi. Le ragioni:
1. **Il carico sulla linea è enorme**: c'è un gran numero di flip-flop da pilotare e l'interconnessione è molto lunga. È **difficile progettare un buffer** in grado di pilotare questa grande capacità **garantendo tempi di salita e discesa ridotti**.
2. **Il ritardo della lunga interconnessione crea uno skew rilevante.**
3. Problemi di **cross-talk**.
4. La slide lascia l'elenco aperto («.....»).

![[lez009-clock-p9-albero-ad-hoc-perche.png]]
*p.9: la linea di clock che raggiunge i flip-flop di tre file di celle.*

---

## 4. La struttura ad albero con buffer distribuiti (pp. 11–12)

**Dalla linea unica all'albero (p.11).** Invece di una struttura come quella a **sinistra** nella figura (una catena di due inverter che pilota con **un'unica linea** tutti i flip-flop), si passa alla struttura a **destra**: si usano **inverter (o buffer) distribuiti sul chip**, **dimensionati opportunamente** in modo da **minimizzare la componente deterministica dello skew**.

È l'approccio **normalmente usato nel flusso di progetto con sintesi automatica**:
- i buffer sono distribuiti **dopo il piazzamento e collegamento delle celle standard**;
- il **numero** e il **sizing** degli stadi buffer sono calcolati **automaticamente dal programma di place & route**.

![[lez009-clock-p11-albero-buffer-distribuiti.png]]
*p.11: a sinistra la linea unica, a destra l'albero con buffer distribuiti.*

✍️ Appunti di p.11: aggiungere buffer **compensa l'albero** e **riduce lo skew sistematico**, ma **aumenta quello casuale**; per questo i buffer vanno inseriti «in modo ragionato».

**Il limite: la componente casuale (p.12).**
- Può essere **rilevante**: a causa della variabilità dei parametri, le caratteristiche dei buffer possono differire da quanto previsto in progetto.
- Può capitare che i clock di uscita siano ottenuti **attraversando un numero diverso di buffer** (nella figura un ramo ha tre inverter in cascata, gli altri uno solo): si può dimostrare che questo comporta una **maggiore dipendenza dello skew dalle variazioni di processo**.

![[lez009-clock-p12-albero-ad-hoc-variabilita.png]]
*p.12: rami con un numero diverso di buffer.*

---

## 5. Il criterio di dimensionamento (p.13)

Nel determinare il sizing dei buffer si cerca di **minimizzare lo skew massimo**. Indicando con $T_{CKi}$ il ritardo con cui il clock arriva all'$i$-esimo flip-flop, il parametro da minimizzare è

> 🧮 $$\max_{i,j}\ \left|\,T_{CKi} - T_{CKj}\,\right|$$

cioè la differenza, in valore assoluto, fra il tempo di arrivo **più lungo** e **più corto**, su tutte le coppie di flip-flop.

---

## 6. Esempio: lo skew di un albero (pp. 14–17)

### I dati (p.14)
- Capacità d'ingresso di un singolo flip-flop: **4 fF**.
- Un registro da 32 elementi: $C_{REG32} = 32\cdot 4 = 128$ fF.
- Un registro da 64 elementi: $C_{REG64} = 64\cdot 4 = 256$ fF.
- Inverter di riferimento 1X: ritardo intrinseco $t_o = 1.8$ ps, capacità d'ingresso $C_{go} = 0.36$ fF.
- Resistenze delle interconnessioni **trascurate**; la figura riporta le sole **capacità di interconnessione**, a cui si aggiungono le capacità d'ingresso degli inverter e dei registri.

Il clock arriva in un punto **P**, da cui partono due rami:
- **ramo B**: un inverter **10X** che pilota il registro b (32 flip-flop, $C_B = 128$ fF) e un filo di $C_{W1} = 18$ fF;
- **ramo A**: tre inverter in cascata **2X → 4X → 10X**, con fili $C_{W2} = 8$ fF, $C_{W3} = 10$ fF, $C_{W4} = 15$ fF, che pilotano il registro a (16 flip-flop, $C_A = 64$ fF).

![[lez009-clock-p14-esempio-albero-capacita.png]]
*p.14: l'albero dell'esempio, con le capacità.*

### Come si calcola il ritardo di un ramo
Ogni stadio è un inverter, il cui ritardo è il suo ritardo intrinseco per l'**electrical effort** $h$ (→ [[lez005-effort]]):
$$t_{stadio} = t_o\cdot h,\qquad h = \frac{C_{carico}}{C_{ingresso}},\qquad C_{ingresso} = N\cdot C_{go}\ \text{per un inverter } N\text{X}$$

Il ritardo da **P** al clock di un registro è la somma dei ritardi degli stadi del ramo. Lo stadio che precede P è **comune** ai due rami, quindi non entra nella differenza (lo skew).

### Derivazione — ritardo del ramo B (p.15)
$$
\begin{aligned}
t_B &= t_o\cdot h && \text{un solo stadio, l'inverter 10X}\\
&= 1.8\cdot\frac{C_B + C_{W1}}{10\cdot C_{go}} && h = \frac{128+18\ \text{fF}}{10\cdot 0.36\ \text{fF}}\\
&= 1.8\cdot\frac{146}{3.6} = 1.8\cdot 40.56 && \text{sostituisco}\\
&\approx 73\ \text{ps}
\end{aligned}
$$

### Derivazione — ritardo del ramo A (p.16)
Tre stadi. Ogni inverter pilota il **filo** che lo segue **e** l'ingresso dell'inverter successivo ($N\cdot C_{go}$ con $N$ la sua taglia):
$$
\begin{aligned}
t_A &= t_o\left(\frac{C_{W2}+4C_{go}}{2C_{go}} + \frac{C_{W3}+10C_{go}}{4C_{go}} + \frac{C_A + C_{W4}}{10C_{go}}\right) && \text{somma dei tre stadi}\\
&= 1.8\left(\frac{8+4\cdot0.36}{2\cdot0.36} + \frac{10+10\cdot0.36}{4\cdot0.36} + \frac{64+15}{10\cdot0.36}\right) && \text{valori in fF}\\
&= 1.8\left(\frac{9.44}{0.72} + \frac{13.6}{1.44} + \frac{79}{3.6}\right) && \text{numeratori e denominatori}\\
&= 1.8\,(13.11 + 9.44 + 21.94) = 1.8\cdot 44.5 && \text{valori dei tre stadi}\\
&\approx 80.1\ \text{ps}
\end{aligned}
$$

**Skew:** $\Delta = t_A - t_B = 80.1 - 73 = \mathbf{7.1\ ps}$.

![[lez009-clock-p15-esempio-albero-tb.png]]
*p.15: il ritardo del ramo B.*

![[lez009-clock-p16-esempio-albero-ta.png]]
*p.16: il ritardo del ramo A e lo skew.*

### Ridurre lo skew cambiando le taglie (p.17)
Si può agire sulle **dimensioni degli inverter**. Aumentando a **13X** l'ultimo inverter del ramo A (quello che pilota il registro a), cambiano **due** stadi: l'ultimo (ha più corrente) e il penultimo (pilota ora un ingresso più grande, $13\cdot C_{go}$):
$$
\begin{aligned}
t_A &= 1.8\left(\frac{8+4\cdot0.36}{2\cdot0.36} + \frac{10+13\cdot0.36}{4\cdot0.36} + \frac{64+15}{13\cdot0.36}\right) && \text{solo le parti con 13}\\
&= 1.8\,(13.11 + 10.19 + 16.88) = 1.8\cdot 40.19 && \text{14.68/1.44 e 79/4.68}\\
&\approx 72.3\ \text{ps}
\end{aligned}
$$

**Skew:** $\Delta = t_A - t_B = 72.3 - 73 = \mathbf{-0.7\ ps}$.

![[lez009-clock-p17-esempio-albero-13x.png]]
*p.17: l'ultimo inverter del ramo A portato a 13X.*

---

## 7. Skew dovuto alle interconnessioni (pp. 18–22)

Qui si considera l'effetto **delle resistenze dei fili**, trascurate nell'esempio precedente.

### Il modello (p.18)
Un inverter pilota due registri, con due fili diversi:
- **Linea 1** → registro **a** (8 elementi nella figura): resistenza $R'$, capacità del filo $C'$, carico $C_{La}$;
- **Linea 2** → registro **b** (32 elementi): resistenza $R''$, capacità del filo $C''$, carico $C_{Lb}$.

Nello schema equivalente l'inverter è una resistenza $R_{driver}$, e ogni filo è **a T**: due metà $R/2$ con la capacità del filo al nodo centrale e il carico in fondo.

![[lez009-clock-p18-skew-interconnessioni-circuito.png]]
*p.18: il circuito e il suo schema equivalente.*

### Le espressioni dei ritardi (p.19)
Il ritardo ha la forma dell'**Elmore delay** (Lezione 8), $0.69\cdot\sum C_k\,R_k$, dove $R_k$ è la resistenza **in comune** fra il cammino fino al registro e il cammino fino al condensatore $C_k$:
$$
\begin{aligned}
T_a &= 0.69\left[C_{La}(R'+R_{driver}) + C'(R'/2+R_{driver}) + C_{Lb}\,R_{driver} + C''\,R_{driver}\right]\\
T_b &= 0.69\left[C_{Lb}(R''+R_{driver}) + C''(R''/2+R_{driver}) + C_{La}\,R_{driver} + C'\,R_{driver}\right]
\end{aligned}
$$
In $T_a$ le capacità dell'**altro** ramo ($C_{Lb}$, $C''$) vedono **solo** $R_{driver}$, che è in comune.

![[lez009-clock-p19-skew-interconnessioni-ta-tb.png]]
*p.19: le espressioni di $T_a$ e $T_b$.*

### Derivazione — lo skew (p.20)
$$
\begin{aligned}
\Delta = T_b - T_a &= 0.69\big[\,C_{Lb}R'' + C_{Lb}R_{driver} + C''\tfrac{R''}{2} + C''R_{driver} + C_{La}R_{driver} + C'R_{driver} && \text{sottraggo } T_a\text{ da }T_b\\
&\qquad - C_{La}R' - C_{La}R_{driver} - C'\tfrac{R'}{2} - C'R_{driver} - C_{Lb}R_{driver} - C''R_{driver}\,\big]\\
&= 0.69\left[C_{Lb}R'' + C''\,(R''/2) - C_{La}R' - C'\,(R'/2)\right] && \text{i termini con } R_{driver}\text{ si cancellano}
\end{aligned}
$$
Nella slide i termini che si annullano sono sottolineati con lo stesso colore. Il risultato **non contiene $R_{driver}$**: in questo esempio lo skew **dipende dalla resistenza delle interconnessioni**.

![[lez009-clock-p20-skew-interconnessioni-delta.png]]
*p.20: la semplificazione dei termini con $R_{driver}$.*

### Esempio numerico (p.21)
Dati dalla figura:

| | Linea 1 → registro a | Linea 2 → registro b |
|---|---|---|
| Geometria | $L = 40$ µm, $W = 40$ nm | $L = 90$ µm, $W = 40$ nm |
| Resistenza | $R'/2 = 50\ \Omega$, quindi $R' = 100\ \Omega$ | $R''/2 = 112.5\ \Omega$, quindi $R'' = 225\ \Omega$ |
| Capacità del filo | $C' = 8$ fF | $C'' = 18$ fF |
| Carico | registro a: 32 flip-flop, $C_{La} = 128$ fF | registro b: 64 flip-flop, $C_{Lb} = 256$ fF |

Con $R$ in kΩ e $C$ in fF il prodotto viene in ps:
$$
\begin{aligned}
\Delta &= 0.69\,(0.1125\cdot18 + 0.225\cdot256 - 0.050\cdot8 - 0.100\cdot128) && \text{da }C_{Lb}R'' + C''R''/2 - C_{La}R' - C'R'/2\text{: }\\
&= 0.69\,(2.025 + 57.6 - 0.4 - 12.8) && \text{prodotti}\\
&= 0.69\cdot 46.425 \approx \mathbf{32\ ps} && \text{somma e prodotto}
\end{aligned}
$$

> ⚠️ La slide scrive «$\Delta = t_B + t_A$», ma il calcolo (e l'espressione di p.20) è la **differenza** $T_b - T_a$.

Lo skew è **significativo**: il registro con la **capacità maggiore** è pilotato dalla linea con la **resistenza più grande**. Le due resistenze sono nel rapporto $90/40 = 2.25$, uguale al rapporto delle lunghezze, perché la resistenza è proporzionale a $L/W$.

![[lez009-clock-p21-skew-esempio-numeri.png]]
*p.21: lo schema con i valori e lo skew di 32 ps.*

### Ridurre lo skew allargando la linea (p.22)
Si **allarga la Linea 2** da 40 nm a **200 nm** per ridurne la resistenza. Questo **aumenta anche la sua capacità**, che resta però ben inferiore a quella del registro.
- $R''$ scala come $1/W$: $225\cdot40/200 = 45\ \Omega$, cioè $R''/2 = 22.5\ \Omega$.
- $C''$ passa da 18 a **90 fF**: nella figura scala come $W$ ($18\cdot 200/40 = 90$).

$$
\begin{aligned}
\Delta &= 0.69\,(0.0225\cdot 90 + 0.045\cdot 256 - 0.050\cdot 8 - 0.100\cdot 128) && \text{nuove } R'' \text{ e } C''\\
&= 0.69\,(2.025 + 11.52 - 0.4 - 12.8) && \text{prodotti}\\
&= 0.69\cdot 0.345 \approx \mathbf{0.2\ ps} && \text{somma e prodotto}
\end{aligned}
$$

Il termine dominante $C_{Lb}R''$ scende da 57.6 a 11.52. Il termine $C''\,R''/2$ resta 2.025, perché $C''$ cresce come $W$ e $R''$ cala come $1/W$.

✍️ Appunti di p.22: «aggiungo linee di interconnessione **in parallelo** ⇒ è come se aumentassi $W$ ⇒ $R\downarrow$, $C\uparrow$»; la capacità **aumenta l'effetto capacitivo**.

![[lez009-clock-p22-skew-esempio-larghezza.png]]
*p.22: la Linea 2 allargata a 200 nm.*

---

## 8. Distribuzione a griglia (pp. 23–31)

### Cos'è (p.24)
- È una **rete di interconnessioni orizzontali e verticali che ricopre il chip** e rende il clock disponibile sull'intero circuito.
- Usa **livelli di metal con ridotta resistenza di strato**, per **minimizzare il ritardo sulla griglia stessa**.
- È **pilotata da buffer**. La capacità complessiva del clock e quella della griglia sono particolarmente elevate: i buffer vanno dimensionati in modo da fornire un clock con **fronti di salita e discesa ripidi**.

![[lez009-clock-p24-griglia-schema.png]]
*p.24: il clock driver (tre inverter in cascata) pilota la griglia, a cui sono collegati i flip-flop.*

### Vantaggi (p.25)
- **Dimensionando opportunamente la griglia** (riducendone la resistenza) **lo skew sistematico può essere drasticamente limitato**.
- La griglia è **in larga misura indipendente dalla posizione dei flip-flop** nel circuito: il clock è reso disponibile uniformemente sul chip.
- **Lo skew fra due punti vicini è estremamente ridotto**: utile per **prevenire violazioni dell'hold** fra registri adiacenti.

✍️ Appunti di p.25: «il clock arriva allo stesso flip-flop da più percorsi» (la griglia è una maglia: ogni punto è raggiunto da più cammini in parallelo).

![[lez009-clock-p25-griglia-hold.png]]
*p.25: i vantaggi della griglia.*

### Esempio: clock applicato a ovest (pp. 26–28)
**Il modello (p.26).** La griglia è schematizzata con una **rete di resistenze**; le **capacità** rappresentano sia quelle della griglia sia quelle dei registri. Parametri della simulazione: $R = 50\ \Omega$ e $C = 15$ fF per ogni elemento; alimentazione 1.0 V; ingresso a impulso 0–1 V con fronti di 20 ps e larghezza di 250 ps (periodo 500 ps); libreria a 45 nm. Il clock passa per tre inverter in cascata di taglia crescente ($n_W$ = 10, 50, 250) e viene applicato sul **lato ovest**.

✍️ Appunto di p.26: «Qui non si ha un carico enorme? ⇒ non rallentiamo troppo il sistema» (scrittura poco leggibile).

![[lez009-clock-p26-griglia-esempio-rc.png]]
*p.26: la rete di resistenze e capacità, con i punti ovest, centro ed est.*

**Le forme d'onda (p.27).** Si confrontano la tensione a **ovest** (punto di applicazione, la prima a commutare), al **centro** e a **est**. A causa del punto di applicazione, **lo skew è massimo sul lato est e aumenta muovendosi da ovest verso est**.

![[lez009-clock-p27-griglia-forme-donda.png]]
*p.27: la tensione nei tre punti: la curva di ovest commuta per prima, quella di est per ultima.*

**Lo skew lungo la sezione ovest-est (p.28).** Il grafico mostra lo skew in funzione della posizione:
- con **capacità uguali** in tutti i punti sale da 0 ps a ovest a circa 30 ps a est;
- **aumentando di un fattore 10 la capacità del punto centrale** sale a circa 35 ps a est.

Anche con questa disuniformità lo skew **resta limitato**, grazie alla **ridotta resistenza della griglia**.

![[lez009-clock-p28-griglia-skew-ovest-est.png]]
*p.28: lo skew lungo la sezione ovest-est (rosso: capacità centrale ×10).*

### Esempio 2: il driver ridistribuito (pp. 29–30)
Lo skew **migliora ri-distribuendo il driver fra i vari lati** della griglia: il clock è applicato **contemporaneamente a est e a ovest**, con due driver finali ($n_W = 125$ ciascuno).

✍️ Appunto di p.29: «albero ad hoc realizzato per portare il segnale in due punti» (i driver sono pilotati da un albero ad hoc).

Il grafico di p.30 mostra che **l'uso di due driver riduce sensibilmente lo skew**: il massimo è circa 10 ps al centro e 0 ps ai due bordi. Anche con **driver est ridotto del 20%** rispetto a quello ovest lo skew **resta limitato** (circa 12 ps al centro e circa 3 ps a est): la tecnica è efficace nel ridurre l'impatto della **componente casuale** dello skew.

![[lez009-clock-p29-griglia-due-driver.png]]
*p.29: i due driver, a est e a ovest.*

![[lez009-clock-p30-griglia-skew-due-driver.png]]
*p.30: lo skew con due driver (azzurro: driver uguali; rosso: driver est ridotto del 20%).*

### Svantaggi (p.31)
1. **Elevato uso di risorse di interconnessione**: **un livello di metal dedicato solo al clock**.
2. **Elevata capacità della griglia**, con conseguente **elevata dissipazione di potenza**.
3. **Skew sistematico** fra i flip-flop vicini ai driver e quelli più lontani (dove il clock arriva inevitabilmente in ritardo).

✍️ Appunti di p.31: «rinunciamo a un livello di metal, che dà dei problemi anche agli altri livelli. Un metallo, solitamente, ha una sola direzione e questo invece è un caso particolare» (la griglia ha fili in entrambe le direzioni).

![[lez009-clock-p31-griglia-svantaggi.png]]
*p.31: gli svantaggi della griglia, con gli appunti a mano.*

---

## 9. Distribuzione ad albero ad H (pp. 32–33)

**Cos'è (p.32).** È un altro modo di distribuire il clock **uniformemente sul chip**.
- Invece di driver centralizzati si usano **buffer che operano come repeater**.
- Il clock è disponibile in corrispondenza dei **nodi terminali** della struttura, **distribuiti uniformemente sul chip**, ognuno dei quali serve una **piccola regione**.

Se i **carichi capacitivi sui nodi terminali sono identici**, con **buffer identici** si può **azzerare lo skew sistematico**. Se i nodi **non sono identici o non sono localizzati in modo uniforme**, si agisce sul **sizing degli inverter e sulle interconnessioni** per bilanciare i ritardi e minimizzare lo skew sistematico.

![[lez009-clock-p32-albero-h.png]]
*p.32: l'albero ad H.*

**Vantaggi e svantaggi (p.33).**

| | |
|---|---|
| **Vantaggi** | **minore capacità** della griglia, con **minore potenza dissipata** e maggiore semplicità di progetto dei buffer; possibilità di **minimizzare lo skew sistematico** |
| **Svantaggi** | il posizionamento dei buffer, **disseminati nel chip**, **interferisce con il floorplan**; comporta una **componente randomica dello skew maggiore** rispetto alla griglia |

**Perché la componente casuale è maggiore.** I punti **A** e **B** nella figura sono **fisicamente vicini**, ma il clock arriva a loro **passando per buffer posti a notevole distanza fra loro**: gli effetti delle variazioni di **processo e temperatura** possono essere rilevanti.

![[lez009-clock-p33-albero-h-vantaggi.png]]
*p.33: i punti A e B, vicini ma raggiunti da cammini diversi.*

---

## 10. Albero binario e dorsale (pp. 34–39)

### L'albero binario (p.34)
L'albero ad H distribuisce il clock **uniformemente sul chip**. L'**albero binario** ha invece lo scopo di creare una **dorsale del clock** (*spine*): un'interconnessione **orizzontale o verticale** in cui il clock è disponibile con **skew estremamente ridotto**.
- I buffer **non sono dispersi** sul chip, ma sono **più vicini fra loro**, allocati in una **striscia**.
- La vicinanza **mitiga la componente randomica** dello skew, che è **ulteriormente ridotta cortocircuitando le uscite dei buffer** (come nella griglia).

![[lez009-clock-p34-albero-binario.png]]
*p.34: l'albero binario; le linee azzurre sono i cortocircuiti fra le uscite dei buffer di uno stesso livello.*

### Esempio (pp. 35–36)
La linea che cortocircuita i buffer è schematizzata con **resistenze e capacità** ($R = 50\ \Omega$, $C = 15$ fF). Per evidenziare l'effetto delle disuniformità:
- l'uscita **A3** pilota una **capacità di carico doppia** rispetto alle altre uscite ($10\cdot C$ contro $5\cdot C$);
- il driver che pilota A3 ha **dimensioni ridotte del 20%** rispetto agli altri ($n_W = 40$ contro 50).

Risultato (p.36): lo skew è di **soli 3 ps**, nonostante le differenze di carico e di driving per A3.

![[lez009-clock-p35-albero-binario-esempio.png]]
*p.35: lo schema dell'esempio, con l'uscita A3 «difettosa».*

![[lez009-clock-p36-albero-binario-forme-donda.png]]
*p.36: le tensioni delle uscite A1 e A3: le due curve quasi coincidono.*

### La dorsale (p.37)
Dalla **dorsale del clock** si dipanano i **collegamenti ai vari registri**. **Agendo sulle lunghezze** di questi collegamenti si possono **bilanciare i ritardi**, minimizzando lo skew sistematico.

![[lez009-clock-p37-dorsale.png]]
*p.37: il generatore di clock, la dorsale e i collegamenti verso i registri (Clock₁…Clock_k).*

### Esempi (pp. 38–39)
- **Pentium III (p.38):** distribuzione con **due dorsali** (*Spine 1* e *Spine 2*); i fili che ne partono hanno **lunghezze uguali fra loro** (*length-matched serpentine wires*, a serpentina) per bilanciare i ritardi.
- **Pentium 4 (p.39):** **tre dorsali** di clock (*top*, *middle* e *bottom spine*), da cui partono le **distribuzioni «locali»** del clock; il PLL è al centro.

![[lez009-clock-p38-dorsale-pentium3.png]]
*p.38: le due dorsali del Pentium III.*

![[lez009-clock-p39-pentium4.png]]
*p.39: le tre dorsali del Pentium 4 sulla foto del die e nello schema.*

---

## 11. Distribuzioni ibride (pp. 40–43)

**Idea (p.40).** Combinando gli approcci precedenti si ottengono **schemi ibridi**. Un possibile approccio è usare **una dorsale di clock per pilotare una griglia**.

**Esempio dorsale + griglia (pp. 41–42).**
- La dorsale (i sei buffer A1…A6 dell'albero binario) è collegata al **piano nord-sud**, verticale, della griglia.
- Lo skew **deterministico lungo questo piano verticale è sostanzialmente nullo**, ed è **molto limitato anche nella sezione orizzontale est-ovest**.

Il grafico di p.42 mostra la sezione ovest-est: lo skew è **0 ps al centro** (dove c'è la dorsale) e sale simmetricamente fino a circa **4.6 ps** a ovest e a est. Va confrontato con i 30 ps della griglia pilotata da un solo lato (p.28) e i 10 ps della griglia con due driver (p.30).

![[lez009-clock-p41-dorsale-griglia.png]]
*p.41: la dorsale (in rosso) collegata al piano verticale della griglia.*

![[lez009-clock-p42-dorsale-griglia-skew.png]]
*p.42: lo skew nella sezione ovest-est.*

**Esempio storico: i processori Alpha (p.43).** Tre generazioni con distribuzioni ibride dorsale-griglia:

| | 21064 | 21164 | 21264 |
|---|---|---|---|
| Frequenza | 166 MHz | 300 MHz | 600 MHz |
| Transistori | 1.7 M | 9.3 M | 9.3 M |
| Processo | 0.75 µm, 4 livelli di metal | 0.5 µm, 4 ML | 0.35 µm, 6 ML |
| Potenza | 25 W | 50 W | 72 W |
| Carico del clock | 2.75 nF | 3.75 nF | 2.8 nF |

La slide mostra anche il **floorplan del clock** (una sola striscia di driver nel 21064; pre-driver e driver finali nel 21164; più dorsali e driver distribuiti nel 21264) e, sotto, il **grafico dello skew sul chip** (superfici in 3D) per ciascun processore.

![[lez009-clock-p43-alpha-clocking.png]]
*p.43: la tabella e i grafici dello skew dei processori Alpha.*

---

## Per l'esame

- Definizione di **clock skew**; le tre componenti (sistematica, casuale, di drift) e quali si possono eliminare in progetto.
- Perché una linea di clock non si collega come una normale interconnessione.
- L'albero ad hoc: come si calcola lo **skew** fra due rami ($t = t_o\cdot h$ per stadio) e come si riduce cambiando le taglie.
- Lo skew dovuto ai fili: ricavare $\Delta = 0.69\,[C_{Lb}R'' + C''R''/2 - C_{La}R' - C'R'/2]$, e come l'allargamento della linea lo riduce.
- **Griglia**: com'è fatta, vantaggi e svantaggi; l'effetto del punto di applicazione e dei due driver.
- **Albero ad H**, **albero binario e dorsale**: vantaggi e svantaggi, perché la componente casuale è maggiore nell'albero ad H.
- Distribuzioni **ibride** (dorsale + griglia) e confronto degli skew.

_Aggiornato: 2026-11-03 — ingest di Lez009-clock.pdf_
