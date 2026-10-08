---
tipo: fonte
titolo: "Verilog — parte 2: istanze, direttive, descrizione procedurale, modello di esecuzione, system task"
file_raw: "Lez007_Verilog02.pdf"
pagine: "1-40"
data_ingest: 2026-10-07
formato: slide-pdf
argomenti: [module instance, timescale, include, initial, always, posedge, negedge, bloccante, non bloccante, modello di esecuzione, code di eventi, display, strobe, monitor, race]
---

# Verilog — parte 2 — [[Lez007_Verilog02.pdf]]

## Sommario

Seconda lezione su [[verilog]] (Lezione 8 in [[lezioni]]). Tratta:
- le **istanze di modulo**, collegate per posizione o per nome;
- le **direttive** `` `include `` e `` `timescale ``;
- la **descrizione procedurale** (`initial`, `always`, `always @`) e il controllo del tempo;
- l'assegnamento **bloccante e non bloccante**, sul registro a scorrimento;
- il **modello di esecuzione** a code, che spiega perché il non bloccante è corretto;
- i **system task** di stampa e le buone pratiche contro le race.

A fine lezione il docente ha mostrato un neurone in Verilog ([[verilog-datapath-larghezza-dei-bit]]).

## Punti chiave

1. L'istanza crea la gerarchia; il nome d'istanza è unico; la connessione per nome è più affidabile (pp. 2–5).
2. Le direttive iniziano con `` ` `` e valgono fino alla successiva; `` `timescale `` unità/precisione (pp. 6–10).
3. Tre tipi di procedura; lista degli eventi con posedge/negedge; `#` e `@` (pp. 11–18).
4. `=` aggiorna subito e non è adatto ai circuiti; `<=` si usa sempre per i circuiti (pp. 19–25, 40).
5. Quattro code: attivi, inattivi, non bloccanti, monitor (pp. 26–33).
6. `$display`, `$write`, `$strobe`, `$monitor` e i formati (pp. 34–39).

## Concetti introdotti

[[direttive-di-compilazione-verilog]] · [[descrizione-procedurale-verilog]] · [[assegnamento-bloccante-e-non-bloccante]] · [[modello-di-esecuzione-verilog]] · [[system-task-verilog]] · istanze in [[module-items-verilog]] · esercizi: [[verilog-simulazione-e-assegnamenti]], [[verilog-datapath-larghezza-dei-bit]]

## Note

- Nessun appunto a mano; p.39 contiene l'output di una simulazione.
- Incongruenza: p.19 usa `=` per un circuito combinatorio, p.40 chiede sempre `<=`.
- Refusi: «treaded» (p.17), «mantains» (p.29); Z assente dalla lista delle porte (pp. 4–5).
- Figure: `raw/assets/lez007b-verilog-pN-*.png`; figure 🧩 da `output/grafici/genera_figure_verilog2.py`.

## Domande da esame

- Connessione per posizione e per nome; `` `timescale ``.
- Tipi di procedura; fronti con x/z.
- `=` e `<=`: il registro a scorrimento.
- Le 4 code; race condition.
- Prevedere l'output di `$display`, `$strobe`, `$monitor`.

_Aggiornato: 2026-10-08 — riscritta in forma compatta_
