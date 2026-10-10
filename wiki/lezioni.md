# Lezioni — Architettura dei Sistemi Integrati

Elenco delle lezioni con il **percorso di lettura** delle pagine del wiki.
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

---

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

---

## Lezione 8 — Verilog (parte 2)
**PDF:** [[Lez007_Verilog02.pdf]] (pp. 1–40) · **Fonte:** [[verilog-parte-2]]

> Le slide non sono numerate: si usa il numero di pagina del PDF. Non ci sono appunti a mano; la p.39 contiene l'output di una simulazione.

### Percorso di lettura (file in ordine)

1. [[module-items-verilog]] § regole dell'istanza — pp. 2–5
2. [[direttive-di-compilazione-verilog]] — pp. 6–10
3. [[descrizione-procedurale-verilog]] — pp. 11–18
4. [[assegnamento-bloccante-e-non-bloccante]] — pp. 19–25, 40
5. [[modello-di-esecuzione-verilog]] — ==🟢pp. 26–33, 40==
6. [[system-task-verilog]] — pp. 34–39
7. [[verilog-simulazione-e-assegnamenti]] — esercizi: istanze, timescale, fronti, registro a scorrimento, output dei system task, race
8. [[verilog-datapath-larghezza-dei-bit]] — il codice del neurone mostrato a fine lezione: crescita dei bit (8 → 16 → 17 → 10), virgola fissa, esempio numerico

Prerequisito: Lezione 7 (Verilog parte 1). Collegamento con la Lez006: i registri descritti con `always @(posedge clk)` e `<=` sono i flip-flop di [[latch-e-flip-flop]].

---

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

---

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
_Aggiornato: 2026-10-08 — tolte le liste «Argomenti in ordine di PDF»: restano solo i percorsi di lettura_
