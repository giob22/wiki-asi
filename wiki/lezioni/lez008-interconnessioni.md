---
tipo: lezione
file_raw: "Lez008-interconnessioni.pdf"
lezione: 12
pagine: "1-88"
---

# Lezione 12 — Interconnessioni

> PDF: [[Lez008-interconnessioni.pdf]] (88 pagine: slide numerate da 1 a 79 più pagine di appunti a mano ✍️ del docente, alle pp. 2, 3, 25, 37, 38, 52, 56, 76 e 78). Le slide stampate hanno un numero inferiore di 2–9 rispetto alla pagina del PDF; qui si cita sempre la pagina del PDF. Le figure estratte sono in `raw/assets/lez008-interconnessioni-p*`.

Fin qui le porte sono state dimensionate con l'**electrical e logical effort** ([[lez005-effort]]) supponendo il filo ideale. La lezione toglie questa ipotesi: i fili hanno **capacità e resistenza parassite**, che si calcolano dalla geometria, si modellano (Elmore), si riducono con i **ripetitori**, e creano **disturbi** (crosstalk) che cambiano anche i ritardi. Chiude con lo **scaling** delle interconnessioni.

**Simboli.** $L$, $W$, $H$: lunghezza, larghezza e spessore della linea; $T$ (nelle slide, a volte $t$): distanza dal piano sottostante; $C'$, $C''$: costanti di tecnologia (capacità per unità di area e di perimetro); $R_\square$: resistenza di strato; $R_T$, $C_T$: resistenza e capacità totali della linea; $R_{driver}$ ($R_d$): resistenza switch-level del driver; $C_L$: capacità del carico; $K$: numero di tratti con ripetitori; $C_C$, $C_G$, $r=C_C/C_G$: capacità di crosstalk, del fan-out e loro rapporto; $x$, $y$: fattori di scaling.

---

## 0. Dagli effort ai fili (appunti a mano, pp. 2–3) ✍️

La prima pagina di appunti collega la lezione a [[lez005-effort]]:
- con il metodo a effort, $t_p = t_{p0}\,g\,h$ (**effort logico** $g$ × **effort elettrico** $h$); la capacità d'uscita di una porta pilotata, dimensionata rispetto all'invertitore simmetrico ad area minima, è $C_{out} = C_{g0}\cdot \text{size}\cdot g_{NAND}$ (esempio: un invertitore $2\times$ che pilota una NAND $3\times$);
- **questo è vero se il filo è ideale**: se il filo ha un effetto capacitivo, nel carico va aggiunta la capacità dell'interconnessione, $C_{out} = C_{g0}\cdot \text{size}\cdot g + C_x$;
- l'**interconnessione aggiunge capacità e resistenze parassite**: $W$ e $L$ sono gradi di libertà del progettista, $H$ è fissato dal processo (disegno in sezione con le capacità d'area e di bordo verso il substrato, sopra l'ossido); la capacità segue $C = \varepsilon_0 A_c/d$;
- oltre all'effetto capacitivo c'è quello **resistivo**: $R = \rho\,L/S$ ($S$ = sezione del conduttore);
- nella rete di pull-down il MOS si considera una **resistenza** $R_{MOS}$ e il filo una $R_{int}$ in serie: **se $R_{int} \ll R_{MOS}$ la si può trascurare**;
- richiamo: $t_{p0} = 0.69\,R_0C_{g0}$, quindi $R_0 = t_{p0}/(0.69\,C_{g0})$ è la resistenza di una qualsiasi porta dimensionata per essere equivalente all'invertitore simmetrico ad area minima;
- il filo reale (capacità verso il substrato e resistenza) si approssima con un **modello molto semplificato**, un resistore con un condensatore; risolverlo esattamente richiederebbe un'analisi differenziale.

La pagina successiva (p.3) aggiunge che oltre alla capacità c'è l'**effetto induttivo**, che dipende dallo spessore dei fili e dentro il chip è trascurabile.

