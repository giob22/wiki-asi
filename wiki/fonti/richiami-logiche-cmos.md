---
tipo: fonte
titolo: "Richiami sulle logiche CMOS"
file_raw: "Lez004-Richiami CMOS.pdf"
pagine: "1-36"
data_ingest: 2026-09-24
formato: slide-pdf
argomenti: [porta CMOS, pull-up, pull-down, invertitore CMOS, ritardo di propagazione, modello switch-level, resistenza equivalente, invertitore simmetrico, capacità di carico, dimensionamento, FO4, tempi di salita e discesa, porte complesse AOI/OAI, dimensionamento porte complesse, full-adder]
---

# Richiami sulle logiche CMOS — Lez004-Richiami CMOS.pdf

## Sommario

La lezione applica i modelli del MOS della lezione precedente ([[caratteristiche-modelli-mos]]) alle **porte logiche CMOS**. Si parte dalla struttura **pull-up (PMOS) / pull-down (NMOS)**, in cui una e una sola rete conduce, e dall'**invertitore**, con livelli $V_{OH} = V_{DD}$ e $V_{OL} = 0$ indipendenti dalle dimensioni. Si definisce il **ritardo di propagazione** ($t_{pLH}$, $t_{pHL}$, $t_p$, misurati a $V_{DD}/2$) e lo si stima supponendo il MOS in saturazione a **corrente costante** $I_{sat}$ (α-power). Il **modello switch-level** sostituisce ogni MOS con una resistenza e un interruttore: dall'esponenziale RC si ottiene $t_p = 0.69RC$, e il confronto con la stima a corrente costante dà $R = V_{DD}/(1.4\,I_{sat})$, inversamente proporzionale a $W/L$. Seguono l'**invertitore simmetrico** (PMOS con $W/L$ doppio per la minore mobilità delle lacune), la **capacità di carico** ($C_W$ delle interconnessioni + $C_G = \sum W_iL_iC'_{ox}$ del fan-out) e le regole di **dimensionamento** ($L$ minima; $W$ grado di libertà; invertitori 1x, 2x, 5x). Un **esempio numerico** (32 nm, $V_{DD}$ = 1 V, $I_{sat}$ = 100 µA) dà $R$ ≈ 7.1 kΩ, $C_{go}$ = 0.36 fF, 19.6 ps su 4 fF e **FO4 ≈ 7.1 ps**, parametro della tecnologia indipendente da $W_o$. Un esempio a due stadi confrontato con la simulazione mostra il limite della stima: un ingresso con **tempi di salita/discesa** non trascurabili aumenta il ritardo. La seconda parte tratta le **porte complesse** AOI/OAI (sintesi per ispezione: AND → serie nel pull-down, parallelo nel pull-up), il loro **dimensionamento sul cammino peggiore** ($R/n$ per MOS, gate 1x/2x/4x) e il **full-adder**: funzioni $C_{out}$ e $S = \overline{C_{out}}(a+b+c)+abc$, celle ottimizzate con reti identiche e meno MOS in serie, schema a porte "AOI + inverter".

## Punti chiave

