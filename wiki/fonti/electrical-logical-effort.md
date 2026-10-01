---
tipo: fonte
titolo: "Sistemi combinatori — Electrical & Logical effort"
file_raw: "Lez005-effort.pdf"
pagine: "1-40"
data_ingest: 2026-09-28
formato: slide-pdf
argomenti: [electrical effort, ritardo intrinseco, t_p0, FO4, sizing, logical effort, NAND, NOR, tabella g, cella carry, cella sum, ritardo su un cammino, logical effort complessivo, electrical effort complessivo, effort complessivo, dimensionamento ottimo, ripple-carry, capacità di interconnessione, reconvergent fanout]
---

# Sistemi combinatori: electrical & logical effort — Lez005-effort.pdf

## Sommario

La lezione introduce la tecnica **electrical & logical effort**, che serve a stimare con semplicità il ritardo di un **cammino di porte in cascata** e a trovarne il **dimensionamento ottimo**. Il ritardo dell'invertitore si fattorizza in $t_p = h\,t_{p0}$. **$t_{p0} = 0.69R_oC_{go} = FO4/4$** (1.8 ps nella tecnologia della Lez004) è il **ritardo intrinseco**, parametro della tecnologia indipendente dal sizing. **$h = C_L/C_{in}$** è l'**electrical effort**, che dipende da carico e dimensionamento. Per le altre porte, dimensionate con la stessa $R$ dell'invertitore minimo, compare il **logical effort** $g$, cioè il rapporto fra la capacità d'ingresso della porta e quella dell'invertitore con la stessa resistenza: $t_p = t_{p0}gh$. Tabella: INV 1, NAND2 4/3, NAND3 5/3, NOR2 5/3, NOR3 7/3. Due esempi numerici a due stadi e i limiti del modello (ingressi con tempi di salita non nulli, capacità interne di diffusione). Il $g$ di ogni ingresso delle celle carry e sum del full-adder mostra che l'ingresso C (riporto) è privilegiato. Il ritardo di un cammino è $t_{p0}\sum f_i$ ($9.33\,t_{p0}$ nell'esempio). Per ottimizzarlo si usano i prodotti $G = \prod g_i$, $H = \prod h_i = C_{out}/C_{in}$ e $F = GH$, che **non dipendono dal dimensionamento**. A prodotto fissato la somma è minima con **stadi di effort uguali**, $f_{opt} = F^{1/N}$ (derivazione per $n = 3$): nell'esempio $f = 1.93$, $T_p = 7.72\,t_{p0}$, $X_2 = 1.16$, $X_3 = 1.34$, $X_4 = 2.59$. Applicazione all'**addizionatore ripple-carry**: $H = 1$, $G = 2$, $F = 2$, $X_i = \sqrt2X_c$, $T_{min} = 2\sqrt2\,t_{p0}$ per bit. Infine i **cammini con capacità di filo o diramazioni**, dove $H\neq C_{out}/C_{in}$ e la minimizzazione è numerica (`fminsearch`), anche per il **reconvergent fanout** ($f_1+\max(f_2,f_3)+f_4+f_5$, $d_{opt} = 16.45$).

## Punti chiave

1. La tecnica stima il ritardo di un cammino di porte e ne dà il dimensionamento ottimo ([[Lez005-effort.pdf#page=2]]).
2. $t_p = 0.69R_oC_L = 0.69R_oC_{go}(C_L/C_{go}) = h\,t_{p0}$; $C_{go} = 3C'_{ox}W_oL$ ([[Lez005-effort.pdf#page=3]]).
3. $t_{p0}$: ritardo di un invertitore su un invertitore identico, senza fili; parametro della tecnologia, indipendente da $W_o$; $t_{p0} = FO4/4$ ([[Lez005-effort.pdf#page=4]]).
4. Sizing $x$: $R_o\to R_o/x$, $C_{go}\to xC_{go}$; $t_p = t_{p0}h$ resta formalmente uguale; $t_{p0}$ non dipende dal sizing, $h$ sì e cala con $x$ ([[Lez005-effort.pdf#page=5]]).
5. NAND2 con $R_{eq} = R_o$: $C_{g,\text{nand}} = 4W_oLC'_{ox} = (4/3)C_{go}$ ([[Lez005-effort.pdf#page=6]]).
6. $t_p = t_{p0}gh = t_{p0}f$; $g$ dipende solo dalla funzione logica; definizione di logical effort ([[Lez005-effort.pdf#page=7]]).
7. Tabella: INV 1, NAND2 4/3, NAND3 5/3, NOR2 5/3, NOR3 7/3 ([[Lez005-effort.pdf#page=8]]).
8. Esempio 1: 15 ps + 13 ps; esempio 2: 18 ps + 13 ps ([[Lez005-effort.pdf#page=9]], [[Lez005-effort.pdf#page=10]]).
9. Risultati molto approssimati: ingressi non istantanei; capacità parassite interne (diffusioni di source e drain) trascurate ([[Lez005-effort.pdf#page=11]], [[Lez005-effort.pdf#page=12]]).
10. Cella carry: $g_A = g_B = 4$, $g_C = 2$ (C privilegiato); cella sum: $g_A = g_B = g_C = 5$, $g_{\overline{C_{out}}} = 2$ ([[Lez005-effort.pdf#page=13]], [[Lez005-effort.pdf#page=14]]).
11. Ritardo di cammino $t_p = t_{p0}\sum h_ig_i$; esempio $9.33\,t_{p0}$ ([[Lez005-effort.pdf#page=15]]).
12. Il dimensionamento ottimo minimizza la somma degli effort, che non è facile da minimizzare direttamente ([[Lez005-effort.pdf#page=16]], [[Lez005-effort.pdf#page=17]]).
13. $G = \prod g_i = 25/9$, $H = \prod h_i = 5 = C_{out}/C_{in}$, $F = GH = 125/9$: indipendenti dal dimensionamento ([[Lez005-effort.pdf#page=18]] – [[Lez005-effort.pdf#page=22]]).
14. Minimo di una somma a prodotto fisso: termini uguali, $x = y = z = K^{1/3}$ ([[Lez005-effort.pdf#page=23]], [[Lez005-effort.pdf#page=24]]).
15. Ottimo: $f_i = F^{1/4} = 1.93$, $T_p = 7.72\,t_{p0}$; stadi con ritardi uguali; $X_2 = 1.16$, $X_3 = 1.34$, $X_4 = 2.59$ ([[Lez005-effort.pdf#page=25]], [[Lez005-effort.pdf#page=26]]).
16. Ripple-carry: $n$ full-adder in cascata; ritardo = $n$ volte il ritardo $c\to C_{out}$ ([[Lez005-effort.pdf#page=27]] – [[Lez005-effort.pdf#page=29]]).
17. Cella carry + invertitore: $H = 1$, $G = 2$, $F = 2$, $f_{opt} = \sqrt2$, $T_{min} = 2\sqrt2\,t_{p0}$, $X_i = \sqrt2X_c$ ([[Lez005-effort.pdf#page=30]] – [[Lez005-effort.pdf#page=32]]).
18. $H = C_{out}/C_{in}$ non vale con diramazioni o capacità di filo ([[Lez005-effort.pdf#page=33]]).
19. Con fili $3C_{go}$ e $2C_{go}$: minimizzazione numerica, $X = (2.117, 2.682, 3.662)$ ([[Lez005-effort.pdf#page=34]] – [[Lez005-effort.pdf#page=37]]).
20. Reconvergent fanout: $f_1+\max(f_2,f_3)+f_4+f_5$, $x_{opt} = (1.62, 1.62, 3.37, 6.36)$, $d_{opt} = 16.45$ ([[Lez005-effort.pdf#page=38]] – [[Lez005-effort.pdf#page=40]]).

## Concetti introdotti

- [[electrical-effort]]
- [[logical-effort]]
- [[ritardo-su-un-cammino]]
- [[effort-complessivo]]
- [[dimensionamento-ottimo]]
- [[cammini-con-diramazioni]]

Entità: [[addizionatore-ripple-carry]]; aggiornata [[full-adder]] (logical effort delle celle).
Esercizi: [[logical-effort-cammini]].
Appunti presi a lezione sullo stesso argomento: [[appunti-lezione-5]].

## Numerazione delle pagine

Il numero stampato in fondo a ogni slide coincide con il numero di pagina del PDF (slide $N$ = pagina $N$).

## Figure estratte

32 immagini in `raw/assets/lez005-effort-pN-*.png` (pagine intere a 110 dpi): pp. 3, 4, 5, 6, 8, 9, 10, 11, 12, 13, 14, 15, 17, 19, 21, 22, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 37, 38, 39, 40. Non estratte perché ripetono figure già estratte: p.16 (figura di p.17 con il solo testo del problema), p.18 e p.20 (figura di p.19/21 con la sola definizione), p.23 (solo testo, trascritto), p.36 (figura di p.35 con la funzione da minimizzare, trascritta). p.1 (titolo), p.2 e p.7 contengono solo testo, trascritto nelle pagine concetto.

## Grafici e schemi generati

- `output/grafici/genera_grafici_effort.py`: `grafico-tp-vs-h-logical-effort.svg` (rette di pendenza $g$), `grafico-carry-ritardo-vs-xi-xc.svg` (ottimo $\sqrt2$), `grafico-effort-per-stadio.svg` (effort per stadio in 4 casi).
- `output/grafici/genera_schemi_porte.py`: schemi a transistori con larghezze e calcolo di $g$: invertitore, NAND2, NAND3, NOR2, NOR3, confronto 1x/3x, $\overline{ABC+DE}$, $\overline{AB+AC}$ contro $\overline{A(B+C)}$, cella carry, cella sum.

## Refusi e incongruenze rilevati

> ⚠️ [[Lez005-effort.pdf#page=25]]: «con $X_2 = X_3 = X_4 = 1$ avevamo inizialmente $T_p = 9.93\,t_{po}$» → il valore di p.15 è **9.33** $t_{p0}$ (= 28/3).
> ℹ️ [[Lez005-effort.pdf#page=9]], [[Lez005-effort.pdf#page=10]]: $4/3$ arrotondato a 1.3. Valori esatti: 15.4 ps (slide 15) e **19.0 ps** (slide 18).
> ℹ️ [[Lez005-effort.pdf#page=35]] – [[Lez005-effort.pdf#page=37]]: «$3G_{go}$», «$2G_{go}$» → $C_{go}$.
> ℹ️ [[Lez005-effort.pdf#page=31]]: $C_O$ al posto di $C_{go}$; «$n$» indica i 2 stadi per bit.
> ℹ️ [[Lez005-effort.pdf#page=38]] – [[Lez005-effort.pdf#page=40]]: le capacità $c_4 = 10$ e $c_5 = 12$ sono senza unità (lette come multipli di $C_{go}$).

## Domande aperte

- La scelta del numero di stadi di un cammino (non solo del loro sizing) non è trattata.
- Il modello trascura le capacità di diffusione interne (p.12): non è detto come si includono nel metodo.
- Nel ripple-carry sono trascurati il carico della cella somma e i fili (p.31): quanto cambia l'ottimo includendoli?
- «Altre architetture di addizionatori più veloci» sono annunciate per le lezioni successive (p.27).

## Domande da esame

- Definire $t_{p0}$ e $h$; ricavare $t_p = h\,t_{p0}$; perché $t_{p0} = FO4/4$ è un parametro della tecnologia.
- Definire il logical effort; ricavare $g$ di NAND2, NAND3, NOR2, NOR3 dalle larghezze; dimostrare che $g$ non dipende dal dimensionamento.
- Calcolare $g$ per ogni ingresso di una porta complessa (carry, sum); quale ingresso è privilegiato e perché.
- Calcolare il ritardo di un cammino con $g_i$, $h_i$, $f_i$.
- Definire $G$, $H$, $F$ e mostrare che non dipendono dal dimensionamento.
- Dimostrare che a prodotto costante la somma è minima con termini uguali; ricavare $f_{opt}$, $T_{p,min}$ e i sizing.
- Dimensionare cella carry e invertitore di un ripple-carry ($X_i = \sqrt2X_c$, $2\sqrt2\,t_{p0}$).
- Perché con fili o diramazioni $H\neq C_{out}/C_{in}$; come si imposta il problema (anche con reconvergent fanout).
- Limiti del modello.

_Aggiornato: 2026-09-28 — ingest iniziale; revisione di copertura totale vs PDF (testo + figure)_
