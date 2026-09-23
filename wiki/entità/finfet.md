---
tipo: entità
categoria: dispositivo
---

# FinFET

## Cos'è

> 📄 Fonte: [[Lez003-MOS.pdf#page=54]]

Nel FinFET **la regione di canale è ruotata di 90°** rispetto al MOS standard e forma una sorta di **"pinna"** (*fin*), **circondata su tre lati dalla gate**.

![[lez003-mos-p54-finfet-3d.png]]
*Figura di [[Lez003-MOS.pdf#page=54]]: vista 3D. Una pinna verticale sottile collega Source e Drain; il Gate (verde) la scavalca e la avvolge su tre lati (in arancio il canale sotto il gate); tutto poggia su uno strato di Insulator.*

## Larghezza di canale

> 📄 Fonte: [[Lez003-MOS.pdf#page=55]]

- In conduzione **la corrente fluisce lungo i tre lati della pinna** circondati dalla gate. Per questo il dispositivo è detto anche **"trigate"**.
- **Larghezza del canale:** $W = 2W_1 + W_2$
  - $W_1$ = altezza della pinna (le due facce laterali);
  - $W_2$ = spessore della pinna (la faccia superiore).
- **La lunghezza del canale $L$ coincide con la lunghezza della pinna** coperta dal gate.
- **Nel singolo FinFET $W$ è fissata dalla tecnologia.** Se servono MOS con $W$ maggiore si devono **collegare in parallelo due o più dispositivi**.

![[lez003-mos-p55-finfet-larghezza.png]]
*Figura di [[Lez003-MOS.pdf#page=55]]: stessa vista 3D con le quote: $W_1$ (altezza della pinna, indicata su entrambi i lati), $W_2$ (spessore in cima), $L$ (lunghezza lungo la pinna sotto il gate).*

### Derivazione — $W = 2W_1+W_2$ e dispositivi in parallelo
> 🧩 Derivazione mia (risultato in [[Lez003-MOS.pdf#page=55]])

La larghezza di canale è la misura del bordo del canale **perpendicolare** alla corrente e controllato dal gate. Nel FinFET è il perimetro della sezione della pinna esclusa la base, che poggia sull'isolante: due lati di altezza $W_1$ più il lato superiore $W_2$.
$$W = W_1 + W_2 + W_1 = 2W_1+W_2$$
Con $N$ pinne in parallelo le correnti si sommano, e poiché la corrente è proporzionale a $W$ ($B\propto W$, [[alpha-power-law]], [[Lez003-MOS.pdf#page=28]]):
$$W_{eff} = N\,(2W_1+W_2)$$
**Conseguenza:** la $W$ disponibile al progettista è **quantizzata** a multipli interi di $2W_1+W_2$. Nel MOS planare, invece, $W$ è un grado di libertà continuo ([[Lez003-MOS.pdf#page=5]]).

## Oltre il FinFET

> 📄 Fonte: [[Lez003-MOS.pdf#page=56]] → vedi [[gaafet]]

## Come si usa nel corso

- Terza soluzione di [[nuove-generazioni-mos]] ([[Lez003-MOS.pdf#page=48]]), ultimo stadio dell'evoluzione di [[Lez003-MOS.pdf#page=53]].
- **Tutte le tecnologie dai 16 nm in poi sono FinFET**; l'ultimo nodo planare è stato il 28 nm ([[Lez003-MOS.pdf#page=57]]).
- Didascalia di [[Lez003-MOS.pdf#page=56]]: avvolgere il canale su tre lati con il gate dà **un controllo migliore e previene il leakage**.

## Concetti correlati

- [[nuove-generazioni-mos]], [[gaafet]], [[utb-soi]]
- [[transistore-mos]] ($W$ e $L$), [[alpha-power-law]] ($B\propto W$)
- [[subthreshold-slope]], [[correnti-di-leakage]]

## Fonti

- [[caratteristiche-modelli-mos]] — [[Lez003-MOS.pdf#page=53]], [[Lez003-MOS.pdf#page=54]], [[Lez003-MOS.pdf#page=55]], [[Lez003-MOS.pdf#page=56]], [[Lez003-MOS.pdf#page=57]]

_Aggiornato: 2026-09-24 — creazione da ingest Lez003-MOS.pdf_
