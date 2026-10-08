---
tipo: concetto
importanza_esame: media
prerequisiti: ["descrizione-procedurale-verilog"]
fonti_pdf: ["Lez007_Verilog03.pdf#page=18", "Lez007_Verilog03.pdf#page=28"]
---

# Task e funzioni in Verilog

## Definizione

> 📄 Fonte: [[Lez007_Verilog03.pdf#page=18]]

Task e funzioni eseguono procedure comuni da più punti e spezzano procedure lunghe. Hanno argomenti d'ingresso e d'uscita.

| | Funzione | Task |
|---|---|---|
| Tempo | si esegue in **una** unità di tempo | può contenere **controlli del tempo** (`#`, `@`) |
| Chiamate | **non** può attivare un task | può attivare task e funzioni |
| Argomenti | almeno un **input**; **nessun output né inout** | zero o più, di **qualunque** tipo |
| Ritorno | **un** valore: si usa nelle espressioni | nessun valore |

## Spiegazione

### Task
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=19]] – [[Lez007_Verilog03.pdf#page=25]]

```verilog
task my_task (input a, b, inout c, output d,e);   // oppure le porte nel corpo
  begin
    d = a ^ c;
    e = b & c;
    c = (a) ? 1'b1 : 1'b0;
  end
endtask
```
- Gli **input** si possono solo leggere, gli **output** solo scrivere.
- Gli input vengono **letti all'inizio**, gli output **scritti alla fine**: per questo sono sicuri **solo gli assegnamenti bloccanti**.
- Il task si dichiara **nel modulo** e si attiva **dentro una procedura**. Gli argomenti si passano **nell'ordine della dichiarazione**: `my_task(myA, myB, myC, myD, myE);`.

Esempio della slide: myA = 1, myB = 0, myC = 1, poi due chiamate (la seconda con myA = 0). Risultato:
```
A: 1, B: 0, C: 1, D: x, E: x      // prima della chiamata
A: 1, B: 0, C: 1, D: 0, E: 0      // d = 1^1 = 0, e = 0&1 = 0, c = 1
A: 0, B: 0, C: 0, D: 1, E: 0      // d = 0^1 = 1 (c letto all'inizio), c = 0
```

**Task statici e automatic** (p.25):
- i task sono **statici**: le variabili dichiarate sono **condivise** fra tutte le esecuzioni contemporanee;
- con **`automatic`** il task è **rientrante**, e ogni esecuzione ha le sue copie ([[fork-join-e-blocchi-verilog]]).

### Funzioni
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=26]] – [[Lez007_Verilog03.pdf#page=28]]

- Le porte sono **solo input**.
- L'intestazione `function [range] nome` dichiara implicitamente l'**uscita**: il valore si restituisce assegnandolo al nome.

```verilog
function [7:0] getbyte(input [15:0] address);
begin
  getbyte = result_expression;
end
endfunction

function automatic integer factorial;        // ricorsiva: serve automatic
input [31:0] operand;
if (operand >= 2) factorial = factorial (operand - 1) * operand;
else              factorial = 1;
endfunction
```
🧩 factorial(4) = 4·3·2·1 = 24. Le chiamate sono annidate, e ognuna ha bisogno del suo `operand`: per questo serve `automatic`.

> 🎯 Esame: le 4 differenze; argomenti dei task (input all'inizio, output alla fine); `automatic`.

## Connessioni

- [[descrizione-procedurale-verilog]], [[fork-join-e-blocchi-verilog]]

## Fonti

- [[verilog-parte-3]]

_Aggiornato: 2026-10-08 — riscritta in forma compatta_
