---
tipo: concetto
importanza_esame: alta
prerequisiti: ["ritardo-su-un-cammino", "logical-effort", "electrical-effort"]
fonti_pdf: ["Lez005-effort.pdf#page=18", "Lez005-effort.pdf#page=19", "Lez005-effort.pdf#page=20", "Lez005-effort.pdf#page=21", "Lez005-effort.pdf#page=22", "Lez005-effort.pdf#page=33", "lezione5_appunti_a_mano.pdf#page=2"]
---

# Effort complessivo di un cammino: $G$, $H$, $F$

## Definizione

> 📄 Fonte: [[Lez005-effort.pdf#page=18]] – [[Lez005-effort.pdf#page=22]]

Per un cammino di $N$ stadi si definiscono tre **prodotti** lungo il cammino:
- **logical effort complessivo:** $G = \prod_i g_i$;
- **electrical effort complessivo:** $H = \prod_i h_i$;
- **effort complessivo:** $F = \prod_i f_i = \prod_i g_ih_i = \prod_i g_i\prod_i h_i = GH$.

La proprietà che conta: **nessuno dei tre dipende dal dimensionamento delle gate**, al contrario della **somma** $\sum f_i$, cioè del ritardo ([[ritardo-su-un-cammino]]).

## Formule

> 🧮 Formula chiave ([[Lez005-effort.pdf#page=22]], [[Lez005-effort.pdf#page=33]]):
> $$G = \prod_i g_i,\qquad H = \prod_i h_i = \frac{C_{out}}{C_{in}},\qquad F = \prod_i f_i = G\,H = G\,\frac{C_{out}}{C_{in}}$$
> con $C_{in}$ = capacità d'ingresso del **primo** stadio e $C_{out}$ = carico dell'**ultimo** stadio.
> **Validità:** $H = C_{out}/C_{in}$ vale solo se il cammino **non ha diramazioni né capacità aggiuntive** (interconnessioni) oltre a quelle delle gate ([[Lez005-effort.pdf#page=33]], [[cammini-con-diramazioni]]).

| Simbolo | Significato | Unità |
|---|---|---|
| $G$ | prodotto dei logical effort | — |
| $H$ | prodotto degli electrical effort | — |
| $F$ | effort complessivo del cammino | — |
| $C_{in}$ | capacità d'ingresso del cammino (primo stadio) | F |
| $C_{out}$ | carico finale del cammino | F |

## Derivazioni

### Derivazione — $G$ dell'esempio e sua indipendenza dal sizing
**Fonte:** [[Lez005-effort.pdf#page=19]]
**Cammino:** INV (fisso, 1) → NAND3 ($X_2$) → NOR2 ($X_3$) → INV ($X_4$) → $C_L = 5C_{go}$ ([[dimensionamento-ottimo]])
$$G = g_1g_2g_3g_4 = 1\cdot\frac53\cdot\frac53\cdot1 = \frac{25}{9}$$
**Evidentemente $G$ non dipende dal dimensionamento delle gates**: ogni $g_i$ dipende solo dalla funzione logica ([[logical-effort]]).

![[lez005-effort-p19-G-complessivo.png]]
*Figura di [[Lez005-effort.pdf#page=19]]: il cammino con i fattori di sizing $X_2$, $X_3$, $X_4$ e le capacità d'ingresso $(5/3)C_{go}X_2$, $(5/3)C_{go}X_3$, $C_{go}X_4$; $g_1 = 1$, $g_2 = g_3 = 5/3$, $g_4 = 1$ e il calcolo di $G = 25/9$.*

### Derivazione — $H = C_{out}/C_{in}$ (prodotto "telescopico")
**Fonte:** [[Lez005-effort.pdf#page=20]], [[Lez005-effort.pdf#page=21]]
**Si parte da:** gli $h_i$ del cammino con sizing ([[Lez005-effort.pdf#page=17]])
$$
h_1 = \frac{\tfrac53C_{go}X_2}{C_{go}} = \frac53X_2,\quad
h_2 = \frac{\tfrac53C_{go}X_3}{\tfrac53C_{go}X_2} = \frac{X_3}{X_2},\quad
h_3 = \frac{C_{go}X_4}{\tfrac53C_{go}X_3} = \frac35\frac{X_4}{X_3},\quad
h_4 = \frac{5C_{go}}{C_{go}X_4} = \frac5{X_4}
$$
$$
H = \frac53X_2\cdot\frac{X_3}{X_2}\cdot\frac35\frac{X_4}{X_3}\cdot\frac5{X_4} = \frac53\cdot\frac35\cdot5\cdot\frac{X_2X_3X_4}{X_2X_3X_4} = 5
$$
🧩 **Perché si semplifica sempre.** Senza fili né diramazioni, il carico dello stadio $i$ è esattamente la capacità d'ingresso dello stadio $i+1$: $h_i = C_{in,i+1}/C_{in,i}$. Nel prodotto ogni capacità intermedia compare una volta al numeratore e una volta al denominatore:
$$
H = \frac{C_{in,2}}{C_{in,1}}\cdot\frac{C_{in,3}}{C_{in,2}}\cdots\frac{C_{out}}{C_{in,N}} = \frac{C_{out}}{C_{in,1}} = \frac{5C_{go}}{C_{go}} = 5
$$
Restano solo il carico finale e l'ingresso del primo stadio, che il progettista **non** sceglie (sono dati del problema). **Anche $H$ non dipende dal dimensionamento delle gates.**

Negli appunti ([[lezione5_appunti_a_mano.pdf#page=2]]): «la produttoria delle $h$ è indipendente dal dimensionamento».

![[lez005-effort-p21-H-cout-cin.png]]
*Figura di [[Lez005-effort.pdf#page=21]]: stesso cammino con $h_1 = (5/3)X_2$, $h_2 = X_3/X_2$, $h_3 = (3/5)(X_4/X_3)$, $h_4 = 5/X_4$; $H = 5$, e nel riquadro rosa $H = C_{out}/C_{in}$.*

### Derivazione — $F = GH$
**Fonte:** [[Lez005-effort.pdf#page=22]]
$$
F = \prod_i f_i = \prod_i g_ih_i = \prod_i g_i\cdot\prod_i h_i = GH = \frac{25}{9}\cdot5 = \frac{125}{9}\approx13.9
$$
**Anche l'effort complessivo non dipende dal dimensionamento**, ed è «**facilmente calcolabile!**».
**Sanity check** (🧩): con tutti gli stadi 1x ([[Lez005-effort.pdf#page=15]]) gli effort sono $5/3$, $5/3$, 1, 5 e il loro prodotto vale $\tfrac53\cdot\tfrac53\cdot1\cdot5 = \tfrac{125}{9}$ ✓. Con il dimensionamento ottimo ([[Lez005-effort.pdf#page=26]]) sono tutti 1.93 e $1.93^4 = 13.9$ ✓. Il prodotto non cambia, la somma sì (9.33 contro 7.72).

![[lez005-effort-p22-F-GH.png]]
*Figura di [[Lez005-effort.pdf#page=22]]: definizione di $F = \prod f_i = \prod g_ih_i = \prod g_i\prod h_i = GH$; nell'esempio $F = GH = 125/9$ «facilmente calcolabile!».*

## Spiegazione

### Perché passare dalla somma al prodotto
> 📄 Fonte: [[Lez005-effort.pdf#page=17]]

Il ritardo è la **somma** $t_{p0}\sum f_i$, e ogni $f_i$ dipende dai fattori di sizing $X_i$: la somma «non sembra facilmente minimizzabile». Il **prodotto** $F$ invece è una costante del problema. Sapere che il prodotto è fissato basta a trovare l'ottimo della somma ([[dimensionamento-ottimo]]): è il trucco di tutto il metodo.

### Esempi di calcolo di $G$, $H$, $F$
> 🧩 Esempi miei, con cammini delle slide e degli appunti

| Cammino | $G$ | $H$ | $F$ |
|---|---|---|---|
| INV → NAND3 → NOR2 → INV, $C_L = 5C_{go}$ ([[Lez005-effort.pdf#page=19]]) | 25/9 | 5 | 125/9 ≈ 13.9 |
| Catena ×1, ×2, ×4 su $8C_{go}$ (appunti p.1) | 1 | 8 | 8 |
| INV → NAND2 → NOR2 → INV su $20C_{go}$ (appunti p.2) | $\tfrac43\cdot\tfrac53 = 20/9$ | 20 | 400/9 ≈ 44.4 |
| Un bit del ripple-carry: cella carry + invertitore ([[Lez005-effort.pdf#page=31]]) | $2\cdot1 = 2$ | 1 | 2 |

### Quando $H \neq C_{out}/C_{in}$
> 📄 Fonte: [[Lez005-effort.pdf#page=33]]

Se su un nodo intermedio c'è una **capacità di filo** o una **diramazione** verso altre porte fuori dal cammino, il carico di quello stadio non è più solo $C_{in,i+1}$ e il prodotto non si semplifica. Allora **$H$ dipende dal dimensionamento** e il metodo del prodotto costante non si applica direttamente ([[cammini-con-diramazioni]]).
🧩 Esempio con i numeri di [[Lez005-effort.pdf#page=9]] (filo $C_1$ = 2 fF fra i due stadi): $h_1h_2 = \frac{3.08}{0.48}\cdot\frac{8}{1.08} = 6.42\cdot7.41 = 47.5$, mentre $C_{out}/C_{in} = 8/0.48 = 16.7$. Il filo "rompe" la semplificazione.

![[lez005-effort-p33-h-non-vale-formule.png]]
*Figura di [[Lez005-effort.pdf#page=33]]: riepilogo $G = \prod g_i$, $H = C_{out}/C_{in}$, $F = G\,C_{out}/C_{in}$, $f_i = F^{1/n}$; «la relazione $H = C_{out}/C_{in}$ NON vale nel caso che il cammino abbia diramazioni o altre capacità aggiuntive (interconnessioni) oltre a quelle delle gates».*

> 🎯 Esame: definire $G$, $H$, $F$; dimostrare che non dipendono dal dimensionamento (prodotto telescopico per $H$); calcolarli su un cammino; dire quando $H = C_{out}/C_{in}$ non vale.

## Perché importa

$F$ è il "costo" totale del cammino e non lo si può ridurre con il sizing. Il sizing può solo **distribuirlo** fra gli stadi, e la distribuzione migliore è quella uniforme ([[dimensionamento-ottimo]]).

## Connessioni

- [[ritardo-su-un-cammino]]: la somma $\sum f_i$ da minimizzare.
- [[logical-effort]]: i $g_i$ che formano $G$.
- [[electrical-effort]]: gli $h_i$ che formano $H$.
- [[dimensionamento-ottimo]]: $f_{opt} = F^{1/N}$.
- [[cammini-con-diramazioni]]: quando $H$ non è più $C_{out}/C_{in}$.

## Fonti

- [[electrical-logical-effort]], [[appunti-lezione-5]]
- [[Lez005-effort.pdf#page=18]], [[Lez005-effort.pdf#page=19]], [[Lez005-effort.pdf#page=20]], [[Lez005-effort.pdf#page=21]], [[Lez005-effort.pdf#page=22]], [[Lez005-effort.pdf#page=33]]
- [[lezione5_appunti_a_mano.pdf#page=2]]

_Aggiornato: 2026-09-28 — creazione da ingest Lez005-effort.pdf + appunti lezione 5_
