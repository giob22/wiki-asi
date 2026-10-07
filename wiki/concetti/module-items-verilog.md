---
tipo: concetto
importanza_esame: alta
prerequisiti: ["modulo-verilog", "tipi-di-dato-verilog"]
fonti_pdf: ["Lez007_Verilog01.pdf#page=39", "Lez007_Verilog01.pdf#page=40", "Lez007_Verilog01.pdf#page=41", "Lez007_Verilog01.pdf#page=42", "Lez007_Verilog01.pdf#page=43", "Lez007_Verilog01.pdf#page=44", "Lez007_Verilog01.pdf#page=45", "Lez007_Verilog01.pdf#page=46", "Lez007_Verilog01.pdf#page=47"]
---

# Module item e continuous assign

## Definizione

> 📄 Fonte: [[Lez007_Verilog01.pdf#page=39]], [[Lez007_Verilog01.pdf#page=40]]

I **module item** sono le istruzioni che descrivono la **funzionalità** del circuito dentro un modulo ([[modulo-verilog]]). Ne esistono vari tipi. **Alcuni non si usano mai per la sintesi** e non vengono mostrati nel corso.

| Tipo di item | Nota ([[Lez007_Verilog01.pdf#page=40]]) | Dettaglio | Esempio (🧩, con a = 1, b = 0) |
|---|---|---|---|
| **Continuous assign** [[Lez007_Verilog01.pdf#page=41]] | assegna un **driver** a una **net** | **va sempre preferito**. Descrive la funzionalità del circuito che pilota un nodo. **Solo per logica combinatoria** | `assign y = a & b;` → y = 1 & 0 = 0; se b passa a 1, y diventa subito 1 |
| **Module instance** [[Lez007_Verilog01.pdf#page=42]] | aggiunge un **sotto-modulo** alla gerarchia | il sotto-circuito `b_op` si può definire in un altro file come modulo e usare nel modulo corrente come **istanza** | `and2 u_and (a, b, y);` → una copia del modulo and2, y = 0 |
| **Procedural description** [[Lez007_Verilog01.pdf#page=43]] | l'**unico item usabile per i registri**; permette l'**assegnamento di valori alle variabili** | descrive una **sequenza di eventi**. A volte semplifica la descrizione della logica combinatoria. Si usa anche nel **testbench** per pilotare la simulazione | `always @(posedge clk) q <= a & b;` → al fronte q prende 0 e lo tiene fino al fronte successivo |
| **Gate and UDP instance** [[Lez007_Verilog01.pdf#page=44]] | **raramente** usato per la sintesi | come un'istanza di modulo, ma con **oggetti definiti dal linguaggio** | `and g1 (y, a, b);` → porta AND predefinita, y = 0 |
| **Generate constructs** [[Lez007_Verilog01.pdf#page=45]] | generazione di codice **parametrica** | progetto di architetture flessibili; «more in future lessons» | con N = 4, un `for` dentro `generate` crea 4 AND: A = 1011 e B = 0110 danno y = 0010 |

I tipi di item mostrati nel corso sono quindi **5**. ✍️ È probabilmente questo il «5 tipi» annotato per errore come «5 tipi di container» a [[Lez007_Verilog01.pdf#page=8]] ([[struttura-progetto-verilog]]).

### Un esempio per ogni tipo di item
> 🧩 Esempi miei, tutti su una AND fra `a` e `b`; 📚 sintassi IEEE 1364 (le slide danno solo `assign T = A * B;`)

**1. Continuous assign:**
```verilog
assign y = a & b;              // il filo y è pilotato da una AND
```

**2. Module instance:**
```verilog
module and2 (x1, x2, z);       // modulo definito altrove, anche in un altro file
  input x1, x2;  output z;
  assign z = x1 & x2;
endmodule

wire y, y2;
and2 u_and (a, b, y);                    // tipo "and2", istanza "u_and", per posizione
and2 u_and2 (.x1(a), .x2(b), .z(y2));   // stessa cosa, collegamento per nome
```
Il collegamento **per nome** (`.porta(segnale)`) non dipende dall'ordine delle porte ed è più sicuro. Esempio più ampio, un ripple-carry a 4 bit fatto di 4 istanze di full-adder ([[addizionatore-ripple-carry]], [[full-adder]]):
```verilog
module full_adder (a, b, cin, s, cout);
  input a, b, cin;  output s, cout;
  assign s    = a ^ b ^ cin;                       // somma
  assign cout = (a & b) | (a & cin) | (b & cin);   // riporto (maggioranza)
endmodule

module rca4 (A, B, cin, S, cout);
  input  [3:0] A, B;  input cin;
  output [3:0] S;     output cout;
  wire c1, c2, c3;                                  // riporti interni
  full_adder fa0 (A[0], B[0], cin, S[0], c1);
  full_adder fa1 (A[1], B[1], c1,  S[1], c2);
  full_adder fa2 (A[2], B[2], c2,  S[2], c3);
  full_adder fa3 (A[3], B[3], c3,  S[3], cout);
endmodule
```

**Le regole dell'istanza** ([[Lez007_Verilog02.pdf#page=2]] – [[Lez007_Verilog02.pdf#page=5]]):
- l'istanza di modulo **crea la gerarchia** del progetto;
- sintassi: `<module name> <instance name> (<port connections>);`
  - **module name:** il nome di un modulo **già dichiarato** in uno dei file del progetto;
  - **instance name:** **unico nel modulo corrente**. Un modulo si può istanziare **più volte** in un altro modulo, ma ogni istanza deve avere un **nome diverso**;
- connessione delle porte:
  - **posizionale:** veloce ma **inaffidabile**. L'ordine è quello della **dichiarazione del modulo** istanziato;
  - **per nome:** **più affidabile**. Si scrive `.porta_del_modulo_istanziato(segnale_del_modulo_corrente)`.

```verilog
module b_op (myB, myZ, myI, Y);              // la dichiarazione fissa l'ordine delle porte
  /* module signals and items */
endmodule

// dentro myModule:
b_op inst1 (B, zero, invert, B1);                              // posizionale (p.4)
b_op inst1 (.myB(B), .myZ(zero), .myI(invert), .Y(B1));         // per nome (p.5)
//           ↑ nome nel modulo istanziato  ↑ nome nel modulo corrente
```
🧩 Perché la posizionale è inaffidabile: se la dichiarazione di `b_op` cambia ordine, per esempio `(myZ, myB, myI, Y)`, la riga posizionale collega B a myZ **senza dare errori**. Esercizio in [[verilog-simulazione-e-assegnamenti]].

![[lez007b-verilog-p5-connessione-per-nome.png]]
*Figura di [[Lez007_Verilog02.pdf#page=5]]: la connessione per nome. Le frecce indicano che `.Y(B1)` collega la porta Y di `b_op` («name in the instance module») al segnale B1 di `myModule` («name in the current module»).*

**3. Procedural description:**
```verilog
reg q;
always @(posedge clk)
  q <= a & b;                  // un flip-flop che memorizza a AND b
```
Gli altri casi (combinatoria, latch non voluto, testbench) sono nella sezione «La descrizione procedurale: quattro casi».

**4. Gate e UDP instance:**
```verilog
and g1 (y, a, b);              // porta AND predefinita: prima l'uscita, poi gli ingressi

primitive mia_and (z, x1, x2); // UDP: una porta definita con la sua tabella di verità
  output z;  input x1, x2;
  table
  // x1 x2 : z
     0  ?  : 0;
     ?  0  : 0;
     1  1  : 1;
  endtable
endprimitive
```

**5. Generate:**
```verilog
parameter N = 4;
genvar i;
generate
  for (i = 0; i < N; i = i + 1) begin : and_bit
    assign y[i] = a[i] & b[i];  // N porte AND, una per bit
  end
endgenerate
```

![[lez007-verilog-p40-module-items.png]]
*Figura di [[Lez007_Verilog01.pdf#page=40]]: la tabella dei module item. ✍️ Annotazione sulla «Procedural description»: «viola(?) il funzionamento combinatorio di un circuito».*

> ⚠️ ✍️ **L'annotazione di [[Lez007_Verilog01.pdf#page=40]]** («viola il funzionamento combinatorio di un circuito») va letta così (🧩 chiarimento del 2026-10-07).
> - La descrizione procedurale segue un **modello di scrittura sequenziale**: le istruzioni del blocco si leggono una dopo l'altra, una «sequenza di eventi» ([[Lez007_Verilog01.pdf#page=43]]). La logica combinatoria invece funziona tutta **in parallelo**. In questo senso è «diversa» dal funzionamento combinatorio.
> - **Non** vuol dire che si usi solo per i registri. La slide p.43 dice che «sometimes simplifies the description of comb. logic». La frase giusta: **i registri si descrivono solo con la descrizione procedurale**, ma la descrizione procedurale serve anche per la **logica combinatoria** (sintetizzabile) e per i **testbench** (non sintetizzabile).
> - La sequenza è solo il modo di scrivere. Il blocco resta un item **concorrente** con gli altri ([[modulo-verilog]]), e la sintesi ne ricava un circuito equivalente: un `if/else` diventa un multiplexer.

### La descrizione procedurale: quattro casi
> 🧩 Esempi miei; 📚 sintassi dello standard IEEE 1364 (le slide non mostrano il codice procedurale, rimandato alle prossime lezioni)

**1. Logica combinatoria, sintetizzabile.** Un multiplexer 2:1:
```verilog
reg y;
always @(*)            // si rivaluta quando cambia un qualsiasi ingresso
  if (sel) y <= a;
  else     y <= b;     // diventa un mux, nessun registro
```

> ℹ️ Gli esempi usano `<=` anche per la logica combinatoria, come chiede la regola del docente: «always use non-blocking value assignment for circuit description» ([[Lez007_Verilog02.pdf#page=40]], [[assegnamento-bloccante-e-non-bloccante]]). Il dettaglio di procedure, eventi e assegnamenti è in [[descrizione-procedurale-verilog]].

**2. Registro, sintetizzabile.** Un flip-flop D ([[latch-e-flip-flop]]):
```verilog
reg q;
always @(posedge clk)  // solo sul fronte di salita del clock
  q <= d;              // diventa un flip-flop
```

**3. La trappola: un latch non voluto.**
```verilog
reg y;
always @(*)
  if (en) y <= d;      // manca l'else: con en = 0, y deve "ricordare" il valore
                       // → la sintesi inserisce un LATCH
```
🧩 Un'uscita che non viene assegnata in tutti i casi deve conservare il valore precedente, quindi serve un elemento di memoria. Per avere logica combinatoria pura ogni uscita va assegnata in **tutti** i rami.

**4. Non sintetizzabile: un testbench** (l'uso di p.43, «used in testbench to drive the simulation»):
```verilog
module tb;
  reg clk, a, b;
  wire y;
  and2 dut (a, b, y);            // il circuito da provare (istanza)

  initial begin                  // generatore di clock
    clk = 0;
    forever #5 clk = ~clk;       // inverte clk ogni 5 unità di tempo
  end

  initial begin                  // stimoli
    a = 0; b = 0;
    #10 a = 1;
    #10 b = 1;
    #10 $display("y = %b", y);   // stampa sulla console del simulatore
    $finish;                     // fine della simulazione
  end
endmodule
```
Perché non è sintetizzabile:
- **`#10`, `#5`** sono ritardi «a orologio». In hardware nessun componente aspetta un tempo scritto nel codice: i ritardi veri dipendono da porte e fili ([[ritardo-di-propagazione]]).
- **`$display`, `$finish`** sono comandi per il simulatore, senza equivalente fisico.
- **`forever` senza clock** è un ciclo nel tempo della simulazione, non una struttura del circuito.
- **`initial`** vuol dire «all'istante zero della simulazione». In un ASIC non esiste un istante zero: all'accensione i registri hanno un valore casuale, per questo serve il reset ([[reset-sincrono-e-asincrono]]).

| Caso | Item | Sintetizzabile? | Diventa |
|---|---|---|---|
| 1 | `always @(*)` con tutte le uscite assegnate | sì | logica combinatoria |
| 2 | `always @(posedge clk)` | sì | flip-flop |
| 3 | `always @(*)` con un'uscita non sempre assegnata | sì, ma sbagliato | latch non voluto |
| 4 | `initial` con `#ritardi`, `$display`, `forever` | **no** | solo simulazione |

🧩 **UDP** (*user-defined primitive*) e **gate primitives**: 📚 Verilog ha porte predefinite (`and`, `or`, `nand`…) che si istanziano come moduli, per esempio `nand g1 (y, a, b);`. È una descrizione strutturale a livello gate ([[livelli-di-astrazione]]), che nell'RTL si usa raramente.

## Formule

> 📄 Fonte: [[Lez007_Verilog01.pdf#page=46]], [[Lez007_Verilog01.pdf#page=47]]

**Continuous assign**, assegnamento di un **driver** a una net:
```verilog
assign netname = expression;
```
- L'espressione può contenere **net**, **variabili**, **operatori** e **numeri costanti** ([[numeri-e-operatori-verilog]]).
- Nel caso più semplice l'espressione è un numero, una net o una variabile.

✍️ Appunti di [[Lez007_Verilog01.pdf#page=47]] (da verificare), sui numeri costanti: «valore di un bit bloccato 0 o 1». 🧩 Per esempio `assign zero_flag = 1'b0;` collega un filo fisso a massa.

## Spiegazione

### L'esempio: il moltiplicatore
> 📄 Fonte: [[Lez007_Verilog01.pdf#page=46]]

```verilog
module myModule ( A,B,c,zero,invert,m ,Z);   // Z aggiunta: nella slide manca (refuso)
input signed [15:0] A, B;
input zero, invert, c, m;
output [15:0] Z;
wire [15:0] B1;
wire signed [15:0] S, T;

assign T = A * B;

endmodule
```

✍️ Appunti di [[Lez007_Verilog01.pdf#page=46]] (da verificare): «l'espressione che descrive il comportamento ingresso-uscita».

![[lez007-verilog-p46-continuous-assign-esempio.png]]
*Figura di [[Lez007_Verilog01.pdf#page=46]]: il modulo con `assign T = A * B;` e lo schema: la riga descrive il moltiplicatore fra A e B, la cui uscita è T.*

> ℹ️ Nella slide la lista delle porte è `( A,B,c,zero,invert,m )`, senza **Z**, anche se Z è dichiarata `output`. A [[Lez007_Verilog01.pdf#page=37]] la lista contiene Z.

#### Derivazione — quanti bit ha davvero T = A * B
**Fonte:** [[Lez007_Verilog01.pdf#page=46]] (`assign T = A * B;` con T, A, B a 16 bit)
> 🧩 Analisi mia; 📚 regole di larghezza delle espressioni dello standard IEEE 1364

$$
\begin{aligned}
|A\cdot B|_{max} &= (2^{15})^2 = 2^{30} && \text{A, B signed a 16 bit: } -2^{15} \le A, B < 2^{15}\\
\text{bit necessari} &= 32 && \text{il prodotto di due numeri a } n \text{ bit ne richiede } 2n \\
\text{larghezza dell'espressione} &= \max(16, 16, 16) = 16 && \text{📚: max fra operandi e lato sinistro}
\end{aligned}
$$

**Risultato:** T riceve **solo i 16 bit meno significativi** del prodotto. Se il prodotto vero non sta in 16 bit, cioè fuori da $[-2^{15},\ 2^{15}-1]$, il valore di T è sbagliato (*overflow*).
**Sanity check:** A = B = 256 = $2^8$ ⇒ A·B = $2^{16}$, che in 16 bit vale 0.
**Ipotesi:** è un'osservazione sul codice delle slide, che non tratta la larghezza dei risultati. Per tenere tutto il prodotto servirebbe T a 32 bit.

### Il continuous assign e i tipi di dato
🧩 Collegamento con [[tipi-di-dato-verilog]]:
- `assign` assegna un **driver**, quindi il lato sinistro dev'essere una **net** (`wire`). Il moltiplicatore pilota il filo T.
- Una variabile (`reg`) si assegna invece con un **valore**, dentro una descrizione procedurale.
- Per questo nel testbench della demo ([[Lez007_Verilog01.pdf#page=59]]) gli ingressi assegnati dentro `initial begin … end` devono essere `reg`, non `wire` ([[verilog-modulo-e-testbench]]).

### Tutti gli item del blocco aritmetico
> 🧩 Mio completamento dell'esempio: le slide scrivono solo il moltiplicatore. Serve a vedere i tipi di item; i dettagli di `b_op` sono un'ipotesi

```verilog
assign T = A * B;                  // continuous assign: moltiplicatore
b_op u_bop (B, zero, invert, B1);  // module instance: b_op definito in un altro file
assign S = A + B1 + c;             // continuous assign: sommatore con riporto
assign Z = m ? T : S;              // continuous assign: mux (operatore condizionale)
```

Ogni blocco dello schema di [[Lez007_Verilog01.pdf#page=12]] diventa un item; l'ordine delle righe non conta, perché sono istruzioni concorrenti ([[modulo-verilog]]). L'ordine delle porte nell'istanza di `b_op` dipende da come è dichiarato quel modulo, che le slide non mostrano.

![[lez007-verilog-p12-module-porte-io.png]]
*Figura di [[Lez007_Verilog01.pdf#page=12]]: lo schema del blocco aritmetico, da cui si leggono i quattro item.*

> 🎯 Esame: i tipi di module item e quando si usano; perché il continuous assign è solo combinatorio; cos'è un'istanza di modulo; perché i registri richiedono la descrizione procedurale.

## Perché importa

È qui che il codice diventa circuito: ogni `assign` è una rete combinatoria che pilota un filo, ogni istanza è un blocco della gerarchia. La sintesi trasforma questi item in celle di libreria ([[esempio-guidato-dal-codice-al-chip]]).

## Connessioni

- [[modulo-verilog]], [[tipi-di-dato-verilog]], [[numeri-e-operatori-verilog]]
- [[progettazione-gerarchica]]: il module instance realizza la gerarchia.
- [[latch-e-flip-flop]]: i registri si descrivono con la descrizione procedurale (prossime lezioni).

## Fonti

- [[verilog-parte-1]]
- [[Lez007_Verilog01.pdf#page=39]] – [[Lez007_Verilog01.pdf#page=47]]

_Aggiornato: 2026-10-06 — creazione da ingest Lez007_Verilog01.pdf_
_Aggiornato: 2026-10-07 — «5 tipi»: probabilmente i 5 tipi di module item (p.40)_
_Aggiornato: 2026-10-07 — chiarito il dubbio sulla descrizione procedurale (p.40) con 4 esempi_
_Aggiornato: 2026-10-07 — esempi di codice per ogni definizione_
_Aggiornato: 2026-10-07 — colonna di esempi nelle tabelle_
_Aggiornato: 2026-10-07 — collegamenti e integrazioni dalla Lez007_Verilog02 (parte 2)_
