---
tipo: concetto
importanza_esame: alta
prerequisiti: ["sistemi-vlsi"]
fonti_pdf: ["Lez002-TecnicheDiProgetto.pdf#page=2", "Lez002-TecnicheDiProgetto.pdf#page=12"]
---

# Livelli di astrazione nel progetto VLSI

## Definizione

> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=2]], [[Lez002-TecnicheDiProgetto.pdf#page=3]]

Il progetto VLSI è difficile per due motivi:
- **elevata complessità:** spesso milioni di porte;
- **time to market ridotto:** il dispositivo va immesso presto sul mercato, per l'evoluzione tecnologica e la concorrenza.

Si basa quindi su tre **capisaldi**:
1. programmi **CAD**;
2. **livelli di astrazione**;
3. **progettazione gerarchica** ([[progettazione-gerarchica]]).

Il flusso si completa **raffinando** la descrizione da un livello al successivo:
$$\text{Specifiche} \to \text{comportamentale} \to \text{RTL} \to \text{Gate} \to \text{Transistor} \to \text{Layout} \to \text{specifiche rispettate?}$$

![[lez002-progetto-p3-livelli-astrazione.png]]
*Figura di p.3: la catena dei livelli. Se le specifiche non sono rispettate si torna indietro (bottom-up, [[flussi-top-down-bottom-up]]).*

## Spiegazione

### I livelli
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=4]] – [[Lez002-TecnicheDiProgetto.pdf#page=11]]

| Livello | Come è descritto il sistema | Cosa si ottiene |
|---|---|---|
| **Specifiche** | operazioni da svolgere + parametri di prestazione (**frequenza**, **potenza**, **area**). Requisiti in linguaggio naturale, possono essere **incompleti o contraddittori** | il punto di partenza |
| **Comportamentale** | **programma eseguibile** in un linguaggio ad alto livello (C, MATLAB) | una descrizione **univoca**; la si **simula** con vettori di test e si confronta con le specifiche |
| **RTL** (*register-transfer*) | **blocchi combinatori** collegati a **registri**, scritti in un **HDL** (Verilog, VHDL) | la struttura interna, con il comportamento noto **in ogni ciclo di clock**; prime stime approssimative. È l'«**architettura**» del sistema |
| **Gate** | interconnessione di **porte logiche**. L'insieme delle porte disponibili è la **libreria**; l'elenco delle celle usate e dei loro collegamenti è la **netlist** | stime **molto più accurate** di area, velocità e potenza |
| **Transistor** | le celle di libreria fatte di NMOS e PMOS, ciascuno con le sue dimensioni: porte CMOS complesse, porte di trasmissione, logiche dinamiche. Descritte da una netlist (per esempio SPICE) | simulazione di funzionamento e prestazioni |
| **Layout** | descrizione **geometrica**: rettangoli di polisilicio, diffusioni N e P, metal | le **maschere** ([[fabbricazione-cmos]]); l'**area esatta**; **solo qui** si calcolano con precisione i **parassiti delle interconnessioni**, quindi frequenza e potenza |

![[lez002-progetto-p7-microcontrollore-rtl.png]]
*Figura di p.7: RTL di un microcontrollore a 16 bit. I registri (Data, Op, accum, Program Counter, zero) e la logica combinatoria (ALU, controllo, multiplexer) collegati da bus a 16 bit.*

### Sintesi e place and route automatici
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=9]], [[Lez002-TecnicheDiProgetto.pdf#page=12]]

- **Sintesi:** passare da RTL a gate è molto complesso, perché la netlist può avere milioni di gate. I programmi di sintesi trasformano **in modo quasi automatico** una descrizione RTL in HDL in una **netlist equivalente**.
- **Place and route:** il layout può avere **miliardi di rettangoli**. I programmi di piazzamento e collegamento partono dalla netlist e dalla geometria delle celle standard, e generano il layout. Le celle sono allineate su **righe parallele** separate da **canali di collegamento** ([[piazzamento-celle-standard]]).

![[figura-progetto-livelli-riporto.svg]]
*🧩 Lo stesso circuito piccolo (il riporto registrato) ai sei livelli ([[esempio-guidato-dal-codice-al-chip]]).*

> 🎯 Esame: i livelli di astrazione, come è descritto il sistema e cosa si valuta a ciascuno; netlist e libreria; perché i parassiti si conoscono solo al layout.

## Connessioni

- [[flussi-top-down-bottom-up]], [[flusso-di-progetto-semicustom]], [[celle-standard]], [[verilog]] (il linguaggio dell'RTL)

## Fonti

- [[tecniche-di-progetto-vlsi]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta_
