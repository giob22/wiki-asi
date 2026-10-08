---
tipo: fonte
titolo: "Verilog — parte 2: istanze, direttive, descrizione procedurale, modello di esecuzione, system task"
file_raw: "Lez007_Verilog02.pdf"
pagine: "1-40"
data_ingest: 2026-10-07
formato: slide-pdf
argomenti: [module instance, connessione posizionale, connessione per nome, direttive di compilazione, include, timescale, descrizione procedurale, initial, always, always @, lista degli eventi, posedge, negedge, tipi di istruzioni, controllo del tempo, ritardo, controllo di evento, assegnamento di valore, assegnamento bloccante, assegnamento non bloccante, registro a scorrimento, modello di esecuzione, eventi di aggiornamento e di valutazione, code degli eventi, tempo di simulazione, system task, display, write, strobe, monitor, specifiche di formato, race condition, buone pratiche]
---

# Verilog — parte 2 — Lez007_Verilog02.pdf

## Sommario

Seconda lezione su [[verilog]] ([[Lez007_Verilog02.pdf#page=1]]). Riprende la tabella dei module item ([[Lez007_Verilog02.pdf#page=2]]) e approfondisce quattro temi.
- **Istanze di modulo:** la sintassi, il collegamento delle porte per posizione (veloce ma inaffidabile) o per nome (più affidabile), sull'esempio `b_op` dentro `myModule` ([[module-items-verilog]]).
- **Direttive di compilazione:** l'elenco completo, il carattere `` ` `` (ASCII 0x60), la loro portata; in dettaglio `` `include `` e `` `timescale ``, con unità e precisione ([[direttive-di-compilazione-verilog]]).
- **Descrizione procedurale:**
  - i tre tipi di procedura (`initial`, `always`, `always @`) e la lista degli eventi con `posedge` e `negedge`;
  - i tipi di istruzioni e il controllo del tempo (`#`, `@`);
  - tutto in [[descrizione-procedurale-verilog]].
- **Assegnamento di valore:**
  - bloccante `=` contro non bloccante `<=`, sull'esempio del registro a scorrimento;
  - il **modello di esecuzione** con le 4 code di eventi, che spiega perché il non bloccante descrive correttamente i registri.
  - Vedi [[assegnamento-bloccante-e-non-bloccante]] e [[modello-di-esecuzione-verilog]].
- **System task di stampa:** `$display`, `$write`, `$strobe`, `$monitor`, formati e caratteri speciali, con un esempio simulato. Si chiude con le buone pratiche contro le *race condition* ([[system-task-verilog]]).

## Punti chiave

1. L'istanza di modulo crea la gerarchia del progetto ([[Lez007_Verilog02.pdf#page=2]]).
2. Sintassi `<module name> <instance name> (<port connections>);`. Il nome del modulo dev'essere già dichiarato in un file del progetto; il nome d'istanza è unico nel modulo corrente; un modulo si può istanziare più volte ([[Lez007_Verilog02.pdf#page=3]]).
3. La connessione **posizionale** segue l'ordine delle porte nella dichiarazione del modulo; quella **per nome** è più affidabile ([[Lez007_Verilog02.pdf#page=4]], [[Lez007_Verilog02.pdf#page=5]]).
4. Le direttive iniziano con l'accento grave (ASCII 0x60), diverso dall'apostrofo (0x27). Valgono da dove vengono lette, in tutti i file successivi, finché un'altra direttiva non le sostituisce ([[Lez007_Verilog02.pdf#page=6]]).
5. Per le simulazioni semplici servono `` `include `` e `` `timescale ``; `` `timescale `` agisce sulle istruzioni delle procedure ([[Lez007_Verilog02.pdf#page=7]]).
6. `` `include `` inserisce un file intero ([[Lez007_Verilog02.pdf#page=8]]). `` `timescale unità/precisione ``: unità dei ritardi e arrotondamento; la precisione più fine di tutto il progetto fissa quella della simulazione ([[Lez007_Verilog02.pdf#page=9]], [[Lez007_Verilog02.pdf#page=10]]).
7. Le procedure sono sequenze ordinate di istruzioni, ma non si possono chiamare e sono concorrenti con gli altri item. Ce ne sono 3 tipi: `initial`, `always`, `always @` ([[Lez007_Verilog02.pdf#page=11]], [[Lez007_Verilog02.pdf#page=12]]).
8. La lista degli eventi di `always @` usa `or` o `,` e contiene espressioni, `posedge` o `negedge`. Un fronte si riconosce dal bit meno significativo, secondo una tabella 0/1/x/z ([[Lez007_Verilog02.pdf#page=13]], [[Lez007_Verilog02.pdf#page=14]]).
9. `always @` serve sia per la logica combinatoria sia per quella sequenziale ([[Lez007_Verilog02.pdf#page=15]]).
10. Tipi di istruzioni: controllo del tempo, assegnamento di valore, controllo di flusso, task/funzioni, system task, controllo dei thread ([[Lez007_Verilog02.pdf#page=16]]).
11. `#<espressione>;` ferma la procedura per un tempo; `@(<eventi>);` la ferma fino a un evento ([[Lez007_Verilog02.pdf#page=17]], [[Lez007_Verilog02.pdf#page=18]]).
12. Nelle procedure si usa solo l'assegnamento di valore: bloccante `=` o non bloccante `<=`. A sinistra va una variabile ([[Lez007_Verilog02.pdf#page=19]]).
13. Il bloccante aggiorna subito la variabile e non è adatto a descrivere circuiti: nel registro a scorrimento il secondo flip-flop campiona il valore calcolato dopo il fronte ([[Lez007_Verilog02.pdf#page=20]] – [[Lez007_Verilog02.pdf#page=24]]).
14. Il non bloccante calcola il nuovo valore senza aggiornarlo subito; il modello di esecuzione garantisce l'aggiornamento corretto ([[Lez007_Verilog02.pdf#page=25]]).
15. Modello di esecuzione: eventi di aggiornamento e di valutazione, processi, 4 code (attivi, inattivi, non bloccanti, monitor), tempo di simulazione ([[Lez007_Verilog02.pdf#page=26]] – [[Lez007_Verilog02.pdf#page=33]]).
16. `$display`, `$write`, `$strobe`, `$monitor`: specifiche di formato `%`, caratteri speciali, comportamenti diversi ([[Lez007_Verilog02.pdf#page=34]] – [[Lez007_Verilog02.pdf#page=39]]).
17. Buone pratiche: usare sempre il non bloccante per descrivere circuiti, e controllare i risultati quando il circuito è stabile, per evitare le *race* ([[Lez007_Verilog02.pdf#page=40]]).

## Concetti introdotti

- [[direttive-di-compilazione-verilog]]
- [[descrizione-procedurale-verilog]]
- [[assegnamento-bloccante-e-non-bloccante]]
- [[modello-di-esecuzione-verilog]]
- [[system-task-verilog]]
- Aggiornati: [[module-items-verilog]] (istanze), [[struttura-progetto-verilog]], [[verilog]], [[eda-playground]]
- Esercizi: [[verilog-simulazione-e-assegnamenti]]

**Codice di fine lezione** (non nel PDF): il docente ha mostrato su EDA Playground un **neurone** in Verilog, cioè due moltiplicatori, un sommatore e un registro con reset asincrono. Codice, spiegazione ed esempio numerico in [[verilog-datapath-larghezza-dei-bit]]; schermata in `raw/assets/lez007b-verilog-neurone-codice-prof.png`.

## Numerazione delle pagine

- Le slide non sono numerate: nel wiki si usa il numero di pagina del PDF.
- In questo PDF **non ci sono appunti a mano**.
- La p.39 contiene una schermata con l'output del simulatore.
- Nel wiki questa lezione è la **Lezione 8**: il nome del file (`Lez007_Verilog02`) indica che è la seconda parte del materiale su Verilog.

## Figure estratte

28 immagini in `raw/assets/lez007b-verilog-pN-*.png`: pp. 2–6, 9, 10, 12–19, 21–23, 25, 27, 31, 33, 35–40.

Figure mie (🧩), generate con `output/grafici/genera_figure_verilog2.py`:
- `figura-verilog2-shiftreg-bloccante-vs-non.svg`
- `figura-verilog2-code-eventi.svg`
- `figura-verilog2-display-strobe-monitor.svg`

## Refusi e incongruenze rilevati

> ℹ️ [[Lez007_Verilog02.pdf#page=4]], [[Lez007_Verilog02.pdf#page=5]]: come nella parte 1, la lista delle porte di `myModule` non contiene **Z**, che però è dichiarata `output`.

> ℹ️ [[Lez007_Verilog02.pdf#page=17]]: «X or Z are treaded as a 0 delay» → «treated».

> ℹ️ [[Lez007_Verilog02.pdf#page=29]]: «mantains» → «maintains».

> ⚠️ [[Lez007_Verilog02.pdf#page=19]] contro [[Lez007_Verilog02.pdf#page=40]]: l'esempio di p.19 descrive un invertitore combinatorio con l'assegnamento **bloccante** (`B = ~A;`), ma p.40 raccomanda il **non bloccante** per qualunque descrizione di circuito. Vedi [[assegnamento-bloccante-e-non-bloccante]].

## Domande aperte

- Le istruzioni di controllo di flusso (`if`, `case`, cicli), le funzioni e il controllo dei thread (`fork`/`join`) sono solo elencate a p.16: probabilmente saranno trattate più avanti.
- Generate e array, annunciati nella parte 1, non sono ancora stati trattati.

## Domande da esame

- Connessione posizionale e per nome: differenze e rischi.
- `` `timescale ``: significato di unità e precisione; come viene arrotondato `#10.1234` con `` `timescale 1ns/1ps ``.
- I tre tipi di procedura; la lista degli eventi; `posedge` e `negedge` con i valori x e z.
- Bloccante e non bloccante: perché il registro a scorrimento con `=` non funziona; quale usare e dove.
- Il modello di esecuzione: le 4 code e in che ordine vengono svuotate.
- Differenze fra `$display`, `$write`, `$strobe`, `$monitor`; leggere l'output dell'esempio di p.39.
- Che cos'è una race condition e come evitarla.

_Aggiornato: 2026-10-07 — ingest iniziale; revisione di copertura totale vs PDF (testo e figure)_
_Aggiornato: 2026-10-08 — collegato l'esercizio sul neurone (codice di fine lezione)_
