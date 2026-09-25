---
tipo: fonte
titolo: "Caratteristiche e modelli per il transistore MOS"
file_raw: "Lez003-MOS.pdf"
pagine: "1-57"
data_ingest: 2026-09-24
formato: slide-pdf
argomenti: [NMOS, PMOS, capacità di gate, modello level 1, effetto body, effetti di canale corto, degradazione della mobilità, saturazione della velocità, DIBL, alpha-power law, temperatura, leakage, conduzione sottosoglia, I_OFF, subthreshold slope, strained silicon, UTB SOI, FinFET, GAAFET]
---

# Caratteristiche e modelli per il transistore MOS — Lez003-MOS.pdf

## Sommario

La lezione parte da un'osservazione: i circuiti digitali sono in logica **CMOS**, quindi per valutarne le prestazioni servono le caratteristiche di **NMOS** e **PMOS**. Si richiamano la **struttura del MOS** (S/D $n^+$ in substrato p, body al potenziale più basso, $L$ minima per tutti, $W$ grado di libertà del progettista), la **capacità di gate** $C_G = WLC'_{ox}$ e il **modello del primo ordine (level 1)** con le tre regioni e l'effetto body. Un confronto con le caratteristiche reali di un dispositivo da **45 nm** mostra che quel modello vale solo a canale lungo ($L > 1\,\mu$m). I tre **fenomeni di canale corto** (saturazione della velocità, dipendenza della mobilità da $V_{GS}$, **DIBL**) spiegano la saturazione anticipata, la dipendenza quasi lineare da $V_{GS}$ e la corrente crescente in saturazione. Si introduce quindi il modello empirico **α-power law** (parametri $B$, $\alpha$, $D$, $\lambda$, $V_T$), con un fit sul dispositivo da 45 nm e la proporzionalità $B\propto W$, e se ne ricava la versione per il **PMOS** con le sostituzioni $V_{SG}$, $V_{SD}$, $|V_{TP}|$. Seguono gli effetti della **temperatura**. La seconda parte tratta il MOS spento: i tre meccanismi di **leakage** ($I_1$ giunzioni, $I_2$ sottosoglia, $I_3$ gate/tunnel, con gli ossidi high-k), la **conduzione sottosoglia** con DIBL ed effetto body, la **corrente di OFF** e la potenza statica, la **subthreshold slope** $S = nV_{th}\ln10\approx100$ mV, il rapporto $I_{D0}/I_{OFF} = 10^{V_T/S}$ con un esempio numerico, e gli effetti termici su $I_{OFF}$. Chiudono le **nuove generazioni di MOS**: strained silicon, UTB SOI, FinFET, nanosheet/GAAFET, con la cronologia dei nodi (28 nm ultimo planare, FinFET da 16 nm, GAAFET 2 nm nel 2026).

## Punti chiave

