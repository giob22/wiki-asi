---
tipo: concetto
importanza_esame: alta
prerequisiti: ["livelli-di-astrazione", "celle-standard"]
fonti_pdf: ["Lez002-TecnicheDiProgetto.pdf#page=22", "Lez002-TecnicheDiProgetto.pdf#page=23", "Lez002-TecnicheDiProgetto.pdf#page=24", "Lez002-TecnicheDiProgetto.pdf#page=28"]
---

# Flusso di progetto semicustom (front-end e back-end) e chiusura del timing

## Definizione

> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=22]], [[Lez002-TecnicheDiProgetto.pdf#page=23]]

Il flusso di progetto di un sistema a **celle standard** si divide in due fasi, ***front-end*** e ***back-end***. Le fasi di sviluppo su **FPGA** sono concettualmente simili ([[fpga]]).

**Front-end.**
1. Il sistema è descritto a **livello RTL** in un **HDL** (*design capture*).
   - 💡 Nel corso l'HDL è [[verilog]]. I file per la sintesi vanno tenuti separati dai testbench usati nella simulazione pre-layout ([[struttura-progetto-verilog]], [[Lez007_Verilog01.pdf#page=6]]).
2. Si assegnano i **vincoli di temporizzazione** (per esempio la frequenza di clock).
3. Si esegue la **sintesi logica**, che produce la **netlist** del sistema, cioè l'interconnessione di celle di libreria.
4. Si fanno **simulazioni pre-layout** per verificare il funzionamento.

**Back-end** (implementazione fisica).
1. Il sistema viene opportunamente **partizionato**.
2. ***Floorplanning*** ([[floorplanning]]).
3. Le celle di libreria vengono **piazzate** sul chip (***placement***, [[piazzamento-celle-standard]]).
4. Le celle vengono **collegate** con interconnessioni metalliche (***routing***, [[channel-routing-left-edge]], [[maze-routing]]).
5. Ottenuto il layout, si fa la **verifica finale**: si **estraggono** dal layout i **parametri parassiti ($R$, $C$) delle interconnessioni** (*circuit extraction*) e con una **simulazione post-layout** si controlla che il sistema funzioni anche tenendone conto.
6. ***Tape-out***: 📚 consegna del layout finale alla fonderia per realizzare le maschere.

![[lez002-progetto-p23-semicustom-flow.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=23]]: Design Capture (Descrizione RTL) → HDL ⇄ Pre-Layout Simulation → Logic Synthesis → **netlist** (fine del front-end) → Floorplanning → Placement → Routing → Tape-out (back-end), con Circuit Extraction → Post-Layout Simulation che verifica il layout. La p.22 mostra la sola parte di front-end.*

## Spiegazione

### Chiusura del timing
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=24]]

- I **parametri parassiti del layout** sono **molto importanti** per le prestazioni.
- In fase di sintesi logica il layout non esiste ancora, quindi **si può solo stimare l'effetto delle interconnessioni** sulle prestazioni.
- Se dopo il *place and route* il circuito **non ha le prestazioni richieste**, servono **più iterazioni progettuali** prima che il progetto soddisfi le specifiche, cioè si raggiunga la **«chiusura del timing»** (*timing closure*).

![[lez002-progetto-p24-chiusura-timing.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=24]]: lo stesso flusso con una freccia «Design Iteration» che riporta dal back-end all'inizio del front-end.*

🧩 **Perché i fili contano tanto:** il ritardo di una porta dipende dalla capacità di carico, che comprende le capacità dei fili $C_W$ ([[capacita-di-carico]]). In sintesi i fili non si conoscono ancora, quindi i ritardi stimati possono essere sbagliati. Nella Lez005 i fili rendevano non più costante l'effort complessivo e cambiavano il dimensionamento ottimo ([[cammini-con-diramazioni]]). Per ridurre le iterazioni si stima l'effetto dei fili già in sintesi: [[wireload-model]].