### La capacità di gate (p.9, slide 7)
Si ottiene facilmente dalle dimensioni dei MOS: $C_g = W\,L\,C'_{ox}$, con $C'_{ox}=\varepsilon_{ox}/t_{ox}$.

### L'estrazione dei parametri (pp. 8, 14–17)
Le slide mostrano l'estrazione della capacità da strutture di test: il calcolo dei parassiti nelle **strutture di test** produce un **file di tecnologia** (operazione onerosa, fatta una sola volta); i programmi di estrazione circuitale usano poi tabelle e regole per ottenere i parassiti dalla geometria delle interconnessioni.

---

## 1. Le interconnessioni: parametri parassiti (pp. 1–18)

### Perché contano (pp. 2–5)
- Negli schemi logici i collegamenti sono **ideali**. In realtà sono layer fisici con **resistenza e capacità parassite**, che possono influenzare significativamente le prestazioni.
- I collegamenti sono linee di **metal**, separate da strati di **ossido**; le **vie** collegano livelli diversi. Le tecnologie attuali hanno **oltre 10 livelli** di metal.

![[lez008-interconnessioni-p6-layers-intel-65nm.png]]
*p.6: i livelli di interconnessione del processo Intel 65 nm.*

### Quali parassiti (p.7)
- Capacità, resistenze e induttanze.
- **L'induttanza si può quasi sempre trascurare** nei circuiti digitali: le interconnessioni sono così brevi che il suo effetto è ininfluente. ✍️ (p.3) Dipende dallo spessore dei fili, quindi dentro il chip è trascurabile.
- **L'effetto di R e C diventa sempre più rilevante con lo scaling.**

### Capacità di una linea (pp. 10–12)
Linea di lunghezza $L$, larghezza $W$, spessore $H$, a distanza $T$ dal piano sottostante (substrato o un altro metal). $W$ e $L$ le sceglie il progettista; $T$ dipende dalla tecnologia e dal livello di metal.
- **Capacità d'area**, come un condensatore piano: $C_1 = \varepsilon WL/T = C'A$.
- **Capacità di bordo**, perché lo spessore $H$ non è trascurabile: $C_2 \propto 2WH + 2LH = p\,H$ (p.11), cioè è **proporzionale all'area delle facce laterali**, non uguale. Il fattore di proporzionalità è una costante di tecnologia $k$ (capacità per unità di area, F/µm²), quindi $C_2 = k\,H\,p = C''p$ con $C'' = kH$ (F/µm) e $p$ perimetro. $2WH + 2LH$ è un'area, non una capacità.
- **Totale:** $C = C'A + C''p$. $C'$ e $C''$ dipendono dal layer e da quello sottostante.
- Per $L \gg W$:
$$C = C'WL + 2C''(W+L) \approx (C'W + 2C'')\,L = C_L\,L$$
Si parla quindi di **capacità per unità di lunghezza**.

![[lez008-interconnessioni-p12-capacita-area-perimetro.png]]
*p.12: capacità d'area e capacità di bordo.*

### Capacità fra linee adiacenti (pp. 13–17)
- Due linee affiancate sullo stesso layer hanno una capacità **laterale**, proporzionale a $L/d$. Spesso è **la componente predominante**, specialmente per i livelli alti (metal 7, 8).
- In pratica la struttura è molto più complessa: la capacità fra due linee dipende anche dai layer sopra e sotto.
- Il calcolo esatto è molto oneroso, quindi si fa un'**estrazione basata su regole**:
  - si pre-caratterizza la tecnologia una sola volta, calcolando le capacità di alcune configurazioni rappresentative;
  - si memorizzano in tabelle;
  - delle regole permettono di estrapolare i valori per le geometrie reali.

![[lez008-interconnessioni-p13-capacita-laterale.png]]
*p.13: la capacità fra linee adiacenti.*

