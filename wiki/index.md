# Index — Architettura dei Sistemi Integrati

- [[overview]] — panoramica del corso e filo logico
- [[lezioni]] — elenco delle lezioni in ordine
- [[log]] — registro delle modifiche
- `wiki/corso-completo.md` — testo di studio, generato da `wiki/lezioni/` (`output/genera_corso_completo.py`); sorgente del sito (`corso.toml`, `output/crea_sito.py`)

## Lezioni (un file per PDF)

| File | PDF | Argomenti |
|---|---|---|
| [[lez001-introduzione]] | Lez001-introduzione.pdf | sistemi VLSI, legge di Moore, costi e resa, FPGA, ASIC, structured ASIC, SoC e IP |
| [[lez002-tecniche-di-progetto]] | Lez002-TecnicheDiProgetto.pdf | livelli di astrazione, top-down e bottom-up, flusso semicustom, wireload model, floorplanning, celle standard, left-edge, maze routing |
| [[lez003-mos]] | Lez003-MOS.pdf | modello del primo ordine, effetti di canale corto, α-power law, PMOS, leakage, sottosoglia, FinFET |
| [[lez004-richiami-cmos]] | Lez004-Richiami CMOS.pdf | porta CMOS, ritardo, switch-level, FO4, porte complesse, full-adder |
| [[lez005-effort]] | Lez005-effort.pdf | electrical e logical effort, ritardo di un cammino, dimensionamento ottimo, ripple-carry, diramazioni |
| [[lez005-appunti-a-mano]] | lezione5_appunti_a_mano.pdf | appunti della Lezione 5 |
| [[lez006-latch-registri]] | Lez006-latch-registri.pdf | latch e flip-flop, master-slave, timing, reset, latch SRAM e SRIS, sense-amplifier, latch impulsati |
| [[lez007-verilog-01]] | Lez007_Verilog01.pdf | Verilog: progetto, modulo, tipi di dato, module item, numeri e operatori |
| [[lez007-verilog-02]] | Lez007_Verilog02.pdf | Verilog: direttive, procedure, bloccante e non bloccante, modello di esecuzione, stampe, il neurone |
| [[lez007-verilog-03]] | Lez007_Verilog03.pdf | Verilog: if e case, task e funzioni, fork-join, funzioni di sistema, file, memorie |
| [[lez007-verilog-04]] | Lez007_Verilog04.pdf | Verilog: assign-deassign, force-release, ritardi, `define e `ifdef, parametri, generate |
| [[lez007-verilog-05]] | Lez007_Verilog05.pdf | macchine a stati finiti: Moore e Mealy, F e G, codifica degli stati, FSM in Verilog a 3 e 2 blocchi, tolleranza ai guasti |
| [[lez008-interconnessioni]] | Lez008-interconnessioni.pdf | capacità d'area, di bordo e laterale, resistenza di strato, modelli del filo, Elmore delay, linea distribuita, $	au_{eq}$, esempi numerici, ripetitori e $K^*$, crosstalk (flottante e pilotato, schermatura, staggered repeaters, effetto sui ritardi), scaling delle interconnessioni |
| [[lez009-clock]] | Lez009-clock.pdf | clock skew (sistematico, casuale, drift), albero ad hoc, skew dei fili, griglia, albero ad H, albero binario e dorsale, distribuzioni ibride |
| [[lez010-timing]] | Lez010-timing.pdf | setup, hold e clock-to-q, vincoli di temporizzazione, pipelining, skew e jitter e il loro effetto sui vincoli |
| [[lez011-adder]] | Lez011-adder.pdf | addizionatori: carry select (e migliorato), generazione e propagazione, carry skip (e migliorato), false path, parallel prefix (Sklansky, Kogge-Stone), confronto, multi-operando e carry-save |
| [[lez012-multiplier]] | Lez012-multiplier.pdf | moltiplicatori: array multiplier e carry-save, MAC, pipelined, numeri con segno, alberi di Wallace e di Dadda, recoding di Booth |
| [[lez014-testing]] | Lez014-testing.pdf | testing: resa e costo dei difetti, modelli di guasto (stuck-at, stuck-off/on, bridge), test esaustivo, fault coverage e fault simulation, algoritmo manifestazione-propagazione-consistenza, circuiti ridondanti, controllabilità e osservabilità, IDDQ, scan, BIST (LFSR, firma, aliasing) |

