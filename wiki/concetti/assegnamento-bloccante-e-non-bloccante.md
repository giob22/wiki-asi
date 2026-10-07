---
tipo: concetto
importanza_esame: alta
prerequisiti: ["descrizione-procedurale-verilog", "tipi-di-dato-verilog", "latch-e-flip-flop"]
fonti_pdf: ["Lez007_Verilog02.pdf#page=19", "Lez007_Verilog02.pdf#page=20", "Lez007_Verilog02.pdf#page=21", "Lez007_Verilog02.pdf#page=22", "Lez007_Verilog02.pdf#page=23", "Lez007_Verilog02.pdf#page=24", "Lez007_Verilog02.pdf#page=25", "Lez007_Verilog02.pdf#page=40"]
---

# Assegnamento bloccante (=) e non bloccante (<=)

## Definizione

> 📄 Fonte: [[Lez007_Verilog02.pdf#page=19]]

Nelle descrizioni procedurali ([[descrizione-procedurale-verilog]]) **l'assegnamento di valore dovrebbe essere l'unico metodo di assegnamento**.
- Due tipi: **bloccante** (operatore **`=`**) e **non bloccante** (operatore **`<=`**).
- L'**operando sinistro** dev'essere una **variabile** (`reg`, [[tipi-di-dato-verilog]]).
- L'**operando destro** può essere un'**espressione**.
- **Nota:** Verilog ammette **altri tipi di assegnamento** dentro le procedure, ma sono considerati **cattiva pratica** per il progetto di circuiti.

```verilog
module myModule (A, B);
  input  wire A;
  output reg  B;          // a sinistra di un assegnamento procedurale: variabile
  always @ (A)
  begin
    B = ~A;               // la slide: un invertitore
  end
endmodule
```

> 📚 Fonte esterna: gli «altri tipi» sono per esempio `assign`/`deassign` e `force`/`release` dentro un blocco procedurale (*procedural continuous assignment*), che si usano solo per il debug in simulazione.

| | **Bloccante `=`** [[Lez007_Verilog02.pdf#page=20]] | **Non bloccante `<=`** [[Lez007_Verilog02.pdf#page=25]] |
|---|---|---|
| Quando cambia la variabile | **subito**, appena l'istruzione viene eseguita | **dopo**: il nuovo valore viene calcolato, ma la variabile viene aggiornata più tardi dal modello di esecuzione |
| Somiglia a… | l'assegnamento dei linguaggi di programmazione | un registro: tutti campionano insieme, poi tutti cambiano insieme |
| Per descrivere circuiti | **non adatto** | **da usare sempre** ([[Lez007_Verilog02.pdf#page=40]]) |
| Esempio (🧩) con a = 1, b = 0 prima del blocco | `a = b; b = a;` → a = 0, poi b = 0 (legge il nuovo a): **a = 0, b = 0** | `a <= b; b <= a;` → entrambi i lati destri letti prima: **a = 0, b = 1**, uno scambio |

## Spiegazione

### L'esempio del registro a scorrimento con il bloccante
> 📄 Fonte: [[Lez007_Verilog02.pdf#page=21]], [[Lez007_Verilog02.pdf#page=22]]

Circuito voluto: due flip-flop D in cascata con lo stesso clock, I → Q1 → Y.

```verilog
module shftReg(clk, I, Y);
  input  wire I, clk;
  output reg  Y;
  reg Q1;
  always @ (posedge clk)
  begin
    Q1 = I;      // bloccante
    Y  = Q1;     // bloccante
  end
endmodule
```

Sul fronte positivo del clock:
1. la procedura si attiva;
2. **Q1 viene aggiornato subito** al nuovo valore di I;
3. **Y prende lo stesso valore di Q1**, quello **appena** aggiornato.

**Risultato:** il primo flip-flop campiona l'ingresso calcolato **prima** del fronte, il secondo quello calcolato **dopo**. Y e Q1 sono identici: in simulazione il registro a scorrimento si comporta come **un solo flip-flop**.

![[lez007b-verilog-p22-bloccante-forme-onda.png]]
*Figura di [[Lez007_Verilog02.pdf#page=22]]: forme d'onda di clk, I, Q1, Y. Q1 e Y (inizialmente X) cambiano insieme a ogni fronte, seguendo I: le frecce mostrano che Y prende il valore di Q1 dello stesso istante.*

#### Derivazione — perché con = Y = Q1
**Fonte:** [[Lez007_Verilog02.pdf#page=21]] (descrizione a parole)
> 🧩 Passaggi espliciti, con I = 1 e Q1 = 0, Y = 0 prima del fronte

$$
\begin{aligned}
&\text{fronte di clk:} && Q1 = 0,\ Y = 0,\ I = 1\\
&Q1 = I \ \Rightarrow\ Q1 = 1 && \text{aggiornato subito (bloccante)}\\
&Y = Q1 \ \Rightarrow\ Y = 1 && \text{legge il Q1 già aggiornato}
\end{aligned}
$$
In un vero registro a 2 stadi, dopo il fronte dovrebbe essere Q1 = 1 e **Y = 0**, il vecchio Q1.

### Ancora peggio: procedure diverse
> 📄 Fonte: [[Lez007_Verilog02.pdf#page=23]], [[Lez007_Verilog02.pdf#page=24]]

```verilog
always @ (posedge clk) begin Q1 = I;  end
always @ (posedge clk) begin Y  = Q1; end
```
- Il problema è **ancora più grave** quando i registri sono definiti in **procedure diverse** o in **moduli diversi**.
- Le procedure sono **concorrenti**: l'**ordine di esecuzione è sconosciuto** e **non dovrebbe alterare il risultato**.

🧩 Con il bloccante invece lo altera:
- se il simulatore esegue prima la procedura di Q1, Y legge il nuovo Q1, e si torna a un solo flip-flop;
- se esegue prima quella di Y, Y legge il vecchio Q1, e il circuito funziona.

Lo stesso codice dà due circuiti diversi a seconda del simulatore: è una ***race condition*** ([[modello-di-esecuzione-verilog]]).

**Il motivo** ([[Lez007_Verilog02.pdf#page=24]]):
- l'evento «posedge clk» **cambia lo stato** del circuito;
- anche l'assegnamento bloccante **genera un evento** che cambia lo stato;
- per descrivere correttamente un circuito **sincrono** bisogna **programmare** (*schedule*) la valutazione degli effetti dei diversi eventi: prima si calcolano tutti i valori nuovi, poi si aggiornano.

### La soluzione: il non bloccante
> 📄 Fonte: [[Lez007_Verilog02.pdf#page=25]]

```verilog
always @ (posedge clk) begin Q1 <= I;  end
always @ (posedge clk) begin Y  <= Q1; end
```
- Il **nuovo valore** di Q1 e di Y viene **calcolato**, ma le variabili **non vengono aggiornate** subito.
- Il **modello di esecuzione** di Verilog garantisce l'aggiornamento corretto dei segnali: Y prende il Q1 di **prima** del fronte, in qualunque ordine vengano eseguite le procedure ([[modello-di-esecuzione-verilog]]).

![[figura-verilog2-shiftreg-bloccante-vs-non.svg]]
*🧩 Figura mia (`output/grafici/genera_figure_verilog2.py`): gli stessi clk e I applicati alle due versioni, con le forme d'onda calcolate nello script.*
- *Con il **bloccante** Q1 e Y sono identici, cioè un solo registro.*
- *Con il **non bloccante** Y è Q1 ritardato di un ciclo, cioè due registri. Y resta X un ciclo in più, finché il primo valore non attraversa entrambi gli stadi.*

![[lez007b-verilog-p25-non-bloccante.png]]
*Figura di [[Lez007_Verilog02.pdf#page=25]]: il registro a scorrimento con `<=` in due procedure separate.*

### Buone pratiche
> 📄 Fonte: [[Lez007_Verilog02.pdf#page=40]]

- **Usare sempre l'assegnamento non bloccante per descrivere i circuiti.** Il bloccante si può usare negli `initial` e nelle procedure **non sintetizzabili**, cioè nei testbench.
- In simulazione, fornire sempre i nuovi ingressi e controllare i risultati **quando il circuito è in uno stato stabile** ([[system-task-verilog]]).

> ⚠️ **Incongruenza fra slide:** l'esempio di [[Lez007_Verilog02.pdf#page=19]] descrive un invertitore **combinatorio** con il bloccante (`B = ~A;`), mentre [[Lez007_Verilog02.pdf#page=40]] dice di usare **sempre** il non bloccante per descrivere circuiti. 🧩 Per questo corso conviene seguire la regola di p.40 e scrivere `B <= ~A;`.
> 📚 Fonte esterna: in letteratura è diffusa una regola diversa, «non bloccante per la logica sequenziale, bloccante per la combinatoria in `always @(*)`». All'esame vale quella del docente.

> 🎯 Esame: differenza fra `=` e `<=`; perché il registro a scorrimento con `=` diventa un solo flip-flop; perché con procedure separate il risultato dipende dall'ordine; quale assegnamento usare per i circuiti e quale nei testbench.

## Perché importa

È la differenza fra descrivere **registri che campionano tutti insieme**, come nei circuiti sincroni della Lez006 ([[latch-e-flip-flop]], [[parametri-di-timing-flip-flop]]), e una sequenza di istruzioni in stile C, che non corrisponde all'hardware.

## Connessioni

- [[descrizione-procedurale-verilog]]: dove si usano gli assegnamenti.
- [[modello-di-esecuzione-verilog]]: la coda degli eventi non bloccanti che rende corretto `<=`.
- [[tipi-di-dato-verilog]]: a sinistra solo variabili (`reg`).
- [[flip-flop-master-slave]]: il registro vero campiona sul fronte e cambia dopo il clock-to-q; il `<=` riproduce questo comportamento in simulazione.

## Fonti

- [[verilog-parte-2]]
- [[Lez007_Verilog02.pdf#page=19]] – [[Lez007_Verilog02.pdf#page=25]], [[Lez007_Verilog02.pdf#page=40]]

_Aggiornato: 2026-10-07 — creazione da ingest Lez007_Verilog02.pdf_