### Resistenza (pp. 19–20)
$$R = \rho\,\frac{L}{HW} = R_\square\,\frac{L}{W}$$
- $R_\square = \rho/H$ è la **resistenza di strato** (*sheet resistance*), in Ω per quadrato. Due conduttori con lo stesso rapporto $L/W$ hanno la stessa resistenza.
- Anche le **vie** hanno una resistenza: spesso se ne mettono **più in parallelo** per ridurla.

![[lez008-interconnessioni-p19-resistenza-sheet.png]]
*p.19: la resistenza di strato.*

---

## 2. Modelli e calcolo del ritardo dei fili (pp. 21–41)

### I modelli (pp. 22–24)
Si può rappresentare un filo come:
- ideale, senza parassiti;
- capacità concentrata;
- R e C concentrate;
- R e C distribuite.

Il filo si divide in segmenti, e per ogni segmento si calcolano R e C. Si vuole il ritardo fra l'ingresso del driver e gli ingressi del fan-out. Il driver si rappresenta con la sua resistenza switch-level $R_n$; ogni capacità di nodo include anche gli ingressi delle porte collegate. ✍️ (p.24) Risolvere il circuito esatto è un problema differenziale con tante variabili quante capacità, quindi si preferisce un modello semplificato.

![[lez008-interconnessioni-p22-modelli.png]]
*p.22: i modelli del filo.*

### L'Elmore delay (pp. 25–27)
Si approssima la dinamica verso un nodo d'uscita come quella di un **semplice circuito RC**, con una sola costante di tempo:
$$\tau_i = \sum_k C_k\,R_{k,i},\qquad t_{p,i} \approx 0.69\,\tau_i$$
- $R_{k,i}$ è la **resistenza in comune** fra il cammino dal nodo d'uscita $i$ a massa e il cammino dal nodo $k$ a massa (con il nodo d'ingresso a massa);
- $R_{k,i} = R_{i,k}$.

Esempio della slide (rete ad albero, uscita nel nodo 4):
$$\tau_4 = C_1R_1 + C_2R_1 + C_3(R_1+R_3) + C_4(R_1+R_3+R_4) + C_5(R_1+R_3)$$
Per un'altra uscita (il nodo 2) la costante cambia:
$$\tau_2 = C_1R_1 + C_2(R_1+R_2) + C_3R_1 + C_4R_1 + C_5R_1$$

![[lez008-interconnessioni-p28-elmore.png]]
*p.28: l'Elmore delay.*

### La linea distribuita (pp. 28–32)
Una linea di lunghezza $L$, pilotata da un generatore ideale e aperta all'altro estremo, si divide in $n$ segmenti con resistenza $r\Delta L$ e capacità $c\Delta L$. Applicando Elmore all'ultimo nodo:
$$\tau = \sum_{j=1}^{n} c\Delta L\;j\,r\Delta L = \frac{n(n+1)}{2}\,rc\,\Delta L^2 \approx \frac12\,R_TC_T$$
con $R_T$ e $C_T$ resistenza e capacità **totali** della linea. È il **ritardo intrinseco** della linea.

Si può sostituire la linea con un **modello a T** o a **π**, equivalenti per Elmore (p.30).

![[lez008-interconnessioni-p33-modelli-t-pi.png]]
*p.33: modelli a T e a π.*