## Esame

- [[ripasso-porte-ritardi-memorie-interconnessioni]] — (la parte sulle interconnessioni è ora la lezione [[lez008-interconnessioni]]) ripasso: ritardo di propagazione, electrical e logical effort, latch e flip-flop, interconnessioni (Elmore, ripetitori, scaling), crosstalk e glitch (Lez003–Lez006, Lez008, appunti)

## Esame

- [[formulario-lez003-mos]] — tutte le formule della Lezione 3 (MOS), per il ripasso
- [[prima-prova-intercorso]] — esercitazione del 05/11/2026 (prima prova intercorso): 5 esercizi spiegati uno ad uno, con le tipologie (porte complesse, ritardo di un cammino, Elmore, dimensionamento ottimo, ripetitori)

- [[pseudoesercizi-prima-prova]] — cinque pseudoesercizi (uno per tipologia A–E) sul modello della prima prova, con tracce e soluzioni complete
- [[pseudoesercizi-prima-prova-2]] — seconda serie di cinque pseudoesercizi (A–E) con porte diverse, variabile ripetuta, capacità di filo con minimizzazione numerica e ripetitori con $K^*$ non intero

- [[pseudoesercizi-prima-prova-3]] — terza serie di cinque pseudoesercizi (A–E): rapporto NMOS/PMOS 3 con dimostrazione del PMOS $3W_o$, ritardo di un cammino, Elmore con resistenze trascurate in parte, dimensionamento ottimo a quattro stadi, ripetitori con fasce di $L$ e due strati; più una domanda di teoria sul registro sense-amplifier

- [[pseudoesercizio-mix-15-minuti]] — un solo pseudoesercizio da 15 minuti, facile, che mescola le tipologie A–E: porta $y=\overline{A+BC}$ con logical effort, cammino con dimensionamento ottimo, filo con Elmore e $\tau_{eq}$, ripetitori; per riprendere le formule

- [[pseudoesercizi-prima-prova-4]] — quarta serie nel formato dell'intercorso (cinque esercizi A–E con molte domande inverse: porte con larghezze diverse nella stessa rete e dai $g$ alla funzione, cammino con taglia ottima di uno stadio, Elmore con inverse su $L_2$ e sulla taglia del driver, dimensionamento ottimo con celle bloccate/ramo extra/filo, ripetitori con soglie e criterio indipendente dalla taglia) più tre blocchi di teoria: porte ed effort, interconnessioni e ripetitori, latch/registri e timing
- [[pseudoesercizi-prima-prova-5]] — quinta serie, un po' più difficile e della stessa lunghezza: due porte duali a 5 ingressi e forma espansa contro fattorizzata, cammino con la porta finale espansa che fa pagare lo stadio prima, albero di Elmore a due giunti con trappola del criterio del 20 %, ottimo con NAND2 bloccata e filo, ripetitori con soglie e metallo a resistenza dimezzata; una domanda di teoria su leakage, FinFET, high-$k$ e low-$k$

- [[esercizi-brevi-tutti-gli-argomenti]] — sedici esercizi brevi (3–6 minuti) su tutte le lezioni, con molte domande inverse: costi e resa, channel routing, α-power e sottosoglia, FO4 e logical effort, cammini, ripetitori, crosstalk e scaling, latch e flip-flop, `=`/`<=`, FSM Moore/Mealy, setup/hold/skew/jitter, skew del clock; più dodici affermazioni vero/falso

## Altro

