---
tipo: concetto
importanza_esame: alta
prerequisiti: []
fonti_pdf: ["Lez003-MOS.pdf#page=2", "Lez003-MOS.pdf#page=6"]
---

# Transistore MOS (NMOS): struttura, simboli, geometria, capacità di gate

## Definizione

> 📄 Fonte: [[Lez003-MOS.pdf#page=2]], [[Lez003-MOS.pdf#page=3]]

I circuiti digitali sono in **logica CMOS**, quindi per valutarne le prestazioni bisogna conoscere NMOS e PMOS. La lezione richiama il modello del primo ordine e poi descrive i dispositivi attuali, **senza studiare la derivazione fisica** dei modelli.

Nell'**NMOS**:
- source e drain sono regioni di **tipo N** dentro un **substrato P**;
- il **body** (substrato) si collega al **potenziale più basso** del circuito, così le giunzioni sono **polarizzate in inversa**;
- il dispositivo **conduce quando $V_{GS} > V_T$** ($V_T$ = tensione di soglia).

![[lez003-mos-p3-nmos-struttura.png]]
*Figura di p.3: struttura dell'NMOS, con source e drain $n^+$, canale di lunghezza $L$ e larghezza $W$, ossido e gate.*

> ⚠️ La slide scrive «la corrente fluisce dal source verso il drain»: vale per gli **elettroni**. La corrente convenzionale dell'NMOS va da drain a source, come indica la freccia del simbolo.

## Simboli e geometria

> 📄 Fonte: [[Lez003-MOS.pdf#page=4]], [[Lez003-MOS.pdf#page=5]]

- Nel corso si usano i **simboli semplificati** a 3 terminali; la freccia indica il verso della corrente. Il simbolo con il body non si usa, per non appesantire gli schemi.
- Parametri geometrici: **lunghezza di canale $L$** e **larghezza di canale $W$**.
- In logica CMOS **tutti i dispositivi hanno la $L$ minima** della tecnologia, perché riducendo $L$ migliorano velocità, area e potenza.
- **$W$ è il grado di libertà del progettista.**

![[lez003-mos-p4-nmos-simboli.png]]
*Figura di p.4: simboli dell'NMOS.*

> ⚠️ A p.4 la slide dice che per l'NMOS «B è collegato all'alimentazione positiva»: è la frase della slide PMOS copiata. Per l'NMOS il body va a massa.

## Formule

> 📄 Fonte: [[Lez003-MOS.pdf#page=6]]

Gate e canale formano un **condensatore a facce piane e parallele**. La **capacità di gate** è:

> 🧮 Formula chiave:
> $$C_G = \varepsilon_{ox}\,\frac{W L}{t_{ox}} = W L\, C'_{ox}, \qquad C'_{ox} = \frac{\varepsilon_{ox}}{t_{ox}}$$

- $\varepsilon_{ox}$: costante dielettrica dell'ossido di gate;
- $t_{ox}$: spessore dell'ossido;
- $C'_{ox}$: capacità di gate **per unità di area** (F/m²).

![[lez003-mos-p6-capacita-gate.png]]
*Figura di p.6: il condensatore fra gate e canale.*

> 🎯 Esame: struttura, collegamento del body e perché; $L$ minima e $W$ libera; $C_G$ e $C'_{ox}$.

## Connessioni

- [[modello-mos-primo-ordine]], [[pmos]], [[capacita-di-carico]], [[fabbricazione-cmos]]

## Fonti

- [[caratteristiche-modelli-mos]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta, senza derivazioni_
