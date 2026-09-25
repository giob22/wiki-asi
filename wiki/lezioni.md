# Lezioni — Architettura dei Sistemi Integrati

Elenco delle lezioni con gli argomenti del wiki, **nell'ordine in cui compaiono nei PDF**.
Regola: 1 PDF = 1 lezione, salvo diversa indicazione (lezioni con più PDF vengono unite su richiesta).
Ordine delle lezioni ricavato dalla data di creazione dei PDF.

---

## Lezione 3 — Caratteristiche e modelli per il transistore MOS
**PDF:** [[Lez003-MOS.pdf]] (pp. 1–57) · **Fonte:** [[caratteristiche-modelli-mos]]

> Numerazione dal nome del file («Lez003»). Le lezioni 1 e 2 non sono ancora state ingerite.

### Percorso di lettura (file in ordine)

Per capire tutta la lezione, leggi questi file in quest'ordine. Seguono l'ordine in cui gli argomenti compaiono nel PDF.

1. [[transistore-mos]] — pp. 2–6
2. [[modello-mos-primo-ordine]] — pp. 7–8
3. [[effetti-di-canale-corto]] — pp. 9–12 (riprendere la sezione su pp. 20–21 dopo il punto 5)
4. [[degradazione-della-mobilita]] — pp. 13–14, 19
5. [[saturazione-della-velocita]] — pp. 15–18
6. [[dibl]] — pp. 22–23
7. [[alpha-power-law]] — pp. 24–28
8. [[pmos]] — pp. 29–32
9. [[dipendenza-dalla-temperatura]] — p. 33 (e p. 47)
10. [[correnti-di-leakage]] — pp. 34–38
11. [[conduzione-sottosoglia]] — pp. 39–42
12. [[subthreshold-slope]] — pp. 43–46
13. [[rapporto-id0-ioff]] — esercizio sull'esempio di p. 46
14. [[nuove-generazioni-mos]] — p. 48 (quadro d'insieme, poi le entità)
15. [[strained-silicon]] — p. 49
16. [[utb-soi]] — pp. 50–52
17. [[finfet]] — pp. 53–55
18. [[gaafet]] — pp. 56–57

Riepilogo finale: [[caratteristiche-modelli-mos]] (punti chiave, refusi, domande da esame).

### Argomenti in ordine di PDF

1. Titolo: caratteristiche e modelli per il transistore MOS → [[caratteristiche-modelli-mos]] ([[Lez003-MOS.pdf#page=1]])
2. Perché studiare NMOS e PMOS (logica CMOS); obiettivi della lezione → [[transistore-mos]] ([[Lez003-MOS.pdf#page=2]])
3. Struttura dell'NMOS, collegamento del body, condizione di conduzione → [[transistore-mos]] ([[Lez003-MOS.pdf#page=3]])
4. Simboli circuitali dell'NMOS → [[transistore-mos]] ([[Lez003-MOS.pdf#page=4]])
5. Parametri geometrici $L$ e $W$; $L$ minima → [[transistore-mos]] ([[Lez003-MOS.pdf#page=5]])
6. Capacità di gate $C_G$ e $C'_{ox}$ → [[transistore-mos]] ([[Lez003-MOS.pdf#page=6]])
7. Modello level 1: tre regioni, $K_n$, effetto di substrato → [[modello-mos-primo-ordine]] ([[Lez003-MOS.pdf#page=7]])
8. Caratteristiche del modello level 1 → [[modello-mos-primo-ordine]] ([[Lez003-MOS.pdf#page=8]])
9. Caratteristiche I-V di un dispositivo da 45 nm; validità del modello per $L > 1\,\mu$m → [[effetti-di-canale-corto]] ([[Lez003-MOS.pdf#page=9]])
10. Effetti di canale corto (introduzione) → [[effetti-di-canale-corto]] ([[Lez003-MOS.pdf#page=10]])
11. Sezione «Caratteristiche in conduzione» → [[effetti-di-canale-corto]] ([[Lez003-MOS.pdf#page=11]])
12. Elenco dei fenomeni di canale corto → [[effetti-di-canale-corto]] ([[Lez003-MOS.pdf#page=12]])
13. Fattore $K$, mobilità, $|v| = \mu E$, $E\approx V_{DS}/L$ → [[degradazione-della-mobilita]] ([[Lez003-MOS.pdf#page=13]])
14. I due fenomeni di degradazione della mobilità → [[degradazione-della-mobilita]] ([[Lez003-MOS.pdf#page=14]])
15. Saturazione della velocità: la legge lineare perde validità → [[saturazione-della-velocita]] ([[Lez003-MOS.pdf#page=15]])
16. Andamento $v(E)$: zona lineare e $v_{sat}$ → [[saturazione-della-velocita]] ([[Lez003-MOS.pdf#page=16]])
17. Modello a spezzata con campo critico $E_c$ → [[saturazione-della-velocita]] ([[Lez003-MOS.pdf#page=17]])
18. $V_{sat}$, dipendenza da $L$, $I_D$ che satura prima → [[saturazione-della-velocita]] ([[Lez003-MOS.pdf#page=18]])
19. Mobilità ridotta da $V_{GS}$ e dipendenza lineare di $I_{sat}$ → [[degradazione-della-mobilita]] ([[Lez003-MOS.pdf#page=19]])
20. Limitazioni del modello a canale lungo (figura a 45 nm) → [[effetti-di-canale-corto]] ([[Lez003-MOS.pdf#page=20]])
21. Caratteristiche in saturazione $I_D$–$V_{GS}$: canale lungo vs corto → [[effetti-di-canale-corto]], [[degradazione-della-mobilita]] ([[Lez003-MOS.pdf#page=21]])
22. DIBL: definizione e modello $V_T\approx V_{TO}-\eta V_{DS}$ → [[dibl]] ([[Lez003-MOS.pdf#page=22]])
23. DIBL: effetto sulle caratteristiche → [[dibl]] ([[Lez003-MOS.pdf#page=23]])
24. α-power law: riscrittura del modello del primo ordine → [[alpha-power-law]] ([[Lez003-MOS.pdf#page=24]])
25. α-power law: parametri $B$, $\alpha$, $D$; casi $\alpha = 2$ e $\alpha = 1$ → [[alpha-power-law]] ([[Lez003-MOS.pdf#page=25]])
26. α-power law: range di $\alpha$, termine $(1+\lambda V_{DS})$, equazioni finali → [[alpha-power-law]] ([[Lez003-MOS.pdf#page=26]])
27. α-power law: fit del dispositivo da 45 nm → [[alpha-power-law]] ([[Lez003-MOS.pdf#page=27]])
28. $B$ proporzionale a $W$ → [[alpha-power-law]] ([[Lez003-MOS.pdf#page=28]])
29. PMOS: struttura, body, conduzione → [[pmos]] ([[Lez003-MOS.pdf#page=29]])
30. Simboli circuitali del PMOS → [[pmos]] ([[Lez003-MOS.pdf#page=30]])
31. Sostituzioni per le equazioni PMOS e convenzione su $i_D$ → [[pmos]] ([[Lez003-MOS.pdf#page=31]])
32. Equazioni α-power del PMOS → [[pmos]] ([[Lez003-MOS.pdf#page=32]])
33. Dipendenza dalla temperatura → [[dipendenza-dalla-temperatura]] ([[Lez003-MOS.pdf#page=33]])
34. Sezione «Correnti di leakage» → [[correnti-di-leakage]] ([[Lez003-MOS.pdf#page=34]])
35. Meccanismi di leakage $I_1$, $I_2$, $I_3$ → [[correnti-di-leakage]] ([[Lez003-MOS.pdf#page=35]])
36. $I_1$: giunzioni polarizzate inversamente → [[correnti-di-leakage]] ([[Lez003-MOS.pdf#page=36]])
37. $I_3$: corrente di gate, tunneling, ossidi high-k → [[correnti-di-leakage]] ([[Lez003-MOS.pdf#page=37]])
38. $I_2$: leakage sottosoglia → [[correnti-di-leakage]] ([[Lez003-MOS.pdf#page=38]])
39. Corrente in debole inversione, $V_{th}$, $n$, $I_{D0}$ → [[conduzione-sottosoglia]] ([[Lez003-MOS.pdf#page=39]])
40. Sottosoglia con DIBL ed effetto body; forma semplificata → [[conduzione-sottosoglia]] ([[Lez003-MOS.pdf#page=40]])
41. Grafico semilog, pendenza sottosoglia, OFF-current → [[conduzione-sottosoglia]] ([[Lez003-MOS.pdf#page=41]])
42. $I_{OFF}$ e potenza statica → [[conduzione-sottosoglia]] ([[Lez003-MOS.pdf#page=42]])
43. Subthreshold slope $S = nV_{th}\ln10\approx100$ mV → [[subthreshold-slope]] ([[Lez003-MOS.pdf#page=43]])
44. Forma in base 10; $I_{OFF}$ e $I_{D0}$ in funzione di $S$ → [[subthreshold-slope]] ([[Lez003-MOS.pdf#page=44]])
45. Rapporto $I_{D0}/I_{OFF}$ → [[subthreshold-slope]] ([[Lez003-MOS.pdf#page=45]])
46. Esempio numerico ($S$ = 100 e 70 mV) → [[subthreshold-slope]], [[rapporto-id0-ioff]] ([[Lez003-MOS.pdf#page=46]])
47. Effetti termici su $I_{OFF}$ → [[dipendenza-dalla-temperatura]] ([[Lez003-MOS.pdf#page=47]])
48. Nuove generazioni di MOS → [[nuove-generazioni-mos]] ([[Lez003-MOS.pdf#page=48]])
49. Strained silicon → [[strained-silicon]] ([[Lez003-MOS.pdf#page=49]])
50. UTB SOI: bulk vs SOI → [[utb-soi]] ([[Lez003-MOS.pdf#page=50]])
51. UTB: vista 3D → [[utb-soi]] ([[Lez003-MOS.pdf#page=51]])
52. UTB: niente leakage di giunzione, fully depleted, $S$ ridotta → [[utb-soi]] ([[Lez003-MOS.pdf#page=52]])
53. Evoluzione planar → UTB → double gate → FinFET → [[nuove-generazioni-mos]], [[finfet]] ([[Lez003-MOS.pdf#page=53]])
54. FinFET: la pinna → [[finfet]] ([[Lez003-MOS.pdf#page=54]])
55. FinFET: $W = 2W_1+W_2$, dispositivi in parallelo → [[finfet]] ([[Lez003-MOS.pdf#page=55]])
56. Oltre il FinFET: stacked nanosheet → [[gaafet]] ([[Lez003-MOS.pdf#page=56]])
57. Nodi tecnologici: 28 nm, 16 nm, GAAFET 2 nm → [[nuove-generazioni-mos]], [[gaafet]] ([[Lez003-MOS.pdf#page=57]])

Esercizi collegati: [[rapporto-id0-ioff]]

---

## Lezione 4 — Richiami sulle logiche CMOS
**PDF:** [[Lez004-Richiami CMOS.pdf]] (pp. 1–36) · **Fonte:** [[richiami-logiche-cmos]]

> Numerazione dal nome del file («Lez004»). Prerequisito: Lezione 3, in particolare [[alpha-power-law]] e [[pmos]].

### Percorso di lettura (file in ordine)

Per capire tutta la lezione, leggi questi file in quest'ordine. Seguono l'ordine in cui gli argomenti compaiono nel PDF.

1. [[porta-logica-cmos]] — p. 2
2. [[invertitore-cmos]] — p. 3 (la sezione sull'invertitore simmetrico, p. 12, va letta dopo il punto 4)
3. [[ritardo-di-propagazione]] — pp. 4–7 (la parte sui limiti, p. 21, va ripresa al punto 9)
4. [[modello-switch-level]] — pp. 8–11
5. [[invertitore-cmos]] § invertitore simmetrico — p. 12
6. [[capacita-di-carico]] — p. 13
7. [[dimensionamento-dei-dispositivi]] — pp. 14–15
8. [[ritardo-switch-level]] — esercizio, casi 1–2 (pp. 16–17)
9. [[fo4]] — pp. 18–19 (poi caso 3 dell'esercizio)
10. [[ritardo-switch-level]] caso 4 — p. 20, poi [[ritardo-di-propagazione]] § limiti — p. 21
11. [[tempi-di-salita-e-discesa]] — pp. 21–22
12. [[porte-cmos-complesse]] — pp. 23–24
13. [[dimensionamento-porte-complesse]] — pp. 25–28
14. [[sintesi-dimensionamento-porte-cmos]] — esercizio, casi 1–2
15. [[full-adder]] — pp. 29–36 (poi casi 3–4 dell'esercizio)

Riepilogo finale: [[richiami-logiche-cmos]] (punti chiave, refusi, domande da esame).

### Argomenti in ordine di PDF

1. Titolo: richiami sulle logiche CMOS → [[richiami-logiche-cmos]] ([[Lez004-Richiami CMOS.pdf#page=1]])
2. Porte logiche CMOS: pull-up PMOS e pull-down NMOS, una e una sola rete in conduzione, potenza statica minimizzata → [[porta-logica-cmos]] ([[Lez004-Richiami CMOS.pdf#page=2]])
3. Invertitore CMOS: $V_{OH}=V_{DD}$, $V_{OL}=0$ indipendenti dalle dimensioni; invertitore equivalente → [[invertitore-cmos]] ([[Lez004-Richiami CMOS.pdf#page=3]])
4. Ritardo di propagazione: livello $V_{DD}/2$, $t_{pLH}$, $t_{pHL}$, $t_p$ → [[ritardo-di-propagazione]] ([[Lez004-Richiami CMOS.pdf#page=4]])
5. Carica di $C_L$ attraverso il PMOS e scarica attraverso l'NMOS → [[ritardo-di-propagazione]] ([[Lez004-Richiami CMOS.pdf#page=5]])
6. Stima a corrente costante: $I_Ppprox B_P(V_{DD}-|V_{TP}|)^{lpha_P}$, $\Delta T = C\Delta V/I_p$ → [[ritardo-di-propagazione]] ([[Lez004-Richiami CMOS.pdf#page=6]])
7. Formule di $t_{pLH}$ e $t_{pHL}$ a corrente costante → [[ritardo-di-propagazione]] ([[Lez004-Richiami CMOS.pdf#page=7]])
8. Modello switch-level: MOS = resistenza + interruttore → [[modello-switch-level]] ([[Lez004-Richiami CMOS.pdf#page=8]])
9. Transitorio RC e $t_{pLH} = R_PC\ln2 = 0.69R_PC$ → [[modello-switch-level]] ([[Lez004-Richiami CMOS.pdf#page=9]])
10. $R_P$, $R_N = V_{DD}/(1.4\,I_{sat})$; $R\propto1/(W/L)$ → [[modello-switch-level]] ([[Lez004-Richiami CMOS.pdf#page=10]])
11. Conclusione: MOS assimilati a resistenze $\propto(W/L)^{-1}$ → [[modello-switch-level]] ([[Lez004-Richiami CMOS.pdf#page=11]])
12. Invertitore simmetrico: $R_Ppprox R_N$ ⇔ $(W/L)_Ppprox2(W/L)_N$ → [[invertitore-cmos]] ([[Lez004-Richiami CMOS.pdf#page=12]])
13. Capacità di carico: $C_W$ e $C_G = \sum W_iL_iC'_{ox}$ → [[capacita-di-carico]] ([[Lez004-Richiami CMOS.pdf#page=13]])
14. Dimensionamento: $L$ minima, $W$ grado di libertà → [[dimensionamento-dei-dispositivi]] ([[Lez004-Richiami CMOS.pdf#page=14]])
15. Dimensionamento di un invertitore: versioni 1x, 2x, 5x → [[dimensionamento-dei-dispositivi]] ([[Lez004-Richiami CMOS.pdf#page=15]])
16. Esempio numerico: $R_N$ = 7.1 kΩ, $C_{go}$ = 0.36 fF → [[ritardo-switch-level]], [[capacita-di-carico]] ([[Lez004-Richiami CMOS.pdf#page=16]])
17. Esempio numerico: $t_p$ = 19.6 ps con $C_L$ = 4 fF → [[ritardo-switch-level]] ([[Lez004-Richiami CMOS.pdf#page=17]])
18. FO4: definizione, $C_L = 4C_{go}$ → [[fo4]] ([[Lez004-Richiami CMOS.pdf#page=18]])
19. FO4 ≈ 7.1 ps, indipendente da $W_o$, parametro della tecnologia → [[fo4]] ([[Lez004-Richiami CMOS.pdf#page=19]])
20. Esempio a due stadi con interconnessioni: 24.7 ps e 19.6 ps → [[ritardo-switch-level]] ([[Lez004-Richiami CMOS.pdf#page=20]])
21. Simulazione: il secondo stadio è più lento (ingresso non ideale) → [[ritardo-di-propagazione]], [[tempi-di-salita-e-discesa]] ([[Lez004-Richiami CMOS.pdf#page=21]])
22. Tempi di salita e di discesa (10 %–90 %) → [[tempi-di-salita-e-discesa]] ([[Lez004-Richiami CMOS.pdf#page=22]])
23. Porte CMOS complesse: regole di sintesi per ispezione → [[porte-cmos-complesse]] ([[Lez004-Richiami CMOS.pdf#page=23]])
24. Esempio $Y = \overline{A+BCD}$ → [[porte-cmos-complesse]], [[sintesi-dimensionamento-porte-cmos]] ([[Lez004-Richiami CMOS.pdf#page=24]])
25. Dimensionamento porte complesse: pull-down ($R$, $R/2$) → [[dimensionamento-porte-complesse]] ([[Lez004-Richiami CMOS.pdf#page=25]])
26. Dimensionamento porte complesse: pull-up ($R/3$) → [[dimensionamento-porte-complesse]] ([[Lez004-Richiami CMOS.pdf#page=26]])
27. Da resistenze a larghezze ($W_o$, $2W_o$, $6W_o$) → [[dimensionamento-porte-complesse]] ([[Lez004-Richiami CMOS.pdf#page=27]])
28. Gate 1x, 2x, 4x → [[dimensionamento-porte-complesse]] ([[Lez004-Richiami CMOS.pdf#page=28]])
29. Full-adder: definizione, pesi, tabella di verità → [[full-adder]] ([[Lez004-Richiami CMOS.pdf#page=29]])
30. Funzioni $C_{out}$, $S$ e $S = \overline{C_{out}}(a+b+c)+abc$ → [[full-adder]] ([[Lez004-Richiami CMOS.pdf#page=30]])
31. Cella del riporto: schema originario e semplificazione → [[full-adder]] ([[Lez004-Richiami CMOS.pdf#page=31]])
32. Cella del riporto ottimizzata e dimensionamento → [[full-adder]], [[sintesi-dimensionamento-porte-cmos]] ([[Lez004-Richiami CMOS.pdf#page=32]])
33. Cella della somma: schema originario e semplificazione → [[full-adder]] ([[Lez004-Richiami CMOS.pdf#page=33]])
34. Cella della somma ottimizzata e dimensionamento → [[full-adder]], [[sintesi-dimensionamento-porte-cmos]] ([[Lez004-Richiami CMOS.pdf#page=34]])
35. Full-adder a porte: AOI + inverter → [[full-adder]] ([[Lez004-Richiami CMOS.pdf#page=35]])
36. Rappresentazione a blocchi semplificata → [[full-adder]] ([[Lez004-Richiami CMOS.pdf#page=36]])

Esercizi collegati: [[ritardo-switch-level]], [[sintesi-dimensionamento-porte-cmos]]

_Aggiornato: 2026-09-24 — aggiunta Lezione 3 (Lez003-MOS.pdf) con percorso di lettura_
_Aggiornato: 2026-09-24 — aggiunta Lezione 4 (Lez004-Richiami CMOS.pdf) con percorso di lettura_