1. PUN di PMOS verso $V_{DD}$, PDN di NMOS verso massa; una e una sola rete conduce ⇒ uscita $V_{DD}$ o 0 e potenza statica minima; ogni ingresso pilota entrambe le reti ([[Lez004-Richiami CMOS.pdf#page=2]]).
2. Invertitore: $V_{OH} = V_{DD}$, $V_{OL} = 0$ indipendentemente dalle dimensioni; porte complesse riconducibili a un invertitore equivalente ([[Lez004-Richiami CMOS.pdf#page=3]]).
3. Ritardo misurato a $V_{DD}/2$ tra ingresso e uscita; $t_p = (t_{pLH}+t_{pHL})/2$ ([[Lez004-Richiami CMOS.pdf#page=4]]).
4. $t_{pLH}$: $C_L$ caricata dal PMOS (NMOS spento); $t_{pHL}$: scaricata dall'NMOS ([[Lez004-Richiami CMOS.pdf#page=5]]).
5. Stima a corrente costante (saturazione, λ trascurato): $t_{pLH}\simeq C\,\frac{V_{DD}/2}{B_P(V_{DD}-|V_{TP}|)^{\alpha_P}}$, $t_{pHL}\simeq C\,\frac{V_{DD}/2}{B_N(V_{DD}-V_{TN})^{\alpha_N}}$ ([[Lez004-Richiami CMOS.pdf#page=6]], [[Lez004-Richiami CMOS.pdf#page=7]]).
6. Switch-level: MOS = resistenza + interruttore; $v_O = V_{DD}(1-e^{-t/RC})$ ⇒ $t_p = RC\ln2 = 0.69RC$ ([[Lez004-Richiami CMOS.pdf#page=8]], [[Lez004-Richiami CMOS.pdf#page=9]]).
7. $R = V_{DD}/(1.4\,I_{sat})$, $R\propto1/(W/L)$: per la stima dei ritardi i MOS sono resistenze inversamente proporzionali a $W/L$ ([[Lez004-Richiami CMOS.pdf#page=10]], [[Lez004-Richiami CMOS.pdf#page=11]]).
8. Invertitore simmetrico: $R_P\approx R_N$ ⇔ $(W/L)_P\approx2(W/L)_N$ (mobilità delle lacune; fattore dipendente dalla tecnologia, 2 come riferimento) ([[Lez004-Richiami CMOS.pdf#page=12]]).
9. $C_L$ = $C_W$ (interconnessioni) + $C_G = \sum W_iL_iC'_{ox}$ (fan-out) ([[Lez004-Richiami CMOS.pdf#page=13]]).
10. $L$ minima (solo vantaggi: $R$ ↓, $C_G$ ↓, area ↓); $W$ = grado di libertà (compromesso $R$ / $C_G$ / area) ([[Lez004-Richiami CMOS.pdf#page=14]]).
11. Invertitori 1x, 2x, 5x: versioni per carichi elevati o per poca capacità a monte ([[Lez004-Richiami CMOS.pdf#page=15]]).
12. Esempio: $R_N$ = 7.1 kΩ, $C_{go} = 3C_{G,N}$ = 0.36 fF, $t_p$ = 19.6 ps su 4 fF ([[Lez004-Richiami CMOS.pdf#page=16]], [[Lez004-Richiami CMOS.pdf#page=17]]).
13. FO4 = $0.69R_N\cdot4C_{go}$ ≈ 7.1 ps; non dipende da $W_o$ ⇒ parametro della tecnologia; ritardi di porta ~ decine di ps ([[Lez004-Richiami CMOS.pdf#page=18]], [[Lez004-Richiami CMOS.pdf#page=19]]).
14. Due stadi: 24.7 ps e 19.6 ps stimati, ma in simulazione il secondo è più lento per l'ingresso non ideale ([[Lez004-Richiami CMOS.pdf#page=20]], [[Lez004-Richiami CMOS.pdf#page=21]]).
15. $t_{FALL}$: 90 % → 10 %; $t_{RISE}$: 10 % → 90 % ([[Lez004-Richiami CMOS.pdf#page=22]]).
16. Porte AOI/OAI per ispezione: PDN AND → serie, OR → parallelo; PUN il duale ([[Lez004-Richiami CMOS.pdf#page=23]], [[Lez004-Richiami CMOS.pdf#page=24]]).
17. Dimensionamento sul cammino peggiore: $n$ MOS in serie ⇒ $R/n$ ciascuno ⇒ NMOS $nW_o$, PMOS $2nW_o$; gate 1x/2x/4x ([[Lez004-Richiami CMOS.pdf#page=25]] – [[Lez004-Richiami CMOS.pdf#page=28]]).
18. Full-adder: $a+b+c = 2C_{out}+s$; $C_{out} = c(a+b)+ab$; $S = \overline{C_{out}}(a+b+c)+abc$ ([[Lez004-Richiami CMOS.pdf#page=29]], [[Lez004-Richiami CMOS.pdf#page=30]]).
19. Celle ottimizzate: reti identiche, max 2 (riporto) e 3 (somma) MOS in serie invece di 3 e 4; dimensionamento minimo $2W_o$/$4W_o$ e $2W_o$, $3W_o$ / $4W_o$, $6W_o$ ([[Lez004-Richiami CMOS.pdf#page=31]] – [[Lez004-Richiami CMOS.pdf#page=34]]).
20. Full-adder = "AOI + inverter" per $C_{out}$ e per $S$; rappresentazione a blocchi ([[Lez004-Richiami CMOS.pdf#page=35]], [[Lez004-Richiami CMOS.pdf#page=36]]).

## Concetti introdotti

- [[porta-logica-cmos]]
- [[invertitore-cmos]]
- [[ritardo-di-propagazione]]
- [[modello-switch-level]]
- [[capacita-di-carico]]
- [[dimensionamento-dei-dispositivi]]
- [[fo4]]
- [[tempi-di-salita-e-discesa]]
- [[porte-cmos-complesse]]
- [[dimensionamento-porte-complesse]]

Entità: [[full-adder]].
Esercizi: [[ritardo-switch-level]], [[sintesi-dimensionamento-porte-cmos]].
Concetti della lezione 3 riusati: [[alpha-power-law]], [[pmos]], [[transistore-mos]] ($C_G$), [[conduzione-sottosoglia]] (potenza statica).

## Numerazione delle pagine

Il numero stampato in fondo a ogni slide coincide con il numero di pagina del PDF (slide $N$ = pagina $N$). Il nome del file contiene uno spazio: i link sono nella forma `[[Lez004-Richiami CMOS.pdf#page=N]]`.

## Figure estratte

25 immagini in `raw/assets/lez004-cmos-pN-*.png` (pagine intere a 110 dpi): pp. 2, 3, 4, 5, 8, 9, 13, 15, 16, 17, 18, 20, 21, 22, 24, 26, 27, 28, 29, 31, 32, 33, 34, 35, 36. Non estratte perché ripetono figure già estratte: p.6 (circuito di p.5), p.19 (figura FO4 di p.18), p.25 (schema di p.26 con le sole resistenze della PDN), p.30 (tabella di p.29). Le pp. 1, 7, 10, 11, 12, 14, 23 contengono solo testo e formule, trascritte nelle pagine concetto.

## Grafici generati

3 grafici SVG in `output/grafici/` (script `genera_grafici_cmos.py`, riusa le primitive di `genera_grafici_mos.py`, solo numpy):
- `grafico-rc-carica-scarica.svg` — transitorio RC normalizzato, $t_p = 0.69RC$ e $t_{RISE} = 2.2RC$ → [[modello-switch-level]];
- `grafico-corrente-costante-vs-rc.svg` — rampa a corrente costante vs esponenziale RC con lo stesso $t_p$ → [[ritardo-di-propagazione]];
- `grafico-tp-vs-carico-invertitori.svg` — $t_p$ vs $C_L$ per invertitori 1x/2x/3x/5x con i punti degli esempi → [[dimensionamento-dei-dispositivi]].

## Refusi e incongruenze rilevati

> ⚠️ [[Lez004-Richiami CMOS.pdf#page=12]]: «$(W/L)_P\approx2\,(W/L)_P$» → corretto $(W/L)_P\approx2\,(W/L)_N$. Vedi [[invertitore-cmos]].
> ⚠️ [[Lez004-Richiami CMOS.pdf#page=20]]: $C_{L1} = 4\,\text{fF}+3\times0.36\,\text{fF}$ = **5.08 fF**, non 5.05 fF; di conseguenza $t_{p1}$ = 24.9 ps invece di 24.7 ps. Vedi [[ritardo-switch-level]].
> ℹ️ [[Lez004-Richiami CMOS.pdf#page=9]]: «$\log(2)$» indica il logaritmo **naturale** ($\ln2$ = 0.693).
> ℹ️ [[Lez004-Richiami CMOS.pdf#page=10]]: nel denominatore di $R_N$ compare «$V_T$» al posto di $V_{TN}$.
> ℹ️ [[Lez004-Richiami CMOS.pdf#page=16]]: «Supponiamo inoltre cha» → «che» (solo ortografia).
> ℹ️ [[Lez004-Richiami CMOS.pdf#page=24]] vs [[Lez004-Richiami CMOS.pdf#page=25]]: l'esempio cambia funzione ($\overline{A+BCD}$ → $\overline{A+B+CD}$). Non è un errore, ma è facile confonderle.

## Domande aperte

- La simulazione di p.21 non riporta i valori numerici dei ritardi: nel wiki sono letti a occhio dalla griglia (~28 ps e ~39 ps).
- Come i tool di timing tengono conto della pendenza dell'ingresso: annunciato «più avanti» (p.21).
- Il fattore 2 del PMOS «dipende dalla specifica tecnologia» (p.12): non è dato un modo per ricavarlo dai parametri α-power.
- La slide di p.19 non motiva la scelta del fan-out 4.
- Le dimensioni degli invertitori finali del full-adder (pp. 31–34) non sono indicate.

## Domande da esame

- Struttura PUN/PDN e regola «una e una sola rete conduce»: conseguenze.
- Invertitore CMOS: livelli logici, perché non dipendono dalle dimensioni.
- Definire $t_{pLH}$, $t_{pHL}$, $t_p$. Stimare $t_{pLH}$ a corrente costante (ipotesi e passaggi).
- Modello switch-level: ricavare $0.69RC$ e $R = V_{DD}/(1.4\,I_{sat})$; perché $R\propto L/W$.
- Invertitore simmetrico: condizione e motivo del fattore 2.
- Capacità di carico: componenti, $C_G = \sum W_iL_iC'_{ox}$, $C_{go} = 3C_{G,N}$.
- Perché $L$ minima; perché $W$ è il grado di libertà; invertitori $k$x.
- FO4: definizione, calcolo, indipendenza da $W_o$.
- Esempio numerico a uno e due stadi; perché la simulazione dà un secondo stadio più lento.
- $t_{RISE}$ e $t_{FALL}$.
- Sintesi di una porta AOI/OAI per ispezione e suo dimensionamento (gate 1x/2x/4x).
- Full-adder: funzioni, espressione di $S$ tramite $C_{out}$, celle ottimizzate e dimensionamento.

_Aggiornato: 2026-09-24 — ingest iniziale; revisione di copertura totale vs PDF (testo + figure)_
