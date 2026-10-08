---
tipo: concetto
importanza_esame: alta
prerequisiti: ["descrizione-procedurale-verilog", "assegnamento-bloccante-e-non-bloccante"]
fonti_pdf: ["Lez007_Verilog03.pdf#page=2", "Lez007_Verilog03.pdf#page=17"]
---

# Controllo di flusso: if-else, case, casez, casex, cicli

## Definizione

> 📄 Fonte: [[Lez007_Verilog03.pdf#page=2]]

Condizionali (`if-else`), decisioni a più vie (`case`, `casez`, `casex`) e cicli (`forever`, `repeat`, `while`, `for`). **Si usano solo dentro le procedure.**

## Spiegazione

### if-else
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=3]], [[Lez007_Verilog03.pdf#page=4]]

```
if (<expr 1>) <istruzione o blocco begin…end>
else if (<expr 2>) <…>
else <…>
```
- `else if` ed `else` si possono omettere.
- Un'espressione è **vera** se il risultato è diverso da zero e **senza x né z**.
- Si esegue **un solo** blocco: quello della prima espressione vera.
- È **logica combinatoria** solo se le espressioni **coprono tutti i casi**, compresi x e z; **altrimenti descrive una memoria**. L'**else** garantisce la copertura.

```verilog
always @ (A or B)
  if (A & B) C <= 1'b0;
  else       C <= 1'b1;     // NAND: senza else, C conserverebbe il valore → memoria
```

### Il modello del registro
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=5]]

Un registro si descrive **sempre** così (arst = reset asincrono, rst = reset sincrono):
```verilog
always @ (posedge clk or posedge arst)
begin
  if (arst)        Q <= 8'd0;
  else if (rst)    Q <= 8'd0;
  else             Q <= D;
end
```
- Il reset **sincrono non è nella lista degli eventi**.
- `arst` si valuta **per primo**: ha priorità e tiene il registro resettato anche su un fronte di clock.
- Se `arst` è falso, la procedura è partita per il clock, e si può controllare `rst`.
- Si usa `<=` per evitare le race.

È la versione Verilog di [[reset-sincrono-e-asincrono]].

### case
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=6]] – [[Lez007_Verilog03.pdf#page=9]]

```
case (<case expression>)
  <value list 1> : <istruzione o blocco>
  <value list 2> : <istruzione o blocco>
  default        : <istruzione o blocco>
endcase
```
- I rami sono **mutuamente esclusivi**: se ne esegue uno solo.
- Una **value list** è una lista di espressioni separate da virgole (`8'd0, 8'd1 :`), in **OR** fra loro.
- Le liste si controllano **in ordine**: vince la **prima** che coincide.
- Nei circuiti si usano **costanti** nelle liste. Espressione e liste possono contenere **x** e **z**.
- **`default`** è opzionale: si esegue se nessuna lista coincide.

✍️ Appunto di p.7 sul default: «assicura che non ci siano memorie nel circuito sintetizzato».

### Decoder, case combinatorio, case con memoria
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=10]] – [[Lez007_Verilog03.pdf#page=12]]

```verilog
module myDecoder (ctrl, mybus);          // ctrl a 4 bit → un solo filo a 1 su 8
input [3:0] ctrl;
output reg [7:0] mybus;
always @ (ctrl)
  case (ctrl)
    4'd0:    mybus <= 8'b0000_0001;
    4'd1:    mybus <= 8'b0000_0010;
    …
    4'd6:    mybus <= 8'b0100_0000;
    default  mybus <= 8'b1000_0000;      // ctrl da 7 a 15
  endcase
endmodule
```
- Con il **default** l'uscita è definita per **ogni** ingresso: è un **blocco combinatorio**, senza memoria.
- Lo stesso codice può fare da **ROM**. ✍️ Appunto: «non è una memoria».

**Questo invece NON è combinatorio** (p.11):
```verilog
always @ (A)
  case (A)
    1'b0:    Y[0] <= 1'b1;
    default  Y[1] <= 1'b1;      // nessun ramo assegna tutte le uscite → Y ricorda
  endcase
```
![[figura-verilog3-case-memoria.svg]]
*🧩 Figura mia: dopo il primo A = 1, Y resta 11 per sempre.*

**Il case è combinatorio quando** (p.12):
1. la case expression contiene **tutti gli ingressi**;
2. non usa **posedge** né **negedge**;
3. i segnali modificati sono le **uscite**;
4. **tutte le uscite** sono definite **per ogni valore** della case expression.

### case nel testbench e priority encoder
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=13]], [[Lez007_Verilog03.pdf#page=14]]

Nel testbench il case riconosce i valori sconosciuti e flottanti:
```verilog
case (generatedSignal)
  1'bx:    $display("signal is unknown");
  1'bz:    $display("signal is floating");
  default  $display("signal is %b", generatedSignal);
endcase
```
La case expression può essere una **costante**. È il caso del **priority encoder**, in cui almeno un bit di mybus è a 1, e vince il primo bit a 1 nell'ordine delle liste:
```verilog
case (1'b1)
  mybus[0]: ctrl <= 2'b00;
  mybus[1]: ctrl <= 2'b01;
  mybus[2]: ctrl <= 2'b10;
  default   $display("error detected");
endcase
```

### casez e casex
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=15]], [[Lez007_Verilog03.pdf#page=16]]

I **do-not-care** sono bit che non servono a calcolare l'uscita. Nel priority encoder, se mybus[0] = 1 gli altri bit non contano.
- **`casez`**: i bit **z** sono do-not-care. Il simbolo `?` si usa al posto di z.
- **`casex`**: i bit **z e x** sono do-not-care.

```verilog
casez (mybus)
  3'b??1:  ctrl <= 2'b00;
  3'b?10:  ctrl <= 2'b01;
  3'b100:  ctrl <= 2'b10;
  default  $display("error detected");
endcase
```
![[figura-verilog3-decoder-encoder.svg]]
*🧩 Figura mia: la tabella completa del decoder e del priority encoder.*

🧩 Con mybus = 000 il default non assegna `ctrl`. Per la regola di p.12 sarebbe una memoria: in un circuito il default deve assegnare un valore.

### Cicli
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=17]]

| Ciclo | Comportamento |
|---|---|
| `forever <blocco>` | ripete per sempre (per es. `forever #5 clk = ~clk;`) |
| `repeat (n) <blocco>` | ripete n volte; se n è x o z, zero volte |
| `while (expr) <blocco>` | ripete finché expr è vera |
| `for (init; expr; step) <blocco>` | esegue init; finché expr è vera esegue il blocco e poi step |

> 🎯 Esame: quando if e case sono combinatori e quando descrivono memoria; il modello del registro; case, casez, casex; i cicli.

## Connessioni

- [[reset-sincrono-e-asincrono]], [[array-e-memorie-verilog]] (la ROM in stile decoder), [[latch-e-flip-flop]] (le memorie non volute sono latch)

## Fonti

- [[verilog-parte-3]]

_Aggiornato: 2026-10-08 — riscritta in forma compatta_
