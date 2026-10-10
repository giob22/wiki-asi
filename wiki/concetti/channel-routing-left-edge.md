---
tipo: concetto
importanza_esame: alta
prerequisiti: ["piazzamento-celle-standard"]
fonti_pdf: ["Lez002-TecnicheDiProgetto.pdf#page=43", "Lez002-TecnicheDiProgetto.pdf#page=59"]
---

# Channel routing e algoritmo left-edge

## Definizione

> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=43]] – [[Lez002-TecnicheDiProgetto.pdf#page=46]]

Il **channel routing** collega i pin che si affacciano su un **canale di collegamento** fra due righe di celle. Si considera il caso con **due layer**, metal1 e metal2; con più livelli gli algoritmi sono simili ma più sofisticati.

- I pin stanno sui **lati superiore e inferiore** del canale.
- Il canale è diviso in **tracce orizzontali** (le *tracce*) e **tracce verticali**, che formano una **griglia**.
- La **distanza minima fra due tracce** è fissata dalle **regole di progetto**: minima distanza fra due linee di metal, o fra una linea e una via.
- Orizzontali e verticali stanno su **due layer diversi**.
- **L'altezza del canale dipende dal numero di tracce** usate. **Obiettivo:** collegare tutto con un canale di **altezza minima**.
- L'algoritmo più semplice è il **left-edge**.

> ⚠️ Il «canale» di routing **non è il canale del MOSFET**. Quello del MOSFET è il silicio sotto il gate, dentro ogni transistore. Il canale di routing è la striscia fra due righe di celle, dove passano i fili di metal.

![[figura-progetto-due-canali.svg]]
*🧩 A sinistra il canale del MOSFET, a destra il canale di routing diviso in tracce.*

![[lez002-progetto-p44-channel-routing.png]]
*Figura di p.44: canale con tracce orizzontali e verticali.*

## Spiegazione

### Il grafo dei vincoli verticali
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=47]] – [[Lez002-TecnicheDiProgetto.pdf#page=52]]

- Un **grafo** è un insieme di **nodi** collegati da **archi**. È **orientato** se gli archi hanno un verso; agli archi si può associare un **peso**.
- **Vincolo verticale:** se in una colonna c'è un pin della net X in alto e uno della net Y in basso, **X deve stare su una traccia più alta di Y**. Altrimenti i due tratti verticali si toccherebbero. Si disegna l'arco **X → Y**.
- Esempi della slide: colonna 2, N1 → N3; colonna 3, N4 → N5; colonna 4, N5 → N3.
- Ci si muove **dall'alto in basso** (si riempie prima la traccia più alta) e **da sinistra a destra**.

![[lez002-progetto-p52-vcg-completo.png]]
*Figura di p.52: il canale dell'esempio e il grafo dei vincoli verticali completo.*

### L'algoritmo
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=52]] – [[Lez002-TecnicheDiProgetto.pdf#page=57]]

1. **Passo 1:** si costruisce il **grafo dei vincoli verticali**.
2. **Passo 2:** si riempiono le tracce dall'alto. Per ogni traccia:
   - si considerano le net **da cui partono solo archi uscenti**, cioè senza vincoli pendenti;
   - da sinistra a destra si piazza la net più a sinistra, poi le altre **che non interferiscono** con quelle già piazzate;
   - si **eliminano dal grafo** le net piazzate e si passa alla traccia successiva.

Risultato dell'esempio: **5 tracce** (svolgimento in [[routing-left-edge-e-maze]]).

![[lez002-progetto-p57-left-edge-risultato.png]]
*Figura di p.57: il risultato con 5 tracce.*

### I cicli e il dogleg
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=58]], [[Lez002-TecnicheDiProgetto.pdf#page=59]]

- Il left-edge **fallisce** quando il grafo dei vincoli ha un **ciclo**. Esempio: N1 → N2 in una colonna e N2 → N1 in un'altra.
- Soluzione: il ***dog-leg routing***, in cui **una stessa net può usare più tracce orizzontali**. Nell'esempio N1 usa due tracce.

![[lez002-progetto-p58-dogleg-problema.png]]
*Figura di p.58: il ciclo N1 → N2 → N1.*

![[lez002-progetto-p59-dogleg-soluzione.png]]
*Figura di p.59: la soluzione dogleg.*

> 🎯 Esame: cos'è il channel routing e perché si minimizza l'altezza del canale; costruire il grafo dei vincoli; eseguire il left-edge; cicli e dogleg.

## Connessioni

- [[piazzamento-celle-standard]], [[maze-routing]], [[routing-left-edge-e-maze]]

## Fonti

- [[tecniche-di-progetto-vlsi]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta_
