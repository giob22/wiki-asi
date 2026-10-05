---
tipo: esercizio
argomento: "Channel routing con l'algoritmo left-edge, dogleg e maze routing"
difficoltà: media
---

# Routing: left-edge, dogleg e maze routing

## Metodo

**A. Left-edge** ([[channel-routing-left-edge]])
1. **Numera le colonne** da sinistra ([[Lez002-TecnicheDiProgetto.pdf#page=47]]).
2. **Intervalli:** per ogni net, la colonna più a sinistra e quella più a destra fra tutti i suoi pin (sopra e sotto).
3. **VCG:** per ogni colonna con un pin X in alto e un pin Y in basso (X ≠ Y), arco **X → Y** (X sopra Y).
4. **Controlla i cicli** nel VCG. Se ci sono, il left-edge puro fallisce: serve il **dogleg** ([[Lez002-TecnicheDiProgetto.pdf#page=58]]).
5. **Riempi le tracce dall'alto.** Candidate = net senza archi entranti da net non ancora piazzate. Ordinale per estremo sinistro; piazza la prima e poi ogni candidata che non si sovrappone (estremo sinistro > estremo destro dell'ultima piazzata). Rimuovi le piazzate e passa alla traccia successiva.
6. **Verifica:** numero di tracce ≥ densità del canale (🧩 il massimo numero di intervalli che attraversano una colonna).

**B. Maze routing** ([[maze-routing]])
1. Propagazione da S: numera le celle libere in ordine di distanza (1, 2, 3, …) attorno agli ostacoli, fino a raggiungere T.
2. Ri-tracciamento da T: ogni passo verso una cella adiacente con valore inferiore di 1, fino a S.

## Formule usate

- Vincolo verticale: pin X in alto e Y in basso nella stessa colonna ⇒ traccia(X) sopra traccia(Y) — [[channel-routing-left-edge]] ([[Lez002-TecnicheDiProgetto.pdf#page=49]])
- Due net sulla stessa traccia solo se i loro intervalli non si sovrappongono — [[Lez002-TecnicheDiProgetto.pdf#page=54]]

## Casi svolti

### Caso 1 — Il canale delle slide
**Traccia** ([[Lez002-TecnicheDiProgetto.pdf#page=46]], [[Lez002-TecnicheDiProgetto.pdf#page=47]]): collegare tutti i terminali con la stessa etichetta, con un canale di altezza minima.

| Colonna | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **sopra** | – | N1 | N4 | N5 | N1 | N6 | N7 | – | N4 | N9 | N10 | N10 |
| **sotto** | N2 | N3 | N5 | N3 | N5 | N2 | N6 | N8 | N9 | N8 | N7 | N9 |

![[lez002-progetto-p46-left-edge-problema.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=46]]: il canale di collegamento con le etichette dei pin.*

**Passo 0 — intervalli** (🧩 calcolati da me dalla tabella):

> 🧩 **Cos'è un intervallo, in parole semplici.**
> - Nel left-edge ogni net usa **un solo tratto orizzontale**, su una traccia. Da quel tratto partono i tratti verticali che salgono ai pin di sopra e scendono ai pin di sotto ([[channel-routing-left-edge]]).
> - Il tratto orizzontale deve quindi passare sopra **tutti** i pin della net: parte dalla colonna del pin più a sinistra e arriva alla colonna del pin più a destra. **Quell'insieme di colonne è l'intervallo.**
> - Esempio: **N4** ha pin nelle colonne 3 (sopra) e 9 (sopra), quindi intervallo **3–9**. **N5** ha pin nelle colonne 4 (sopra), 3 e 5 (sotto), quindi intervallo **3–5**. Conta il pin più a sinistra e quello più a destra, sopra o sotto che siano.
>
> **A cosa serve:**
> - **Due net possono stare sulla stessa traccia solo se i loro intervalli non hanno colonne in comune.** Altrimenti i due fili orizzontali, sullo stesso metal e alla stessa altezza, si toccherebbero: sarebbe un corto circuito.
> - **Densità:** se in una colonna passano 5 intervalli, lì servono 5 tracce diverse. Il numero massimo, su tutte le colonne, è il minimo numero di tracce possibile.

![[figura-progetto-intervalli-left-edge.svg]]
*🧩 Figura mia (`output/grafici/genera_figure_progetto.py`).*
- *① Il canale delle slide: la net N4 ha i pin nelle colonne 3 e 9, quindi il suo tratto orizzontale copre le colonne da 3 a 9.*
- *② Gli intervalli di tutte le net, con i pin (●). La colonna 3 è attraversata da 5 intervalli (in rosso): la densità è 5.*
- *③ Il risultato del left-edge: su ogni traccia solo intervalli che non si sovrappongono. Per esempio N1 e N10 insieme sulla traccia 1.*


| Net | N1 | N2 | N3 | N4 | N5 | N6 | N7 | N8 | N9 | N10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Intervallo | 2–5 | 1–6 | 2–4 | 3–9 | 3–5 | 6–7 | 7–11 | 8–10 | 9–12 | 11–12 |

**Passo 1 — grafo dei vincoli verticali** ([[Lez002-TecnicheDiProgetto.pdf#page=49]] – [[Lez002-TecnicheDiProgetto.pdf#page=52]]):

| Colonna | sopra → sotto | arco |
|---|---|---|
| 2 | N1, N3 | N1 → N3 (p.49) |
| 3 | N4, N5 | N4 → N5 (p.50) |
| 4 | N5, N3 | N5 → N3 (p.51) |
| 5 | N1, N5 | N1 → N5 |
| 6 | N6, N2 | N6 → N2 |
| 7 | N7, N6 | N7 → N6 |
| 9 | N4, N9 | N4 → N9 |
| 10 | N9, N8 | N9 → N8 |
| 11 | N10, N7 | N10 → N7 |
| 12 | N10, N9 | N10 → N9 |

Le colonne 1 e 8 hanno un solo pin e non generano archi. Il grafo non ha cicli, quindi il left-edge funziona.

![[lez002-progetto-p52-vcg-completo.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=52]]: il VCG completo.*

![[lez002-progetto-p50-vcg-col3.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=50]]: costruzione del VCG alla colonna 3 (N4 → N5).*

![[lez002-progetto-p51-vcg-col4.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=51]]: alla colonna 4 si aggiunge N5 → N3.*

**Passo 2 — piazzamento dei segmenti** ([[Lez002-TecnicheDiProgetto.pdf#page=53]] – [[Lez002-TecnicheDiProgetto.pdf#page=57]]):

| Traccia | Candidate (nessun vincolo pendente), per estremo sinistro | Piazzate | Scartate e perché | Fonte |
|---|---|---|---|---|
| **1** (più alta) | N1 (2–5), N4 (3–9), N10 (11–12) | **N1, N10** | N4: si sovrappone a N1 | pp. 53–54 |
| **2** | N4 (3–9), N7 (7–11) | **N4** | N7: si sovrappone a N4 (7 ≤ 9) | p.55 |
| **3** | N5 (3–5), N7 (7–11), N9 (9–12) | **N5, N7** | N9: si sovrappone a N7 | p.56 |
| **4** | N3 (2–4), N6 (6–7), N9 (9–12) | **N3, N6, N9** | — | 🧩 |
| **5** | N2 (1–6), N8 (8–10) | **N2, N8** | — | 🧩 |

Spiegazione delle candidate, 🧩 passo per passo:
- **Traccia 1:** N1, N4, N10 sono i nodi da cui escono solo archi (p.53).
- **Traccia 2:** tolti N1 e N10, diventano liberi N4 e N7 (il suo unico predecessore era N10). N5 ha ancora N4 sopra, N9 ha ancora N4.
- **Traccia 3:** tolto N4, si liberano N5 (predecessori N1, N4 piazzati) e N9 (predecessori N4, N10 piazzati); N7 è ancora libero.
- **Traccia 4:** tolti N5 e N7, si liberano N3 (predecessori N1, N5) e N6 (predecessore N7); N9 è ancora libero.
- **Traccia 5:** tolti N3, N6, N9, si liberano N2 (predecessore N6) e N8 (predecessore N9).

**Risultato:** **5 tracce orizzontali** ✓ ([[Lez002-TecnicheDiProgetto.pdf#page=57]]).

**Verifica di ottimalità** (🧩, rifatta anche con uno script): alla colonna 3 passano gli intervalli di N1, N2, N3, N4 e N5, cioè 5 net; nessuna colonna ne ha di più. La **densità del canale è 5**, quindi nessuna soluzione può usare meno di 5 tracce: qui il left-edge ha trovato l'ottimo.

> ℹ️ Nella slide 54 si legge «N10 può invece essere messa sulla traccia più alta assieme ad N.»: è «assieme a N1».

![[lez002-progetto-p54-left-edge-traccia1.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=54]]: traccia 1 con N1 e N10; N4 (tratteggiato) non ci sta.*

![[lez002-progetto-p55-left-edge-traccia2.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=55]]: N1 e N10 eliminati dal grafo; restano N4 e N7 senza vincoli; N4 va sulla seconda traccia.*

![[lez002-progetto-p56-left-edge-traccia3.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=56]]: N4 sulla traccia 2; restano i sottografi N5 → N3, N9 → N8, N7 → N6 → N2; N5 e N7 vanno sulla terza traccia.*

![[lez002-progetto-p53-left-edge-passo2a.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=53]]: inizio del passo 2, con N1, N4, N10 evidenziati.*

![[lez002-progetto-p47-left-edge-colonne.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=47]]: le colonne numerate da 1 a 12.*

### Caso 2 — Un ciclo nel VCG: dogleg
**Traccia** ([[Lez002-TecnicheDiProgetto.pdf#page=58]], [[Lez002-TecnicheDiProgetto.pdf#page=59]]): pin in alto N1, –, N2; in basso N2, –, N1.
1. Colonna 1: N1 → N2; colonna 3: N2 → N1. **Ciclo** ⇒ il left-edge fallisce.
2. **Dogleg:** N1 usa due tracce. Traccia 1 dalla colonna 1 alla colonna 2; tratto verticale nella colonna 2; traccia 3 dalla colonna 2 alla colonna 3. N2 occupa la traccia 2 dalla colonna 1 alla colonna 3.
3. Verifica: colonna 1, N1 (sopra) arriva alla traccia 1 e N2 (sotto) alla traccia 2, 1 sopra 2 ✓. Colonna 3, N2 (sopra) arriva alla traccia 2 e N1 (sotto) alla traccia 3, 2 sopra 3 ✓.

**Risultato:** 3 tracce.

### Caso 3 — Maze routing da S a T
**Traccia** ([[Lez002-TecnicheDiProgetto.pdf#page=61]], [[Lez002-TecnicheDiProgetto.pdf#page=62]]): trovare il cammino più breve da S a T sulla griglia con ostacoli.
1. **Propagazione:** dalle 4 celle libere attorno a S (valore 1) l'onda cresce aggirando il blocco a destra di S e quello in alto; T viene raggiunto alla distanza 8.
2. **Ri-tracciamento:** da T si scende 7, 6, 5, 4, 3, 2, 1 fino a S (cammino rosso in figura); esiste anche un cammino diverso della stessa lunghezza (verde).

**Risultato:** cammino minimo di **8 passi** (🧩 conteggio mio dalla figura).

## Trappole

- **Il verso dell'arco:** pin in **alto** → pin in **basso** (chi è sopra va su una traccia più alta).
- **Le colonne con un solo pin** non generano vincoli.
- **Una net può stare su una traccia solo se è libera da vincoli:** non basta che non si sovrapponga.
- **Sovrapposizione:** due intervalli che si toccano nella stessa colonna (per esempio 3–9 e 9–12) **si sovrappongono**, perché userebbero la stessa colonna sulla stessa traccia.
- **Cicli nel VCG** ⇒ serve il dogleg.
- **Maze routing:** l'ordine delle net cambia il risultato ([[Lez002-TecnicheDiProgetto.pdf#page=63]]).

## Fonti

- [[tecniche-di-progetto-vlsi]]
- [[Lez002-TecnicheDiProgetto.pdf#page=46]] – [[Lez002-TecnicheDiProgetto.pdf#page=63]]

_Aggiornato: 2026-10-02 — creazione da ingest Lez002-TecnicheDiProgetto.pdf_
_Aggiornato: 2026-10-05 — spiegazione semplice degli intervalli e figura_
