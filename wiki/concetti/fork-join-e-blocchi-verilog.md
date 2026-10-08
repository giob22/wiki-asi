---
tipo: concetto
importanza_esame: media
prerequisiti: ["descrizione-procedurale-verilog", "task-e-funzioni-verilog"]
fonti_pdf: ["Lez007_Verilog03.pdf#page=29", "Lez007_Verilog03.pdf#page=30", "Lez007_Verilog03.pdf#page=31", "Lez007_Verilog03.pdf#page=32", "Lez007_Verilog03.pdf#page=33", "Lez007_Verilog03.pdf#page=34"]
---

# fork-join, blocchi con nome e disable in Verilog

## Definizione

> 📄 Fonte: [[Lez007_Verilog03.pdf#page=29]]

```
fork
  <variables and parameters declaration>
  <parallel block>
join
```

| Regola | Esempio (🧩) |
|---|---|
| Un **blocco parallelo** è simile a uno sequenziale, ma **tutte le istruzioni vengono eseguite in modo concorrente** | `fork a = 1; b = 1; join` → a e b vengono assegnati «insieme» |
| Tutte le istruzioni **iniziano allo stesso tempo di simulazione** | `fork #5 a = 1; #10 b = 1; join` partito a t = 0: a cambia a 5, b a 10 |
| Più **task** avviati in parallelo hanno lo **stesso tempo di partenza** | i due `delay_childs` qui sotto partono entrambi a t = 0 |
| Le istruzioni **dopo il `join`** aspettano che **tutto** il blocco parallelo sia finito | nell'esempio sopra, ciò che segue il join parte a t = 10, quando finisce il ramo più lungo |

🧩 **Confronto con begin-end:** `begin #5 a = 1; #10 b = 1; end` cambia a a t = 5 e b a t = 15, perché i ritardi si sommano. Con `fork … join` i ritardi partono tutti da 0, quindi b cambia a t = 10.

## Spiegazione

### L'esempio di fork-join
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
  initial
    begin
      fork
        delay_childs(.myNum(1),.myDel(2));
        delay_childs(.myNum(2),.myDel(1));
      join
      $display("%fns: exit from fork\n",$realtime());
    end
endmodule
```
- Le **2 istanze** di `delay_childs` partono **allo stesso tempo** di simulazione.
- Il task è **`automatic`**, **altrimenti il valore degli ingressi sarebbe lo stesso** per le due chiamate ([[task-e-funzioni-verilog]]).
- La prima istanza dura **2 ns**, la seconda **1 ns**.

Risultato:
```
1.000000ns: terminated child # 2
2.000000ns: terminated child # 1
2.000000ns: exit from fork
```
🧩 Il figlio 2 finisce prima, a 1 ns, perché ha il ritardo più breve. Il join aspetta il figlio più lento (2 ns), quindi l'uscita dal fork è a 2 ns.
🧩 Senza `automatic`, myNum e myDel sarebbero variabili uniche, condivise. La seconda chiamata le sovrascriverebbe (2, 1), ed entrambe le esecuzioni aspetterebbero 1 ns e stamperebbero «child # 2».

![[figura-verilog3-fork-join.svg]]
*🧩 Figura mia (`output/grafici/genera_figure_verilog3.py`).*
- *In alto le due chiamate del task partono insieme a 0 ns e il join aspetta la più lunga.*
- *In basso i due rami annidati di p.34, che aspettano il fronte di salita (10 ns) e quello di discesa (20 ns) del clock.*

### Blocchi con nome e disable
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=32]], [[Lez007_Verilog03.pdf#page=33]]

- I blocchi sequenziali e paralleli sono **molto simili**, e possono avere un'**etichetta** (un nome):
  - così possono avere **variabili locali, parametri**, ecc.;
  - un blocco con nome può essere **argomento** di alcuni task e funzioni;
  - il nome si scrive **«: nome»** dopo `begin` (blocchi sequenziali) o dopo `fork` (paralleli).
- Il comando **`disable`** ferma l'esecuzione di un blocco con nome:
  ```verilog
  begin : block_name
    rega = regb;
    disable block_name;
    regc = rega; // this assignment will never execute
  end
  ```
- `disable` può fermare anche l'esecuzione di un **task**:
  ```verilog
  task proc_a;
  begin
    // some code
    if (a == 0)
      disable proc_a; // return if true
  end
  endtask
  ```

🧩 Usato così, `disable` è il `return` o il `break` dei linguaggi di programmazione. Esempio di ciclo interrotto:
```verilog
begin : cerca
  for (i = 0; i < 16; i = i + 1)
    if (mem[i] == 8'hFF) disable cerca;   // esce appena trova 8'hFF
end
```

### Blocchi annidati
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=34]]

**Blocchi sequenziali e paralleli si possono annidare in qualunque ordine.**
```verilog
`timescale 1ns/1ps
module nestedBlocks();
  reg clk = 1'b0;
  initial
    begin
      fork
        @(negedge clk)
          begin
            $display("%fns: negedge clk triggered\n",$realtime());
          end
        @ (posedge clk)
          begin
            $display("%fns: posedge clk triggered\n",$realtime());
          end
      join
      $display("%fns: exit from fork\n",$realtime());
    end

  initial
    begin
      #10;
      clk = 1'b1;
      #10;
      clk = 1'b0;
    end
endmodule
```
- Un **blocco parallelo** è annidato nel blocco sequenziale del **primo** `initial`.
- **Due blocchi sequenziali** sono annidati nel blocco parallelo ed eseguiti in modo **concorrente**.

Risultato della simulazione:
```
10.000000ns: posedge clk triggered
20.000000ns: negedge clk triggered
20.000000ns: exit from fork
```
🧩 Entrambi i rami partono a 0 e restano fermi in attesa del loro evento. clk sale a 10 ns (ramo posedge) e scende a 20 ns (ramo negedge). Il join esce quando finisce il secondo, a 20 ns.

> 🎯 Esame: semantica di fork-join e differenza da begin-end; quando si esce dal join; perché il task dell'esempio dev'essere automatic; disable.

## Perché importa

Nei testbench serve fare più cose in parallelo: generare il clock, applicare gli stimoli, controllare le uscite, mettere un limite di tempo. fork-join lo permette dentro una sola procedura. Non si usa per descrivere circuiti: nel circuito il parallelismo c'è già, perché tutti gli item sono concorrenti ([[modulo-verilog]]).

## Connessioni

- [[task-e-funzioni-verilog]]: task automatic.
- [[descrizione-procedurale-verilog]]: blocchi sequenziali begin-end, eventi @, ritardi #.
- [[system-task-verilog]]: `$display` e `$realtime` negli esempi.

## Fonti

- [[verilog-parte-3]]
- [[Lez007_Verilog03.pdf#page=29]] – [[Lez007_Verilog03.pdf#page=34]]

_Aggiornato: 2026-10-08 — creazione da ingest Lez007_Verilog03.pdf_
