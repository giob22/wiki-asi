---
tipo: entità
categoria: dispositivo
---

# UTB SOI (Ultra-Thin Body Silicon-On-Insulator)

## Cos'è

> 📄 Fonte: [[Lez003-MOS.pdf#page=50]], [[Lez003-MOS.pdf#page=51]]

Nei MOS **ultra thin body (UTB), silicon on insulator**, la regione di canale che separa Source e Drain è **estremamente sottile (pochi nm)** ed è **accresciuta su uno strato isolante di ossido**. La tecnologia si chiama **Silicon On Insulator, SOI**.

![[lez003-mos-p50-bulk-vs-soi.png]]
*Figura di [[Lez003-MOS.pdf#page=50]]. **Dispositivo bulk:** Gate su Gate Oxide, Inversion Layer (lo strato di canale, in blu) tra Source e Drain scavati nel Silicon Substrate. **Dispositivo SOI:** Source, Drain e un canale sottilissimo (**substrato ultra sottile**) poggiano su un **Buried Oxide (BOx)**, uno strato isolante sepolto, sopra il Silicon Substrate.*

![[lez003-mos-p51-utb-3d.png]]
*Figura di [[Lez003-MOS.pdf#page=51]]: vista 3D di un transistore ultrathin-body silicon-on-insulator: Gate (verde) sopra il canale sottile, Source e Drain ai lati, **Buried insulator** (azzurro) sotto.*

## Vantaggi

> 📄 Fonte: [[Lez003-MOS.pdf#page=52]]

1. **Grazie al SOI si azzera il leakage dovuto alle giunzioni con il substrato** (la componente $I_1$ di [[correnti-di-leakage]]): 🧩 sotto il canale c'è ossido, non un substrato drogato con cui formare giunzioni pn.
2. **Quando il dispositivo è interdetto**, il sottile strato di silicio che forma il canale è **completamente svuotato di portatori** (*fully-depleted SOI*). Questa condizione e lo spessore molto ridotto del canale **migliorano il controllo della gate** sul passaggio di corrente e **riducono la corrente di leakage**.
3. **In particolare si riduce il subthreshold slope** ([[subthreshold-slope]]).

![[lez003-mos-p52-utb-subthreshold.png]]
*Figura di [[Lez003-MOS.pdf#page=52]]: a destra, *Drain Current* [A/µm] in scala log (da 1E-11 a 1E-03) in funzione di *Gate Voltage* [V] (0–1 V) per un UTB con gate lungo $L_g$ = 18 nm e tre spessori del film di silicio: $T_{si}$ = 3 nm (linea sottile), 5 nm (linea spessa), 7 nm (punteggiata). Nel riquadro: sezione con S, G (18 nm), D, BOX e $T_{si}$. **Più il film è sottile, più la curva sottosoglia è ripida** (S più piccola) **e più bassa è la corrente a gate = 0**: circa 1E-10 A/µm con 3 nm, circa 3E-09 con 5 nm, circa 5E-08 con 7 nm (letture mie). Per $T_{si}$ = 3 nm compaiono due curve sottili molto vicine, una con marcatori puntiformi. In conduzione (1 V) tutte convergono verso 1E-03 A/µm.*

> 🧩 Lettura quantitativa mia della figura di p.52: con 7 nm la corrente a $V_G = 0$ è circa 5E-08 A/µm, con 3 nm circa 1E-10 A/µm. Assottigliare il body di 4 nm riduce il leakage di circa **2.5–3 decadi** (un fattore ~500), a corrente in conduzione quasi invariata. È esattamente il «ridurre $S$ a parità di corrente in conduzione» dell'esempio di [[Lez003-MOS.pdf#page=46]].

## Come si usa nel corso

Seconda soluzione di [[nuove-generazioni-mos]] ([[Lez003-MOS.pdf#page=48]]); passo intermedio dell'evoluzione verso il [[finfet]] ([[Lez003-MOS.pdf#page=53]]).

## Concetti correlati

- [[correnti-di-leakage]], [[subthreshold-slope]], [[conduzione-sottosoglia]]
- [[nuove-generazioni-mos]], [[finfet]]

## Fonti

- [[caratteristiche-modelli-mos]] — [[Lez003-MOS.pdf#page=50]], [[Lez003-MOS.pdf#page=51]], [[Lez003-MOS.pdf#page=52]]

_Aggiornato: 2026-09-24 — creazione da ingest Lez003-MOS.pdf_
