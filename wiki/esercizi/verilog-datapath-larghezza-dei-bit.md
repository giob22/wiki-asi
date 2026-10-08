---
tipo: esercizio
argomento: "Verilog: datapath aritmetici, crescita dei bit in moltiplicazioni e somme, virgola fissa, troncamento (il neurone mostrato a lezione)"
difficoltà: media
---

# Datapath in Verilog: quanti bit servono (il neurone)

> 📄 Fonte: codice mostrato dal docente su EDA Playground a fine lezione (Lezione 8, Verilog parte 2). Non è nel PDF: la schermata è salvata in `raw/assets/lez007b-verilog-neurone-codice-prof.png`. Le spiegazioni sono mie (🧩) e usano le regole delle slide su part-select, `always @`, `<=` e reset.

## Metodo

1. **Moltiplicazione:** n bit × m bit → **n + m bit**. Con numeri signed il caso peggiore è $(-2^{n-1})\cdot(-2^{m-1}) = +2^{n+m-2}$, che richiede proprio n + m bit.
2. **Somma:** due numeri a n bit → **n + 1 bit**; $k$ numeri → $n + \lceil \log_2 k \rceil$ bit.
3. **Virgola fissa** Qi.f (i bit interi, segno compreso, e f bit frazionari; valore = intero / $2^f$):
   - nel prodotto i bit frazionari **si sommano**: Q$i_1$.$f_1$ × Q$i_2$.$f_2$ = Q($i_1$+$i_2$).($f_1$+$f_2$);
   - nella somma l'allineamento resta, la parte intera cresce di 1 bit.
4. **Riduzione finale:** scartare i k bit bassi equivale a dividere per $2^k$ (troncamento). Si scelgono k per riportare la parte frazionaria alla precisione voluta, e si tengono abbastanza bit interi per evitare l'overflow.
5. **In Verilog:**
   - `wire` della larghezza giusta per ogni risultato intermedio ([[tipi-di-dato-verilog]]);
   - `signed` su tutti gli operandi, per un'aritmetica in complemento a 2;
   - part-select `[MSB -: N]` per tenere gli N bit alti ([[numeri-e-operatori-verilog]]).

## Formule usate

