---
tipo: lezione
file_raw: "Lez002-TecnicheDiProgetto.pdf"
lezione: 2
pagine: "1-63"
---

# Lezione 2 — Tecniche di progetto dei sistemi VLSI

> PDF: [[Lez002-TecnicheDiProgetto.pdf]]. Il numero stampato sulle slide coincide con la pagina del PDF.

La lezione spiega **come si progetta** un sistema VLSI:
- i livelli di astrazione attraversati dal progetto;
- il flusso a celle standard e il problema della chiusura del timing;
- il back-end: floorplan, piazzamento delle celle e routing.

---

## 1. Perché il progetto VLSI è difficile (p.2)

Il progetto di un sistema VLSI è complicato per due motivi:
- **complessità elevata:** i circuiti contengono spesso **milioni di porte logiche** elementari;
- **time to market ridotto:** il nuovo dispositivo va immesso **presto sul mercato**, per la continua evoluzione tecnologica e la concorrenza.

Le tecniche di progetto si basano quindi su tre **capisaldi**:
1. **programmi CAD** sofisticati (progettazione assistita al calcolatore);
2. diversi **livelli di astrazione**;
3. tecniche di **progettazione gerarchica**.

---

## 2. I livelli di astrazione (pp. 3–12)

Il progetto si completa **raffinando** la descrizione da un livello a quello successivo, sempre più dettagliato:

$$\text{Specifiche} \to \text{comportamentale} \to \text{RTL} \to \text{gate} \to \text{transistor} \to \text{layout} \to \text{specifiche rispettate?}$$

Se le specifiche sono rispettate il progetto è finito; altrimenti si torna indietro.

![[lez002-progetto-p3-livelli-astrazione.png]]
*p.3: la catena dei livelli. A sinistra la freccia «top-down», a destra «bottom-up»; il rombo finale verifica le specifiche.*

### Specifiche (p.4)
- Descrivono le **operazioni** che il sistema deve saper fare.
- Fissano i **parametri di prestazione**: **frequenza** operativa, **potenza** dissipata, **area** occupata sul chip.
- Sono un insieme di requisiti scritti in **linguaggio naturale**, e possono essere **incompleti o contraddittori**.

### Descrizione comportamentale (p.5)
- Il sistema è descritto da un **programma eseguibile**, scritto in un linguaggio ad alto livello: per esempio C o MATLAB.
- Si ottiene così:
  - una descrizione **univoca** del comportamento, che toglie le ambiguità delle specifiche;
  - la possibilità di **simulare** il sistema applicando in ingresso dei **vettori di test**, e di verificare che i risultati siano coerenti con le specifiche.

### Descrizione RTL (pp. 6–7)
- **RTL** sta per *Register-Transfer Level*. Il sistema è descritto collegando **blocchi combinatori**, che calcolano funzioni logiche, con **elementi di memoria**, cioè **registri**.
- Si delinea la **struttura interna** del sistema, e se ne conosce con precisione il comportamento **in ogni ciclo di clock**.
- Si possono fare le **prime stime**, ancora approssimative, delle prestazioni.
- La descrizione è scritta in un **linguaggio di descrizione dell'hardware** (HDL), come **Verilog** o VHDL. Verilog è il linguaggio delle Lezioni 7–9.
- La descrizione RTL si chiama anche «**architettura**» del sistema.

![[lez002-progetto-p7-microcontrollore-rtl.png]]
*p.7: RTL di un microcontrollore a 16 bit. Si riconoscono:*
- *i **registri**: Data e Op (caricano il dato e il codice operativo), l'accumulatore, il Program Counter, il flag zero, tutti con il reset;*
- *la **logica combinatoria**: l'ALU, il blocco di controllo, i multiplexer.*

### Descrizione a livello gate (pp. 8–9)
- I blocchi dell'RTL sono descritti come **interconnessione di porte logiche elementari**.
- L'insieme delle porte disponibili si chiama **libreria**.
- La **netlist** è il listato che **elenca le celle usate** e ne descrive i **collegamenti**.
- A questo livello le stime di **area, velocità e potenza** sono **molto più accurate**.

**Sintesi automatica (p.9):** passare da RTL a gate può essere **estremamente complesso**, perché la netlist può avere centinaia di migliaia o milioni di gate. I **programmi di sintesi** fanno questo passaggio in modo **quasi del tutto automatico**: da una descrizione HDL a livello RTL producono una **netlist equivalente**.

