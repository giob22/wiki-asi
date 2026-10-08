# Lezioni — Architettura dei Sistemi Integrati

Elenco delle lezioni con gli argomenti del wiki, **nell'ordine in cui compaiono nei PDF**.
Regola: 1 PDF = 1 lezione, salvo diversa indicazione (lezioni con più PDF vengono unite su richiesta).
Ordine delle lezioni ricavato dalla data di creazione dei PDF.

---

## Lezione 1 — Introduzione al corso
**PDF:** [[Lez001-introduzione.pdf]] (pp. 1–63) · **Fonte:** [[introduzione-al-corso]]

### Percorso di lettura (file in ordine)

1. [[introduzione-al-corso]] § punti chiave 1–4 — pp. 1–5 (docente, testi, esame, esercitazioni)
2. [[sistemi-vlsi]] — pp. 6–12
3. [[storia-e-legge-di-moore]] — pp. 13–23 (e [[intel-4004]])
4. [[costi-dei-circuiti-integrati]] — pp. 24–27
5. [[fabbricazione-cmos]] — pp. 28–31, più la spiegazione del processo di fabbricazione dei MOSFET
6. [[costi-dei-circuiti-integrati]] § costi variabili — pp. 32–33, 36–37
7. [[resa-di-fabbricazione]] — pp. 34–35
8. [[tecniche-di-implementazione]] — pp. 38–39 (albero e tendenze)
9. [[fpga]] — pp. 40–43
10. [[asic-full-custom]] § ASIC e ASSP — pp. 44–45
11. [[idm-fabless-e-fonderie]] — pp. 46–47
12. [[system-on-chip-e-ip]] — pp. 48–52
13. [[asic-full-custom]] § full-custom — pp. 53–55
14. [[celle-standard]] — pp. 56–57
15. [[structured-asic]] — pp. 58–60
16. [[tecniche-di-implementazione]] § confronto — pp. 61–63

### Argomenti in ordine di PDF