- `output/` — script delle figure e animazioni (*Dal codice al chip*, fabbricazione CMOS).
- `output/pseudoesercizi-prima-prova.html` — i cinque pseudoesercizi in un unico file HTML, con figure (schemi a transistor, cammini, reti RC, grafici) e soluzioni apribili; generato da `output/grafici/genera_pseudoesercizi_prima_prova.py`.
- `output/pseudoesercizi-prima-prova-2.html` — la serie 2 degli pseudoesercizi in HTML con 15 figure; generato da `output/grafici/genera_pseudoesercizi_prima_prova_2.py` a partire dal .md.
- `output/pseudoesercizi-prima-prova-3.html` — la serie 3 (cinque esercizi e la domanda di teoria) in HTML con 17 figure; generato da `output/grafici/genera_pseudoesercizi_prima_prova_3.py` a partire dal .md.
- `output/pseudoesercizio-mix-15-minuti.html` — lo pseudoesercizio mix da 15 minuti in HTML con 7 figure; generato da `output/grafici/genera_pseudoesercizio_mix_15_minuti.py` a partire dal .md.
- `output/circuito-mostro-intercorso.html` — il circuito «mostro» da prima prova: porta complessa a 6 ingressi a transistor e cammino R1 → logica → filo con ripetitori → R2 con diramazioni, ramo RC e skew, 2 figure e 8 domande senza soluzione; generato da `output/grafici/genera_circuito_mostro.py`.
- `output/pseudoesercizi-prima-prova-4.html` — la serie 4 (cinque esercizi e tre blocchi di teoria) in HTML con 16 figure; generato da `output/grafici/genera_pseudoesercizi_prima_prova_4.py` a partire dal .md.
- `output/pseudoesercizi-prima-prova-5.html` — la serie 5 (cinque esercizi e una domanda di teoria) in HTML con 15 figure; generato da `output/grafici/genera_pseudoesercizi_prima_prova_5.py` a partire dal .md.
- `output/cerca-nel-corso.html` — barra di ricerca su tutto il corso: si scrive un argomento (es. assegnazione, ripple carry, setup hold) e compaiono le sezioni di tutte le lezioni con lezione, titolo, estratto evidenziato e, al clic, il testo completo con formule, immagini e link alla pagina del PDF; tollera refusi e conosce qualche sinonimo inglese/italiano; generato da `output/grafici/genera_cerca_nel_corso.py` a partire da `wiki/lezioni/` (da rigenerare dopo ogni nuovo ingest).
- `output/esercizi-brevi-tutti-gli-argomenti.html` — i sedici esercizi brevi in HTML con 22 figure (grafici di costo e resa, canale di routing, α-power, sottosoglia, cammino, τ(K), crosstalk, forme d'onda latch/flip-flop, grafi FSM, bilancio del periodo, albero di clock); generato da `output/grafici/genera_esercizi_brevi_tutti_gli_argomenti.py` a partire dal .md.

_Aggiornato: 2026-10-10 — nuova struttura, un file per PDF_
_Aggiornato: 2026-11-01 — aggiunto il ripasso in esame/ (riscritto nel pomeriggio)_
_Aggiornato: 2026-11-03 — aggiunte Lez009-clock e Lez010-timing_
_Aggiornato: 2026-11-05 — aggiunta la pagina sulla prima prova intercorso_
_Aggiornato: 2026-11-06 — aggiunti gli pseudoesercizi sul modello della prima prova_
_Aggiornato: 2026-11-08 — aggiunta la serie 2 degli pseudoesercizi_
_Aggiornato: 2026-11-08 — aggiunta la versione HTML della serie 2_
_Aggiornato: 2026-11-09 — aggiunta la serie 3 degli pseudoesercizi con la domanda di teoria_
_Aggiornato: 2026-11-09 — aggiunta la versione HTML della serie 3_
_Aggiornato: 2026-11-11 — aggiunto lo pseudoesercizio mix da 15 minuti (md e HTML)_
_Aggiornato: 2026-11-12 — aggiunto il circuito mostro dell'intercorso (HTML con 2 figure)_
_Aggiornato: 2026-11-12 — aggiunta la serie 5 degli pseudoesercizi (md e HTML)_
_Aggiornato: 2026-11-23 — aggiunta la pagina di ricerca sul corso_
_Aggiornato: 2026-11-29 — aggiunta Lez011-adder_
_Aggiornato: 2026-12-02 — porting sul template wiki-template (corso-completo.md generato, corso.toml, sito)_
_Aggiornato: 2026-12-02 — ingerita la lezione 12 (interconnessioni)_