> 🧩 **Esempio concreto** ([[esempio-guidato-dal-codice-al-chip]] § Derivazioni). Prendiamo la NAND3 U4 del riporto registrato, con la tabella di p.34 (In1, $t_{pHL} = 0.069 + 8.43\,C + 0.364\,T$) e valori ipotetici in ns e pF.
> - In sintesi il filo d è stimato 0.02 pF, quindi $t_{pHL}$ = 0.274 ns.
> - Dopo il routing il filo vero vale 0.06 pF, quindi $t_{pHL}$ = 0.611 ns.
> - Il cammino che sembrava in regola sfora: serve un'altra iterazione. L'in-place optimization mette una NAND3_X2, con $k_C$ circa dimezzato, e il ritardo scende a circa 0.358 ns.


![[figura-progetto-chiusura-timing.svg]]
*🧩 Figura mia (`output/grafici/genera_figure_progetto.py`): i tre ritardi calcolati qui sopra, scomposti nei tre termini della tabella NAND3 di [[Lez002-TecnicheDiProgetto.pdf#page=34]]. Ritardo intrinseco $t_0$ in grigio, termine di carico $k_C C$ in verde acqua, termine di pendenza $k_T T$ in arancio. Cambia quasi solo il termine di carico: in sintesi il filo d è sottostimato; la NAND3_X2 dimezza $k_C$ e recupera metà del termine.*

### Sintesi fisica e in-place optimization
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=28]]

I CAD più recenti usano tecniche più avanzate del wireload model:
- **sintesi fisica:** già in fase di sintesi si fa un **primo piazzamento e collegamento di tentativo**, per ottenere una **stima accurata dei parassiti** del layout;
- ***in-place optimization***: durante il piazzamento e collegamento si **modificano le net più critiche** per il timing, **aggiungendo buffer**, **variando le dimensioni delle celle**, **ri-sintetizzando una parte del circuito**.

**Le fasi di sintesi e di piazzamento-collegamento non sono più nettamente distinte.**

![[lez002-progetto-p28-sintesi-fisica.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=28]]: il flusso con due annotazioni: «sintesi fisica (place & route di tentativo per stimare i parassiti)» sulla Logic Synthesis e «in-place optimization (le net critiche vengono ristrutturate)» su Placement e Routing.*

🧩 **Collegamento con la Lez005:** «aggiungere buffer» e «variare le dimensioni delle celle» sono esattamente le leve del dimensionamento con il logical effort. Inserire invertitori-buffer su un cammino con un carico grande riduce il ritardo ([[dimensionamento-ottimo]]); scegliere la versione 1x, 2x o 4x di una cella cambia il suo $h$ ([[electrical-effort]]). Il CAD fa automaticamente quello che nella Lez005 si fa a mano.

> 🎯 Esame: descrivere front-end e back-end; cos'è la netlist; cos'è la chiusura del timing e perché servono iterazioni; differenza fra wireload model e sintesi fisica; cos'è l'in-place optimization.

## Connessioni

- [[livelli-di-astrazione]]: RTL → gate → layout.
- [[wireload-model]]: stima dei fili in sintesi.
- [[floorplanning]], [[piazzamento-celle-standard]], [[channel-routing-left-edge]], [[maze-routing]]: le fasi del back-end.
- [[parametri-di-timing-flip-flop]]: i vincoli di temporizzazione riguardano i cammini fra registri.

## Fonti

- [[tecniche-di-progetto-vlsi]]
- [[Lez002-TecnicheDiProgetto.pdf#page=22]], [[Lez002-TecnicheDiProgetto.pdf#page=23]], [[Lez002-TecnicheDiProgetto.pdf#page=24]], [[Lez002-TecnicheDiProgetto.pdf#page=28]]

_Aggiornato: 2026-10-02 — creazione da ingest Lez002-TecnicheDiProgetto.pdf_
_Aggiornato: 2026-10-03 — aggiunto esempio concreto (riporto registrato, [[esempio-guidato-dal-codice-al-chip]])_
_Aggiornato: 2026-10-03 — aggiunte figure (porte, celle, RTL, netlist, back-end) da `output/grafici/genera_figure_progetto.py`_
_Aggiornato: 2026-10-06 — collegamenti alla Lez007 (Verilog)_
