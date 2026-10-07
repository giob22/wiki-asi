---
tipo: concetto
importanza_esame: media
prerequisiti: ["verilog", "progettazione-gerarchica"]
fonti_pdf: ["Lez007_Verilog01.pdf#page=5", "Lez007_Verilog01.pdf#page=6", "Lez007_Verilog01.pdf#page=7", "Lez007_Verilog01.pdf#page=8", "Lez007_Verilog01.pdf#page=9"]
---

# Struttura di un progetto Verilog: file, container, gerarchia

## Definizione

> 📄 Fonte: [[Lez007_Verilog01.pdf#page=5]] – [[Lez007_Verilog01.pdf#page=7]]

Un progetto Verilog/SystemVerilog è formato da:
- **più file**;
- una descrizione **mista Verilog-SystemVerilog** (file `.v` e `.sv`);
- file **collegati** fra loro con **direttive di compilazione** (*compiler directives*) o con **script**.

**Ogni file è una lista di blocchi** (***container***), ciascuno preceduto da eventuali direttive di compilazione e formato da un'interfaccia e da una descrizione.

| Container | Linguaggio | Sintetizzabile? | Esempio (🧩) |
|---|---|---|---|
| **`module`** [[Lez007_Verilog01.pdf#page=7]] | Verilog | **può** esserlo | `module somma (a, b, s); ... assign s = a + b; endmodule` → con a = 3, b = 4 l'hardware dà s = 7 |
| **`program`** [[Lez007_Verilog01.pdf#page=7]] | SystemVerilog | **no** | `program test; initial $display("inizio"); endprogram` → stampa un messaggio in simulazione, non diventa hardware |
| **`interface`** [[Lez007_Verilog01.pdf#page=7]] | SystemVerilog | **di solito sì** | `interface bus_dati; logic [7:0] dato; logic valido; endinterface` → 9 fili raggruppati sotto un solo nome |

**Esempio dei tre container** (🧩; 📚 la sintassi di `program` e `interface` è SystemVerilog, che nel corso non si usa):
```verilog
module somma (a, b, s);        // module: descrive un blocco di circuito
  input  [7:0] a, b;
  output [7:0] s;
  assign s = a + b;
endmodule

program test_somma;            // program (SV): solo verifica, non sintetizzabile
  initial $display("inizio del test");
endprogram

interface bus_dati;            // interface (SV): un gruppo di segnali riusabile
  logic [7:0] dato;
  logic       valido;
endinterface
```

Le **direttive di compilazione** si scrivono con l'**apice inverso** `` ` `` davanti, il carattere di codice **ASCII 96** ([[Lez007_Verilog01.pdf#page=7]]).
> 📚 Fonte esterna (standard IEEE 1364): esempi di direttive sono `` `include `` (inserisce un altro file), `` `define `` (definisce una macro), `` `timescale `` (unità di tempo della simulazione).

**Esempio di direttive** (🧩; 📚 IEEE 1364):
```verilog
`timescale 1ns/1ps      // nei ritardi #N l'unità è 1 ns, la precisione 1 ps
`define LARGHEZZA 16    // macro: ogni `LARGHEZZA nel codice diventa 16
`include "b_op.v"       // copia qui il contenuto del file b_op.v

module myModule (A, Z);
  input  [`LARGHEZZA-1:0] A;   // diventa [15:0]
  output [`LARGHEZZA-1:0] Z;
  assign Z = A;
endmodule
```
Il carattere `` ` `` è l'apice inverso (ASCII 96), da non confondere con l'apostrofo `'` dei numeri come `8'hFF`.
Dettagli su portata delle direttive, `` `include `` e `` `timescale `` (unità e precisione): [[direttive-di-compilazione-verilog]] (Lez007_Verilog02).

![[lez007-verilog-p5-struttura-progetto.png]]
*Figura di [[Lez007_Verilog01.pdf#page=5]]: quattro file (tre `.v` e un `.sv`) collegati da frecce. Sotto, ✍️ gli appunti: «i file vanno collegati: direttive (pragma) / script di configurazione di simulazione o sintesi»; in verde «meglio evitarle» vicino alle direttive e «ho un'organizzazione migliore» sotto gli script; «2 tipi di file: sintesi / simulazione, verifica, testing».*

![[lez007-verilog-p7-container-direttive.png]]
*Figura di [[Lez007_Verilog01.pdf#page=7]]: un file è una sequenza di container; ognuno è preceduto da una `` `<compiler directive> `` ed è formato da «Container Interface» e «Container description». In basso: «ASCII: 96».*

## Spiegazione

### Codice sintetizzabile e non sintetizzabile
> 📄 Fonte: [[Lez007_Verilog01.pdf#page=6]]

I file servono a due scopi: **simulazione** e **sintesi**. La regola: **tenere separate le strutture sintetizzabili da quelle non sintetizzabili**.

✍️ Appunti di [[Lez007_Verilog01.pdf#page=5]] (da verificare): due tipi di file, quelli per la **sintesi** e quelli per **simulazione, verifica, testing**. Per collegare i file, gli **script** di configurazione di simulazione o di sintesi danno «un'organizzazione migliore» delle direttive, che sarebbe «meglio evitare».
🧩 È coerente con [[Lez007_Verilog01.pdf#page=9]]: niente inclusioni annidate fra file, sarà il testbench o lo script a includerli tutti.

### Progettazione gerarchica
> 📄 Fonte: [[Lez007_Verilog01.pdf#page=8]]

- La **gerarchia** serve a **progettare** e a **verificare** più facilmente ([[progettazione-gerarchica]]).
- **La gerarchia è indipendente dall'organizzazione in file:** si realizza con **istruzioni dentro i container**. Un modulo ne contiene un altro **istanziandolo** ([[module-items-verilog]]), non perché sta nello stesso file.
- **Top-level del circuito:** il container più esterno del circuito. **Tutto ciò che contiene dev'essere sintetizzabile.**
- **Top-level della simulazione:** il **testbench**, che contiene il circuito e lo pilota.

**Esempio di gerarchia, con i file** (🧩):
```verilog
// file alu.v — TOP-LEVEL DEL CIRCUITO: solo codice sintetizzabile
module alu (A, B, Z);
  input  [15:0] A, B;
  output [15:0] Z;
  aritm u_aritm (A, B, Z);      // sotto-modulo: la gerarchia nasce dall'istanza
endmodule

// file aritm.v — sotto-modulo, sintetizzabile
module aritm (A, B, Z);
  input  [15:0] A, B;
  output [15:0] Z;
  assign Z = A + B;
endmodule

// file tb_alu.sv — TOP-LEVEL DELLA SIMULAZIONE (testbench): non sintetizzabile
module tb_alu;
  reg  [15:0] A, B;
  wire [15:0] Z;
  alu dut (A, B, Z);            // il circuito da provare
  initial begin
    A = 16'd3;  B = 16'd4;
    #10 $display("Z = %d", Z);  // dopo 10 unità di tempo stampa 7
  end
endmodule
```
La gerarchia è tb_alu → alu → aritm. Per la sintesi si danno solo `alu.v` e `aritm.v`, per la simulazione tutti e tre i file.

![[lez007-verilog-p8-progettazione-gerarchica.png]]
*Figura di [[Lez007_Verilog01.pdf#page=8]]:*
- *«module 1» contiene «program 1», «module 2» e «Interface 1» e «Interface 2»; «module 2» contiene «module 3» e «module 4», collegati alle interfacce.*
- *A sinistra il **circuito**, il cui top-level è «module 2», con la nota «Everything within must be synthesizable». A destra il top-level della **simulazione**, «module 1», cioè il **testbench**.*
- *✍️ In alto: «5 tipi di container ⇒ noi utilizzeremo solo il Module».*

> ⚠️ ✍️ **«5 tipi di container» non corrisponde a nessuno standard** (verificato il 2026-10-07). Le slide ne nominano tre: `module`, `program`, `interface` ([[Lez007_Verilog01.pdf#page=7]]).
> 📚 Fonte esterna: lo standard SystemVerilog chiama questi blocchi *design element*.
> - In una bozza dello standard la definizione è: «a design element is a SystemVerilog **module**, **program**, **interface**, **package**, **primitive** or **configuration**», cioè **6** ([Accellera, sv-bc 6293](https://accellera.org/images/eda/sv-bc/6293.html)).
> - IEEE 1800-2009 aggiunge il **`checker`**: i container diventano **7**, cioè `module`, `program`, `interface`, `checker`, `package`, `primitive`, `config` ([COMP.CE.250, Tampere University](https://plus.tuni.fi/graderA/static/compce250-compce250-spring-2026/lec/COMP.CE.250-2-systemverilog-intro_ALL.pdf)).
> - Nel solo Verilog (IEEE 1364) sono di meno: `module`, `primitive` (le UDP, [[module-items-verilog]]) e, da Verilog-2001, `config`.
>
> 🧩 **Da dove può venire il 5.** Nell'appunto il numero è chiaramente un 5, quindi l'eventuale errore è avvenuto mentre si prendeva l'appunto. Ipotesi, dalla più probabile:
> 1. **i 5 tipi di module item:** la tabella di [[Lez007_Verilog01.pdf#page=40]] elenca esattamente **5 tipi di item** (continuous assign, module instance, procedural description, gate e UDP instance, generate; [[module-items-verilog]]). L'appunto mette insieme probabilmente due frasi del docente: «ci sono 5 tipi di item» e «useremo solo il module» come container. Il secondo concetto è di questa slide, il primo di p.40;
> 2. **i blocchi della figura:** lo schema di questa slide contiene 5 container che non sono interfacce (module 1, program 1, module 2, module 3, module 4);
> 3. un numero sentito male a lezione.
>
> **Versione da usare all'esame:** i tipi di container delle slide sono **3** (`module`, `program`, `interface`). Nel corso si usa **solo il `module`**.

🧩 **Perché il testbench sta fuori dal circuito:** il testbench genera gli ingressi e osserva le uscite. Usa costrutti di simulazione (tempi, valori iniziali, stampa) che non diventano hardware ([[tipi-di-dato-verilog]]). Mettendolo **sopra** il top-level del circuito, la sintesi può prendere solo il circuito.

### Regole pratiche
> 📄 Fonte: [[Lez007_Verilog01.pdf#page=9]]

- Tenere i container **sintetizzabili** e **non sintetizzabili** in **file distinti**: simulazione e sintesi sono più facili da gestire.
- **Evitare le inclusioni annidate:** usare il testbench (o gli script) per includere **tutti** i file.
- **Definire sempre il container top-level** del circuito.
- **Creare un testbench per ogni modulo o sotto-modulo** che deve essere verificato.

**Esempio: perché evitare le inclusioni annidate** (🧩, con i moduli della lezione).

Da evitare:
```verilog
// file myModule.v
`include "b_op.v"            // myModule include il suo sotto-modulo
module myModule (...);  ...  b_op u_bop (...);  ...  endmodule

// file tb_myModule.sv
`include "b_op.v"            // il testbench include b_op per provarlo da solo...
`include "myModule.v"        // ...e myModule, che include di nuovo b_op.v
module tb_myModule;  ...  endmodule
```
Il compilatore vede `module b_op` **due volte** e si ferma con un errore di definizione doppia. In più, guardando il testbench non si capisce che `b_op.v` entra due volte, e se un file del circuito includesse un file di sola simulazione la sintesi fallirebbe.

Corretto:
```verilog
// b_op.v e myModule.v: nessun `include
// tb_myModule.sv: l'unico punto che include i file
`include "b_op.v"
`include "myModule.v"
module tb_myModule;  ...  endmodule
```
Istanziare non vuol dire includere: per scrivere `b_op u_bop (...)` dentro `myModule` basta che `b_op` venga compilato da qualche parte. In alternativa, nessun file contiene `` `include `` e lo **script** passa al tool la lista dei file. Per la sintesi la lista non comprende il testbench.

🧩 **Esempio** (la demo di [[Lez007_Verilog01.pdf#page=59]], [[verilog-modulo-e-testbench]]): il file `design.sv` contiene il modulo `LU`, cioè il circuito; il file `testbench.sv` contiene il modulo `tb_LU`, che istanzia `LU` e ne pilota gli ingressi.

> 🎯 Esame: come si organizza un progetto in file e container; perché la gerarchia non dipende dai file; differenza fra top-level del circuito e testbench; perché separare sintetizzabile e non sintetizzabile.

## Perché importa

È l'equivalente in codice della [[progettazione-gerarchica]] della Lez002: il blocco aritmetico dell'ALU diventa un `module`, il suo sotto-blocco `b_op` un modulo istanziato ([[modulo-verilog]]).

## Connessioni

- [[verilog]]: il linguaggio.
- [[modulo-verilog]]: il container usato nel corso.
- [[module-items-verilog]]: l'istanza di modulo, con cui si costruisce la gerarchia.
- [[progettazione-gerarchica]], [[flusso-di-progetto-semicustom]]: simulazione pre-layout e sintesi logica partono da questi file ([[Lez002-TecnicheDiProgetto.pdf#page=22]]).

## Fonti

- [[verilog-parte-1]]
- [[Lez007_Verilog01.pdf#page=5]] – [[Lez007_Verilog01.pdf#page=9]]

_Aggiornato: 2026-10-06 — creazione da ingest Lez007_Verilog01.pdf_
_Aggiornato: 2026-10-07 — verificato il numero di container (standard IEEE 1800)_
_Aggiornato: 2026-10-07 — ipotesi sull'origine dell'appunto «5 tipi di container»_
_Aggiornato: 2026-10-07 — «5 tipi»: probabilmente i 5 tipi di module item (p.40)_
_Aggiornato: 2026-10-07 — esempi di codice per ogni definizione_
_Aggiornato: 2026-10-07 — colonna di esempi nelle tabelle_
_Aggiornato: 2026-10-07 — collegamenti e integrazioni dalla Lez007_Verilog02 (parte 2)_
