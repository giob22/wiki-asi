---
tipo: entità
categoria: architettura
---

# Celle standard e ASIC cell-based

## Cos'è

> 📄 Fonte: [[Lez001-introduzione.pdf#page=56]], [[Lez002-TecnicheDiProgetto.pdf#page=20]]

Nell'approccio **cell-based** l'elemento atomico del progetto **non è più un rettangolo del layout** ([[asic-full-custom]]) ma una **cella** che appartiene a una **libreria di celle standard**.
- Le celle standard sono **legate alla particolare tecnologia costruttiva** e sono **pre-caratterizzate**, ad esempio **dalla silicon foundry** ([[idm-fabless-e-fonderie]]).
- Il circuito si progetta **collegando opportunamente le celle standard e le varie IP** ([[system-on-chip-e-ip]]).
- **Produttività molto maggiore** rispetto al full-custom: non bisogna progettare e verificare il layout di nessuna cella logica, e si può contare su **potenti programmi CAD**. **È la tecnica di progetto digitale prevalente.**
- Il tempo per avere il circuito funzionante resta comunque **significativo**: bisogna attendere tutti i passi del *wafer processing*, l'incapsulamento, ecc. ([[Lez001-introduzione.pdf#page=56]]).

## Organizzazione del layout

> 📄 Fonte: [[Lez001-introduzione.pdf#page=57]], [[Lez002-TecnicheDiProgetto.pdf#page=21]]

- **Tutte le celle hanno la stessa altezza.** La **larghezza è variabile** e dipende dalla funzione logica, dal numero di ingressi, dalle $W$ dei MOS, ecc.
- Le celle sono organizzate in **righe**. In ogni riga le **linee di alimentazione si collegano automaticamente affiancando le celle**.
- I **canali di collegamento** (*routing channels*) servono a collegare i terminali di ingresso e uscita delle celle.
- Un livello di metal (per esempio m1) per le interconnessioni **orizzontali**, un altro (m2) per quelle **verticali**; in generale si usano diversi livelli di metal.

![[lez001-intro-p57-standard-cells.png]]
*Figura di [[Lez001-introduzione.pdf#page=57]] (identica a [[Lez002-TecnicheDiProgetto.pdf#page=21]], p.33 e p.43): un blocco con quattro **righe di celle** (*rows of cells*), le **logic cell** di larghezza diversa, una **feedthrough cell** (cella vuota che lascia passare un filo verticale attraverso una riga), i **routing channel** fra le righe (collegamenti tratteggiati) e un **functional module** (RAM, moltiplicatore…) piazzato a parte.*

🧩 **Perché la stessa altezza:** così le celle si possono affiancare liberamente in una riga e le linee di $V_{DD}$ (in alto) e GND (in basso) di celle adiacenti combaciano, formando due binari continui per tutta la riga ([[piazzamento-celle-standard]]). La larghezza variabile riflette le $W$ dei transistori: una cella «4x» è più larga di una «1x» ([[dimensionamento-dei-dispositivi]]).

> 🧩 **Esempio concreto: porta, cella, istanza** ([[esempio-guidato-dal-codice-al-chip]])
> Il riporto $ab+ac+bc$ sintetizzato con 3 NAND2 + 1 NAND3 + 1 flip-flop.
> - **Porta logica:** «una NAND a 2 ingressi», cioè una funzione, senza forma né dimensioni ([[Lez002-TecnicheDiProgetto.pdf#page=8]]).
> - **Cella:** NAND2_X1, il layout di quella porta **in versione 1x**, disegnato e caratterizzato una volta dalla fonderia. In libreria ci sono anche NAND2_X2, NAND2_X4…, più larghe.
> - **Istanza:** U1, U2 e U3 sono tre copie della **stessa** cella NAND2_X1, ciascuna con il suo nome e le sue net (U1 riceve $a$ e $b$, U2 riceve $a$ e $c$…).
> - **Una cella non è sempre una porta semplice:** DFF_X1 contiene un registro master-slave intero ([[flip-flop-master-slave]]), ma per il CAD è un'unica cella con i pin D, CK, Q.
> - **«Gate» del MOS:** è un'altra cosa. Dentro NAND2_X1 ci sono 2 strisce di polisilicio, e ognuna fa da gate a un NMOS e a un PMOS ([[transistore-mos]]).
>
> I nomi «_X1», «_X2» sono una convenzione di esempio: ogni libreria ha la sua.


![[figura-progetto-porte-logiche.svg]]
*🧩 Figura mia (`output/grafici/genera_figure_progetto.py`): i simboli delle porte con la loro funzione: INV, NAND2, NOR2, NAND3, AOI21 (AND dei primi due ingressi, poi NOR con il terzo) e il flip-flop D. Il simbolo dice solo **cosa** calcola la porta, non com'è fatta: è il livello gate di [[Lez002-TecnicheDiProgetto.pdf#page=8]].*

![[figura-progetto-cella-nand2-layout.svg]]
*🧩 Figura mia (`output/grafici/genera_figure_progetto.py`), layout schematico di una cella NAND2 in due versioni.*
- *In alto e in basso i **binari VDD e GND** in metal 1: tutte le celle hanno la stessa altezza, così affiancandole i binari si uniscono ([[Lez002-TecnicheDiProgetto.pdf#page=21]]).*
- *Nella **n-well** (verde chiaro) c'è la **diffusione p** con i 2 PMOS in parallelo; sotto, la **diffusione n** con i 2 NMOS in serie.*
- *Le due **strisce di poly** sono i gate dei MOS, cioè gli ingressi A e B. L'uscita **Y** in metal 1 unisce i drain.*
- ***NAND2_X2:** ogni MOS è ripiegato in due «dita» (A B B A). La W raddoppia, l'altezza resta uguale e la cella si allarga ([[dimensionamento-dei-dispositivi]]).*

![[figura-progetto-cella-vs-istanza.svg]]
*🧩 Figura mia (`output/grafici/genera_figure_progetto.py`): a sinistra la libreria, dove NAND2_X1 compare **una volta**. Al centro le **tre istanze** U1, U2, U3 usate nel riporto, ognuna con i suoi ingressi e la sua net d'uscita. A destra cosa c'è dentro la cella: lo stesso layout per tutte e tre le istanze.*

## Cosa si conosce di ogni cella

> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=33]], [[Lez002-TecnicheDiProgetto.pdf#page=34]]

Di ogni cella di libreria si conosce:
- la **posizione esatta dei terminali** di ingresso e di uscita (per il routing);
- la **caratterizzazione** in termini di **ritardi** e **potenza dissipata** (per la sintesi e l'analisi del timing).

### Esempio: NAND a 3 ingressi (STMicroelectronics)
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=34]]

![[lez002-progetto-p34-nand3-standard-cell.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=34]]: layout della cella NAND3: binario $V_{DD}$ in alto e GND in basso (azzurro, metal); le strisce rosse verticali sono i gate in polisilicio; i **pin di I/O** sono i piccoli quadrati indicati dalle frecce. Accanto la tabella dei ritardi.*

| Cammino | 1.2 V – 125 °C | 1.6 V – −40 °C |
|---|---|---|
| In1 → $t_{pLH}$ | $0.073 + 7.98C + 0.317T$ | $0.020 + 2.73C + 0.253T$ |
| In1 → $t_{pHL}$ | $0.069 + 8.43C + 0.364T$ | $0.018 + 2.14C + 0.292T$ |
| In2 → $t_{pLH}$ | $0.101 + 7.97C + 0.318T$ | $0.026 + 2.38C + 0.255T$ |
| In2 → $t_{pHL}$ | $0.097 + 8.42C + 0.325T$ | $0.023 + 2.14C + 0.269T$ |
| In3 → $t_{pLH}$ | $0.120 + 8.00C + 0.318T$ | $0.031 + 2.37C + 0.258T$ |
| In3 → $t_{pHL}$ | $0.110 + 8.41C + 0.280T$ | $0.027 + 2.15C + 0.223T$ |

$C$ = **capacità di carico**; $T$ = **tempo di salita/discesa dell'ingresso**.

> ❓ Le slide non indicano le unità. 🧩 Le più probabili per una libreria di questo tipo sono ns per i ritardi e per $T$, e pF per $C$; le stime numeriche qui sotto usano queste unità come ipotesi.

### Come leggere la tabella
> 🧩 Analisi mia, che collega la tabella ai modelli del corso

Ogni ritardo ha la forma
$$t_p = t_0 + k_C\,C + k_T\,T$$

1. **Il termine $k_C\,C$ è il modello switch-level.** Da $t_p = 0.69\,R\,C$ ([[modello-switch-level]]) la pendenza in $C$ vale $0.69\,R$, quindi la resistenza equivalente è $R = k_C/0.69$. Con le unità ipotizzate (ns/pF = kΩ): a 1.2 V e 125 °C, $R \approx 7.98/0.69 = 11.6$ kΩ; a 1.6 V e −40 °C, $R \approx 2.73/0.69 = 4.0$ kΩ. È lo stesso ordine di grandezza della Lez004 (7.1 kΩ, [[Lez004-Richiami CMOS.pdf#page=16]]).
2. **Il termine $k_T\,T$ è l'effetto della pendenza dell'ingresso.** Un ingresso lento allunga il ritardo. È il fenomeno visto nella simulazione della Lez004, dove la stima analitica sottostimava il secondo stadio, con la promessa: «vedremo più avanti come viene portato in conto questo fenomeno nei tool» ([[Lez004-Richiami CMOS.pdf#page=21]], [[tempi-di-salita-e-discesa]]). **Eccolo:** le librerie caratterizzano il ritardo anche in funzione di $T$.
3. **Il termine costante $t_0$ è il ritardo intrinseco** (a carico nullo), dovuto alle capacità interne della cella ([[Lez005-effort.pdf#page=12]]). Cresce da In1 a In3 (0.073 → 0.101 → 0.120): gli ingressi della NAND non sono equivalenti. Dipende dalla posizione del transistore nella serie di NMOS, cioè quanti nodi interni vanno caricati o scaricati ([[logical-effort]]).
4. **$t_{pHL}$ ha pendenza un po' maggiore di $t_{pLH}$** a 1.2 V (8.43 contro 7.98): la rete di pull-down, con 3 NMOS in serie, è leggermente più debole del pull-up a PMOS in parallelo. Il dimensionamento simmetrico ([[dimensionamento-porte-complesse]]) li rende solo **circa** uguali.
5. **Due condizioni operative (*corner*).** A 1.2 V e 125 °C la cella è circa **3 volte più lenta** che a 1.6 V e −40 °C (7.98/2.73 = 2.9): meno tensione significa meno corrente, e la temperatura alta riduce la mobilità ([[dipendenza-dalla-temperatura]]). Il progetto deve funzionare nel caso peggiore, per questo le librerie si caratterizzano in più condizioni.
   > 💡 Connessione: in questa tecnologia il caso peggiore è a **125 °C**, quindi prevale il calo della mobilità. La Lez003 osserva che nelle **ultime generazioni** prevale invece la riduzione della soglia, e il caso critico diventa la **temperatura minima** ([[Lez003-MOS.pdf#page=33]]).

**Esempio** (🧩, con le unità ipotizzate): In1, $t_{pLH}$, $C$ = 0.1 pF, $T$ = 0.2 ns.
$$
\begin{aligned}
\text{1.2 V, 125 °C:}\quad t_{pLH} &= 0.073 + 7.98\cdot0.1 + 0.317\cdot0.2 = 0.073 + 0.798 + 0.063 = 0.934\ \text{ns}\\
\text{1.6 V, −40 °C:}\quad t_{pLH} &= 0.020 + 2.73\cdot0.1 + 0.253\cdot0.2 = 0.020 + 0.273 + 0.051 = 0.344\ \text{ns}
\end{aligned}
$$
Il termine dominante è quello in $C$: il carico (gate pilotati + fili) è ciò che conta di più, come in tutto il corso.

## Come si usa nel corso

- È l'unità del flusso di progetto semicustom: la sintesi produce una **netlist di celle** ([[flusso-di-progetto-semicustom]]), il back-end le **piazza e collega** ([[piazzamento-celle-standard]], [[channel-routing-left-edge]]).
- Le celle di libreria si progettano a livello transistore con le tecniche delle Lez004–Lez006.

## Link ai concetti correlati

- [[asic-full-custom]], [[tecniche-di-implementazione]], [[piazzamento-celle-standard]], [[flusso-di-progetto-semicustom]], [[modello-switch-level]], [[tempi-di-salita-e-discesa]]

## Fonti

- [[introduzione-al-corso]], [[tecniche-di-progetto-vlsi]]
- [[Lez001-introduzione.pdf#page=56]], [[Lez001-introduzione.pdf#page=57]]
- [[Lez002-TecnicheDiProgetto.pdf#page=20]], [[Lez002-TecnicheDiProgetto.pdf#page=21]], [[Lez002-TecnicheDiProgetto.pdf#page=33]], [[Lez002-TecnicheDiProgetto.pdf#page=34]]

_Aggiornato: 2026-10-02 — creazione da ingest Lez001 + Lez002_
_Aggiornato: 2026-10-03 — aggiunto esempio concreto (riporto registrato, [[esempio-guidato-dal-codice-al-chip]])_
_Aggiornato: 2026-10-03 — aggiunte figure (porte, celle, RTL, netlist, back-end) da `output/grafici/genera_figure_progetto.py`_
