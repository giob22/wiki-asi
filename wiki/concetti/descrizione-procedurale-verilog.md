---
tipo: concetto
importanza_esame: alta
prerequisiti: ["module-items-verilog"]
fonti_pdf: ["Lez007_Verilog02.pdf#page=11", "Lez007_Verilog02.pdf#page=18"]
---

# Descrizione procedurale: initial, always, always @

## Definizione

> 📄 Fonte: [[Lez007_Verilog02.pdf#page=11]], [[Lez007_Verilog02.pdf#page=12]]

Una procedura è una **sequenza ordinata di istruzioni**, come nei linguaggi di programmazione. A differenza di quelli:
- **non si può chiamare**;
- **l'intera procedura è concorrente** con gli altri module item.

| Tipo | Uso | Note |
|---|---|---|
| `initial` | simulazione | eseguita **una sola volta**, all'inizio |
| `always` | simulazione | **ricomincia** appena finisce (per es. `always #5 clk = ~clk;`) |
| `always @ (lista eventi)` | **descrizione dell'hardware** | eseguita sugli **eventi** dei segnali |

Tutte e tre usano la stessa sintassi (`begin … end`) e gli stessi tipi di istruzioni.

## Spiegazione

### La lista degli eventi
> 📄 Fonte: [[Lez007_Verilog02.pdf#page=13]] – [[Lez007_Verilog02.pdf#page=15]]

- Eventi separati da `or` oppure da `,`: `always @ (A or posedge B or negedge C)`.
- Un'**espressione** scatta quando **cambia valore**.
- `posedge` / `negedge` scattano su un **fronte del bit meno significativo**:

| Da \ A | 0 | 1 | x | z |
|---|---|---|---|---|
| **0** | — | posedge | posedge | posedge |
| **1** | negedge | — | negedge | negedge |
| **x** | negedge | posedge | — | — |
| **z** | negedge | posedge | — | — |

🧩 In pratica: posedge = qualunque passaggio «verso l'alto», negedge = «verso il basso».

`always @` serve **sia per la logica combinatoria sia per quella sequenziale**:
```verilog
always @ (A or B)        // combinatoria: tutti gli ingressi nella lista (una NAND)
  C <= ~(A & B);

always @ (posedge clk)   // sequenziale: solo il fronte del clock (un flip-flop D)
  Q <= D;
```

### Istruzioni e controllo del tempo
> 📄 Fonte: [[Lez007_Verilog02.pdf#page=16]] – [[Lez007_Verilog02.pdf#page=18]]

Le istruzioni più usate:
- controllo del tempo;
- assegnamento di valore ([[assegnamento-bloccante-e-non-bloccante]]);
- controllo di flusso (if, case, cicli: [[controllo-di-flusso-verilog]]);
- task e funzioni ([[task-e-funzioni-verilog]]);
- system task: stampa, `$stop`/`$finish`, file, matematica ([[system-task-verilog]], [[funzioni-di-sistema-verilog]]);
- controllo dei thread: `fork`/`join` ([[fork-join-e-blocchi-verilog]]).

**Il controllo del tempo** può fermare la procedura in due modi:
- **`#<espressione>;`** ferma la procedura per un tempo:
  - l'espressione è sempre unsigned;
  - x e z valgono 0;
  - l'unità è quella di `` `timescale `` ([[direttive-di-compilazione-verilog]]);
- **`@(<eventi>);`** la ferma fino a un evento, con le stesse regole della lista di `always @`.

```verilog
initial begin
  statement1;
  #10;               // pausa di 10 unità di tempo
  @(posedge clk);    // poi aspetta il fronte di salita
  statement2;
end
```

> 🎯 Esame: i tre tipi di procedura; lista degli eventi e fronti con x/z; `always @` combinatorio e sequenziale; `#` e `@`.

## Connessioni

- [[assegnamento-bloccante-e-non-bloccante]], [[modello-di-esecuzione-verilog]], [[latch-e-flip-flop]]

## Fonti

- [[verilog-parte-2]]

_Aggiornato: 2026-10-08 — riscritta in forma compatta_
