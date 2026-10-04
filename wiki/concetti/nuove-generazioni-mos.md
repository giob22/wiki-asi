---
tipo: concetto
importanza_esame: media
prerequisiti: ["transistore-mos", "correnti-di-leakage", "subthreshold-slope"]
fonti_pdf: ["Lez003-MOS.pdf#page=48", "Lez003-MOS.pdf#page=53", "Lez003-MOS.pdf#page=56", "Lez003-MOS.pdf#page=57"]
---

# Nuove generazioni di MOS

## Definizione

> 📄 Fonte: [[Lez003-MOS.pdf#page=48]]

Le **nuove generazioni di MOS** sono state sviluppate per tre scopi:
1. **migliorare le caratteristiche** (più corrente, cioè più velocità);
2. **contenere la corrente di leakage** ([[correnti-di-leakage]]);
3. **migliorare il controllo di $I_D$ tramite la gate**.

Le soluzioni presentate:
- **Strained silicon** → [[strained-silicon]]
- **Ultrathin body silicon-on-insulator, UTB SOI** → [[utb-soi]]
- **FinFET** → [[finfet]] (e oltre: nanosheet / GAAFET → [[gaafet]])

## Formule

Unica relazione quantitativa della sezione: la larghezza di canale del FinFET, $W = 2W_1+W_2$ ([[Lez003-MOS.pdf#page=55]]) → [[finfet]].

## Spiegazione

### Evoluzione della struttura

> 📄 Fonte: [[Lez003-MOS.pdf#page=53]]

![[lez003-mos-p53-evoluzione-finfet.png]]
*Figura di [[Lez003-MOS.pdf#page=53]]: «Evoluzione dal MOS tradizionale al UTB al FinFET». Quattro sezioni in sequenza: **Planar** (gate su Bulk-Si) → **UTB planar** (gate su un sottile strato di SOI) → **Double gate** (Gate 1 sopra e Gate 2 sotto il canale) → **Fin FET** (gate che avvolge una pinna verticale, in arancio).*

🧩 Il filo conduttore (lettura mia della sequenza, coerente con [[Lez003-MOS.pdf#page=48]] e [[Lez003-MOS.pdf#page=52]]): ogni passo **aumenta la superficie del canale controllata dal gate** e **riduce lo spessore del canale**. Il gate "domina" meglio il canale rispetto a drain e substrato, quindi si riducono gli [[effetti-di-canale-corto]] (in particolare il [[dibl]]), la [[subthreshold-slope]] e il leakage.

| Dispositivo | Lati del canale controllati dal gate | Pagina |
|---|---|---|
| MOS planare bulk | 1 (sopra) | [[Lez003-MOS.pdf#page=3]] |
| UTB SOI | 1, ma canale sottilissimo e completamente svuotato | [[Lez003-MOS.pdf#page=50]] |
| Double gate | 2 | [[Lez003-MOS.pdf#page=53]] |
| FinFET (*trigate*) | 3 | [[Lez003-MOS.pdf#page=54]] |
| Nanosheet / GAAFET | 4 (gate tutt'intorno) | [[Lez003-MOS.pdf#page=56]], [[Lez003-MOS.pdf#page=57]] |

### Cronologia dei nodi tecnologici

> 📄 Fonte: [[Lez003-MOS.pdf#page=57]]

- **L'ultimo nodo tecnologico con dispositivi planari è stato quello a 28 nm.**
- **Tutte le tecnologie successive (dai 16 nm in poi) sono di tipo FinFET.**
- **Il nodo tecnologico attuale (2026) è il Gate All Around FET (GAAFET) a 2 nm**, basato su **nanosheet** o **nanowire**.

> 🎯 Esame: elencare le tre soluzioni e gli scopi comuni; descrivere l'evoluzione planar → UTB → double gate → FinFET → nanosheet/GAA; ricordare i nodi (28 nm ultimo planare, FinFET da 16 nm, GAAFET 2 nm nel 2026).

## Perché importa

Collega i problemi fisici visti nella lezione (mobilità, canale corto, leakage sottosoglia) alle soluzioni tecnologiche: ogni generazione esiste per attaccarne uno o più.

## Connessioni

- [[strained-silicon]] → [[degradazione-della-mobilita]]: aumenta $\mu$.
- [[utb-soi]] → [[correnti-di-leakage]] ($I_1$ azzerata) e [[subthreshold-slope]] ($S$ ridotta).
- [[finfet]], [[gaafet]] → controllo del gate su 3–4 lati.
- [[transistore-mos]]: il MOS planare di partenza.
- [[storia-e-legge-di-moore]]: l'evoluzione dei nodi tecnologici da 10 µm a pochi nm ([[Lez001-introduzione.pdf#page=19]]).

## Fonti

- [[caratteristiche-modelli-mos]]
- [[Lez003-MOS.pdf#page=48]], [[Lez003-MOS.pdf#page=53]], [[Lez003-MOS.pdf#page=56]], [[Lez003-MOS.pdf#page=57]]

_Aggiornato: 2026-09-24 — creazione da ingest Lez003-MOS.pdf; revisione di copertura totale vs PDF_
_Aggiornato: 2026-10-02 — collegamenti alle Lez001/Lez002_
