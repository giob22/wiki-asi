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

_Aggiornato: 2026-09-24 — aggiunta Lezione 3 (Lez003-MOS.pdf) con percorso di lettura_