### Livello transistor (p.10)
- Le celle della libreria sono realizzate con **NMOS e PMOS**, ognuno con le sue dimensioni di canale.
- I transistori formano **porte CMOS complesse**, strutture a **porte di trasmissione**, **logiche dinamiche**, ecc.
- Anche qui il circuito è descritto da una **netlist** (per esempio un listato **SPICE**), che si **simula** per verificare il funzionamento e valutare le prestazioni.

### Livello layout (pp. 11–12)
- Il sistema è descritto in modo **geometrico**: un insieme di **rettangoli** di polisilicio, di diffusioni N e P, di metal, che insieme formano i transistori e le linee di interconnessione.
- Le informazioni del layout servono a realizzare le **maschere** fotolitografiche.
- Dal layout si ottiene l'**area esatta** del circuito.
- **Solo a livello layout** si calcolano con precisione i **parametri parassiti delle interconnessioni**, quindi solo qui si valutano accuratamente **frequenza** e **potenza**.

**Piazzamento e collegamento automatico (p.12):** il layout di un circuito VLSI può avere **miliardi di rettangoli**, quindi servono programmi CAD per il layout automatico. I programmi di **piazzamento e collegamento** (*place and route*) partono dalla **netlist** a livello gate e dalla **geometria delle celle standard**, e generano il layout. Le celle sono allineate su **righe parallele**, separate da **canali di collegamento**.

---

## 3. Flussi top-down e bottom-up (pp. 13–17)

