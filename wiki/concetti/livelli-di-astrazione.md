---
tipo: concetto
importanza_esame: alta
prerequisiti: ["sistemi-vlsi"]
fonti_pdf: ["Lez002-TecnicheDiProgetto.pdf#page=2", "Lez002-TecnicheDiProgetto.pdf#page=3", "Lez002-TecnicheDiProgetto.pdf#page=4", "Lez002-TecnicheDiProgetto.pdf#page=5", "Lez002-TecnicheDiProgetto.pdf#page=6", "Lez002-TecnicheDiProgetto.pdf#page=7", "Lez002-TecnicheDiProgetto.pdf#page=8", "Lez002-TecnicheDiProgetto.pdf#page=9", "Lez002-TecnicheDiProgetto.pdf#page=10", "Lez002-TecnicheDiProgetto.pdf#page=11", "Lez002-TecnicheDiProgetto.pdf#page=12"]
---

# Livelli di astrazione nel progetto VLSI

## Definizione

> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=2]], [[Lez002-TecnicheDiProgetto.pdf#page=3]]

Il progetto di un sistema VLSI è complicato da:
- **elevata complessità** dei circuiti (spesso **milioni di porte** logiche elementari);
- ridotto ***time to market***: il nuovo dispositivo va immesso rapidamente sul mercato, vista la continua evoluzione tecnologica e la concorrenza.

Le tecniche di progetto si basano su tre **capisaldi**:
1. sofisticati **programmi CAD** (progettazione assistita al calcolatore);
2. diversi **livelli di astrazione** progettuale;
3. tecniche di **progettazione gerarchica** ([[progettazione-gerarchica]]).

Il flusso di progetto **si completa attraverso un raffinamento fra diversi livelli di astrazione**:
$$\text{Specifiche} \to \text{comportamentale} \to \text{RTL} \to \text{Gate} \to \text{Transistor} \to \text{Layout} \to \text{specifiche rispettate?}$$

![[lez002-progetto-p3-livelli-astrazione.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=3]]: catena verticale Specifiche → descrizione comportamentale → RTL (register-transfer) → Gate → Transistor → Layout → rombo «Specifiche rispettate?». Con «sì» si va a «fine»; con «no» una linea risale e rientra, con frecce orizzontali, ai livelli RTL, Gate, Transistor e Layout. A sinistra la freccia «TOP DOWN» (in giù), a destra «BOTTOM UP» (in su) ([[flussi-top-down-bottom-up]]).*

## Spiegazione

### I livelli, uno per uno

| Livello | Come è descritto il sistema | Cosa si ottiene / si può valutare | Fonte |
|---|---|---|---|
| **Specifiche** | descrizione delle **operazioni** che il sistema deve fare + **parametri di prestazione**: **frequenza operativa**, **potenza dissipata**, **area sul chip**. È un insieme di requisiti in **linguaggio naturale**, che possono essere **incompleti o contraddittori** | il punto di partenza | p.4 |
| **Comportamentale** | un **programma eseguibile** in un linguaggio ad alto livello (C, MATLAB…) | una descrizione **univoca** del comportamento; la possibilità di **simulare** il sistema con **vettori di test** e di verificare la congruenza con le specifiche | p.5 |
| **RTL** (*register-transfer*) | **blocchi combinatori** (funzioni logiche) collegati a **elementi di memoria** (registri), in un **HDL** (**Verilog**, **VHDL**) | la **struttura interna** del sistema, con il comportamento noto **in ogni ciclo di clock**; **prime stime**, approssimative, dei parametri di prestazione. È detta anche «**architettura**» del sistema | pp. 6–7 |
| **Gate** | interconnessione di **porte logiche elementari**. L'insieme delle porte usate è la **libreria**; il listato che elenca le celle usate e ne descrive le connessioni è la **netlist** | stime **molto più accurate** di area, velocità e potenza | p.8 |
| **Transistor** | le celle di libreria realizzate con **NMOS e PMOS**, ciascuno con le sue dimensioni di canale, in **porte CMOS complesse**, **strutture a porte di trasmissione**, **logiche dinamiche**, ecc. Descritte da una netlist (per esempio un listato **SPICE**) | simulazione per verificare funzionamento e prestazioni | p.10 |
| **Layout** | descrizione **geometrica**: rettangoli di **polisilicio**, **diffusioni N e P**, **metallizzazioni**… che definiscono transistori e interconnessioni | le **maschere** fotolitografiche ([[fabbricazione-cmos]]); l'**area esatta**; **solo qui** si calcolano con precisione i **parametri parassiti delle interconnessioni**, quindi frequenza e potenza | p.11 |

🧩 **Il filo logico:** scendendo di livello la descrizione diventa più dettagliata e le stime delle prestazioni più precise, ma ogni modifica costa di più. Le specifiche fissano frequenza, potenza e area, ma queste si conoscono davvero solo alla fine (layout). Per questo il flusso non è una discesa lineare ma un ciclo ([[flussi-top-down-bottom-up]]).

> 🧩 **Esempio concreto: il riporto registrato a ogni livello** ([[esempio-guidato-dal-codice-al-chip]])
> - **Specifiche:** «a ogni fronte del clock $y$ = 1 se almeno due fra $a$, $b$, $c$ valgono 1; clock ≥ 500 MHz». Non dice quanto vale $y$ all'accensione: è incompleta.
> - **Comportamentale:** `maggioranza(a,b,c)` restituisce `a+b+c >= 2`, provato sugli 8 vettori di test.
> - **RTL:** `always @(posedge clk) y <= (a & b) | (a & c) | (b & c);`, cioè un registro e la logica davanti al suo ingresso.
> - **Gate:** 3 NAND2 + 1 NAND3 + 1 flip-flop D, scelti dalla libreria.
> - **Transistor:** 4 MOS per NAND2, 6 per NAND3, più quelli del registro.
> - **Layout:** 5 celle affiancate in una riga, collegate da fili di metal.


![[figura-progetto-livelli-riporto.svg]]
*🧩 Figura mia (`output/grafici/genera_figure_progetto.py`): lo stesso circuito ai sei livelli di [[Lez002-TecnicheDiProgetto.pdf#page=3]]. (1) Specifiche in linguaggio naturale. (2) Programma C provato sugli 8 vettori. (3) RTL: blocco combinatorio davanti al registro e la riga di Verilog. (4) Gate: 3 NAND2 + 1 NAND3 + flip-flop D. (5) Transistor: la NAND2 con 2 PMOS in parallelo e 2 NMOS in serie. (6) Layout: celle in riga collegate da fili di metal.*

### Esempio di RTL: un microcontrollore
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=7]]

![[lez002-progetto-p7-microcontrollore-rtl.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=7]]: struttura RTL di un microcontrollore a 16 bit. Registri **Data** (carica DataIn con LoadData) e **Op** (carica l'opcode con LoadOp), un blocco **Controllo** (macchina a stati: genera EnMem, ReadM, LoadOp, LoadData, opcode, LoadAcc, incPc, loadPc, addcontrol), una **ALU** che opera fra il dato e l'accumulatore **accum**, un registro **zero** (flag z), un **Program Counter** e un multiplexer che sceglie fra PC e dato per l'uscita **Address**. Tutti i registri hanno un ingresso di **reset**; i bus sono a 16 bit.*

🧩 Si riconoscono i due ingredienti dell'RTL: **registri** (Data, Op, accum, PC, zero), cioè flip-flop con reset e caricamento condizionale ([[latch-e-flip-flop]], [[reset-sincrono-e-asincrono]], [[caricamento-condizionale]]), e **logica combinatoria** fra un registro e l'altro (ALU, mux, controllo). Il ritardo di quella logica fissa il periodo di clock ([[parametri-di-timing-flip-flop]]).


![[figura-progetto-rtl-riporto.svg]]
*🧩 Figura mia (`output/grafici/genera_figure_progetto.py`), il livello RTL ([[Lez002-TecnicheDiProgetto.pdf#page=6]]).*
- *In alto il codice Verilog e lo schema a blocchi: logica combinatoria ($ab+ac+bc$) davanti all'ingresso D del registro.*
- *Sotto le forme d'onda: y cambia **solo sui fronti di salita** del clock e prende la maggioranza dei valori campionati in quell'istante (scritti sotto ogni fronte).*
- *Prima del primo fronte y è indefinito (zona tratteggiata).*

![[figura-progetto-netlist-gate.svg]]
*🧩 Figura mia (`output/grafici/genera_figure_progetto.py`), il livello gate ([[Lez002-TecnicheDiProgetto.pdf#page=8]]).*
- *Sopra lo schema: le rotaie a, b, c portano gli ingressi alle tre NAND2; le loro uscite n1, n2, n3 entrano nella NAND3 U4; la sua uscita d va all'ingresso D del flip-flop U5.*
- *Sotto la netlist corrispondente, una riga per istanza, e il riepilogo di istanze, celle, net e fan-out.*

> 💡 Connessione: il linguaggio con cui si scrive l'RTL è [[verilog]] (Lez007). Lo schema RTL degli appunti della Lez007, una rete combinatoria più i registri, è lo stesso di questa tabella ([[Lez007_Verilog01.pdf#page=2]]). Per come si scrive un blocco: [[modulo-verilog]].

### Sintesi automatica
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=9]]

- Il passaggio da RTL a gate può essere **estremamente complesso**: la netlist finale può contenere **centinaia di migliaia o milioni di gate**.
- I **programmi di sintesi** permettono, in modo **quasi del tutto automatico**, di passare da una descrizione HDL a livello RTL a una **netlist equivalente**.

### Piazzamento e collegamento automatico
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=12]]

- Il layout di un circuito VLSI può includere **miliardi di rettangoli** elementari: sono fondamentali i **programmi CAD per il layout automatico**.
- I programmi di **piazzamento e collegamento** (*place and route*), partendo dalla **netlist a livello gate** e dai **dettagli geometrici delle celle standard**, generano automaticamente il layout del circuito. Le celle sono allineate su **più righe parallele**, intercalate da **canali di collegamento** ([[piazzamento-celle-standard]]).
- Nella figura i livelli Gate, Transistor e Layout sono evidenziati insieme: 🧩 con le celle standard il livello transistore è già fatto (dentro le celle di libreria), e il CAD passa direttamente dalla netlist di gate al layout.

> 🎯 Esame: elencare i livelli di astrazione e dire per ciascuno come è descritto il sistema e cosa si può valutare; cos'è una netlist, cos'è una libreria; perché i parassiti si conoscono davvero solo al livello layout.

## Perché importa

Ogni lezione del corso lavora a un livello: Lez003 dispositivo, Lez004–Lez005 transistor e gate (porte e cammini), Lez006 registri (RTL), Lez002 dal gate al layout.

## Connessioni

- [[flussi-top-down-bottom-up]]: come si percorrono i livelli.
- [[progettazione-gerarchica]]: il secondo caposaldo.
- [[flusso-di-progetto-semicustom]]: lo stesso flusso visto dagli strumenti CAD.
- [[celle-standard]]: la libreria del livello gate.
- [[logical-effort]], [[porte-cmos-complesse]]: strumenti dei livelli gate e transistor.

## Fonti

- [[tecniche-di-progetto-vlsi]]
- [[Lez002-TecnicheDiProgetto.pdf#page=2]] – [[Lez002-TecnicheDiProgetto.pdf#page=12]]

_Aggiornato: 2026-10-02 — creazione da ingest Lez002-TecnicheDiProgetto.pdf_
_Aggiornato: 2026-10-03 — aggiunto esempio concreto (riporto registrato, [[esempio-guidato-dal-codice-al-chip]])_
_Aggiornato: 2026-10-03 — aggiunte figure (porte, celle, RTL, netlist, back-end) da `output/grafici/genera_figure_progetto.py`_
_Aggiornato: 2026-10-06 — collegamenti alla Lez007 (Verilog)_
