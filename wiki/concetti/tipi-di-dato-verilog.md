---
tipo: concetto
importanza_esame: alta
prerequisiti: ["modulo-verilog"]
fonti_pdf: ["Lez007_Verilog01.pdf#page=23", "Lez007_Verilog01.pdf#page=38"]
---

# Tipi di dato e dichiarazione dei segnali in Verilog

## Definizione

> 📄 Fonte: [[Lez007_Verilog01.pdf#page=23]] – [[Lez007_Verilog01.pdf#page=25]]

- Ogni bit vale **0**, **1**, **X** (valore sconosciuto) o **Z** (alta impedenza). I segnali sono di solito **vettori**, e i 4 valori valgono per ogni bit.
- Due famiglie di tipi:

| | **Variabili** (`reg`) | **Net** (`wire`) |
|---|---|---|
| Cosa sono | memorizzano un valore | connessioni fisiche fra nodi |
| Memoria | sì: tengono lo stato di registri e memorie | no |
| Cosa si assegna | **solo un valore** | **solo un driver** |

✍️ Appunti: p.24 «set di valori quaternario, per le situazioni eccezionali»; p.25 «alla net posso assegnare un driver, non un valore».

```verilog
wire w;  assign w = a & b;              // net: il driver è una AND
reg  r;  always @(posedge clk) r <= d;  // variabile: tiene il valore fra un fronte e l'altro
```

![[figura-verilog-valori-e-tipi.svg]]
*🧩 Figura mia: i 4 valori di un bit; variabile (valore memorizzato) e net (filo pilotato da un driver).*

## Spiegazione

### La tabella dei tipi
> 📄 Fonte: [[Lez007_Verilog01.pdf#page=26]] – [[Lez007_Verilog01.pdf#page=29]]

| Tipo | Gruppo | Default | Uso |
|---|---|---|---|
| `integer`, `time` | variabile | X | solo simulazione |
| `real`, `realtime` | variabile | 0 | solo simulazione |
| **`reg`** | variabile | X | **per i segnali**: memorie e logica combinatoria |
| **`wire`** | net | Z | **per i segnali**: logica combinatoria, driver singolo |
| `tri`, `supply0/1`, `tri0/1`, `wand`, `wor`, `triand`, `trior` | net | Z | **mai in RTL** (driver multipli, alimentazioni) |

Per i segnali RTL si usano **solo `reg` e `wire`**. ✍️ p.28: gli altri «servono più a basso livello».
🧩 I default si spiegano così: una variabile mai assegnata è sconosciuta (X), una net senza driver è scollegata (Z).

### La dichiarazione di un segnale
> 📄 Fonte: [[Lez007_Verilog01.pdf#page=30]] – [[Lez007_Verilog01.pdf#page=37]]

```
<direction> <type> <arithmetic> <vector range> <name> <array range>
```

| Campo | Valori | Significato |
|---|---|---|
| direction | `input` / `output` / `inout` | input: non si assegna; output: non si legge; inout: entrambe le cose. Solo per le porte |
| type | `reg` / `wire` / omesso | omesso = `wire` |
| arithmetic | `signed` / omesso | signed = complemento a 2; omesso = unsigned |
| vector range | `[MSB:LSB]` / omesso | omesso = 1 bit. Buona pratica: LSB = 0, MSB > 0. Il bit MSB è sempre il più significativo |
| name | stringa | non inizia con `$` né con un numero, niente spazi, case-sensitive |
| array range | `[MSB:LSB]` / omesso | per le memorie ([[array-e-memorie-verilog]]) |

Esempio: `input signed [15:0] A, B;` sono due porte d'ingresso, `wire` (tipo omesso), a 16 bit, in complemento a 2. 🧩 Stessi bit, valore diverso: `4'b1111` vale 15 da unsigned e −1 da signed (−8 + 4 + 2 + 1).

### Stringhe
> 📄 Fonte: [[Lez007_Verilog01.pdf#page=38]]

Non esiste un tipo stringa: una stringa si mette in un `reg` con 8 bit per carattere.
```verilog
reg [4*8:1] myString;      // 4 caratteri × 8 bit = 32 bit
myString = "abcd";
```

> 🎯 Esame: i 4 valori; variabili e net; perché `reg` e `wire`; i campi della dichiarazione; `signed`.

## Connessioni

- [[module-items-verilog]]: a una net si assegna un driver con `assign`.
- [[assegnamento-bloccante-e-non-bloccante]]: alle variabili si assegnano valori nelle procedure.

## Fonti

- [[verilog-parte-1]]

_Aggiornato: 2026-10-08 — riscritta in forma compatta_
