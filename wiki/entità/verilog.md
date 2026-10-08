---
tipo: entità
categoria: linguaggio
---

# Verilog e SystemVerilog

## Cos'è

> 📄 Fonte: [[Lez007_Verilog01.pdf#page=3]], [[Lez007_Verilog01.pdf#page=4]]

**Verilog** è un **linguaggio di descrizione dell'hardware** (HDL). Con esso si scrive la descrizione **RTL** di un circuito, che i programmi di sintesi trasformano poi in una netlist di celle ([[livelli-di-astrazione]], [[Lez002-TecnicheDiProgetto.pdf#page=6]]).

✍️ Appunti, [[Lez007_Verilog01.pdf#page=2]] (da verificare): «descrivere il circuito dal punto di vista funzionale → livello RTL». Lo schema RTL è una rete combinatoria (COMB) i cui ingressi sono gli ingressi del circuito e le uscite dei registri, e le cui uscite vanno all'uscita e ai registri. Descrivere il circuito significa descriverne le **funzioni ingresso-uscita**: «voglio capire la f.d.t. tra input e output».

![[lez007-verilog-p2-appunti-rtl-comb-registri.png]]
*✍️ Appunti di [[Lez007_Verilog01.pdf#page=2]]: lo schema RTL disegnato a lezione, con una nuvola COMB (in verde: «oltre a logiche combinatorie») collegata ai REGISTRI. Sotto: «sito edaplayground → mail universitaria» ([[eda-playground]]).*

🧩 È lo stesso schema del livello RTL della Lez002, registri più logica combinatoria fra un registro e l'altro ([[livelli-di-astrazione]], [[Lez002-TecnicheDiProgetto.pdf#page=6]]). Verilog è lo strumento con cui lo si scrive.

## Storia

> 📄 Fonte: [[Lez007_Verilog01.pdf#page=3]]

| Anno | Evento |
|---|---|
| 1984 | linguaggio **proprietario** sviluppato da «Automated Integrated Design Systems» (dal 1985 **Gateway Design Automation**); usato per **verifica/logica** e per la **documentazione formale** dei circuiti |
| 1990 | **Cadence** acquisisce Gateway Design Automation |
| 1995 | Cadence rilascia la versione di **pubblico dominio** tramite **Open Verilog International** (OVI, oggi **Accellera**) |
| 1995 | standard **IEEE 1364-1995** (Verilog-95) |
| 2001 | revisione: **IEEE 1364-2001** (Verilog-2001) |
| 2005 | modifiche minori: **IEEE 1364-2005** (Verilog-2005) |
| 2005 | **Synopsys** fornisce ad Accellera le estensioni di Verilog per la verifica: **SystemVerilog** (IEEE P1800-2005) |
| 2009 | Verilog e SystemVerilog vengono **fusi** in **SystemVerilog-2009** (IEEE 1800-2009) |
| 2017 | standard SystemVerilog aggiornato: **IEEE 1800-2017** |

✍️ Appunti di [[Lez007_Verilog01.pdf#page=3]] (da verificare):
- «Nasce come linguaggio per report → ma è una descrizione formale → perché non progettarci sistemi?» È il passaggio dalla documentazione alla progettazione.
- «Verilog non supporta le classi.» SystemVerilog «include Verilog (core del linguaggio)».
- «Noi studieremo il Verilog e non SystemVerilog.»

## Verilog e SystemVerilog

> 📄 Fonte: [[Lez007_Verilog01.pdf#page=4]]

- **SystemVerilog include Verilog.**
- **Verilog è (quasi) sempre sintetizzabile.**
- Le **estensioni di SystemVerilog** servono (di solito) alla **validazione** o a **definizioni a livello di sistema**.
- Estensioni dei file: **`.v`** per Verilog, **`.sv`** per SystemVerilog.

🧩 **«Sintetizzabile»** vuol dire che un programma di sintesi sa trasformare quella descrizione in porte e registri, cioè in hardware ([[Lez002-TecnicheDiProgetto.pdf#page=9]]). Il codice che serve solo a simulare, come i testbench, non deve esserlo per forza ([[struttura-progetto-verilog]]).

**Esempio** (🧩; 📚 IEEE 1364 e 1800). Lo stesso multiplexer in Verilog, e due estensioni tipiche di SystemVerilog:
```verilog
// file mux.v — Verilog: descrive il circuito, sintetizzabile
module mux (a, b, sel, y);
  input  a, b, sel;
  output y;
  assign y = sel ? b : a;
endmodule

// file tb_mux.sv — SystemVerilog: estensioni per la verifica
class Stimolo;                     // classe (non esiste in Verilog)
  rand bit a, b, sel;              // valori generati a caso dal simulatore
endclass

// SystemVerilog: definizioni comuni a tutto il sistema
typedef enum {IDLE, RUN, STOP} stato_t;   // un tipo definito una volta per tutti i file
```

> 🎯 Esame: cos'è Verilog e a quale livello di astrazione si usa; differenza fra Verilog e SystemVerilog; cosa significa sintetizzabile.

## Come si usa nel corso

- È il linguaggio per scrivere il livello RTL e i testbench delle esercitazioni ([[Lez001-introduzione.pdf#page=4]]).
- Le prime pagine: [[struttura-progetto-verilog]] → [[modulo-verilog]] → [[tipi-di-dato-verilog]] → [[module-items-verilog]] → [[numeri-e-operatori-verilog]].
- Simulazione online: [[eda-playground]].
- Parte 2 ([[verilog-parte-2]]): [[direttive-di-compilazione-verilog]] → [[descrizione-procedurale-verilog]] → [[assegnamento-bloccante-e-non-bloccante]] → [[modello-di-esecuzione-verilog]] → [[system-task-verilog]].
- Parte 3 ([[verilog-parte-3]]): [[controllo-di-flusso-verilog]] → [[task-e-funzioni-verilog]] → [[fork-join-e-blocchi-verilog]] → [[funzioni-di-sistema-verilog]] → [[file-in-verilog]] → [[array-e-memorie-verilog]].

## Link ai concetti correlati

- [[livelli-di-astrazione]], [[flusso-di-progetto-semicustom]] (il «design capture» in HDL), [[progettazione-gerarchica]]

## Fonti

- [[verilog-parte-1]]
- [[Lez007_Verilog01.pdf#page=2]] (appunti), [[Lez007_Verilog01.pdf#page=3]], [[Lez007_Verilog01.pdf#page=4]]

_Aggiornato: 2026-10-06 — creazione da ingest Lez007_Verilog01.pdf_
_Aggiornato: 2026-10-07 — esempi di codice per ogni definizione_
_Aggiornato: 2026-10-07 — collegamenti e integrazioni dalla Lez007_Verilog02 (parte 2)_
_Aggiornato: 2026-10-08 — collegamenti alla Lez007_Verilog03 (parte 3)_