**Il ritardo cresce con il quadrato della lunghezza (p.32).** A $W$ fissata:
- $C_T = (C'W + 2C'')\,L$;
- $R_T = \rho L/W$;
- quindi $R_TC_T = \rho\,(C' + 2C''/W)\,L^2$.

### Un filo fra due porte (pp. 33–36)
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
*p.36: il filo fra due porte e il circuito equivalente.*

![[lez008-interconnessioni-p41-modelli-tau-eq.png]]
*p.41: i modelli e il significato dei termini di $\tau_{eq}$.*

---

## 3. Esempi numerici con i fili (pp. 42–53)

Parametri comuni: $R_\square$ = 0.1 Ω/□, $W$ = 40 nm, capacità 0.2 fF/µm; $C_{go}$ = 0.36 fF, $t_{p0}$ = 1.8 ps, $R_N$ = 7.1 kΩ.

### Esempio 1: fili corti (pp. 42–44)
- Prima linea, 4 µm: $R = 0.1 \times 4/0.04 = 10$ Ω, $C = 0.8$ fF.
- Seconda linea, 3 µm: $R = 7.5$ Ω, $C = 0.6$ fF.
- La resistenza della linea è **trascurabile** rispetto a quella del driver: basta la sola capacità.

Ritardi con il metodo a effort, aggiungendo il filo al carico:
- invertitore 1x che pilota una NAND 2x ($2\cdot\frac43C_{go}$) e il filo: $t_{p1} = 1.8\cdot(0.96 + 0.8)/0.36 = 8.8$ ps;
- NAND 2x che pilota un invertitore 2x ($2C_{go}$) e il filo: $t_{p2} = 1.8\cdot\frac43\cdot(0.72 + 0.6)/0.96 = 3.3$ ps.

### Esempio 2: fili lunghi (pp. 45–50)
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
*p.49: i ritardi dell'esempio 2.*

### Esempio 3: una linea lunga fra due invertitori 10x (pp. 51–53)
Linea di 280 µm: $R_T = 700$ Ω, $C_T = 56$ fF. $R_{driver} = R_N/10 = 710$ Ω, $C_L = 10C_{go} = 3.6$ fF.
$$\tau_{eq} = 3.6\ \text{fF} \times 710\ \Omega\left(1 + \frac{56}{3.6} + \frac{700}{710} + \frac12\cdot\frac{700}{710}\cdot\frac{56}{3.6}\right) = 64.4\ \text{ps},\qquad t_p = 0.69\,\tau_{eq} = 44.5\ \text{ps}$$

- È **molto maggiore del FO4** (7.1 ps). ✍️ (p.52) Se il solo filo introduce un ritardo di diversi FO4, è un grave collo di bottiglia, visto che un periodo di clock vale 15–20 FO4.
- Con una linea **10 volte più lunga** (2.8 mm, fra due punti lontani del chip): $\tau_{eq} = 2.38$ ns, $t_p = 1.65$ ns.
- Si potrebbero usare invertitori più grandi, ma il ritardo **non scende mai sotto il ritardo intrinseco** della linea, $\frac12R_TC_T = 1.96$ ns: è un **limite invalicabile**.

---

## 4. I ripetitori (pp. 54–62)

### L'idea (p.54)
Il ritardo intrinseco cresce con il **quadrato** della lunghezza. Conviene allora **spezzare la linea** con invertitori intermedi, i **ripetitori**: il ritardo della linea diminuisce, ma si aggiungono i ritardi dei ripetitori.

✍️ (p.56) Il ripetitore è un componente **attivo**: interrompe il percorso resistivo continuo, quindi i driver sono indipendenti e il ritardo totale è la somma dei ritardi dei tratti.

### Dimezzare la linea (pp. 55–57)
Con un ripetitore a metà (uguale al driver), il ritardo è quello di due stadi uguali con mezza linea ciascuno. Il confronto dà:
$$\tau_{finale} - \tau_{iniziale} = R_{driver}C_L - \frac{R_TC_T}{4}$$

**Il ripetitore conviene se il ritardo intrinseco della linea è almeno il doppio del ritardo senza interconnessione**, cioè se $\frac12R_TC_T > 2\,R_{driver}C_L$.

![[lez008-interconnessioni-p57-repeater-dimezzare.png]]
*p.57: la condizione di convenienza.*

### $K$ ripetitori (pp. 58–59)
Dividendo la linea in $K$ parti uguali:
$$\tau_{tot} = K\left[R_{driver}\left(\frac{C_T}{K} + C_L\right) + \frac{R_T}{K}\left(C_L + \frac{C_T}{2K}\right)\right] = R_{driver}C_T + R_TC_L + K\,R_{driver}C_L + \frac{R_TC_T}{2K}$$

Ponendo $d\tau_{tot}/dK = 0$:

> 🧮 $$K^* = \sqrt{\frac{R_TC_T}{2\,R_{driver}C_L}},\qquad \tau^*_{tot} = R_{driver}C_T + R_TC_L + 2\sqrt{\frac{R_{driver}C_L\,R_TC_T}{2}}$$

**Con il numero ottimo di ripetitori il ritardo cresce linearmente con $L$**: $R_TC_T$ è sotto radice, e gli altri termini sono già lineari.

![[lez008-interconnessioni-p59-repeaters-k-ottimo.png]]
*p.59: il numero ottimo di ripetitori.*

### Gli esempi (pp. 60–61)

| Linea | Senza ripetitori | Ritardo intrinseco | $K^*$ | Con ripetitori |
|---|---|---|---|---|
| 280 µm | 44.5 ps | $0.69\cdot\frac12R_TC_T$ = 13.5 ps ≫ $2t_{p0}$ (3.6 ps) | 2.8 → 3 | **38.9 ps**: riduzione poco rilevante |
| 2.8 mm | 1.65 ns | — | 27.7 → 28 | **389 ps**: riduzione significativa |

Il ritardo senza linea è $t_{p0}$ = 1.8 ps, perché un invertitore 10x pilota un invertitore 10x.

### Osservazioni (p.62)
- Usare il **modello più semplice** compatibile con la precisione richiesta.
- **Le capacità hanno un ruolo fondamentale** e quasi mai si possono trascurare.
- **Le resistenze contano** quando sono confrontabili con quella del driver: le **interconnessioni globali**.
- **Caso particolare: la distribuzione del clock.** Qui le resistenze sono fondamentali, perché un ritardo sul clock, che sincronizza tutto il sistema, può causare errori di timing (v. [[lez009-clock]]).

---

## 5. Disturbi: il crosstalk (pp. 63–78)

Il **crosstalk** è dovuto all'**accoppiamento capacitivo** fra due interconnessioni adiacenti. Ha due effetti:
1. **disturbi** (commutazioni spurie): una transizione sulla linea **aggressore** provoca una commutazione spuria sulla linea **vittima**, che era ferma;
2. **variazione dei ritardi**: i ritardi su una linea cambiano se le linee vicine commutano insieme.

![[lez008-interconnessioni-p64-crosstalk.png]]
*p.64: aggressore e vittima.*

### Vittima flottante (pp. 65–66)
Il nodo vittima è **flottante** quando non è collegato attivamente a nessuna sorgente di tensione, né all'alimentazione né a massa. Succede nei **circuiti dinamici**: il livello logico è mantenuto solo dalla capacità del nodo. Esempio: un **latch dinamico** con clock in memorizzazione, con il dato salvato su $C_Y$ (lo stesso latch dinamico di [[lez006-latch-registri]]).

Una commutazione $\Delta V_X$ dell'aggressore si ripartisce su un **partitore capacitivo**:
$$\Delta V_Y = \frac{C_{XY}}{C_Y + C_{XY}}\,\Delta V_X$$

**Il livello logico della vittima viene alterato in modo irreversibile.** Le logiche dinamiche sono molto sensibili al crosstalk, e per questo **si evitano nelle strutture a celle standard**: il routing automatico non permette di controllare con precisione il crosstalk sui nodi flottanti.

![[lez008-interconnessioni-p66-crosstalk-flottante.png]]
*p.66: il partitore capacitivo sul nodo flottante.*

### Vittima pilotata (pp. 67–68)
Se la vittima è pilotata da una porta, il driver **riporta il nodo** al suo valore: il disturbo è **transitorio**. Con $R_X$ e $R_Y$ resistenze equivalenti di aggressore e vittima:
- l'ampiezza del disturbo $\Delta V_Y$ è tanto maggiore quanto **più rapida** è la commutazione dell'aggressore;
- è tanto minore quanto **più piccola è $R_Y$**;
- il transitorio si estingue con costante di tempo $\tau_Y = R_Y\,(C_Y + C_{XY})$.

![[lez008-interconnessioni-p68-crosstalk-pilotato.png]]
*p.68: la vittima pilotata.*

### Come limitarlo (pp. 69–71)
- **Evitare le logiche dinamiche**; se ci sono, proteggere i nodi flottanti dal passaggio di linee aggressori.
- Rendere i **tempi di salita e discesa** più grandi possibile; questo però **peggiora i ritardi**.
- Evitare che due linee corrano **parallele e vicine** per lunghi tratti.
- Usare **linee o strati di schermo**: fra due linee adiacenti, o fra due linee sovrapposte, si inserisce una linea (o uno strato) a potenziale costante, massa o alimentazione. Le capacità di crosstalk diventano **capacità verso massa**. Il prezzo è più area e più risorse di routing.
- Usare tecniche di **cancellazione**, come gli **staggered repeaters**: con ripetitori sfalsati, ogni segmento della vittima vede sia un fronte di salita sia uno di discesa dell'aggressore. La cancellazione non è perfetta, per i ritardi lungo i segmenti, ma il crosstalk diminuisce.

![[lez008-interconnessioni-p70-schermatura.png]]
*p.70: linee e strati di schermo.*

![[lez008-interconnessioni-p71-staggered-repeaters.png]]
*p.71: i ripetitori sfalsati.*

### Crosstalk e ritardi (pp. 72–77)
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
*p.77: il fattore di ritardo in funzione delle commutazioni vicine.*

---

## 6. Lo scaling delle interconnessioni (pp. 79–88)

Con lo scaling le dimensioni si riducono di un fattore $x > 1$. Le interconnessioni si dividono in tre classi:
- **locali:** collegano porte vicine; la loro lunghezza si riduce di $x$;
- **intermedie:** collegano sottosistemi diversi; per l'aumento di complessità la loro lunghezza **resta costante**;
- **globali:** la loro lunghezza **cresce** di un fattore $y$.

Considerando solo la capacità per unità di area (p.83), con $W$, $H$, $t$ ridotti di $x$:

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

### Non ridurre lo spessore $H$ (pp. 85–87)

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
*p.87: lo scaling selettivo.*

---

---

## 7. Appunti e integrazioni sugli esempi ✍️ 🧩

### La derivazione di $\tau_{eq}$ con il modello a π (p.37, appunti) ✍️
Sul modello a π, con $C_T/2$ all'ingresso (vede solo $R_{driver}$) e $C_L + C_T/2$ all'uscita (vede $R_{driver}+R_T$), l'Elmore delay dà:
$$\begin{aligned}
\tau_{eq} &= \left(C_L + \tfrac{C_T}{2}\right)(R_{driver}+R_T) + \tfrac{C_T}{2}R_{driver} && \text{Elmore sul π}\\
&= C_LR_{driver} + C_LR_T + \tfrac{C_T}{2}R_{driver} + \tfrac{C_T}{2}R_T + \tfrac{C_T}{2}R_{driver} && \text{prodotto}\\
&= C_LR_{driver} + C_LR_T + C_TR_{driver} + \tfrac{C_TR_T}{2} && \text{sommo i due }\tfrac{C_T}{2}R_{driver}
\end{aligned}$$
Gli appunti sottolineano che il blocco ($R_T$, $C_T$) **non** è equivalente a $R_T$ con tutta $C_T$ in coda, ma a $R_T$ con $C_T/2$ su ciascun lato: è il motivo per cui compare il fattore $\tfrac12$ in $C_TR_T/2$. Normalizzando rispetto a $R_{driver}C_L$, il termine $1$ è il **ritardo ideale** (senza resistenze e capacità parassite), $C_T/C_L$ l'**effetto della sola capacità** (il driver deve caricare e scaricare sia $C_L$ sia $C_T$), $R_T/R_{driver}$ l'**effetto resistivo** della linea rispetto al driver, e l'ultimo termine il **ritardo intrinseco** dell'interconnessione, che **non si può eliminare in alcun modo** perché è indipendente dal circuito che si progetta.

### Il passo dell'Elmore delay (p.25, appunti) ✍️
Per capire la «resistenza condivisa» si considera la carica del nodo 1 ($C_1$): passa sia per $R_D$ sia per $R_1$, quindi
$$\frac{V_1}{R_1+R_D} = i_1 = C_1\frac{dV_1}{dt}\;\Rightarrow\; V_1 = C_1(R_1+R_D)\frac{dV_1}{dt}\quad (\tau_1 = C_1(R_1+R_D))$$
(i segni sono quelli degli appunti: $V_1 = \tau_1\,dV_1/dt$, da cui $dt = \tau_1\,dV_1/V_1$). Il contributo di $C_1$ alla costante di tempo del nodo d'uscita è $C_1$ per la **resistenza che il suo cammino ha in comune** con quello dell'uscita.

### Verifiche 🧩
> 🧩 **Convenienza di un ripetitore a metà linea.** Dalla formula con $K$ tratti, $\tau(K) = R_{driver}C_T + R_TC_L + K\,R_{driver}C_L + \frac{R_TC_T}{2K}$ (p.58), si ha $\tau(2)-\tau(1) = R_{driver}C_L - \frac{R_TC_T}{4}$ (p.57); il ripetitore conviene quando questa differenza è negativa, cioè $\frac12R_TC_T > 2R_{driver}C_L$.

> 🧩 **Numero ottimo.** $\frac{d\tau}{dK} = R_{driver}C_L - \frac{R_TC_T}{2K^2} = 0 \Rightarrow K^* = \sqrt{R_TC_T/(2R_{driver}C_L)}$ (p.59). Nei due esempi: $K^*=\sqrt{700\cdot56/(2\cdot710\cdot3.6)}\approx 2.8$ e $\sqrt{7000\cdot560/(2\cdot710\cdot3.6)}\approx27.7$, arrotondati a 3 e 28. Con $K^*$ i due termini $K R_{driver}C_L$ e $R_TC_T/(2K)$ valgono entrambi $\sqrt{R_{driver}C_L R_TC_T/2}$, da cui il $2\sqrt{\cdot}$ di $\tau^*_{tot}$.

> 🧩 **Esempio 3, numeri.** $R_T = R_\square L/W = 0.1\cdot280/0.04 = 700\ \Omega$; $C_T = 0.2\ \text{fF/µm}\cdot280\ \text{µm}=56$ fF; $R_{driver}=R_N/10=710\ \Omega$; $C_L = 10C_{go}=3.6$ fF.

### Altre note a mano (pp. 38, 52, 54, 56, 60, 76, 78) ✍️
Queste pagine contengono annotazioni a mano sullo stesso contenuto delle slide vicine: soglia del 20 % per trascurare $R_T$ e $C_T$; il FO4 come ritardo di un invertitore che pilota 4 invertitori identici, riferimento di velocità indipendente dal layout, con periodo di clock di 15–20 FO4; il ripetitore come componente attivo; per l'esempio 3 si può prendere direttamente l'invertitore maggiore; il bilancio di carica del crosstalk con transizione opposta; la nota sul clock. Sono riportate nelle sezioni corrispondenti con il simbolo ✍️.

> ❓ Non trascritti: le curve di confronto fra i modelli a pp. 34 e 39 (linea distribuita con $R_T = 1$ kΩ e $C_T=100$ fF; $R_T=R_{driver}=1$ kΩ e $C_L=C_T=20$ fF), che nelle slide sono solo grafici senza valori scritti. La slide di p.88 è ancora l'esempio del processo Intel 65 nm (come p.6). Le annotazioni a mano delle pp. 38, 52, 54, 56, 60, 76 e 78 provengono dalla trascrizione già fatta nel ripasso, non da una nuova lettura diretta.

_Aggiornato: 2026-12-02 — ingest della Lez008 (testo dal ripasso, verificato sul testo del PDF e sulle pagine a mano pp. 2, 25, 37)_
