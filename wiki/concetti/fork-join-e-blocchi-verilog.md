---
tipo: concetto
importanza_esame: media
prerequisiti: ["task-e-funzioni-verilog"]
fonti_pdf: ["Lez007_Verilog03.pdf#page=29", "Lez007_Verilog03.pdf#page=34"]
---

# fork-join, blocchi con nome e disable

## Definizione

> 📄 Fonte: [[Lez007_Verilog03.pdf#page=29]]

```
fork
  <dichiarazioni>
  <blocco parallelo>
join
```
- Nel **blocco parallelo** tutte le istruzioni partono **allo stesso tempo** di simulazione, anche se sono task.
- Le istruzioni dopo il **`join`** aspettano che **tutto** il blocco sia finito.

🧩 `fork #5 a = 1; #10 b = 1; join` cambia a a 5 e b a 10. Con `begin … end` b cambierebbe a 15.

## Spiegazione

### Esempio
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=30]], [[Lez007_Verilog03.pdf#page=31]]

```verilog
`timescale 1ns/1ps
module forkTest();
  task automatic delay_childs;
    input integer myNum;
    input time myDel;
    begin
      #myDel;
      $display("%fns: terminated child # %d\n",$realtime(),myNum);
    end
  endtask
  initial begin
    fork
      delay_childs(.myNum(1),.myDel(2));
      delay_childs(.myNum(2),.myDel(1));
    join
    $display("%fns: exit from fork\n",$realtime());
  end
endmodule
```
Output: `1.000000ns: terminated child # 2` · `2.000000ns: terminated child # 1` · `2.000000ns: exit from fork`.
- Le due istanze partono insieme; la prima dura 2 ns, la seconda 1 ns.
- Il task è **automatic**, altrimenti le due chiamate vedrebbero gli stessi ingressi.

![[figura-verilog3-fork-join.svg]]
*🧩 Figura mia: i rami del fork-join e dei blocchi annidati di p.34 nel tempo.*

### Blocchi con nome, disable, annidamento
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=32]] – [[Lez007_Verilog03.pdf#page=34]]

- Un blocco può avere un **nome**, scritto `: nome` dopo `begin` o `fork`. Così può avere variabili locali e fare da argomento di task e funzioni.
- **`disable nome;`** ferma un blocco con nome, o un task:
```verilog
begin : block_name
  rega = regb;
  disable block_name;
  regc = rega;          // non viene mai eseguita
end
```
- Blocchi sequenziali e paralleli si possono **annidare** in qualunque ordine. Nell'esempio di p.34 un `fork` contiene due blocchi che aspettano `@(negedge clk)` e `@(posedge clk)`. Con clk che sale a 10 ns e scende a 20 ns, l'output è: posedge a 10 ns, negedge a 20 ns, uscita dal fork a 20 ns.

> 🎯 Esame: fork-join contro begin-end; quando si esce dal join; perché serve automatic; disable.

## Connessioni

- [[task-e-funzioni-verilog]], [[descrizione-procedurale-verilog]]

## Fonti

- [[verilog-parte-3]]

_Aggiornato: 2026-10-08 — riscritta in forma compatta_