1. Body dell'NMOS al potenziale più basso, del PMOS al più alto: giunzioni sempre in inversa ([[Lez003-MOS.pdf#page=3]], [[Lez003-MOS.pdf#page=29]]).
2. $L$ minima per tutti i dispositivi; $W$ è il grado di libertà del progettista ([[Lez003-MOS.pdf#page=5]]).
3. $C_G = \varepsilon_{ox}WL/t_{ox} = WLC'_{ox}$ ([[Lez003-MOS.pdf#page=6]]).
4. Level 1: interdizione / triodo $K_n[(V_{GS}-V_T)V_{DS}-V_{DS}^2/2]$ / pinch-off $\tfrac12K_n(V_{GS}-V_T)^2$; $K_n = \mu_nC'_{ox}W/L$; $V_T\approx V_{TO}+k_\gamma V_{SB}$ ([[Lez003-MOS.pdf#page=7]]).
5. Il level 1 vale per $L > 1\,\mu$m; i dispositivi attuali hanno $L$ di decine di nm ([[Lez003-MOS.pdf#page=9]]).
6. Fenomeni di canale corto: saturazione della velocità, $\mu$ dipendente da $V_{GS}$, DIBL ([[Lez003-MOS.pdf#page=12]]).
7. La velocità satura a $v_{sat}$ oltre $E_c$ ⇒ $I_D$ satura a $V_{DS} = V_{sat} < V_{GS}-V_T$; $V_{sat}$ diminuisce con $L$ ([[Lez003-MOS.pdf#page=17]], [[Lez003-MOS.pdf#page=18]]).
8. $\mu$ cala con $V_{GS}$ ⇒ $I_{sat}$ quasi lineare in $V_{GS}$ ([[Lez003-MOS.pdf#page=19]], [[Lez003-MOS.pdf#page=21]]).
9. DIBL: $V_T\approx V_{TO}-\eta V_{DS}$ ⇒ $I_D$ cresce in saturazione ([[Lez003-MOS.pdf#page=22]]).
10. α-power: $I_{sat} = B(V_{GS}-V_T)^\alpha(1+\lambda V_{DS})$, $V_{DS,sat} = D(V_{GS}-V_T)^{\alpha/2}$; $1\le\alpha\le2$, $\alpha\to1$ al calare di $L$; $\alpha=2$, $B=K/2$, $D=1$ ⇒ level 1 ([[Lez003-MOS.pdf#page=25]], [[Lez003-MOS.pdf#page=26]]).
11. Fit a 45 nm: $V_T$ = 0.36, $\alpha$ = 1.16, $B$ = 5.9E-4, $D$ = 0.50, $\lambda$ = 0.76; $B\propto W$ ([[Lez003-MOS.pdf#page=27]], [[Lez003-MOS.pdf#page=28]]).
12. PMOS: $V_{SG}$, $V_{SD}$, $|V_{TP}|$ al posto di $V_{GS}$, $V_{DS}$, $V_T$; $i_D$ positiva uscente dal drain ([[Lez003-MOS.pdf#page=31]], [[Lez003-MOS.pdf#page=32]]).
13. Temperatura: $\mu$ ↓ ($I_{sat}$ ↓) contro $V_T$ ↓ ($I_{sat}$ ↑); nelle ultime generazioni prevale il secondo ⇒ caso critico alla temperatura minima ([[Lez003-MOS.pdf#page=33]]).
14. Leakage: $I_1$ (giunzioni, trascurabile), $I_2$ (sottosoglia, **predominante**), $I_3$ (gate, tunnel, cresce al calare di $t_{ox}$ → ossidi high-k) ([[Lez003-MOS.pdf#page=35]] – [[Lez003-MOS.pdf#page=38]]).
15. Sottosoglia: $I_D\approx I_{D0}e^{(V_{GS}-V_{TO}+\eta V_{DS}-k_\gamma V_{SB})/(nV_{th})}$ per $V_{DS}$ > ~100 mV; $V_{th}$ = 26 mV, $1\le n\le2$ ([[Lez003-MOS.pdf#page=39]], [[Lez003-MOS.pdf#page=40]]).
16. $I_{OFF}$ = corrente a $V_{GS} = 0$ ⇒ potenza statica non trascurabile ([[Lez003-MOS.pdf#page=42]]).
17. $S = nV_{th}\ln10\approx60n$ mV ≈ 100 mV ($n\approx1.7$); $I_{D0}/I_{OFF} = 10^{V_T/S}$; esempio: 250 mV/100 mV → ≈316 (slide 330), con 70 mV → ≈3700 ([[Lez003-MOS.pdf#page=43]] – [[Lez003-MOS.pdf#page=46]]).
18. $I_{OFF}$ cresce esponenzialmente con $T$ ($V_{th}\propto T$ e $V_T$ ↓) ([[Lez003-MOS.pdf#page=47]]).
19. Nuove generazioni: strained silicon (trazione NMOS, compressione PMOS con SiGe), UTB SOI (niente $I_1$, fully depleted, $S$ ↓), FinFET ($W = 2W_1+W_2$, pinne in parallelo), nanosheet/GAA ([[Lez003-MOS.pdf#page=48]] – [[Lez003-MOS.pdf#page=56]]).
20. Nodi: 28 nm ultimo planare, FinFET da 16 nm, GAAFET 2 nm nel 2026 ([[Lez003-MOS.pdf#page=57]]).

## Concetti introdotti

- [[transistore-mos]]
- [[modello-mos-primo-ordine]]
- [[effetti-di-canale-corto]]
- [[degradazione-della-mobilita]]
- [[saturazione-della-velocita]]
- [[dibl]]
- [[alpha-power-law]]
- [[pmos]]
- [[dipendenza-dalla-temperatura]]
- [[correnti-di-leakage]]
- [[conduzione-sottosoglia]]
- [[subthreshold-slope]]
- [[nuove-generazioni-mos]]

Entità: [[strained-silicon]], [[utb-soi]], [[finfet]], [[gaafet]].
Esercizi: [[rapporto-id0-ioff]].

## Numerazione delle pagine

Il numero stampato in fondo a ogni slide coincide con il numero di pagina del PDF (slide $N$ = pagina $N$).

## Figure estratte

29 immagini in `raw/assets/lez003-mos-pN-*.png` (pagine intere a 110 dpi): pp. 3, 4, 5, 6, 8, 9, 16, 17, 20, 21, 22, 23, 27, 29, 30, 31, 35, 41, 42, 43, 45, 49, 50, 51, 52, 53, 54, 55, 56. Le figure delle pp. 36–38 sono identiche a quella di p.35 (cambia solo il meccanismo evidenziato nel testo) e sono descritte in [[correnti-di-leakage]]. Tutte le figure del PDF sono incorporate e descritte nelle pagine concetto ed entità.

## Grafici generati

9 grafici SVG in `output/grafici/` (script `genera_grafici_mos.py`, solo numpy): level 1 $I_D$–$V_{DS}$, $v(E)$, $I_{sat}$–$V_{GS}$ per diversi $\alpha$, α-power con il fit di p.27, $V_{DS,sat}$ lungo vs corto, sottosoglia semilog, $I_{D0}/I_{OFF}$ vs $S$, fattore $(1-e^{-V_{DS}/V_{th}})$, $I_{OFF}$ vs $T$.

## Refusi e incongruenze rilevati

> ⚠️ [[Lez003-MOS.pdf#page=3]]: «in conduzione la corrente fluisce dal source verso il drain» per l'NMOS vale per il moto degli **elettroni**; la corrente convenzionale va da D a S, come indica la freccia del simbolo di p.4. Vedi [[transistore-mos]].
> ⚠️ [[Lez003-MOS.pdf#page=4]]: per l'NMOS «B è collegato all'alimentazione positiva» contraddice p.3 (body al potenziale più basso). È la frase della slide PMOS (p.30) ricopiata.
> ⚠️ [[Lez003-MOS.pdf#page=32]]: condizione di triodo del PMOS scritta «$V_{sg} < |V_{Tp}|$» → corretto $V_{SG} > |V_{TP}|$.
> ⚠️ [[Lez003-MOS.pdf#page=29]]: «$V_{GS} < -V_{TP}$» torna solo intendendo $V_{TP}$ come modulo (p.31 usa $|V_{TP}|$).
> ⚠️ [[Lez003-MOS.pdf#page=39]] vs [[Lez003-MOS.pdf#page=43]]: $V_{th}$ = 26 mV vs 25 mV.
> ⚠️ [[Lez003-MOS.pdf#page=46]]: $10^{2.5}\simeq330$ → valore esatto 316.
> ℹ️ [[Lez003-MOS.pdf#page=37]]: «$K_p$» indica il fattore di corrente in generale, non solo quello del PMOS.

## Domande aperte

- Il coefficiente $\eta$ del DIBL e $k_\gamma$ dell'effetto body non hanno valori numerici nelle slide: saranno dati negli esercizi?
- In [[Lez003-MOS.pdf#page=26]] non è specificato se il fattore $(1+\lambda V_{DS})$ vada applicato anche in triodo. Nel wiki è applicato in entrambe le regioni per continuità ([[alpha-power-law]]).
- In [[Lez003-MOS.pdf#page=27]] la slide non dice se gli asterischi sono misure o simulazioni del dispositivo (letti come «dispositivo reale»).
- La dipendenza di $V_T$ dalla temperatura non è quantificata ([[Lez003-MOS.pdf#page=33]], [[Lez003-MOS.pdf#page=47]]).
- L'uso di questi modelli per calcolare **ritardi** e **potenza** delle porte CMOS non è in questa lezione. ✅ Ritardi: trattati nella Lez004 ([[richiami-logiche-cmos]], [[ritardo-di-propagazione]], [[modello-switch-level]]). Potenza dinamica: non ancora.

## Domande da esame

- Struttura del MOS e collegamento del body (NMOS/PMOS). Perché $L$ minima? Cos'è la capacità di gate?
- Modello del primo ordine: regioni, condizioni, effetto body; cosa prevede e perché non vale per i dispositivi attuali.
- Quali sono gli effetti di canale corto e come modificano le caratteristiche?
- Saturazione della velocità: modello a spezzata, $V_{sat}$ e dipendenza da $L$.
- Degradazione della mobilità con $V_{GS}$: meccanismo ed effetto.
- DIBL: definizione, modello, effetti su $I_D$ e su $I_{OFF}$.
- α-power law: equazioni, significato dei parametri, casi $\alpha = 2$ e $\alpha = 1$, $B\propto W$.
- PMOS: sostituzioni e convenzioni.
- Effetto della temperatura su $I_{sat}$ e su $I_{OFF}$.
- Correnti di leakage: meccanismi, quale domina, ossidi high-k.
- Corrente sottosoglia, $I_{OFF}$, potenza statica. Derivare $S = nV_{th}\ln10$ e $I_{D0}/I_{OFF} = 10^{V_T/S}$; esempio numerico.
- Strained silicon, UTB SOI, FinFET ($W = 2W_1+W_2$), GAAFET: scopi e principi.

_Aggiornato: 2026-09-24 — ingest iniziale; revisione di copertura totale vs PDF (testo + figure)_
_Aggiornato: 2026-09-24 — domanda aperta sui ritardi collegata alla Lez004_