- Il flusso che parte dalle specifiche e arriva al layout è **top-down** (dall'alto in basso).
- **Spesso non basta.** Le prestazioni si valutano con precisione **solo a livello layout**. Partendo da una certa descrizione RTL, quindi, non si può essere sicuri che il circuito finale rispetti le specifiche di potenza, area e velocità.
- Se le specifiche non sono rispettate bisogna **migliorare il progetto in verso bottom-up**: si risale a un livello superiore, si modifica, e si ridiscende.

Si può risalire a tre livelli diversi:

| Si risale a… | Cosa si può fare | Sforzo | Miglioramento |
|---|---|---|---|
| **Layout** (p.15) | ottimizzare **piazzamento e collegamento** delle celle per **ridurre i parassiti** | ridotto | limitato |
| **Gate** (p.16) | cambiare per esempio la **struttura dei circuiti aritmetici**, oppure i **vincoli** dati alla sintesi | maggiore: ogni modifica a livello gate richiede **un nuovo layout** | più significativo |
| **RTL** (p.17) | ridurre la potenza introducendo forme di **parallelismo**, o **disabilitando i blocchi** inutili in certe modalità | molto elevato: si ripassa per più livelli prima di avere il nuovo circuito | molto significativo |

La regola: **più in alto si risale, più si può cambiare e più si guadagna, ma più costa.**

![[lez002-progetto-p17-bottom-up-rtl.png]]
*p.17: il ritorno fino al livello RTL. Le pp. 15 e 16 mostrano i ritorni al layout e al gate.*

---

## 4. Progettazione gerarchica (pp. 18–19)

A **ogni livello di astrazione** si usa la progettazione gerarchica: ogni elemento del progetto si **divide ricorsivamente** in elementi più semplici, fino ad arrivare a elementi **«atomici»**, di complessità ridotta.

**Esempio a livello RTL (p.19):**
1. il microcontrollore di p.7 contiene un'**ALU**;
2. l'ALU è divisa in **3 sottoblocchi**: un blocco **aritmetico** (*Aritm*), un blocco **booleano** (*bool*) e un **multiplexer**, comandato da *mode*, che sceglie fra le due uscite;
3. il blocco aritmetico si divide a sua volta in un **moltiplicatore**, un **addizionatore** e un **ulteriore blocco combinatorio** (*b_op*, che prepara il secondo operando), più un multiplexer comandato da *m*.

![[lez002-progetto-p19-progettazione-gerarchica.png]]
*p.19: microcontrollore → ALU → blocco aritmetico.*

Ogni blocco si progetta e si verifica **separatamente**, e la complessità resta gestibile. Lo stesso blocco *Aritm* torna nella [[lez007-verilog-01|Lezione 7]] come esempio di modulo Verilog.

---

## 5. ASIC cell-based e flusso semicustom (pp. 20–24)

### Le celle standard (pp. 20–21)
- Negli ASIC attuali l'elemento atomico del progetto è una **cella** di una **libreria di celle standard**.
- Le celle sono **legate alla tecnologia** e **pre-caratterizzate**, per esempio dalla fonderia.
- Il circuito si progetta **collegando celle standard e IP**.
- La produttività è **molto maggiore** del full-custom: non si progetta né si verifica il layout di nessuna cella, e si usano CAD potenti. **È la tecnica digitale prevalente.**
- Organizzazione:
  - **tutte le celle hanno la stessa altezza**; la larghezza varia con la funzione, il numero di ingressi e le $W$ dei MOS;
  - le celle sono in **righe**, e affiancandole le **linee di alimentazione si collegano da sole**;
  - i **canali di collegamento** lasciano passare i fili fra i terminali delle celle;
  - si usano **più livelli di metal**.

**Porta, cella e istanza.** Sono tre cose diverse:
- una **porta logica** è una funzione, per esempio «NAND a 2 ingressi», senza forma né dimensioni;
- una **cella** è il layout già pronto di una porta **in una certa dimensione** (NAND2_X1, NAND2_X2…), con pin e ritardi noti;
- un'**istanza** è una copia di una cella usata nel circuito, con un nome (U1, U2…). La stessa cella può avere molte istanze.

### Front-end e back-end (pp. 22–23)
Il flusso a celle standard si divide in due fasi. Per le FPGA le fasi sono concettualmente simili.

**Front-end:**
1. il sistema si descrive a **livello RTL** in un **HDL**;
2. si assegnano i **vincoli di temporizzazione** (per esempio la frequenza di clock);
3. la **sintesi logica** produce la **netlist**: il sistema come interconnessione di celle di libreria.

**Back-end** (l'implementazione fisica):
1. il sistema si **partiziona**;
2. le celle si **piazzano** sul chip (*placement*);
3. le celle si **collegano** con interconnessioni metalliche (*routing*);
4. sul layout ottenuto si fa una **verifica finale**: si controlla che il sistema funzioni anche considerando i **parassiti $R$ e $C$** delle interconnessioni.

![[lez002-progetto-p23-semicustom-flow.png]]
*p.23: descrizione RTL → simulazione pre-layout → sintesi → netlist → floorplanning → placement → routing → tape-out. L'estrazione dei parassiti e la simulazione post-layout verificano il layout.*

### Chiusura del timing (p.24)
- I **parassiti del layout** contano moltissimo per le prestazioni.
- Durante la sintesi logica il layout **non esiste ancora**: l'effetto dei fili si può solo **stimare**.
- Se dopo il place and route il circuito **non raggiunge le prestazioni** richieste, servono **altre iterazioni** del progetto, finché le specifiche sono rispettate. Raggiungere questo punto si chiama **chiusura del timing**.

![[lez002-progetto-p24-chiusura-timing.png]]
*p.24: la freccia «Design Iteration» riporta dal back-end all'inizio del front-end.*

---

## 6. Stimare i fili in sintesi (pp. 25–28)

### Wireload model (pp. 25–27)
Per ridurre la probabilità di dover ripetere il progetto, bisogna stimare l'effetto dei fili **già in sintesi**. Il metodo più semplice è il **wireload model**.

**Idea:** la lunghezza di un'interconnessione, e quindi i suoi parassiti, è una **funzione crescente** di due cose:
- il **fan-out** del driver, cioè quante porte deve raggiungere;
- l'**area del blocco** a cui il filo appartiene.

Entrambe le ipotesi sono ragionevoli:
- un filo che collega un'uscita agli ingressi di **6 porte** (fan-out 6) è molto probabilmente **più lungo** di uno con fan-out 1;
- a parità di fan-out, un filo in un blocco di 200 µm × 200 µm è molto probabilmente **più lungo** che in un blocco di 20 µm × 20 µm.

**La tabella (p.26):** dà il **carico capacitivo atteso** in funzione del fan-out e dell'area del blocco. I valori sono ricavati **euristicamente** da statistiche su circuiti già piazzati e collegati.

![[lez002-progetto-p26-wireload-tabella.png]]
*p.26: righe = dimensione del blocco (da 0.5×0.5 a 6×6 mm²), colonne = fan-out (da 1 a 16). L'unità non è indicata. La capacità cresce con il fan-out e con l'area.*

**I limiti (p.27):** i valori sono solo **indicativi**, e per alcune net possono essere **molto imprecisi**. Nell'esempio:
- le net **A** e **B** hanno entrambe fan-out 1, quindi ricevono **la stessa capacità**. È un errore grande: B è molto più lunga, $C_b \gg C_a$;
- la net **C** ha fan-out 4, quindi riceve una capacità $C_c$ **molto maggiore** di $C_b$, anche se le due net hanno **lunghezza confrontabile**.

Il wireload model sa **quante** porte deve raggiungere un filo, ma non **dove** sono.

![[lez002-progetto-p27-wireload-esempio.png]]
*p.27: le net A (corta), B (lunga) e C (fan-out 4) in un blocco a righe.*

### Sintesi fisica e in-place optimization (p.28)
I CAD più recenti usano tecniche più avanzate:
- **sintesi fisica:** già durante la sintesi si fa un **piazzamento e collegamento di tentativo** delle celle, che dà una stima accurata dei parassiti;
- **in-place optimization:** durante il place and route si **modificano le net più critiche** per il timing:
  - si **aggiungono buffer**;
  - si **cambiano le dimensioni delle celle**;
  - si **risintetizza** una parte del circuito.

Sintesi e place and route **non sono più fasi nettamente separate**.

![[lez002-progetto-p28-sintesi-fisica.png]]
*p.28: la sintesi fisica sulla sintesi logica, l'in-place optimization su placement e routing.*

---

## 7. Floorplanning (pp. 29–31)

Il piazzamento comincia con il **floorplanning**: si decide dove mettere i **macroblocchi** del sistema (memorie, IP, blocchi di celle standard, terminali di I/O), lasciando lo spazio necessario fra i blocchi.

Durante il floorplan si decidono:
- l'organizzazione dei **blocchi** sul chip;
- la posizione dei **terminali di I/O**;
- posizione e numero dei **terminali di alimentazione**;
- il tipo di **distribuzione delle alimentazioni**;
- il modo di **distribuire il clock**.

**Obiettivi:** **minimizzare l'area** del chip e **minimizzare i ritardi**.

![[lez002-progetto-p31-chip-planning.png]]
*p.31, chip planning:*
- *sul bordo i pad di I/O;*
- *attorno al core l'anello di alimentazione (core power ring), più una power stripe;*
- *le righe di celle standard;*
- *una macro RAM con il suo anello di alimentazione e l'halo, cioè la zona di rispetto attorno al blocco.*

---

## 8. Piazzamento delle celle standard (pp. 32–42)

### Cosa si sa di ogni cella (pp. 33–34)
Di ogni cella della libreria si conoscono:
- la **posizione esatta dei terminali** di ingresso e di uscita, che serve al routing;
- la **caratterizzazione** di **ritardi** e **potenza**, che serve alla sintesi e all'analisi dei tempi.

**Esempio:** la NAND a 3 ingressi di STMicroelectronics. Ogni ritardo è della forma
$$t_p = t_0 + k_C\,C + k_T\,T$$
dove $C$ è la **capacità di carico** e $T$ il **tempo di salita/discesa dell'ingresso**. La tabella è data in due condizioni operative:

| Cammino | 1.2 V – 125 °C | 1.6 V – −40 °C |
|---|---|---|
| In1 → $t_{pLH}$ | $0.073 + 7.98C + 0.317T$ | $0.020 + 2.73C + 0.253T$ |
| In1 → $t_{pHL}$ | $0.069 + 8.43C + 0.364T$ | $0.018 + 2.14C + 0.292T$ |
| In2 → $t_{pLH}$ | $0.101 + 7.97C + 0.318T$ | $0.026 + 2.38C + 0.255T$ |
| In2 → $t_{pHL}$ | $0.097 + 8.42C + 0.325T$ | $0.023 + 2.14C + 0.269T$ |
| In3 → $t_{pLH}$ | $0.120 + 8.00C + 0.318T$ | $0.031 + 2.37C + 0.258T$ |
| In3 → $t_{pHL}$ | $0.110 + 8.41C + 0.280T$ | $0.027 + 2.15C + 0.223T$ |

Le unità non sono indicate.

Come si legge la tabella:
- il ritardo cresce **con il carico** (termine in $C$) e **con la lentezza dell'ingresso** (termine in $T$);
- i tre ingressi non sono equivalenti;
- la stessa cella è **circa tre volte più lenta** a 1.2 V e 125 °C che a 1.6 V e −40 °C. Per questo le celle si caratterizzano in più condizioni.

![[lez002-progetto-p34-nand3-standard-cell.png]]
*p.34: il layout della cella NAND3, con i binari VDD e GND, i gate in polisilicio e i pin di I/O.*

### Due livelli di metal (pp. 35–37)
- Su una riga le celle sono affiancate e **condividono le linee di alimentazione**.
- Con **due soli livelli** di metal se ne usa uno (per esempio **metal1**) per i fili **orizzontali** e l'altro (**metal2**) per quelli **verticali**. Le **via** collegano le tracce orizzontali a quelle verticali.
- Fra una riga di celle e la successiva si lascia un **canale di collegamento**, dove si completano i fili.
- Esempio (p.36): collegare i pin A-A, B-B, C-C fra due righe.
- **Il problema (p.37):** in una vecchia tecnologia a due livelli i canali di routing sono evidentissimi, e **la maggior parte dell'area è occupata dai fili**. La **percentuale di utilizzo dell'area**, cioè area delle porte / area totale, è **scadente**.

![[lez002-progetto-p36-routing-due-livelli.png]]
*p.36: routing nel canale, con metal1 orizzontale e metal2 verticale.*

![[lez002-progetto-p37-layout-due-livelli.png]]
*p.37: un blocco reale a due livelli di metal; i canali di routing occupano gran parte dell'area.*

### Molti livelli di metal (pp. 38–41)
- Con **più livelli** di metal la percentuale di utilizzo **migliora notevolmente**.
- Le celle usano solo i **primi due livelli**; i fili usano quelli **superiori** (per esempio da metal3 a metal8) e passano **sopra le celle**. L'area dei canali si riduce drasticamente.
- Le celle della riga adiacente sono **ruotate di 180°** e piazzate **senza lasciare canali**: due righe vicine condividono la stessa linea di alimentazione.
- Le tecnologie attuali hanno **una decina** di livelli di metal per le interconnessioni.
- Esempio (p.40): A-A e B-B con **metal3 verticale** e **metal4 orizzontale**, sopra le celle.
- Con **sette livelli** (p.41) le celle sono «**nascoste**» sotto i fili, e l'utilizzo **supera il 90 %**.

![[lez002-progetto-p39-piu-livelli-metal.png]]
*p.39: due righe a contatto, la seconda ribaltata.*

![[lez002-progetto-p41-sette-livelli-metal.png]]
*p.41: blocco a sette livelli di metal, con le celle coperte dai fili.*

### Alimentazioni (p.42)
Le linee orizzontali di alimentazione delle righe sono collegate fra loro da **strisce verticali** (*power stripes*).

![[lez002-progetto-p42-alimentazioni.png]]
*p.42: a sinistra il layout con le sole strisce di alimentazione, a destra lo stesso layout dopo il routing dei segnali.*

---

## 9. Channel routing e algoritmo left-edge (pp. 43–59)

### Il canale (pp. 43–46)
Si considera il caso più semplice, con **due soli layer** per i fili, metal1 e metal2. Con più livelli gli algoritmi sono simili, ma più sofisticati.

> ⚠️ Il «canale» di routing **non è il canale del MOSFET**. Quello del MOSFET è il silicio sotto il gate, dentro ogni transistore. Il canale di routing è la **striscia vuota fra due righe di celle**, dove passano i fili di metal.

- I **terminali** da collegare stanno sui **lati superiore e inferiore** del canale.
- Il canale è diviso in **tracce orizzontali** (le *tracce*) e **tracce verticali**, che formano una **griglia** su cui si allineano i fili.
- La **distanza minima fra due tracce** è fissata dalle **regole di progetto**: la minima distanza fra due linee di metallo, o fra una linea e una via.
- Le linee orizzontali e quelle verticali stanno su **due layer di metal diversi**, collegati dalle via. Così un filo orizzontale può passare sopra uno verticale senza toccarlo.
- **L'altezza del canale dipende dal numero di tracce orizzontali** usate.
- **Obiettivo:** fare tutti i collegamenti con un canale di **altezza minima**, per ridurre l'area.
- L'algoritmo più semplice è il **left-edge**.

![[lez002-progetto-p44-channel-routing.png]]
*p.44: un canale con tracce orizzontali e verticali.*

**Il problema dell'esempio (p.46):** collegare tutti i terminali con la stessa etichetta.

| Colonna | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **sopra** | – | N1 | N4 | N5 | N1 | N6 | N7 | – | N4 | N9 | N10 | N10 |
| **sotto** | N2 | N3 | N5 | N3 | N5 | N2 | N6 | N8 | N9 | N8 | N7 | N9 |

Nel left-edge ogni net usa **un solo tratto orizzontale**, su una traccia, da cui scendono e salgono i tratti verticali verso i suoi pin. Il tratto orizzontale deve coprire tutte le colonne dal pin **più a sinistra** a quello **più a destra** della net: questo insieme di colonne è il suo **intervallo**. Due net possono stare sulla stessa traccia **solo se i loro intervalli non hanno colonne in comune**, altrimenti i due fili si toccherebbero.

| Net | N1 | N2 | N3 | N4 | N5 | N6 | N7 | N8 | N9 | N10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Intervallo | 2–5 | 1–6 | 2–4 | 3–9 | 3–5 | 6–7 | 7–11 | 8–10 | 9–12 | 11–12 |

### Il grafo dei vincoli verticali (pp. 47–52)
**Che cos'è un grafo (p.48):**
- un insieme di **nodi** collegati da **archi**;
- è **non orientato** se gli archi non hanno un verso, **orientato** se ce l'hanno;
- agli archi si può associare un **peso**.

**Il vincolo verticale:**
- Supponiamo che in una colonna ci siano un pin della net X **in alto** e un pin della net Y **in basso**.
- Il tratto verticale di X scende dall'alto fino alla traccia di X, quello di Y sale dal basso fino alla traccia di Y. I due tratti stanno nella stessa colonna e sullo stesso layer.
- Perché non si tocchino, **X deve stare su una traccia più alta di Y**.
- Si rappresenta con un arco orientato **X → Y**.

Ci si muove **dall'alto in basso**, occupando prima la traccia più alta, e **da sinistra a destra**. Colonna per colonna:
- colonna 2: N1 sopra N3, quindi **N1 → N3** (p.49);
- colonna 3: **N4 → N5** (p.50);
- colonna 4: **N5 → N3** (p.51);
- e così via: N1 → N5, N6 → N2, N7 → N6, N4 → N9, N9 → N8, N10 → N7, N10 → N9.

Le colonne 1 e 8 hanno un solo pin e non creano vincoli.

![[lez002-progetto-p52-vcg-completo.png]]
*p.52: il grafo dei vincoli verticali completo.*

### L'algoritmo (pp. 52–57)
1. **Passo 1:** si costruisce il **grafo dei vincoli verticali**.
2. **Passo 2:** si riempiono le tracce **dall'alto**. Per ogni traccia:
   - si considerano le net **da cui escono solo archi**, cioè quelle che non devono stare sotto nessuna net non ancora piazzata;
   - da sinistra a destra, si piazza la net **più a sinistra** e poi ogni altra net che **non interferisce** con quelle già piazzate;
   - le net piazzate si **eliminano dal grafo**, e si passa alla traccia successiva.

Svolgimento dell'esempio:

| Traccia | Net libere | Piazzate | Scartate |
|---|---|---|---|
| 1 (pp. 53–54) | N1, N4, N10 | **N1, N10** | N4: interferisce con N1 |
| 2 (p.55) | N4, N7 | **N4** | N7: interferisce con N4 |
| 3 (p.56) | N5, N7, N9 | **N5, N7** | N9: interferisce con N7 |
| 4 | N3, N6, N9 | **N3, N6, N9** | — |
| 5 | N2, N8 | **N2, N8** | — |

**Risultato (p.57): servono 5 tracce orizzontali.**

Perché le net libere cambiano a ogni traccia:
- **traccia 2:** dopo N1 e N10 si libera N7, che aveva sopra solo N10;
- **traccia 3:** dopo N4 si liberano N5 (vincolata da N1 e N4) e N9 (vincolata da N4 e N10);
- **traccia 4:** dopo N5 e N7 si liberano N3 e N6;
- **traccia 5:** dopo N6 e N9 si liberano N2 e N8.

![[lez002-progetto-p56-left-edge-traccia3.png]]
*p.56: N5 e N7 sulla terza traccia; nel grafo restano N3, N6, N9, N2, N8.*

![[lez002-progetto-p57-left-edge-risultato.png]]
*p.57: il risultato con 5 tracce.*

### Il dogleg (pp. 58–59)
- Il left-edge **può fallire**, e va modificato, quando il grafo dei vincoli contiene un **ciclo**.
- Esempio (p.58): in alto N1, –, N2; in basso N2, –, N1.
  - Nella colonna 1 N1 deve stare sopra N2 (N1 → N2).
  - Nella colonna 3 N2 deve stare sopra N1 (N2 → N1).
  - N1 dovrebbe stare sopra **e** sotto N2: con un solo tratto orizzontale per net è impossibile.
- Soluzione: il **dog-leg routing**, in cui **una stessa net può usare più tracce orizzontali**. Nell'esempio N1 usa **due tracce**, collegate da un tratto verticale nella colonna centrale libera; N2 sta sulla traccia intermedia.

![[lez002-progetto-p58-dogleg-problema.png]]
*p.58: il canale e il ciclo N1 → N2 → N1.*

![[lez002-progetto-p59-dogleg-soluzione.png]]
*p.59: la soluzione dogleg con tre tracce.*

---

## 10. Routing multi-layer e maze routing (pp. 60–63)

### Routing multi-layer (p.60)
Di solito si riserva **una direzione a ogni layer**: per esempio metal2 e metal4 per i fili orizzontali, metal3 e metal5 per quelli verticali. In alcuni casi si toglie questo vincolo per ottimizzare ancora il routing.

### Area routing e algoritmo di Lee (pp. 61–62)
Esistono molti algoritmi per il routing di regioni che **non hanno la forma di un semplice canale rettangolare**. L'**algoritmo di Lee** (*maze routing*) trova il **cammino più breve** fra due pin **anche in presenza di ostacoli**.

Per andare da S a T l'algoritmo ha due passi:
1. **Propagazione:** da S si scrive **1** nelle celle libere adiacenti, poi **2** in quelle adiacenti alle celle con 1, e così via. È un'**onda** che si allarga aggirando gli ostacoli; ogni cella riceve la sua distanza da S. Ci si ferma quando l'onda raggiunge T.
2. **Ri-tracciamento:** da T si torna a S passando ogni volta a una cella adiacente con numero **inferiore di 1**. Il percorso ottenuto è il più breve; se ci sono più scelte possibili, i cammini minimi sono più d'uno.

![[lez002-progetto-p62-maze-routing.png]]
*p.62: a sinistra la propagazione, a destra il ri-tracciamento, con due cammini minimi (rosso e verde).*

### L'ordine delle net (p.63)
- Nel maze routing **l'ordine** in cui si collegano le net **cambia il risultato**.
- Le net collegate per prime sono **privilegiate**. Le altre trovano i fili già fatti come **ostacoli aggiuntivi**.
- Nell'esempio si collega prima la net *a*, e il collegamento della net *b* diventa **molto più lungo**.

![[lez002-progetto-p63-ordine-net.png]]
*p.63: collegando prima a-a′, la net b-b′ deve fare un lungo giro.*

---

## Domande da esame

- Capisaldi del progetto VLSI; livelli di astrazione e cosa si valuta a ciascuno; netlist e libreria.
- Top-down e bottom-up: i tre ritorni con sforzo e guadagno.
- Progettazione gerarchica, con l'esempio dell'ALU.
- Front-end e back-end; chiusura del timing; wireload model e suoi limiti; sintesi fisica e in-place optimization.
- Floorplanning: cosa si decide e con quali obiettivi.
- Cosa si conosce di una cella standard; leggere la tabella dei ritardi.
- Due livelli di metal contro molti livelli; percentuale di utilizzo; power stripes.
- Channel routing: intervalli, grafo dei vincoli verticali, left-edge passo per passo, dogleg.
- Maze routing: propagazione, ri-tracciamento, ordine delle net.

_Aggiornato: 2026-10-10 — file unico per il PDF_
