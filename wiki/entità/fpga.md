---
tipo: entità
categoria: dispositivo
---

# FPGA (Field-Programmable Gate Array)

## Cos'è

> 📄 Fonte: [[Lez001-introduzione.pdf#page=40]], [[Lez001-introduzione.pdf#page=41]]

Una **FPGA** (matrice di porte programmabili) è un **circuito già realizzato**, il cui funzionamento si **personalizza programmando** i **blocchi logici** che lo costituiscono e le **interconnessioni** fra i blocchi.
- Esistono famiglie che raggiungono **milioni di porte logiche equivalenti**, a frequenze di **centinaia di MHz**.
- Includono **microprocessori**, **memorie** e **blocchi aritmetici dedicati**.

![[lez001-intro-p41-fpga-virtex.png]]
*Figura di [[Lez001-introduzione.pdf#page=41]]: die della Xilinx Virtex-II Pro, con il «FPGA Fabric» (la logica programmabile), le «Embedded memories», gli «Hardwired multipliers», un «Embedded PowerPC» al centro e gli «High-speed I/O» sul bordo.*

## Programmazione

> 📄 Fonte: [[Lez001-introduzione.pdf#page=42]]

| Tipo | Come si memorizza la configurazione | Esempi |
|---|---|---|
| **Riprogrammabile** (la maggior parte) | **celle di memoria**, il cui contenuto viene trasferito nella FPGA in fase di programmazione | Xilinx, Intel (ex Altera) |
| **Non volatile** | conserva la programmazione anche **senza alimentazione**, con tecnologia **flash** | Microsemi |
| **One-time programmable** | basata su **antifusibili**: si programma **una sola volta** | — |

🧩 Le celle di memoria di configurazione delle FPGA riprogrammabili sono celle SRAM, cioè bistabili ([[bistabile-e-metastabilita]]): per questo perdono la configurazione quando si toglie l'alimentazione e vanno riprogrammate all'accensione.

### Esempio: dove finisce una funzione logica
> 📚 Fonte esterna: Weste-Harris, *CMOS VLSI Design*, sezione sulle logiche programmabili. Le slide parlano solo di «blocchi logici» programmabili ([[Lez001-introduzione.pdf#page=41]]).

Nelle FPGA a SRAM il blocco logico contiene tipicamente una **LUT** (*look-up table*) e un **flip-flop**. Una LUT a $k$ ingressi è una piccola memoria di $2^k$ bit con un multiplexer: gli ingressi fanno da indirizzo, e il bit letto è l'uscita. Così realizza **qualunque** funzione di $k$ variabili.

🧩 **Esempio** ([[esempio-guidato-dal-codice-al-chip]]): il riporto $C_{out} = ab+ac+bc$ ([[full-adder]]) occupa una LUT a 3 ingressi programmata con 0 0 0 1 0 1 1 1 (indirizzi da 000 a 111). Il registro $y$ è il flip-flop dello stesso blocco. Gli interruttori programmabili portano $a$, $b$, $c$ dentro e $y$ fuori, ed è lì che si perde velocità rispetto a un ASIC.

## Pregi e difetti

> 📄 Fonte: [[Lez001-introduzione.pdf#page=43]]

**Pregi:**
- prodotte **su larga scala**, quindi l'impatto dei **costi fissi** è **drasticamente ridotto** ([[costi-dei-circuiti-integrati]]);
- i programmi CAD per FPGA sono **gratuiti** o comunque a costo limitato.

**Difetti:**
- **uso dell'area del chip estremamente inefficiente**: sul chip servono i dispositivi che rendono programmabili interconnessioni e celle logiche. Inoltre le risorse presenti sono **maggiori di quelle necessarie** all'applicazione specifica, e una parte resta inutilizzata;
- **velocità operativa limitata**: le interconnessioni programmabili introducono un **ritardo molto significativo** nella propagazione dei segnali;
- discorso analogo per la **potenza dissipata**.

**Conclusione della slide: le FPGA si usano essenzialmente quando il volume di produzione è limitato e/o non servono prestazioni particolarmente elevate.**

🧩 Perché le interconnessioni programmabili sono lente: un collegamento attraversa una serie di interruttori (transistori di passo o porte di trasmissione) comandati dalle celle di configurazione. Ognuno aggiunge resistenza e capacità, e il ritardo di una catena RC cresce rapidamente con la lunghezza ([[modello-switch-level]], [[latch-statico]]).

Rispetto a un ASIC, a parità di tecnologia, si stima un miglioramento di **un ordine di grandezza** in area e potenza a favore dell'ASIC ([[Lez001-introduzione.pdf#page=59]]).

## Come si usa nel corso

- Termine di confronto per le altre tecniche ([[tecniche-di-implementazione]]).
- Il flusso di progetto su FPGA è **concettualmente simile** a quello semicustom ([[Lez002-TecnicheDiProgetto.pdf#page=22]], [[flusso-di-progetto-semicustom]]).
- Prototipazione: si sviluppa su FPGA e poi si passa a structured ASIC o ASIC cell-based al crescere dei volumi ([[Lez001-introduzione.pdf#page=62]]).

> 🎯 Esame: cos'è una FPGA; tipi di programmazione; pregi (costi fissi) e difetti (area, velocità, potenza); quando conviene.

## Link ai concetti correlati

- [[tecniche-di-implementazione]], [[costi-dei-circuiti-integrati]], [[structured-asic]], [[celle-standard]]

## Fonti

- [[introduzione-al-corso]]
- [[Lez001-introduzione.pdf#page=40]] – [[Lez001-introduzione.pdf#page=43]], [[Lez001-introduzione.pdf#page=59]], [[Lez001-introduzione.pdf#page=62]], [[Lez001-introduzione.pdf#page=63]]

_Aggiornato: 2026-10-02 — creazione da ingest Lez001-introduzione.pdf_
_Aggiornato: 2026-10-03 — aggiunto esempio concreto (riporto registrato, [[esempio-guidato-dal-codice-al-chip]])_
