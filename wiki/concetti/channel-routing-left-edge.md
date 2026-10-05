---
tipo: concetto
importanza_esame: alta
prerequisiti: ["piazzamento-celle-standard"]
fonti_pdf: ["Lez002-TecnicheDiProgetto.pdf#page=43", "Lez002-TecnicheDiProgetto.pdf#page=44", "Lez002-TecnicheDiProgetto.pdf#page=45", "Lez002-TecnicheDiProgetto.pdf#page=46", "Lez002-TecnicheDiProgetto.pdf#page=47", "Lez002-TecnicheDiProgetto.pdf#page=48", "Lez002-TecnicheDiProgetto.pdf#page=49", "Lez002-TecnicheDiProgetto.pdf#page=52", "Lez002-TecnicheDiProgetto.pdf#page=53", "Lez002-TecnicheDiProgetto.pdf#page=57", "Lez002-TecnicheDiProgetto.pdf#page=58", "Lez002-TecnicheDiProgetto.pdf#page=59"]
---

# Channel routing e algoritmo left-edge

## Definizione

> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=43]] – [[Lez002-TecnicheDiProgetto.pdf#page=46]]

Il **channel routing** collega i terminali che si affacciano su un **canale** di collegamento fra due righe di celle ([[piazzamento-celle-standard]]). Si considera il caso più semplice, con **due soli layer** per le interconnessioni: **metal1 e metal2**. Per più livelli di metal gli algoritmi sono simili ma più sofisticati.

- I **terminali** da collegare stanno sui **lati superiore e inferiore** del canale.
- Il canale è diviso in **tracce orizzontali** (dette semplicemente ***tracce***) e **tracce verticali** (colonne), che formano una **griglia** su cui si allineano le linee di collegamento.
- La **distanza minima fra due tracce** dipende dalle **regole di progetto**: la minima distanza fra due linee di metallo, o fra una linea e una via ([[fabbricazione-cmos]]).
- I segmenti sulle tracce orizzontali e quelli sulle tracce verticali stanno su **due layer di metallo diversi**, collegati da vie. Così un orizzontale può passare sopra un verticale senza contatto.
- **L'altezza del canale è determinata dal numero di tracce orizzontali** necessarie per completare i collegamenti. **Obiettivo: collegare tutto con un canale di altezza minima**, per ottimizzare l'area.
- L'algoritmo più semplice è il **left-edge**.

> ⚠️ **«Canale» qui NON è il canale del MOSFET.** (🧩 chiarimento mio)
> - Il **canale del MOSFET** (Lez003, [[transistore-mos]]) è lo strato sottilissimo di silicio **sotto il gate**, fra source e drain, dove scorre la corrente. Sta **dentro** ogni transistore, quindi dentro le celle; la sua lunghezza è $L$.
> - Il **canale di routing** (questa pagina) è la **striscia vuota fra due righe di celle**, sopra il silicio, dove si disegnano i **fili di metallo** che collegano i pin delle celle ([[Lez002-TecnicheDiProgetto.pdf#page=43]], [[Lez002-TecnicheDiProgetto.pdf#page=44]]). Non contiene transistori: solo tracce di metal e vie.
>
> È come «canale» in idraulica e in televisione: stessa parola, oggetti diversi. Nel back-end «canale» significa sempre il canale di routing.

![[figura-progetto-due-canali.svg]]
*🧩 Figura mia (`output/grafici/genera_figure_progetto.py`).*
- ***A sinistra, il canale del MOSFET** in sezione: sotto il gate in poly e il sottile ossido c'è lo strato di silicio (verde acqua) dove passano gli elettroni da source a drain.*
- ***A destra, il canale di routing** visto dall'alto: due righe di celle (sopra e sotto) e, fra loro, la striscia vuota (azzurra) divisa in **tracce** orizzontali.*
- *I pin delle celle (■) si affacciano sui bordi superiore e inferiore del canale. Ogni net (a, b, c) usa un tratto **orizzontale** su una traccia e tratti **verticali** fino ai suoi pin, su due layer di metal diversi.*
- *Più tracce servono, più il canale è alto: per questo l'obiettivo del left-edge è usarne il meno possibile.*

![[lez002-progetto-p44-channel-routing.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=44]]: un canale di altezza «height» con i terminali b, a, b in alto e a, b in basso. La net a è collegata con una linea a gradini (due tratti orizzontali), la net b con un tratto orizzontale lungo («horizontal track») e tratti verticali («vertical track», tratteggiati).*

![[lez002-progetto-p45-channel-routing-3d.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=45]]: un esempio di canale con terminali numerati 0–10 sopra e sotto, linee verticali arancioni e orizzontali blu. Nel dettaglio 3D cerchiato: il tratto orizzontale (blu, layer superiore) scavalca i due verticali (arancioni, layer inferiore) e si collega a ciascuno con una via (grigia).*

## Formule

🧩 Due grandezze, non nominate nelle slide ma utili per capire l'algoritmo:
- **intervallo di una net:** il tratto orizzontale di una net va dalla colonna più a sinistra alla colonna più a destra dei suoi terminali, $[\,col_{min},\ col_{max}\,]$. Due net possono stare sulla **stessa traccia** solo se i loro intervalli **non si sovrappongono**;
- **densità del canale:** il massimo, su tutte le colonne, del numero di intervalli che attraversano quella colonna. 📚 È un **limite inferiore** al numero di tracce: in quella colonna ogni net che passa ha bisogno della sua traccia.

Spiegazione semplice e figura sull'esempio delle slide: [[routing-left-edge-e-maze]] § Passo 0.

## Spiegazione

### Il grafo dei vincoli verticali
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=47]] – [[Lez002-TecnicheDiProgetto.pdf#page=52]]

Un **grafo** ([[Lez002-TecnicheDiProgetto.pdf#page=48]]) è un insieme di **nodi** collegati da **archi**. È **non orientato** se gli archi non hanno verso, **orientato** se ce l'hanno; agli archi si può associare un **peso**.

![[lez002-progetto-p48-grafo.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=48]]: un grafo non orientato (nodi A–F, D isolato) e uno orientato con pesi (a→b 1, b→c 2, c→a 3, a→d 4).*

**Il vincolo verticale.** Se in una stessa colonna c'è un terminale in alto della net X e uno in basso della net Y, i due tratti verticali stanno sulla stessa colonna (sullo stesso layer) e non devono sovrapporsi. Il tratto di X scende dall'alto fino alla traccia di X, quello di Y sale dal basso fino alla traccia di Y: perché non si tocchino, **X deve stare su una traccia superiore a Y**. Si rappresenta con un arco orientato **X → Y**.

Ci si muove **dall'alto in basso** (si occupa prima la traccia più in alto) e **da sinistra a destra**.

![[lez002-progetto-p49-vcg-col2.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=49]]: le colonne 1–12 numerate. Nella colonna 2 c'è N1 in alto e N3 in basso: N1 deve stare su una traccia superiore a N3, arco N1 → N3. Le pp. 50 e 51 aggiungono N4 → N5 (colonna 3) e N5 → N3 (colonna 4).*

### L'algoritmo left-edge
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=52]] – [[Lez002-TecnicheDiProgetto.pdf#page=57]]

1. **Passo 1:** si costruisce il **grafo dei vincoli verticali** (VCG).
2. **Passo 2:** si riempiono le tracce **dall'alto**. Per ogni traccia:
   - si considerano le net **senza vincoli pendenti**, cioè i nodi da cui escono solo archi (nessun arco entrante da net non ancora piazzate);
   - si scorrono **da sinistra a destra** (in ordine di estremo sinistro, da cui il nome *left edge*): si piazza la prima, poi ogni net successiva **che non interferisce** con quelle già sulla traccia;
   - si **eliminano dal grafo** le net piazzate e si passa alla traccia sotto.

L'esempio completo, passo per passo, è in [[routing-left-edge-e-maze]]: risultato **5 tracce** ([[Lez002-TecnicheDiProgetto.pdf#page=57]]).

![[lez002-progetto-p52-vcg-completo.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=52]]: il problema (pin in alto: –, N1, N4, N5, N1, N6, N7, –, N4, N9, N10, N10; in basso: N2, N3, N5, N3, N5, N2, N6, N8, N9, N8, N7, N9) e il VCG completo: N1 → N5, N1 → N3, N5 → N3, N4 → N5, N4 → N9, N9 → N8, N10 → N9, N10 → N7, N7 → N6, N6 → N2.*

![[lez002-progetto-p57-left-edge-risultato.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=57]]: il risultato con 5 tracce orizzontali (blu) e i tratti verticali (arancioni).*

### Quando il left-edge fallisce: i cicli e il dogleg
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=58]], [[Lez002-TecnicheDiProgetto.pdf#page=59]]

**L'algoritmo left-edge può fallire**, e va modificato, **quando ci sono loop nel grafo dei vincoli verticali**. Esempio: pin in alto N1, –, N2; in basso N2, –, N1.
- Colonna 1: N1 in alto, N2 in basso, quindi N1 → N2.
- Colonna 3: N2 in alto, N1 in basso, quindi N2 → N1.

C'è un **ciclo** N1 → N2 → N1: N1 dovrebbe stare sopra N2 **e** sotto N2. Con un solo tratto orizzontale per net è impossibile.

**Soluzione: *dog-leg routing*.** Si ammette che **una stessa net usi più tracce orizzontali**. Nell'esempio **N1 usa due tracce**: scende dalla colonna 1 su una traccia alta, si sposta nella colonna centrale (libera), scende su una traccia più bassa e raggiunge la colonna 3 in basso. N2 prende la traccia intermedia. Il tratto verticale nella colonna libera è la «zampa di cane» (*dog leg*).

![[lez002-progetto-p58-dogleg-problema.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=58]]: il canale con N1, N2 in alto e N2, N1 in basso; un tentativo di routing lascia due «?» (conflitti); il VCG con il ciclo N1 → N2 → N1.*

![[lez002-progetto-p59-dogleg-soluzione.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=59]]: soluzione dogleg con tre tracce: N1 usa la prima e la terza, N2 la seconda; la colonna centrale ospita il tratto verticale che collega i due pezzi di N1.*

> 🎯 Esame: cos'è il channel routing e perché si vuole minimizzare l'altezza del canale; costruire il VCG da un problema dato; eseguire il left-edge passo per passo; quando fallisce (cicli nel VCG) e come si risolve (dogleg).

## Perché importa

L'altezza del canale è area del chip, e l'area è costo ([[costi-dei-circuiti-integrati]]). È l'algoritmo che fa sparire «la maggior parte dell'area dovuta alle interconnessioni» nelle tecnologie a due metal ([[Lez002-TecnicheDiProgetto.pdf#page=37]]).

## Connessioni

- [[piazzamento-celle-standard]]: dove nascono i canali.
- [[maze-routing]]: routing di regioni non rettangolari e modelli multi-layer.
- [[routing-left-edge-e-maze]]: esempio svolto.

## Fonti

- [[tecniche-di-progetto-vlsi]]
- [[Lez002-TecnicheDiProgetto.pdf#page=43]] – [[Lez002-TecnicheDiProgetto.pdf#page=59]]

_Aggiornato: 2026-10-02 — creazione da ingest Lez002-TecnicheDiProgetto.pdf_
_Aggiornato: 2026-10-05 — chiarimento canale di routing vs canale del MOSFET, con figura_
_Aggiornato: 2026-10-05 — rimando alla spiegazione degli intervalli_
