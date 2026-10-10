---
tipo: esercizio
argomento: "Channel routing con il left-edge, dogleg e maze routing"
difficoltà: media
---

# Routing: left-edge, dogleg e maze routing

## Metodo

**Left-edge** ([[channel-routing-left-edge]]):
1. numera le colonne da sinistra;
2. per ogni net trova l'**intervallo**: dalla colonna del suo pin più a sinistra a quella del pin più a destra, sopra o sotto;
3. costruisci il **grafo dei vincoli**: in ogni colonna con X in alto e Y in basso, arco X → Y;
4. se il grafo ha un **ciclo**, serve il **dogleg**;
5. riempi le tracce dall'alto. Fra le net senza vincoli pendenti, prendi la più a sinistra e poi quelle che non si sovrappongono. Elimina le piazzate e scendi.

**Maze routing** ([[maze-routing]]):
1. **propagazione** da S: numera le celle libere per distanza (1, 2, 3…) finché arrivi a T;
2. **ri-tracciamento** da T: scendi ogni volta di 1 fino a S.

🧩 **Intervallo:** il filo orizzontale di una net deve passare sopra tutti i suoi pin. Due net possono stare sulla stessa traccia **solo se i loro intervalli non hanno colonne in comune**.

## Casi svolti

### Caso 1 — Il canale delle slide
**Traccia** ([[Lez002-TecnicheDiProgetto.pdf#page=46]]):

| Colonna | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **sopra** | – | N1 | N4 | N5 | N1 | N6 | N7 | – | N4 | N9 | N10 | N10 |
| **sotto** | N2 | N3 | N5 | N3 | N5 | N2 | N6 | N8 | N9 | N8 | N7 | N9 |

**Intervalli:**

| Net | N1 | N2 | N3 | N4 | N5 | N6 | N7 | N8 | N9 | N10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Colonne | 2–5 | 1–6 | 2–4 | 3–9 | 3–5 | 6–7 | 7–11 | 8–10 | 9–12 | 11–12 |

**Grafo dei vincoli** ([[Lez002-TecnicheDiProgetto.pdf#page=52]]):
- N1 → N3, N1 → N5, N4 → N5, N5 → N3;
- N4 → N9, N9 → N8, N10 → N9;
- N10 → N7, N7 → N6, N6 → N2.

Non ci sono cicli.

**Tracce** ([[Lez002-TecnicheDiProgetto.pdf#page=53]] – [[Lez002-TecnicheDiProgetto.pdf#page=57]]):

| Traccia | Candidate | Piazzate | Scartate |
|---|---|---|---|
| 1 | N1, N4, N10 | **N1, N10** | N4: si sovrappone a N1 |
| 2 | N4, N7 | **N4** | N7: si sovrappone a N4 |
| 3 | N5, N7, N9 | **N5, N7** | N9: si sovrappone a N7 |
| 4 | N3, N6, N9 | **N3, N6, N9** | — |
| 5 | N2, N8 | **N2, N8** | — |

**Risultato:** 5 tracce.

![[figura-progetto-intervalli-left-edge.svg]]
*🧩 Gli intervalli delle net e il risultato traccia per traccia.*

![[lez002-progetto-p56-left-edge-traccia3.png]]
*Figura di p.56: N5 e N7 sulla terza traccia.*

### Caso 2 — Ciclo e dogleg
**Traccia** ([[Lez002-TecnicheDiProgetto.pdf#page=58]]): in alto N1, –, N2; in basso N2, –, N1.
- Colonna 1 dà N1 → N2, colonna 3 dà N2 → N1: c'è un ciclo.
- **Dogleg:** N1 usa due tracce, collegate da un tratto verticale nella colonna libera. N2 sta sulla traccia intermedia. **Risultato:** 3 tracce.

### Caso 3 — Maze routing
**Traccia** ([[Lez002-TecnicheDiProgetto.pdf#page=62]]): cammino più breve da S a T con ostacoli. L'onda raggiunge T; il ri-tracciamento scende di 1 a ogni passo fino a S. Ci possono essere più cammini minimi (rosso e verde in figura).

## Trappole

- L'arco va dal pin **in alto** al pin **in basso**.
- Una net va piazzata solo se è **libera da vincoli**, non basta che non si sovrapponga.
- Due intervalli che condividono anche **una sola colonna** si sovrappongono.
- Nel maze routing l'**ordine delle net** cambia il risultato.

## Fonti

- [[tecniche-di-progetto-vlsi]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta_