- Larghezza del prodotto: $n + m$. Della somma di $k$ termini: $n + \lceil\log_2 k\rceil$ (🧩).
- Valore in virgola fissa Qi.f: $v = \text{intero} / 2^f$ (🧩).
- Part-select: `outs[16 -: 10]` = `outs[16:7]` — [[numeri-e-operatori-verilog]] ([[Lez007_Verilog01.pdf#page=57]])
- Registro con reset asincrono: `always @(posedge clk or posedge arst)` — [[descrizione-procedurale-verilog]] ([[Lez007_Verilog02.pdf#page=13]]), [[reset-sincrono-e-asincrono]]

## Casi svolti

### Caso 1 — Il neurone mostrato a fine lezione

**Il codice del docente**, trascritto così com'è, refusi compresi:
```verilog
// Code your design here
module neurone(ck, arst, I1, I2, Y);
  input clk, arst;
  input signed [7:0] I1, I2;
  output reg [9:0] Y;

  wire signed [7:0] C1,C2;
  wire signed [15:0] outM1, outM2;

  wire signed [16:0] outs;
  wire signed [9:0] inReg;

  assign outs = outM1 +outM2;
  assign outM1 = I1*C1;
  assign outM2 = I2*C2;

  assign inReg = outs[16 -:10];

  always @ (posedge clk or posedge arts)
    begin
      if (arts)
        Y <= {(10){1'd0}};
      else
        Y <= inReg;
    end

endmodule
```

![[lez007b-verilog-neurone-codice-prof.png]]
*La schermata di EDA Playground (file `design.sv`) con il codice mostrato a fine lezione.*

#### 1. Che circuito è
È un **neurone artificiale**: moltiplica due ingressi per due **pesi**, somma i prodotti e mette il risultato in un registro:
$$Y \leftarrow I_1 \cdot C_1 + I_2 \cdot C_2 \quad\text{(sul fronte del clock, ridotto a 10 bit)}$$

| Riga | Cosa descrive in hardware |
|---|---|
| `assign outM1 = I1*C1;` e `assign outM2 = I2*C2;` | **due moltiplicatori** con segno, 8 × 8 → 16 bit |
| `assign outs = outM1 + outM2;` | **un sommatore** a 17 bit |
| `assign inReg = outs[16 -:10];` | **solo fili**: i 10 bit più significativi, cioè `outs[16:7]` |
| `always @ (posedge clk or posedge arst) …` | **registro a 10 bit con reset asincrono**: con arst = 1 Y va subito a zero (`{(10){1'd0}}` = dieci zeri), altrimenti a ogni fronte Y <= inReg |

- La riga della somma sta **prima** delle moltiplicazioni: non importa, perché gli `assign` sono concorrenti ([[modulo-verilog]]).
- Il registro usa il **non bloccante** `<=`, come chiede la regola del corso ([[assegnamento-bloccante-e-non-bloccante]]).
- Il reset è nella lista degli eventi, quindi è **asincrono** ([[reset-sincrono-e-asincrono]]).

![[figura-verilog2-neurone-bit.svg]]
*🧩 Figura mia (`output/grafici/genera_figure_verilog2.py`).*
- *In alto il datapath con la larghezza di ogni bus: 8 → 16 → 17 → 10.*
- *Al centro i 17 bit di `outs`: i bit 16…7 vengono tenuti (azzurri), i bit 6…0 scartati.*
- *Sotto, i formati in virgola fissa a ogni passo.*

#### 2. Perché i bit crescono: da 8 a 16 a 17
**Moltiplicazione: 8 + 8 = 16 bit.** Un numero signed a 8 bit va da −128 a +127.
$$
\begin{aligned}
|I \cdot C|_{max} &= (-128)\cdot(-128) = 16384 = 2^{14} && \text{caso peggiore: due numeri più negativi}\\
\text{15 bit signed} &\rightarrow \text{max } 2^{14}-1 = 16383 < 16384 && \text{non basta}\\
\text{16 bit signed} &\rightarrow \text{max } 2^{15}-1 = 32767 \ge 16384 && \text{basta: outM1, outM2 a 16 bit}
\end{aligned}
$$

**Somma: 16 + 1 = 17 bit.**
$$
\begin{aligned}
\text{outs}_{max} &= 16384 + 16384 = 32768 = 2^{15} && \text{i due prodotti massimi}\\
\text{16 bit signed} &\rightarrow \text{max } 32767 < 32768 && \text{overflow}\\
\text{17 bit signed} &\rightarrow \text{max } 65535 \ge 32768 && \text{basta: outs a 17 bit}
\end{aligned}
$$

#### 3. Perché alla fine 10 bit: la lettura in virgola fissa
🧩 Il codice non dice come interpretare i numeri. La lettura che dà senso ai 10 bit è la **virgola fissa**.

Come per i prezzi in euro con 2 cifre dopo la virgola: $0.50 \times 0.75 = 0.3750$ ha 4 cifre decimali (2 + 2), e per tornare a 2 cifre si buttano le ultime due, $0.3750 \rightarrow 0.37$. Qui succede lo stesso in binario, con **7 bit dopo la virgola**.

| Segnale | Bit | Formato | Valore | Perché |
|---|---|---|---|---|
| ingressi e pesi | 8 | **Q1.7** | intero / 128, da −1 a +0.99 | formato di partenza |
| prodotti | 16 | **Q2.14** | intero / 16384 | i bit frazionari si sommano: 7 + 7 = 14 |
| somma | 17 | **Q3.14** | intero / 16384 | +1 bit intero: la somma può arrivare a +2 |
| uscita | 10 | **Q3.7** | intero / 128 | si buttano 7 bit (÷ 128) per tornare a 7 bit frazionari; restano 3 bit interi |

Quindi i 10 bit d'uscita sono:
- **7 bit frazionari:** la **stessa precisione** degli ingressi. Di più servirebbe a poco e costerebbe area e registri;
- **3 bit interi**, segno compreso: per contenere i risultati fino a ±2 senza overflow, cosa che con 8 bit non si può fare.

#### 4. Esempio numerico, bit per bit
Valori: I1 = 0.5, C1 = 0.75, I2 = −0.25, C2 = 0.5. In Q1.7 si moltiplica per 128.

| Segnale | Valore vero | Intero | Bit |
|---|---|---|---|
| I1 | 0.5 | 64 | `0100_0000` |
| C1 | 0.75 | 96 | `0110_0000` |
| I2 | −0.25 | −32 | `1110_0000` |
| C2 | 0.5 | 64 | `0100_0000` |

$$
\begin{aligned}
\text{outM1} &= 64 \cdot 96 = 6144 \rightarrow \texttt{0001\_1000\_0000\_0000} && 6144/16384 = 0.375 = 0.5\cdot0.75\ \checkmark\\
\text{outM2} &= -32 \cdot 64 = -2048 \rightarrow \texttt{1111\_1000\_0000\_0000} && -2048/16384 = -0.125\ \checkmark\\
\text{outs} &= 6144 - 2048 = 4096 \rightarrow \texttt{0\_0001\_0000\_0000\_0000} && 4096/16384 = 0.25\ \checkmark\\
\text{inReg} &= \text{outs}[16{:}7] = 4096 / 128 = 32 \rightarrow \texttt{00\_0010\_0000} && 32/128 = 0.25\ \checkmark
\end{aligned}
$$

```
outs (17 bit):   0 0 0 0 1 0 0 0 0 0 | 0 0 0 0 0 0 0
                 └─── bit 16..7 ───┘   └ bit 6..0 ┘
                     si TENGONO          si BUTTANO
inReg (10 bit):  00_0010_0000 = 32  →  32/128 = 0.25
```

**Caso peggiore**, tutti i valori a −1 (−128):

$$
\begin{aligned}
\text{outM1} = \text{outM2} &= (-128)\cdot(-128) = 16384 && = +1.0\\
\text{outs} &= 32768 \rightarrow \texttt{0\_1000\_0000\_0000\_0000} && = +2.0\\
\text{inReg} &= 32768/128 = 256 \rightarrow \texttt{01\_0000\_0000} && 256/128 = +2.0
\end{aligned}
$$

256 **non sta in 8 bit**, che arrivano al massimo a 127, ma sta in 10 (fino a 511). È per questo che l'uscita non è a 8 bit.

**Nota:** scartare i bit bassi **tronca**, cioè arrotonda verso −∞. Per esempio 4100/128 = 32.03 diventa 32: si perdono i decimali oltre il settimo bit.

#### 5. Gli errori nel codice
Così com'è, il codice **non compila**: probabilmente sono refusi scritti al volo in aula.
1. **`ck` contro `clk`:** la lista delle porte contiene `ck`, ma si dichiara `input clk`. `ck` non è dichiarato e `clk` non è nella lista.
2. **`arts` contro `arst`:** nell'`always` compare `arts`, che non esiste. È un identificatore non dichiarato, come nella demo della parte 1 ([[verilog-modulo-e-testbench]]).
3. **`C1` e `C2` senza driver:** sono `wire` mai assegnati, quindi valgono **z**, e i prodotti risultano **x** ([[tipi-di-dato-verilog]]). I pesi vanno forniti come ingressi, come `parameter` costanti o come registri caricabili.

**Versione corretta** (🧩, con i pesi come ingressi):
```verilog
module neurone (clk, arst, I1, I2, C1, C2, Y);
  input  clk, arst;
  input  signed [7:0] I1, I2, C1, C2;   // ingressi e pesi in Q1.7
  output reg [9:0] Y;                   // uscita in Q3.7

  wire signed [15:0] outM1, outM2;      // prodotti in Q2.14
  wire signed [16:0] outs;              // somma in Q3.14
  wire signed [9:0]  inReg;

  assign outM1 = I1 * C1;
  assign outM2 = I2 * C2;
  assign outs  = outM1 + outM2;
  assign inReg = outs[16 -: 10];        // = outs[16:7]: tolgo 7 bit frazionari

  always @ (posedge clk or posedge arst)
    if (arst) Y <= {(10){1'b0}};
    else      Y <= inReg;
endmodule
```

**Variante con pesi costanti** (🧩):
```verilog
parameter signed [7:0] C1 = 8'sd96;     // 0.75 in Q1.7
parameter signed [7:0] C2 = 8'sd64;     // 0.5  in Q1.7
```

## Trappole

- **Risultati intermedi troppo stretti:** con `outM1` a 8 bit si perderebbe quasi tutto il prodotto; con `outs` a 16 bit si avrebbe overflow nel caso (−1)·(−1)+(−1)·(−1).
- **`signed` dimenticato** su un operando: la moltiplicazione diventa unsigned, e i numeri negativi danno risultati sbagliati.
- **Tenere i bit bassi invece degli alti:** `outs[9:0]` taglierebbe la parte intera e il segno.
- **Confondere `[16 -: 10]` con `[16:10]`:** il primo prende 10 bit (16…7), il secondo 7 bit (16…10).
- **Fili senza driver** come C1 e C2: in simulazione valgono z, e l'uscita diventa x.
- **Nomi sbagliati** (`ck`/`clk`, `arts`/`arst`): conviene `` `default_nettype none `` ([[direttive-di-compilazione-verilog]]).

## Fonti

- Codice mostrato a lezione: `raw/assets/lez007b-verilog-neurone-codice-prof.png` (schermata fornita dallo studente)
- [[verilog-parte-2]], [[verilog-parte-1]]
- [[Lez007_Verilog01.pdf#page=57]] (part-select), [[Lez007_Verilog02.pdf#page=13]] (lista degli eventi), [[Lez007_Verilog02.pdf#page=40]] (non bloccante)

_Aggiornato: 2026-10-08 — creazione: codice del neurone mostrato a fine lezione, con spiegazione_