1. Titolo, prof. Nicola Petra → [[introduzione-al-corso]] ([[Lez001-introduzione.pdf#page=1]])
2. Contatti → [[introduzione-al-corso]] ([[Lez001-introduzione.pdf#page=2]])
3. Materiale didattico: Weste–Harris, Rabaey → [[introduzione-al-corso]] ([[Lez001-introduzione.pdf#page=3]])
4. Esame orale, incluse le esercitazioni → [[introduzione-al-corso]] ([[Lez001-introduzione.pdf#page=4]])
5. Organizzazione: teoria + esercitazioni CAD, elaborato → [[introduzione-al-corso]] ([[Lez001-introduzione.pdf#page=5]])
6. Sezione «Problematiche progettuali per i sistemi integrati» → [[sistemi-vlsi]] ([[Lez001-introduzione.pdf#page=6]])
7. Cosa sono i sistemi VLSI → [[sistemi-vlsi]] ([[Lez001-introduzione.pdf#page=7]])
8. Applicazioni; ASIC → [[sistemi-vlsi]] ([[Lez001-introduzione.pdf#page=8]])
9. Fattori di sviluppo: tecnologia e applicazioni → [[sistemi-vlsi]] ([[Lez001-introduzione.pdf#page=9]])
10. Sistema elettronico su PCB: discreti e integrati → [[sistemi-vlsi]] ([[Lez001-introduzione.pdf#page=10]])
11. Circuito integrato: package e chip → [[sistemi-vlsi]] ([[Lez001-introduzione.pdf#page=11]])
12. Lingotto, wafer, chip → [[sistemi-vlsi]] ([[Lez001-introduzione.pdf#page=12]])
13. Gli inventori del circuito integrato → [[storia-e-legge-di-moore]] ([[Lez001-introduzione.pdf#page=13]])
14. Il circuito integrato di Kilby → [[storia-e-legge-di-moore]] ([[Lez001-introduzione.pdf#page=14]])
15. Primi circuiti integrati: ECL Motorola 1966 → [[storia-e-legge-di-moore]] ([[Lez001-introduzione.pdf#page=15]])
16. Legge di Moore (1965) → [[storia-e-legge-di-moore]] ([[Lez001-introduzione.pdf#page=16]])
17. Grafici della legge di Moore (originale, DRAM) → [[storia-e-legge-di-moore]] ([[Lez001-introduzione.pdf#page=17]])
18. Nodo tecnologico → [[storia-e-legge-di-moore]] ([[Lez001-introduzione.pdf#page=18]])
19. Nodi tecnologici: da µm a nm → [[storia-e-legge-di-moore]] ([[Lez001-introduzione.pdf#page=19]])
20. Nodi TSMC → [[storia-e-legge-di-moore]] ([[Lez001-introduzione.pdf#page=20]])
21. Vantaggi della riduzione delle dimensioni → [[storia-e-legge-di-moore]] ([[Lez001-introduzione.pdf#page=21]])
22. Intel 4004 contro Core 10ª generazione → [[storia-e-legge-di-moore]], [[intel-4004]] ([[Lez001-introduzione.pdf#page=22]])
23. Schema del 4004 → [[intel-4004]] ([[Lez001-introduzione.pdf#page=23]])
24. Tecniche di implementazione; COTS → [[costi-dei-circuiti-integrati]] ([[Lez001-introduzione.pdf#page=24]])
25. Perché realizzare sistemi VLSI → [[costi-dei-circuiti-integrati]] ([[Lez001-introduzione.pdf#page=25]])
26. Costi ricorrenti e non ricorrenti; $C_1 = C_F/N + C_V$ → [[costi-dei-circuiti-integrati]] ([[Lez001-introduzione.pdf#page=26]])
27. Costi fissi: progetto e maschere → [[costi-dei-circuiti-integrati]] ([[Lez001-introduzione.pdf#page=27]])
28. Maschere nel processo CMOS; layout → [[fabbricazione-cmos]] ([[Lez001-introduzione.pdf#page=28]])
29. Circuito CMOS: vista in sezione → [[fabbricazione-cmos]] ([[Lez001-introduzione.pdf#page=29]])
30. Circuito CMOS: vista in prospettiva → [[fabbricazione-cmos]] ([[Lez001-introduzione.pdf#page=30]])
31. Circuito CMOS: layout → [[fabbricazione-cmos]] ([[Lez001-introduzione.pdf#page=31]])
32. Costi variabili: processo, package, test → [[costi-dei-circuiti-integrati]] ([[Lez001-introduzione.pdf#page=32]])
33. Costo di processo, $n_C$ → [[costi-dei-circuiti-integrati]] ([[Lez001-introduzione.pdf#page=33]])
34. Resa e difetti → [[resa-di-fabbricazione]] ([[Lez001-introduzione.pdf#page=34]])
35. $Y_W \approx e^{-AD}$ → [[resa-di-fabbricazione]] ([[Lez001-introduzione.pdf#page=35]])
36. $C_{processo} \approx C_{wafer}(A/A_W)e^{AD}$ → [[costi-dei-circuiti-integrati]] ([[Lez001-introduzione.pdf#page=36]])
37. Ricapitolazione dei costi → [[costi-dei-circuiti-integrati]] ([[Lez001-introduzione.pdf#page=37]])
38. Sezione «Tecniche di implementazione» → [[tecniche-di-implementazione]] ([[Lez001-introduzione.pdf#page=38]])
39. Albero delle tecniche e tendenze → [[tecniche-di-implementazione]] ([[Lez001-introduzione.pdf#page=39]])
40. Sezione FPGA → [[fpga]] ([[Lez001-introduzione.pdf#page=40]])
41. FPGA: definizione, Virtex-II Pro → [[fpga]] ([[Lez001-introduzione.pdf#page=41]])
42. FPGA: programmazione → [[fpga]] ([[Lez001-introduzione.pdf#page=42]])
43. FPGA: pregi e difetti → [[fpga]] ([[Lez001-introduzione.pdf#page=43]])
44. Sezione ASIC custom → [[asic-full-custom]] ([[Lez001-introduzione.pdf#page=44]])
45. ASIC, ASSP → [[asic-full-custom]] ([[Lez001-introduzione.pdf#page=45]])
46. IDM e fabless → [[idm-fabless-e-fonderie]] ([[Lez001-introduzione.pdf#page=46]])
47. Fonderie di silicio, modello ibrido → [[idm-fabless-e-fonderie]] ([[Lez001-introduzione.pdf#page=47]])
48. SoC e IP → [[system-on-chip-e-ip]] ([[Lez001-introduzione.pdf#page=48]])
49. Soft IP e hard IP → [[system-on-chip-e-ip]] ([[Lez001-introduzione.pdf#page=49]])
50. Esempio di IP: baseband processor → [[system-on-chip-e-ip]] ([[Lez001-introduzione.pdf#page=50]])
51. Esempio di IP: die → [[system-on-chip-e-ip]] ([[Lez001-introduzione.pdf#page=51]])
52. Hardware-software co-design → [[system-on-chip-e-ip]] ([[Lez001-introduzione.pdf#page=52]])
53. Sezione full-custom e cell-based → [[asic-full-custom]] ([[Lez001-introduzione.pdf#page=53]])
54. Full-custom → [[asic-full-custom]] ([[Lez001-introduzione.pdf#page=54]])
55. Approccio custom: Intel 4004 → [[asic-full-custom]], [[intel-4004]] ([[Lez001-introduzione.pdf#page=55]])
56. Cell-based: celle standard → [[celle-standard]] ([[Lez001-introduzione.pdf#page=56]])
57. Organizzazione a righe delle celle standard → [[celle-standard]] ([[Lez001-introduzione.pdf#page=57]])
58. Sezione ASIC semicustom → [[structured-asic]] ([[Lez001-introduzione.pdf#page=58]])
59. Semicustom: idea, master wafer → [[structured-asic]] ([[Lez001-introduzione.pdf#page=59]])
60. Structured ASIC: personalizzazione con pochi metal → [[structured-asic]] ([[Lez001-introduzione.pdf#page=60]])
61. Confronto delle tecniche → [[tecniche-di-implementazione]] ([[Lez001-introduzione.pdf#page=61]])
62. Costo e volume di produzione → [[tecniche-di-implementazione]] ([[Lez001-introduzione.pdf#page=62]])
63. Tabella di confronto → [[tecniche-di-implementazione]] ([[Lez001-introduzione.pdf#page=63]])

---

## Lezione 2 — Tecniche di progetto dei sistemi VLSI
**PDF:** [[Lez002-TecnicheDiProgetto.pdf]] (pp. 1–63) · **Fonte:** [[tecniche-di-progetto-vlsi]]

### Percorso di lettura (file in ordine)

1. [[livelli-di-astrazione]] — pp. 2–12
2. [[flussi-top-down-bottom-up]] — pp. 13–17
3. [[progettazione-gerarchica]] — pp. 18–19
4. [[celle-standard]] § organizzazione del layout — pp. 20–21
5. [[flusso-di-progetto-semicustom]] — pp. 22–24
6. [[wireload-model]] — pp. 25–27
7. [[flusso-di-progetto-semicustom]] § sintesi fisica — p. 28
8. [[floorplanning]] — pp. 29–31
9. [[celle-standard]] § caratterizzazione (NAND3) — pp. 32–34
10. [[piazzamento-celle-standard]] — pp. 35–42
11. [[channel-routing-left-edge]] — pp. 43–59
12. [[routing-left-edge-e-maze]] — esercizio sull'esempio delle slide
13. [[maze-routing]] — pp. 60–63
14. [[esempio-guidato-dal-codice-al-chip]] — 🧩 ripasso: tutto il flusso su un solo circuito, con l'animazione «Dal codice al chip»

### Argomenti in ordine di PDF

1. Titolo → [[tecniche-di-progetto-vlsi]] ([[Lez002-TecnicheDiProgetto.pdf#page=1]])
2. Complessità, time to market, capisaldi → [[livelli-di-astrazione]] ([[Lez002-TecnicheDiProgetto.pdf#page=2]])
3. Livelli di astrazione → [[livelli-di-astrazione]] ([[Lez002-TecnicheDiProgetto.pdf#page=3]])
4. Specifiche → [[livelli-di-astrazione]] ([[Lez002-TecnicheDiProgetto.pdf#page=4]])
5. Descrizione comportamentale → [[livelli-di-astrazione]] ([[Lez002-TecnicheDiProgetto.pdf#page=5]])
6. Descrizione RTL → [[livelli-di-astrazione]] ([[Lez002-TecnicheDiProgetto.pdf#page=6]])
7. Microcontrollore a livello RTL → [[livelli-di-astrazione]] ([[Lez002-TecnicheDiProgetto.pdf#page=7]])
8. Livello gate: libreria, netlist → [[livelli-di-astrazione]] ([[Lez002-TecnicheDiProgetto.pdf#page=8]])
9. Sintesi automatica → [[livelli-di-astrazione]] ([[Lez002-TecnicheDiProgetto.pdf#page=9]])
10. Livello transistor → [[livelli-di-astrazione]] ([[Lez002-TecnicheDiProgetto.pdf#page=10]])
11. Livello layout → [[livelli-di-astrazione]], [[fabbricazione-cmos]] ([[Lez002-TecnicheDiProgetto.pdf#page=11]])
12. Piazzamento e collegamento automatico → [[livelli-di-astrazione]] ([[Lez002-TecnicheDiProgetto.pdf#page=12]])
13. Sezione flussi top-down e bottom-up → [[flussi-top-down-bottom-up]] ([[Lez002-TecnicheDiProgetto.pdf#page=13]])
14. Top-down non basta → [[flussi-top-down-bottom-up]] ([[Lez002-TecnicheDiProgetto.pdf#page=14]])
15. Bottom-up: layout → [[flussi-top-down-bottom-up]] ([[Lez002-TecnicheDiProgetto.pdf#page=15]])
16. Bottom-up: gate → [[flussi-top-down-bottom-up]] ([[Lez002-TecnicheDiProgetto.pdf#page=16]])
17. Bottom-up: RTL → [[flussi-top-down-bottom-up]] ([[Lez002-TecnicheDiProgetto.pdf#page=17]])
18. Progettazione gerarchica → [[progettazione-gerarchica]] ([[Lez002-TecnicheDiProgetto.pdf#page=18]])
19. Esempio gerarchico: ALU → [[progettazione-gerarchica]] ([[Lez002-TecnicheDiProgetto.pdf#page=19]])
20. Cell-based ASIC → [[celle-standard]] ([[Lez002-TecnicheDiProgetto.pdf#page=20]])
21. Organizzazione a righe → [[celle-standard]] ([[Lez002-TecnicheDiProgetto.pdf#page=21]])
22. Flusso semicustom: front-end → [[flusso-di-progetto-semicustom]] ([[Lez002-TecnicheDiProgetto.pdf#page=22]])
23. Flusso semicustom: back-end → [[flusso-di-progetto-semicustom]] ([[Lez002-TecnicheDiProgetto.pdf#page=23]])
24. Chiusura del timing → [[flusso-di-progetto-semicustom]] ([[Lez002-TecnicheDiProgetto.pdf#page=24]])
25. Wireload model: idea → [[wireload-model]] ([[Lez002-TecnicheDiProgetto.pdf#page=25]])
26. Tabella del wireload → [[wireload-model]] ([[Lez002-TecnicheDiProgetto.pdf#page=26]])
27. Limiti del wireload model → [[wireload-model]] ([[Lez002-TecnicheDiProgetto.pdf#page=27]])
28. Sintesi fisica, in-place optimization → [[flusso-di-progetto-semicustom]] ([[Lez002-TecnicheDiProgetto.pdf#page=28]])
29. Sezione floorplanning → [[floorplanning]] ([[Lez002-TecnicheDiProgetto.pdf#page=29]])
30. Floorplanning → [[floorplanning]] ([[Lez002-TecnicheDiProgetto.pdf#page=30]])
31. Chip planning → [[floorplanning]] ([[Lez002-TecnicheDiProgetto.pdf#page=31]])
32. Sezione piazzamento e collegamento → [[piazzamento-celle-standard]] ([[Lez002-TecnicheDiProgetto.pdf#page=32]])
33. Cosa si conosce di una cella → [[celle-standard]] ([[Lez002-TecnicheDiProgetto.pdf#page=33]])
34. Esempio: NAND3 ST e tabella dei ritardi → [[celle-standard]] ([[Lez002-TecnicheDiProgetto.pdf#page=34]])
35. Due livelli di metal → [[piazzamento-celle-standard]] ([[Lez002-TecnicheDiProgetto.pdf#page=35]])
36. Routing con due livelli → [[piazzamento-celle-standard]] ([[Lez002-TecnicheDiProgetto.pdf#page=36]])
37. Layout a due livelli: utilizzo scadente → [[piazzamento-celle-standard]] ([[Lez002-TecnicheDiProgetto.pdf#page=37]])
38. Più livelli di metal → [[piazzamento-celle-standard]] ([[Lez002-TecnicheDiProgetto.pdf#page=38]])
39. Righe ribaltate, routing sopra le celle → [[piazzamento-celle-standard]] ([[Lez002-TecnicheDiProgetto.pdf#page=39]])
40. Routing con metal3/metal4 → [[piazzamento-celle-standard]] ([[Lez002-TecnicheDiProgetto.pdf#page=40]])
41. Sette livelli di metal, utilizzo > 90 % → [[piazzamento-celle-standard]] ([[Lez002-TecnicheDiProgetto.pdf#page=41]])
42. Alimentazioni: power stripes → [[piazzamento-celle-standard]] ([[Lez002-TecnicheDiProgetto.pdf#page=42]])
43. Routing: caso con due layer → [[channel-routing-left-edge]] ([[Lez002-TecnicheDiProgetto.pdf#page=43]])
44. Channel routing: tracce, regole di progetto → [[channel-routing-left-edge]] ([[Lez002-TecnicheDiProgetto.pdf#page=44]])
45. Channel routing su due layer → [[channel-routing-left-edge]] ([[Lez002-TecnicheDiProgetto.pdf#page=45]])
46. Left-edge: altezza minima, il problema → [[channel-routing-left-edge]], [[routing-left-edge-e-maze]] ([[Lez002-TecnicheDiProgetto.pdf#page=46]])
47. Numerazione delle colonne → [[routing-left-edge-e-maze]] ([[Lez002-TecnicheDiProgetto.pdf#page=47]])
48. Grafi → [[channel-routing-left-edge]] ([[Lez002-TecnicheDiProgetto.pdf#page=48]])
49. VCG: colonna 2 → [[routing-left-edge-e-maze]] ([[Lez002-TecnicheDiProgetto.pdf#page=49]])
50. VCG: colonna 3 → [[routing-left-edge-e-maze]] ([[Lez002-TecnicheDiProgetto.pdf#page=50]])
51. VCG: colonna 4 → [[routing-left-edge-e-maze]] ([[Lez002-TecnicheDiProgetto.pdf#page=51]])
52. Passo 1: VCG completo → [[channel-routing-left-edge]], [[routing-left-edge-e-maze]] ([[Lez002-TecnicheDiProgetto.pdf#page=52]])
53. Passo 2: candidate N1, N4, N10 → [[routing-left-edge-e-maze]] ([[Lez002-TecnicheDiProgetto.pdf#page=53]])
54. Traccia 1: N1, N10 → [[routing-left-edge-e-maze]] ([[Lez002-TecnicheDiProgetto.pdf#page=54]])
55. Traccia 2: N4 → [[routing-left-edge-e-maze]] ([[Lez002-TecnicheDiProgetto.pdf#page=55]])
56. Traccia 3: N5, N7 → [[routing-left-edge-e-maze]] ([[Lez002-TecnicheDiProgetto.pdf#page=56]])
57. Risultato: 5 tracce → [[routing-left-edge-e-maze]] ([[Lez002-TecnicheDiProgetto.pdf#page=57]])
58. Dogleg: il problema dei cicli → [[channel-routing-left-edge]] ([[Lez002-TecnicheDiProgetto.pdf#page=58]])
59. Dogleg: la soluzione → [[channel-routing-left-edge]] ([[Lez002-TecnicheDiProgetto.pdf#page=59]])
60. Routing multi-layer → [[maze-routing]] ([[Lez002-TecnicheDiProgetto.pdf#page=60]])
61. Area routing: algoritmo di Lee → [[maze-routing]] ([[Lez002-TecnicheDiProgetto.pdf#page=61]])
62. Maze routing: propagazione e ri-tracciamento → [[maze-routing]] ([[Lez002-TecnicheDiProgetto.pdf#page=62]])
63. Ordine delle net → [[maze-routing]] ([[Lez002-TecnicheDiProgetto.pdf#page=63]])

Esercizi collegati: [[routing-left-edge-e-maze]]

---

## Lezione 3 — Caratteristiche e modelli per il transistore MOS
**PDF:** [[Lez003-MOS.pdf]] (pp. 1–57) · **Fonte:** [[caratteristiche-modelli-mos]]

> Numerazione dal nome del file («Lez003»).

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
6. Stima a corrente costante: $I_P\approx B_P(V_{DD}-|V_{TP}|)^{\alpha_P}$, $\Delta T = C\Delta V/I_p$ → [[ritardo-di-propagazione]] ([[Lez004-Richiami CMOS.pdf#page=6]])
7. Formule di $t_{pLH}$ e $t_{pHL}$ a corrente costante → [[ritardo-di-propagazione]] ([[Lez004-Richiami CMOS.pdf#page=7]])
8. Modello switch-level: MOS = resistenza + interruttore → [[modello-switch-level]] ([[Lez004-Richiami CMOS.pdf#page=8]])
9. Transitorio RC e $t_{pLH} = R_PC\ln2 = 0.69R_PC$ → [[modello-switch-level]] ([[Lez004-Richiami CMOS.pdf#page=9]])
10. $R_P$, $R_N = V_{DD}/(1.4\,I_{sat})$; $R\propto1/(W/L)$ → [[modello-switch-level]] ([[Lez004-Richiami CMOS.pdf#page=10]])
11. Conclusione: MOS assimilati a resistenze $\propto(W/L)^{-1}$ → [[modello-switch-level]] ([[Lez004-Richiami CMOS.pdf#page=11]])
12. Invertitore simmetrico: $R_P\approx R_N$ ⇔ $(W/L)_P\approx2(W/L)_N$ → [[invertitore-cmos]] ([[Lez004-Richiami CMOS.pdf#page=12]])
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

---

## Lezione 5 — Sistemi combinatori: electrical & logical effort
**PDF:** [[Lez005-effort.pdf]] (pp. 1–40, slide) + [[lezione5_appunti_a_mano.pdf]] (pp. 1–2, appunti a mano) · **Fonti:** [[electrical-logical-effort]], [[appunti-lezione-5]]

> Due PDF per la stessa lezione: le slide del docente e gli appunti presi a mano. Nelle pagine wiki le informazioni sono unite e ogni affermazione rimanda al PDF da cui viene. Prerequisito: Lezione 4 ([[modello-switch-level]], [[capacita-di-carico]], [[fo4]], [[dimensionamento-porte-complesse]], [[full-adder]]).

### Percorso di lettura (file in ordine)

Per capire tutta la lezione, leggi questi file in quest'ordine. Seguono l'ordine delle slide; gli appunti sono integrati nelle stesse pagine.

1. [[electrical-effort]] — slide pp. 2–5; appunti p.1 (modello resistivo, $t_{p0}$, sizing)
2. [[logical-effort]] — pp. 6–8 (definizione, tabella, indipendenza dal sizing, schemi delle porte); appunti p.1–2
3. [[ritardo-su-un-cammino]] — esempi pp. 9–12 (e limiti del modello); appunti: catena ×1/×2/×4
4. [[logical-effort]] § cella carry e cella sum — pp. 13–14 (vedi anche [[full-adder]] § logical effort)
5. [[ritardo-su-un-cammino]] § cammino di p.15
6. [[dimensionamento-ottimo]] § definizione del problema — pp. 16–17
7. [[effort-complessivo]] — pp. 18–22
8. [[dimensionamento-ottimo]] § derivazioni e ottimo — pp. 23–26; appunti p.2
9. [[addizionatore-ripple-carry]] — pp. 27–32
10. [[cammini-con-diramazioni]] — pp. 33–40
11. [[logical-effort-cammini]] — esercizi (10 casi, compreso il «possibile esercizio all'intercorso» degli appunti)

Riepilogo finale: [[electrical-logical-effort]] e [[appunti-lezione-5]] (punti chiave, refusi, domande da esame).

### Argomenti in ordine di PDF — slide

1. Titolo: sistemi combinatori, electrical & logical effort → [[electrical-logical-effort]] ([[Lez005-effort.pdf#page=1]])
2. Scopo della tecnica: ritardo di un cammino e dimensionamento ottimo → [[electrical-effort]] ([[Lez005-effort.pdf#page=2]])
3. Invertitore minimo, $C_{go} = 3C'_{ox}W_oL$, $t_p = h\,t_{p0}$ → [[electrical-effort]] ([[Lez005-effort.pdf#page=3]])
4. $h$ e $t_{p0}$; $t_{p0}$ parametro della tecnologia, $t_{p0} = FO4/4$ → [[electrical-effort]] ([[Lez005-effort.pdf#page=4]])
5. Sizing $x$: $t_{p0}$ invariato, $h$ cala → [[electrical-effort]] ([[Lez005-effort.pdf#page=5]])
6. NAND2 con $R_{eq} = R_o$: $C_{g,nand} = (4/3)C_{go}$ → [[logical-effort]] ([[Lez005-effort.pdf#page=6]])
7. $t_p = t_{p0}gh$; definizione di logical effort → [[logical-effort]] ([[Lez005-effort.pdf#page=7]])
8. Tabella dei logical effort (INV, NAND2/3, NOR2/3) → [[logical-effort]] ([[Lez005-effort.pdf#page=8]])
9. Esempio 1: NAND2 1x → INV 3x → [[ritardo-su-un-cammino]], [[logical-effort-cammini]] ([[Lez005-effort.pdf#page=9]])
10. Esempio 2: NAND2 1x → NAND3 3x → [[ritardo-su-un-cammino]], [[logical-effort-cammini]] ([[Lez005-effort.pdf#page=10]])
11. Limiti: ingressi non istantanei, capacità parassite interne → [[ritardo-su-un-cammino]] ([[Lez005-effort.pdf#page=11]])
12. Capacità di diffusione interne (NAND3) → [[ritardo-su-un-cammino]] ([[Lez005-effort.pdf#page=12]])
13. Logical effort della cella carry ($g_C = 2$, C privilegiato) → [[logical-effort]], [[full-adder]] ([[Lez005-effort.pdf#page=13]])
14. Logical effort della cella sum → [[logical-effort]], [[full-adder]] ([[Lez005-effort.pdf#page=14]])
15. Ritardo su un cammino: $9.33\,t_{p0}$ → [[ritardo-su-un-cammino]] ([[Lez005-effort.pdf#page=15]])
16. Dimensionamento ottimo: il problema ($X_2$, $X_3$, $X_4$) → [[dimensionamento-ottimo]] ([[Lez005-effort.pdf#page=16]])
17. Somma degli effort in funzione dei sizing → [[dimensionamento-ottimo]] ([[Lez005-effort.pdf#page=17]])
18. Logical effort complessivo $G$ (definizione) → [[effort-complessivo]] ([[Lez005-effort.pdf#page=18]])
19. $G = 25/9$, indipendente dal dimensionamento → [[effort-complessivo]] ([[Lez005-effort.pdf#page=19]])
20. Electrical effort complessivo $H$ (definizione) → [[effort-complessivo]] ([[Lez005-effort.pdf#page=20]])
21. $H = 5 = C_{out}/C_{in}$, indipendente dal dimensionamento → [[effort-complessivo]] ([[Lez005-effort.pdf#page=21]])
22. Effort complessivo $F = GH = 125/9$ → [[effort-complessivo]] ([[Lez005-effort.pdf#page=22]])
23. Minimizzare una somma a prodotto costante → [[dimensionamento-ottimo]] ([[Lez005-effort.pdf#page=23]])
24. Derivazione per $n = 3$: termini uguali → [[dimensionamento-ottimo]] ([[Lez005-effort.pdf#page=24]])
25. $f_i = F^{1/4} = 1.93$, $T_p = 7.72\,t_{p0}$ → [[dimensionamento-ottimo]] ([[Lez005-effort.pdf#page=25]])
26. Sizing ottimi $X_2$, $X_3$, $X_4$ → [[dimensionamento-ottimo]] ([[Lez005-effort.pdf#page=26]])
27. Addizionatore a propagazione del riporto: somma binaria → [[addizionatore-ripple-carry]] ([[Lez005-effort.pdf#page=27]])
28. $n$ full-adder in cascata; struttura interna → [[addizionatore-ripple-carry]] ([[Lez005-effort.pdf#page=28]])
29. Ritardo = $n$ volte il ritardo $c	o C_{out}$ → [[addizionatore-ripple-carry]] ([[Lez005-effort.pdf#page=29]])
30. Cella carry con $X_c$ e invertitore con $X_i$ → [[addizionatore-ripple-carry]] ([[Lez005-effort.pdf#page=30]])
31. $H = 1$, $G = 2$, $F = 2$, $T_{min} = 2\sqrt2\,t_{p0}$ → [[addizionatore-ripple-carry]] ([[Lez005-effort.pdf#page=31]])
32. $X_i = \sqrt2\,X_c$ → [[addizionatore-ripple-carry]] ([[Lez005-effort.pdf#page=32]])
33. $H = C_{out}/C_{in}$ non vale con diramazioni o fili → [[cammini-con-diramazioni]], [[effort-complessivo]] ([[Lez005-effort.pdf#page=33]])
34. Capacità di interconnessione $3C_{go}$ e $2C_{go}$ → [[cammini-con-diramazioni]] ([[Lez005-effort.pdf#page=34]])
35. $H 
eq 5$ con i fili → [[cammini-con-diramazioni]] ([[Lez005-effort.pdf#page=35]])
36. Funzione da minimizzare numericamente → [[cammini-con-diramazioni]] ([[Lez005-effort.pdf#page=36]])
37. Soluzione con `fminsearch` → [[cammini-con-diramazioni]] ([[Lez005-effort.pdf#page=37]])
38. Caso generale: reconvergent fanout → [[cammini-con-diramazioni]] ([[Lez005-effort.pdf#page=38]])
39. Effort dei rami e $\max(f_2, f_3)$ → [[cammini-con-diramazioni]] ([[Lez005-effort.pdf#page=39]])
40. Ottimo numerico, $d_{opt} = 16.45$ → [[cammini-con-diramazioni]] ([[Lez005-effort.pdf#page=40]])

### Argomenti in ordine di PDF — appunti a mano

- p.1 — percorso critico $C_{in}	o C_{out}$ del full-adder → [[logical-effort]], [[addizionatore-ripple-carry]] ([[lezione5_appunti_a_mano.pdf#page=1]])
- p.1 — invertitore equivalente, NAND, NOR2 con larghezze e $g$ → [[logical-effort]] ([[lezione5_appunti_a_mano.pdf#page=1]])
- p.1 — porta di riferimento, modello resistivo, $R = V_{DD}/(1.4I_{sat})$ → [[electrical-effort]] ([[lezione5_appunti_a_mano.pdf#page=1]])
- p.1 — $t_{p0} = 0.69R_oC_{go}$, $C_{go} = 3C'_{ox}W_oL_o$, sizing di carico e driver → [[electrical-effort]] ([[lezione5_appunti_a_mano.pdf#page=1]])
- p.1 — catena ×1, ×2, ×4 ($t_{p0}$ = 1 ps) e cosa si trascura → [[ritardo-su-un-cammino]], [[logical-effort-cammini]] ([[lezione5_appunti_a_mano.pdf#page=1]])
- p.1 — NAND2: $t_p/t_{p0} = h\cdot g$ → [[logical-effort]] ([[lezione5_appunti_a_mano.pdf#page=1]])
- p.2 — porta $\overline{ABC+DE}$, $g_A = 7/3$, $g_D = 2$, blocco 3x → [[logical-effort]] ([[lezione5_appunti_a_mano.pdf#page=2]])
- p.2 — $g$ caratteristica del segnale; A in evidenza → [[logical-effort]] ([[lezione5_appunti_a_mano.pdf#page=2]])
- p.2 — cammino «da intercorso» su $20C_{go}$ → [[ritardo-su-un-cammino]], [[logical-effort-cammini]] ([[lezione5_appunti_a_mano.pdf#page=2]])
- p.2 — produttoria delle $h$; minimizzazione della somma → [[effort-complessivo]], [[dimensionamento-ottimo]] ([[lezione5_appunti_a_mano.pdf#page=2]])

Esercizi collegati: [[logical-effort-cammini]]

---

## Lezione 6 — Latch e registri
**PDF:** [[Lez006-latch-registri.pdf]] (pp. 1–44) · **Fonte:** [[latch-e-registri]]

> Le pp. 2–6 sono appunti a mano inseriti nel PDF (✍️); da p.7 pagina PDF = slide + 5. Annotazioni a mano anche a pp. 22, 23, 44.

### Percorso di lettura (file in ordine)

Per capire tutta la lezione, leggi questi file in quest'ordine. Seguono l'ordine delle slide; gli appunti a mano sono integrati nelle stesse pagine.

1. [[latch-e-flip-flop]] — pp. 7–10 (appunti p.2)
2. [[latch-statico]] — p. 11 (appunti p.3: latch dinamico e retroazione)
3. [[bistabile-e-metastabilita]] — appunti p.3 (prerequisito per capire il latch statico e la metastabilità)
4. [[flip-flop-master-slave]] § definizione — pp. 12–13 (appunti p.2)
5. [[parametri-di-timing-flip-flop]] — pp. 14–16 (appunti p.3)
6. [[flip-flop-master-slave]] § derivazioni — pp. 17–21 (appunti p.4)
7. [[reset-sincrono-e-asincrono]] — pp. 22–24
8. [[caricamento-condizionale]] — pp. 25–26
9. [[clock-overlap]] — pp. 27–28 (appunti p.4)
10. [[latch-sram]] — pp. 29–33 e p. 38 (appunti p.5)
11. [[latch-sris]] — pp. 34–37 (appunti p.5)
12. [[registro-sense-amplifier]] — pp. 39–42 (appunti p.6)
13. [[latch-impulsati]] — pp. 43–44

Riepilogo finale: [[latch-e-registri]].

### Argomenti in ordine di PDF

1. Titolo: latch e registri → [[latch-e-registri]] ([[Lez006-latch-registri.pdf#page=1]])
2. ✍️ Appunti: obiettivo, REG–COMB–REG, flip-flop edge-triggered vs D-latch, approccio master-slave → [[latch-e-flip-flop]], [[flip-flop-master-slave]] ([[Lez006-latch-registri.pdf#page=2]])
3. ✍️ Appunti: 3 metriche e metastabilità; latch dinamico; bistabile; latch con retroazione tagliata → [[parametri-di-timing-flip-flop]], [[latch-statico]], [[bistabile-e-metastabilita]] ([[Lez006-latch-registri.pdf#page=3]])
4. ✍️ Appunti: flip-flop a TG, percorsi di $t_s$/$t_q$, $t_h=0$, $t_q>t_h$, overlap, TSPC → [[flip-flop-master-slave]], [[clock-overlap]] ([[Lez006-latch-registri.pdf#page=4]])
5. ✍️ Appunti: latch SRAM a rapporto, duale, SRIS → [[latch-sram]], [[latch-sris]] ([[Lez006-latch-registri.pdf#page=5]])
6. ✍️ Appunti: «strong arm», foto della lavagna → [[registro-sense-amplifier]] ([[Lez006-latch-registri.pdf#page=6]])
7. D-latch: sensibile al livello, trasparenza e memorizzazione (slide 2) → [[latch-e-flip-flop]] ([[Lez006-latch-registri.pdf#page=7]])
8. D-latch: diagramma temporale (slide 3) → [[latch-e-flip-flop]] ([[Lez006-latch-registri.pdf#page=8]])
9. Flip-flop: sensibile al fronte, mai trasparente (slide 4) → [[latch-e-flip-flop]] ([[Lez006-latch-registri.pdf#page=9]])
10. Flip-flop: diagramma temporale (slide 5) → [[latch-e-flip-flop]] ([[Lez006-latch-registri.pdf#page=10]])
11. Latch statico a porte di trasmissione, due configurazioni (slide 6) → [[latch-statico]] ([[Lez006-latch-registri.pdf#page=11]])
12. Flip-flop master-slave (slide 7) → [[flip-flop-master-slave]] ([[Lez006-latch-registri.pdf#page=12]])
13. Master-slave a transistori (slide 8) → [[flip-flop-master-slave]] ([[Lez006-latch-registri.pdf#page=13]])
14. Tempo di setup (slide 9) → [[parametri-di-timing-flip-flop]] ([[Lez006-latch-registri.pdf#page=14]])
15. Tempo di hold (slide 10) → [[parametri-di-timing-flip-flop]] ([[Lez006-latch-registri.pdf#page=15]])
16. Ritardo clock-to-q, riepilogo (slide 11) → [[parametri-di-timing-flip-flop]] ([[Lez006-latch-registri.pdf#page=16]])
17. Stima dei parametri: ipotesi $t_i$, $t_m$ (slide 12) → [[flip-flop-master-slave]] ([[Lez006-latch-registri.pdf#page=17]])
18. Setup del master-slave: $t_s = 3t_i+t_m$ (slide 13) → [[flip-flop-master-slave]] ([[Lez006-latch-registri.pdf#page=18]])
19. Clock-to-q: $t_q = t_i+t_m$ (slide 14) → [[flip-flop-master-slave]] ([[Lez006-latch-registri.pdf#page=19]])
20. Hold: $t_h = 0$ (slide 15) → [[flip-flop-master-slave]] ([[Lez006-latch-registri.pdf#page=20]])
21. Riepilogo timing, $t_s+t_q$, $t_q>t_h$ (slide 16) → [[flip-flop-master-slave]], [[parametri-di-timing-flip-flop]] ([[Lez006-latch-registri.pdf#page=21]])
22. Reset sincrono e asincrono; mux (slide 17, ✍️ annotazione) → [[reset-sincrono-e-asincrono]] ([[Lez006-latch-registri.pdf#page=22]])
23. Reset asincrono: nodi interni (slide 18, ✍️ annotazioni) → [[reset-sincrono-e-asincrono]] ([[Lez006-latch-registri.pdf#page=23]])
24. Reset asincrono con NOR (slide 19) → [[reset-sincrono-e-asincrono]] ([[Lez006-latch-registri.pdf#page=24]])
25. Caricamento condizionale: clock gating (slide 20) → [[caricamento-condizionale]] ([[Lez006-latch-registri.pdf#page=25]])
26. Caricamento condizionale: mux (slide 21) → [[caricamento-condizionale]] ([[Lez006-latch-registri.pdf#page=26]])
27. Clock overlap (slide 22) → [[clock-overlap]] ([[Lez006-latch-registri.pdf#page=27]])
28. Registri avanzati: limiti e alternative (slide 23) → [[clock-overlap]] ([[Lez006-latch-registri.pdf#page=28]])
29. SRAM-latch (slide 24) → [[latch-sram]] ([[Lez006-latch-registri.pdf#page=29]])
30. SRAM-latch: dimensionamento a rapporto (slide 25) → [[latch-sram]] ([[Lez006-latch-registri.pdf#page=30]])
31. SRAM-latch single-transistor-clocked (slide 26) → [[latch-sram]], [[bistabile-e-metastabilita]] ([[Lez006-latch-registri.pdf#page=31]])
32. SRAM-latch duale (slide 27) → [[latch-sram]] ([[Lez006-latch-registri.pdf#page=32]])
33. Registro SRAM-based, TSPC (slide 28) → [[latch-sram]] ([[Lez006-latch-registri.pdf#page=33]])
34. Latch SRIS (slide 29) → [[latch-sris]] ([[Lez006-latch-registri.pdf#page=34]])
35. SRIS: trasparenza (slide 30) → [[latch-sris]] ([[Lez006-latch-registri.pdf#page=35]])
36. SRIS: memorizzazione (slide 31) → [[latch-sris]] ([[Lez006-latch-registri.pdf#page=36]])
37. Registro SRIS (slide 32) → [[latch-sris]] ([[Lez006-latch-registri.pdf#page=37]])
38. Latch e registri con logica embedded (slide 33) → [[latch-sram]] ([[Lez006-latch-registri.pdf#page=38]])
39. Registro di tipo sense-amplifier (slide 34) → [[registro-sense-amplifier]] ([[Lez006-latch-registri.pdf#page=39]])
40. Sense-amplifier: precarica (slide 35) → [[registro-sense-amplifier]] ([[Lez006-latch-registri.pdf#page=40]])
41. Sense-amplifier: valutazione (slide 36) → [[registro-sense-amplifier]] ([[Lez006-latch-registri.pdf#page=41]])
42. Sense-amplifier: proprietà (slide 37) → [[registro-sense-amplifier]] ([[Lez006-latch-registri.pdf#page=42]])
43. Latch impulsati (slide 38) → [[latch-impulsati]] ([[Lez006-latch-registri.pdf#page=43]])
44. SRAM-latch pulsati (slide 39, ✍️ annotazioni) → [[latch-impulsati]] ([[Lez006-latch-registri.pdf#page=44]])

## Lezione 7 — Verilog (parte 1)
**PDF:** [[Lez007_Verilog01.pdf]] (pp. 1–59) · **Fonte:** [[verilog-parte-1]]

> Le slide non sono numerate: si usa il numero di pagina del PDF. Le pp. 2 e 13 sono appunti a mano (✍️); altre annotazioni a mano sono sopra le slide. Gli appunti possono contenere errori: nel wiki sono confrontati con le slide.

### Percorso di lettura (file in ordine)

1. [[verilog]] — pp. 2–4 (appunti p.2: schema RTL)
2. [[struttura-progetto-verilog]] — pp. 5–9
3. [[modulo-verilog]] — pp. 10–22 (appunti p.13)
4. [[tipi-di-dato-verilog]] — pp. 23–38
5. [[module-items-verilog]] — pp. 39–47
6. [[numeri-e-operatori-verilog]] — pp. 48–59
7. [[eda-playground]] — appunti p.2, foto p.59
8. [[verilog-modulo-e-testbench]] — esercizi: dichiarare il blocco aritmetico, la demo LU con testbench, numeri e stringhe

Collegamenti con le lezioni precedenti: lo schema dell'esempio è il blocco Aritm di [[progettazione-gerarchica]] (Lez002 p.19); l'RTL è il livello di [[livelli-di-astrazione]].

### Argomenti in ordine di PDF

1. Titolo: Verilog → [[verilog-parte-1]] ([[Lez007_Verilog01.pdf#page=1]])
2. ✍️ Appunti: descrivere il circuito dal punto di vista funzionale; schema RTL COMB + REGISTRI; f.d.t. ingresso-uscita; EDA Playground → [[verilog]], [[eda-playground]] ([[Lez007_Verilog01.pdf#page=2]])
3. Storia di Verilog (✍️ annotazioni: da linguaggio per report a progettazione; niente classi; si studia Verilog) → [[verilog]] ([[Lez007_Verilog01.pdf#page=3]])
4. Verilog vs SystemVerilog; estensioni .v e .sv → [[verilog]] ([[Lez007_Verilog01.pdf#page=4]])
5. Struttura del progetto: più file, direttive o script (✍️ annotazioni) → [[struttura-progetto-verilog]] ([[Lez007_Verilog01.pdf#page=5]])
6. Simulazione e sintesi: separare sintetizzabile e non → [[struttura-progetto-verilog]] ([[Lez007_Verilog01.pdf#page=6]])
7. Container: module, program, interface; direttive (ASCII 96) → [[struttura-progetto-verilog]] ([[Lez007_Verilog01.pdf#page=7]])
8. Progettazione gerarchica: top-level del circuito e testbench (✍️ «5 tipi di container»: i tipi nelle slide sono 3, il 5 sono probabilmente i 5 tipi di module item di p.40) → [[struttura-progetto-verilog]] ([[Lez007_Verilog01.pdf#page=8]])
9. Regole per la gerarchia e i testbench → [[struttura-progetto-verilog]] ([[Lez007_Verilog01.pdf#page=9]])
10. Module: struttura di riferimento → [[modulo-verilog]] ([[Lez007_Verilog01.pdf#page=10]])
11. Parole riservate; niente ; dopo endmodule → [[modulo-verilog]] ([[Lez007_Verilog01.pdf#page=11]])
12. Porte I/O; esempio del blocco aritmetico (✍️ «unità di calcolo») → [[modulo-verilog]] ([[Lez007_Verilog01.pdf#page=12]])
13. ✍️ Appunti: descrivere il circuito con le regole del linguaggio → [[modulo-verilog]] ([[Lez007_Verilog01.pdf#page=13]])
14. Dichiarazione delle porte: direzione, bit, signed (✍️) → [[modulo-verilog]] ([[Lez007_Verilog01.pdf#page=14]])
15. Segnali interni: B1, T, S → [[modulo-verilog]] ([[Lez007_Verilog01.pdf#page=15]])
16. Circuiteria interna: moltiplicatore, b_op, sommatore, MUX → [[modulo-verilog]] ([[Lez007_Verilog01.pdf#page=16]])
17. Module item: funzionalità e collegamenti → [[modulo-verilog]] ([[Lez007_Verilog01.pdf#page=17]])
18. Item concorrenti: l'ordine non conta (✍️ parametri) → [[modulo-verilog]] ([[Lez007_Verilog01.pdf#page=18]])
19. Parametri → [[modulo-verilog]] ([[Lez007_Verilog01.pdf#page=19]])
20. Task/funzioni/variabili: non sintetizzabili (✍️) → [[modulo-verilog]] ([[Lez007_Verilog01.pdf#page=20]])
21. Commenti → [[modulo-verilog]] ([[Lez007_Verilog01.pdf#page=21]])
22. Formato libero, dichiarazione implicita, case-sensitive → [[modulo-verilog]] ([[Lez007_Verilog01.pdf#page=22]])
23. Tipi di dato: regole e buona pratica → [[tipi-di-dato-verilog]] ([[Lez007_Verilog01.pdf#page=23]])
24. Valori 0, 1, X, Z; vettori (✍️ quaternario) → [[tipi-di-dato-verilog]] ([[Lez007_Verilog01.pdf#page=24]])
25. Variabili e net (✍️ driver, non valore) → [[tipi-di-dato-verilog]] ([[Lez007_Verilog01.pdf#page=25]])
26. Tabella dei tipi e valori di default → [[tipi-di-dato-verilog]] ([[Lez007_Verilog01.pdf#page=26]])
27. Tipi solo per simulazione → [[tipi-di-dato-verilog]] ([[Lez007_Verilog01.pdf#page=27]])
28. Tipi da non usare in RTL (✍️ basso livello) → [[tipi-di-dato-verilog]] ([[Lez007_Verilog01.pdf#page=28]])
29. Per i segnali solo reg e wire → [[tipi-di-dato-verilog]] ([[Lez007_Verilog01.pdf#page=29]])
30. Dichiarazione dei segnali: i campi → [[tipi-di-dato-verilog]] ([[Lez007_Verilog01.pdf#page=30]])
31. Direzione: input, output, inout → [[tipi-di-dato-verilog]] ([[Lez007_Verilog01.pdf#page=31]])
32. Tipo: reg, wire, omesso → [[tipi-di-dato-verilog]] ([[Lez007_Verilog01.pdf#page=32]])
33. Aritmetica: signed, complemento a 2 → [[tipi-di-dato-verilog]] ([[Lez007_Verilog01.pdf#page=33]])
34. Vector range [MSB:LSB] → [[tipi-di-dato-verilog]] ([[Lez007_Verilog01.pdf#page=34]])
35. Regole sui nomi → [[tipi-di-dato-verilog]] ([[Lez007_Verilog01.pdf#page=35]])
36. Array range: memorie (✍️ signed/omesso) → [[tipi-di-dato-verilog]] ([[Lez007_Verilog01.pdf#page=36]])
37. Esempio: dichiarazioni di myModule → [[tipi-di-dato-verilog]], [[modulo-verilog]] ([[Lez007_Verilog01.pdf#page=37]])
38. Stringhe in un reg → [[tipi-di-dato-verilog]] ([[Lez007_Verilog01.pdf#page=38]])
39. Module item: alcuni non sintetizzabili → [[module-items-verilog]] ([[Lez007_Verilog01.pdf#page=39]])
40. Tabella dei 5 tipi di module item (✍️ descrizione procedurale; probabile origine del «5 tipi» di p.8) → [[module-items-verilog]] ([[Lez007_Verilog01.pdf#page=40]])
41. Continuous assign: da preferire, solo combinatorio → [[module-items-verilog]] ([[Lez007_Verilog01.pdf#page=41]])
42. Module instance: b_op → [[module-items-verilog]] ([[Lez007_Verilog01.pdf#page=42]])
43. Descrizione procedurale: sequenza di eventi, registri, testbench → [[module-items-verilog]] ([[Lez007_Verilog01.pdf#page=43]])
44. Gate e UDP instance → [[module-items-verilog]] ([[Lez007_Verilog01.pdf#page=44]])
45. Generate → [[module-items-verilog]] ([[Lez007_Verilog01.pdf#page=45]])
46. Continuous assign: assign T = A * B (✍️) → [[module-items-verilog]] ([[Lez007_Verilog01.pdf#page=46]])
47. Espressioni: net, variabili, operatori, costanti (✍️) → [[module-items-verilog]] ([[Lez007_Verilog01.pdf#page=47]])
48. Numeri: segno, size, base, cifre (✍️) → [[numeri-e-operatori-verilog]] ([[Lez007_Verilog01.pdf#page=48]])
49. Esempio -8'h1a; underscore, size omessa (✍️) → [[numeri-e-operatori-verilog]], [[verilog-modulo-e-testbench]] ([[Lez007_Verilog01.pdf#page=49]])
50. Operatori: categorie → [[numeri-e-operatori-verilog]] ([[Lez007_Verilog01.pdf#page=50]])
51. Operatori logici e di riduzione → [[numeri-e-operatori-verilog]] ([[Lez007_Verilog01.pdf#page=51]])
52. Operatori bitwise → [[numeri-e-operatori-verilog]] ([[Lez007_Verilog01.pdf#page=52]])
53. Uguaglianza: == e === → [[numeri-e-operatori-verilog]] ([[Lez007_Verilog01.pdf#page=53]])
54. Operatore condizionale → [[numeri-e-operatori-verilog]] ([[Lez007_Verilog01.pdf#page=54]])
55. Concatenazione e replica → [[numeri-e-operatori-verilog]] ([[Lez007_Verilog01.pdf#page=55]])
56. Bit-select → [[numeri-e-operatori-verilog]] ([[Lez007_Verilog01.pdf#page=56]])
57. Part-select, +: e -: → [[numeri-e-operatori-verilog]] ([[Lez007_Verilog01.pdf#page=57]])
58. Operatori di shift → [[numeri-e-operatori-verilog]] ([[Lez007_Verilog01.pdf#page=58]])
59. Shift + foto della demo su EDA Playground (modulo LU e testbench) → [[numeri-e-operatori-verilog]], [[verilog-modulo-e-testbench]], [[eda-playground]] ([[Lez007_Verilog01.pdf#page=59]])

## Lezione 8 — Verilog (parte 2)
**PDF:** [[Lez007_Verilog02.pdf]] (pp. 1–40) · **Fonte:** [[verilog-parte-2]]

> Le slide non sono numerate: si usa il numero di pagina del PDF. Non ci sono appunti a mano; la p.39 contiene l'output di una simulazione.

### Percorso di lettura (file in ordine)

1. [[module-items-verilog]] § regole dell'istanza — pp. 2–5
2. [[direttive-di-compilazione-verilog]] — pp. 6–10
3. [[descrizione-procedurale-verilog]] — pp. 11–18
4. [[assegnamento-bloccante-e-non-bloccante]] — pp. 19–25, 40
5. [[modello-di-esecuzione-verilog]] — pp. 26–33, 40
6. [[system-task-verilog]] — pp. 34–39
7. [[verilog-simulazione-e-assegnamenti]] — esercizi: istanze, timescale, fronti, registro a scorrimento, output dei system task, race
8. [[verilog-datapath-larghezza-dei-bit]] — il codice del neurone mostrato a fine lezione: crescita dei bit (8 → 16 → 17 → 10), virgola fissa, esempio numerico

Prerequisito: Lezione 7 (Verilog parte 1). Collegamento con la Lez006: i registri descritti con `always @(posedge clk)` e `<=` sono i flip-flop di [[latch-e-flip-flop]].

### Argomenti in ordine di PDF

1. Titolo: Verilog (parte 2) → [[verilog-parte-2]] ([[Lez007_Verilog02.pdf#page=1]])
2. Module items; l'istanza crea la gerarchia → [[module-items-verilog]] ([[Lez007_Verilog02.pdf#page=2]])
3. Istanza: sintassi, nome del modulo e dell'istanza, posizionale vs per nome → [[module-items-verilog]] ([[Lez007_Verilog02.pdf#page=3]])
4. Connessione posizionale: l'ordine della dichiarazione (b_op) → [[module-items-verilog]], [[verilog-simulazione-e-assegnamenti]] ([[Lez007_Verilog02.pdf#page=4]])
5. Connessione per nome, più affidabile → [[module-items-verilog]] ([[Lez007_Verilog02.pdf#page=5]])
6. Direttive di compilazione: accento grave, portata, elenco → [[direttive-di-compilazione-verilog]] ([[Lez007_Verilog02.pdf#page=6]])
7. `include e `timescale per le simulazioni → [[direttive-di-compilazione-verilog]] ([[Lez007_Verilog02.pdf#page=7]])
8. `include → [[direttive-di-compilazione-verilog]] ([[Lez007_Verilog02.pdf#page=8]])
9. `timescale: unità e precisione → [[direttive-di-compilazione-verilog]] ([[Lez007_Verilog02.pdf#page=9]])
10. `timescale: valori ammessi → [[direttive-di-compilazione-verilog]] ([[Lez007_Verilog02.pdf#page=10]])
11. Descrizione procedurale: simile e diversa dalle procedure dei linguaggi → [[descrizione-procedurale-verilog]] ([[Lez007_Verilog02.pdf#page=11]])
12. Tipi di procedura: initial, always, always @ → [[descrizione-procedurale-verilog]] ([[Lez007_Verilog02.pdf#page=12]])
13. Lista degli eventi: or, virgola, posedge, negedge → [[descrizione-procedurale-verilog]] ([[Lez007_Verilog02.pdf#page=13]])
14. Quando scatta un evento; tabella dei fronti 0/1/x/z → [[descrizione-procedurale-verilog]], [[verilog-simulazione-e-assegnamenti]] ([[Lez007_Verilog02.pdf#page=14]])
15. always @ per logica combinatoria e sequenziale → [[descrizione-procedurale-verilog]] ([[Lez007_Verilog02.pdf#page=15]])
16. Tipi di istruzioni → [[descrizione-procedurale-verilog]], [[system-task-verilog]] ([[Lez007_Verilog02.pdf#page=16]])
17. Controllo del tempo: ritardo # → [[descrizione-procedurale-verilog]] ([[Lez007_Verilog02.pdf#page=17]])
18. Controllo del tempo: evento @ → [[descrizione-procedurale-verilog]] ([[Lez007_Verilog02.pdf#page=18]])
19. Assegnamento di valore: bloccante e non bloccante → [[assegnamento-bloccante-e-non-bloccante]] ([[Lez007_Verilog02.pdf#page=19]])
20. Bloccante: aggiornamento immediato, non adatto ai circuiti → [[assegnamento-bloccante-e-non-bloccante]] ([[Lez007_Verilog02.pdf#page=20]])
21. Bloccante: registro a scorrimento → [[assegnamento-bloccante-e-non-bloccante]] ([[Lez007_Verilog02.pdf#page=21]])
22. Bloccante: forme d'onda → [[assegnamento-bloccante-e-non-bloccante]] ([[Lez007_Verilog02.pdf#page=22]])
23. Bloccante in procedure diverse: ordine sconosciuto → [[assegnamento-bloccante-e-non-bloccante]] ([[Lez007_Verilog02.pdf#page=23]])
24. Bloccante: serve programmare la valutazione degli eventi → [[assegnamento-bloccante-e-non-bloccante]] ([[Lez007_Verilog02.pdf#page=24]])
25. Non bloccante → [[assegnamento-bloccante-e-non-bloccante]], [[modello-di-esecuzione-verilog]] ([[Lez007_Verilog02.pdf#page=25]])
26. Modello di esecuzione: update event, evaluation event, processi → [[modello-di-esecuzione-verilog]] ([[Lez007_Verilog02.pdf#page=26]])
27. Code di eventi e tempo di simulazione → [[modello-di-esecuzione-verilog]] ([[Lez007_Verilog02.pdf#page=27]])
28. Coda attiva e coda inattiva → [[modello-di-esecuzione-verilog]] ([[Lez007_Verilog02.pdf#page=28]])
29. Coda degli eventi non bloccanti → [[modello-di-esecuzione-verilog]] ([[Lez007_Verilog02.pdf#page=29]])
30. Coda degli eventi monitor → [[modello-di-esecuzione-verilog]] ([[Lez007_Verilog02.pdf#page=30]])
31. Il controllo del tempo crea nuove code → [[modello-di-esecuzione-verilog]] ([[Lez007_Verilog02.pdf#page=31]])
32. La coda inattiva riempie quella attiva → [[modello-di-esecuzione-verilog]] ([[Lez007_Verilog02.pdf#page=32]])
33. Non bloccanti, poi monitor, poi tempo successivo → [[modello-di-esecuzione-verilog]] ([[Lez007_Verilog02.pdf#page=33]])
34. System task di stampa → [[system-task-verilog]] ([[Lez007_Verilog02.pdf#page=34]])
35. Specifiche di formato; esempio → [[system-task-verilog]] ([[Lez007_Verilog02.pdf#page=35]])
36. Tabella dei formati → [[system-task-verilog]] ([[Lez007_Verilog02.pdf#page=36]])
37. Caratteri speciali → [[system-task-verilog]] ([[Lez007_Verilog02.pdf#page=37]])
38. $display, $write, $strobe, $monitor a confronto → [[system-task-verilog]] ([[Lez007_Verilog02.pdf#page=38]])
39. Esempio con output del simulatore → [[system-task-verilog]], [[verilog-simulazione-e-assegnamenti]] ([[Lez007_Verilog02.pdf#page=39]])
40. Race condition e buone pratiche → [[modello-di-esecuzione-verilog]], [[assegnamento-bloccante-e-non-bloccante]] ([[Lez007_Verilog02.pdf#page=40]])

## Lezione 9 — Verilog (parte 3)
**PDF:** [[Lez007_Verilog03.pdf]] (pp. 1–66) · **Fonte:** [[verilog-parte-3]]

> Le slide non sono numerate: si usa il numero di pagina del PDF. Appunti a mano (✍️) a pp. 7 e 10; schermate di file e simulazioni a pp. 54–55, 58–59, 66.

### Percorso di lettura (file in ordine)

1. [[controllo-di-flusso-verilog]] — pp. 2–17 (if, registro con reset, case, casez/casex, cicli)
2. [[verilog-case-e-circuiti-combinatori]] — esercizi su if/case: decoder, memoria non voluta, priority encoder, registro
3. [[task-e-funzioni-verilog]] — pp. 18–28
4. [[fork-join-e-blocchi-verilog]] — pp. 29–34
5. [[funzioni-di-sistema-verilog]] — pp. 35–41
6. [[file-in-verilog]] — pp. 42–61
7. [[array-e-memorie-verilog]] — pp. 62–66
8. [[verilog-testbench-task-e-file]] — esercizi: task, fork-join, $random, $fscanf, $readmemh, multicanale

Collegamenti: il registro di p.5 è il reset della Lez006 ([[reset-sincrono-e-asincrono]]); la RAM è un macroblocco del floorplan ([[floorplanning]]).

### Argomenti in ordine di PDF

1. Titolo: Verilog (parte 3) → [[verilog-parte-3]] ([[Lez007_Verilog03.pdf#page=1]])
2. Controllo di flusso: solo nelle procedure → [[controllo-di-flusso-verilog]] ([[Lez007_Verilog03.pdf#page=2]])
3. if-else: sintassi, verità, blocco sequenziale → [[controllo-di-flusso-verilog]] ([[Lez007_Verilog03.pdf#page=3]])
4. if-else: logica combinatoria o memoria; else → [[controllo-di-flusso-verilog]] ([[Lez007_Verilog03.pdf#page=4]])
5. Il modello del registro: reset asincrono e sincrono → [[controllo-di-flusso-verilog]], [[reset-sincrono-e-asincrono]] ([[Lez007_Verilog03.pdf#page=5]])
6. case: sintassi, rami esclusivi → [[controllo-di-flusso-verilog]] ([[Lez007_Verilog03.pdf#page=6]])
7. case: value list in OR (✍️ default) → [[controllo-di-flusso-verilog]] ([[Lez007_Verilog03.pdf#page=7]])
8. case: ordine dei confronti, costanti → [[controllo-di-flusso-verilog]] ([[Lez007_Verilog03.pdf#page=8]])
9. case: x, z, default → [[controllo-di-flusso-verilog]] ([[Lez007_Verilog03.pdf#page=9]])
10. Decoder 4→8 (✍️ ROM) → [[controllo-di-flusso-verilog]], [[verilog-case-e-circuiti-combinatori]] ([[Lez007_Verilog03.pdf#page=10]])
11. case che descrive memoria → [[controllo-di-flusso-verilog]], [[verilog-case-e-circuiti-combinatori]] ([[Lez007_Verilog03.pdf#page=11]])
12. Le 4 condizioni per un case combinatorio → [[controllo-di-flusso-verilog]] ([[Lez007_Verilog03.pdf#page=12]])
13. case nel testbench: x e z → [[controllo-di-flusso-verilog]] ([[Lez007_Verilog03.pdf#page=13]])
14. case con espressione costante: priority encoder → [[controllo-di-flusso-verilog]], [[verilog-case-e-circuiti-combinatori]] ([[Lez007_Verilog03.pdf#page=14]])
15. Do-not-care: casez e casex → [[controllo-di-flusso-verilog]] ([[Lez007_Verilog03.pdf#page=15]])
16. Priority encoder con casez → [[controllo-di-flusso-verilog]] ([[Lez007_Verilog03.pdf#page=16]])
17. I 4 cicli → [[controllo-di-flusso-verilog]] ([[Lez007_Verilog03.pdf#page=17]])
18. Task e funzioni: le differenze → [[task-e-funzioni-verilog]] ([[Lez007_Verilog03.pdf#page=18]])
19. Task: sintassi → [[task-e-funzioni-verilog]] ([[Lez007_Verilog03.pdf#page=19]])
20. Task: esempi e regole sugli argomenti → [[task-e-funzioni-verilog]] ([[Lez007_Verilog03.pdf#page=20]])
21. Task: testbench d'esempio → [[task-e-funzioni-verilog]] ([[Lez007_Verilog03.pdf#page=21]])
22. Task: dichiarato nel modulo, attivato in una procedura → [[task-e-funzioni-verilog]] ([[Lez007_Verilog03.pdf#page=22]])
23. Task: ordine degli argomenti → [[task-e-funzioni-verilog]] ([[Lez007_Verilog03.pdf#page=23]])
24. Task: risultato della simulazione → [[task-e-funzioni-verilog]], [[verilog-testbench-task-e-file]] ([[Lez007_Verilog03.pdf#page=24]])
25. Task statici e automatic → [[task-e-funzioni-verilog]] ([[Lez007_Verilog03.pdf#page=25]])
26. Funzioni: sintassi → [[task-e-funzioni-verilog]] ([[Lez007_Verilog03.pdf#page=26]])
27. Funzioni: il valore di ritorno → [[task-e-funzioni-verilog]] ([[Lez007_Verilog03.pdf#page=27]])
28. Funzioni: getbyte, factorial → [[task-e-funzioni-verilog]] ([[Lez007_Verilog03.pdf#page=28]])
29. fork-join → [[fork-join-e-blocchi-verilog]] ([[Lez007_Verilog03.pdf#page=29]])
30. fork-join: esempio → [[fork-join-e-blocchi-verilog]] ([[Lez007_Verilog03.pdf#page=30]])
31. fork-join: risultato → [[fork-join-e-blocchi-verilog]], [[verilog-testbench-task-e-file]] ([[Lez007_Verilog03.pdf#page=31]])
32. Blocchi con nome → [[fork-join-e-blocchi-verilog]] ([[Lez007_Verilog03.pdf#page=32]])
33. disable → [[fork-join-e-blocchi-verilog]] ([[Lez007_Verilog03.pdf#page=33]])
34. Blocchi annidati → [[fork-join-e-blocchi-verilog]] ([[Lez007_Verilog03.pdf#page=34]])
35. $time, $stime, $realtime → [[funzioni-di-sistema-verilog]] ([[Lez007_Verilog03.pdf#page=35]])
36. Funzioni di conversione → [[funzioni-di-sistema-verilog]] ([[Lez007_Verilog03.pdf#page=36]])
37. $finish, $stop → [[funzioni-di-sistema-verilog]] ([[Lez007_Verilog03.pdf#page=37]])
38. $random → [[funzioni-di-sistema-verilog]] ([[Lez007_Verilog03.pdf#page=38]])
39. Intervalli di $random → [[funzioni-di-sistema-verilog]], [[verilog-testbench-task-e-file]] ([[Lez007_Verilog03.pdf#page=39]])
40. Distribuzioni di probabilità → [[funzioni-di-sistema-verilog]] ([[Lez007_Verilog03.pdf#page=40]])
41. Funzioni matematiche, $clog2 → [[funzioni-di-sistema-verilog]] ([[Lez007_Verilog03.pdf#page=41]])
42. File: fopen, fd, tabella multicanale → [[file-in-verilog]] ([[Lez007_Verilog03.pdf#page=42]])
43. fd e mcd → [[file-in-verilog]] ([[Lez007_Verilog03.pdf#page=43]])
44. $fopen: tipi di apertura → [[file-in-verilog]] ([[Lez007_Verilog03.pdf#page=44]])
45. $fopen: fallimento e mcd → [[file-in-verilog]] ([[Lez007_Verilog03.pdf#page=45]])
46. $fclose, $feof → [[file-in-verilog]] ([[Lez007_Verilog03.pdf#page=46]])
47. $fdisplay, $fwrite, $fstrobe, $fmonitor → [[file-in-verilog]] ([[Lez007_Verilog03.pdf#page=47]])
48. Scrivere in più file e sul terminale → [[file-in-verilog]], [[verilog-testbench-task-e-file]] ([[Lez007_Verilog03.pdf#page=48]])
49. $swrite, $sformat → [[file-in-verilog]] ([[Lez007_Verilog03.pdf#page=49]])
50. $fscanf → [[file-in-verilog]] ([[Lez007_Verilog03.pdf#page=50]])
51. $fscanf: regole del formato → [[file-in-verilog]] ([[Lez007_Verilog03.pdf#page=51]])
52. $fscanf: esempio searched value → [[file-in-verilog]] ([[Lez007_Verilog03.pdf#page=52]])
53. Specificatori di conversione → [[file-in-verilog]] ([[Lez007_Verilog03.pdf#page=53]])
54. $fscanf: esempio → [[file-in-verilog]] ([[Lez007_Verilog03.pdf#page=54]])
55. $fscanf: risultato → [[file-in-verilog]], [[verilog-testbench-task-e-file]] ([[Lez007_Verilog03.pdf#page=55]])
56. $sscanf → [[file-in-verilog]] ([[Lez007_Verilog03.pdf#page=56]])
57. $fgetc, $fgets, $fread → [[file-in-verilog]] ([[Lez007_Verilog03.pdf#page=57]])
58. Esempio con commenti: $fgets + $sscanf → [[file-in-verilog]] ([[Lez007_Verilog03.pdf#page=58]])
59. Esempio con commenti: risultato → [[file-in-verilog]] ([[Lez007_Verilog03.pdf#page=59]])
60. $ftell, $fseek, $rewind → [[file-in-verilog]] ([[Lez007_Verilog03.pdf#page=60]])
61. $fflush, $ferror → [[file-in-verilog]] ([[Lez007_Verilog03.pdf#page=61]])
62. Array: dichiarazione → [[array-e-memorie-verilog]] ([[Lez007_Verilog03.pdf#page=62]])
63. Array: assegnamento di un elemento → [[array-e-memorie-verilog]] ([[Lez007_Verilog03.pdf#page=63]])
64. Memorie; ROM sintetizzabile, RAM no → [[array-e-memorie-verilog]] ([[Lez007_Verilog03.pdf#page=64]])
65. $readmemb, $readmemh → [[array-e-memorie-verilog]] ([[Lez007_Verilog03.pdf#page=65]])
66. $readmemh: esempio e risultato → [[array-e-memorie-verilog]], [[verilog-testbench-task-e-file]] ([[Lez007_Verilog03.pdf#page=66]])

_Aggiornato: 2026-09-24 — aggiunta Lezione 3 (Lez003-MOS.pdf) con percorso di lettura_
_Aggiornato: 2026-09-24 — aggiunta Lezione 4 (Lez004-Richiami CMOS.pdf) con percorso di lettura_
_Aggiornato: 2026-09-28 — aggiunta Lezione 5 (Lez005-effort.pdf + appunti a mano) con percorso di lettura_
_Aggiornato: 2026-10-01 — aggiunta Lezione 6 (Lez006-latch-registri.pdf) con percorso di lettura_
_Aggiornato: 2026-10-02 — aggiunte Lezione 1 (Lez001-introduzione.pdf) e Lezione 2 (Lez002-TecnicheDiProgetto.pdf) con percorsi di lettura_
_Aggiornato: 2026-10-03 — Lezione 2: aggiunto il passo 14 (esempio guidato)_
_Aggiornato: 2026-10-06 — aggiunta Lezione 7 (Lez007_Verilog01.pdf) con percorso di lettura_
_Aggiornato: 2026-10-07 — ipotesi sull'origine dell'appunto «5 tipi di container»_
_Aggiornato: 2026-10-07 — «5 tipi»: probabilmente i 5 tipi di module item (p.40)_
_Aggiornato: 2026-10-07 — aggiunta Lezione 8 (Lez007_Verilog02.pdf) con percorso di lettura_
_Aggiornato: 2026-10-08 — collegato l'esercizio sul neurone (codice di fine lezione)_
_Aggiornato: 2026-10-08 — aggiunta Lezione 9 (Lez007_Verilog03.pdf) con percorso di lettura_
