---
tipo: concetto
importanza_esame: alta
prerequisiti: ["tipi-di-dato-verilog", "module-items-verilog"]
fonti_pdf: ["Lez007_Verilog01.pdf#page=48", "Lez007_Verilog01.pdf#page=49", "Lez007_Verilog01.pdf#page=50", "Lez007_Verilog01.pdf#page=51", "Lez007_Verilog01.pdf#page=52", "Lez007_Verilog01.pdf#page=53", "Lez007_Verilog01.pdf#page=54", "Lez007_Verilog01.pdf#page=55", "Lez007_Verilog01.pdf#page=56", "Lez007_Verilog01.pdf#page=57", "Lez007_Verilog01.pdf#page=58", "Lez007_Verilog01.pdf#page=59"]
---

# Numeri e operatori in Verilog

## Definizione

> 📄 Fonte: [[Lez007_Verilog01.pdf#page=48]], [[Lez007_Verilog01.pdf#page=50]]

**Numeri.** Una costante si scrive
```
<sign> <size> ' <representation base> <digits>
```
- **sign:** `-` oppure omesso.
- **size:** un **intero**, il **numero di bit** della rappresentazione.
- **representation base:** la base usata dalle cifre: **d** (decimale), **b** (binaria), **o** (ottale), **h** (esadecimale).
- **digits:** le cifre nella base scelta.

✍️ Appunti di [[Lez007_Verilog01.pdf#page=48]] (da verificare):
- accanto al segno: «se negativo»;
- accanto a size: «è scorrelato dalla dimensione effettiva».

❓ 🧩 La seconda nota significa probabilmente che il numero di bit lo decide **size**, non il numero di cifre scritte: `8'h1` occupa 8 bit anche se ha una sola cifra.

**Esempi di numeri** (🧩; i risultati sono i bit memorizzati):
```verilog
4'b1010        // 4 bit, binario:      1010         (= 10)
8'd200         // 8 bit, decimale:     1100_1000    (= 200)
8'hFF          // 8 bit, esadecimale:  1111_1111    (= 255)
6'o17          // 6 bit, ottale:       001_111      (= 15: ogni cifra ottale vale 3 bit)
8'h1           // 8 bit anche se c'è una sola cifra: 0000_0001
-4'd3          // 4 bit, negativo:     1101         (complemento a 2 di 0011)
16'b0000_1111_0000_1111   // l'underscore separa le cifre, non cambia il valore
'hFF           // senza size: almeno 32 bit (📚), cioè 0000_00FF in esadecimale
4'b10xz        // un bit può valere anche x (sconosciuto) o z (alta impedenza)
```
Calcoli: 200 = 128 + 64 + 8 → 1100_1000; 17 in ottale = 1·8 + 7 = 15 → 001_111; −3 su 4 bit: 0011 → 1100 (inverto) → 1101 (+1).

**Operatori** ([[Lez007_Verilog01.pdf#page=50]]): unari (1 operando), binari (2) o ternari (3). Categorie:
- **aritmetici:** `+ - * / ** %`;
- **relazionali:** `> >= < <=`;
- **logici:** ogni vettore è un valore booleano, **vero se diverso da zero**;
- **di riduzione:** unari, l'operatore si applica **ai bit del vettore**;
- **bitwise:** binari, si applicano **a ogni bit** dei due operandi;
- **di uguaglianza**;
- **condizionale**;
- **concatenazione e replica:** creano un vettore;
- **bit-select e part-select:** estraggono bit da un vettore;
- **shift**.

**Esempi di operatori aritmetici e relazionali** (🧩, con a = 8'd13 e b = 8'd4; gli altri operatori sono negli esempi delle Derivazioni):
```verilog
wire [7:0] a = 8'd13, b = 8'd4;
wire [7:0] s1, s2, s3, s4, s5, s6;   // dichiarati: niente nomi impliciti
wire       r1, r2, r3;

assign s1 = a + b;    // 17
assign s2 = a - b;    // 9
assign s3 = a * b;    // 52
assign s4 = a / b;    // 3   divisione intera: 13 / 4 = 3 con resto 1
assign s5 = a % b;    // 1   resto della divisione
assign s6 = b ** 2;   // 16  potenza: 4 alla seconda

assign r1 = (a > b);  // 1'b1   13 > 4 è vero
assign r2 = (a <= b); // 1'b0
assign r3 = (a < 8'bx); // 1'bx  un operando con bit x rende il confronto sconosciuto
```
📚 In hardware `*`, `/`, `%` e `**` sono circuiti grandi. Molti programmi di sintesi accettano `/`, `%` e `**` solo con operandi costanti, per esempio la divisione per una potenza di 2, che è uno shift.

## Formule

### Le tabelle degli operatori
> 📄 Fonte: [[Lez007_Verilog01.pdf#page=51]] – [[Lez007_Verilog01.pdf#page=58]]

| Categoria | Simboli | Risultato | Fonte |
|---|---|---|---|
| **Logici** | `!` negazione logica, `&&` AND logico, <code>&#124;&#124;</code> OR logico | **un solo bit** | [[Lez007_Verilog01.pdf#page=51]] |
| **Riduzione** (unari) | `&` AND, <code>&#124;</code> OR, `~&` NAND, <code>~&#124;</code> NOR, `^` XOR, `~^` o `^~` XNOR di riduzione | **un solo bit** | [[Lez007_Verilog01.pdf#page=51]] |
| **Bitwise** binari | `&` AND, <code>&#124;</code> OR, `^` XOR, `~^` o `^~` XNOR | **un vettore** | [[Lez007_Verilog01.pdf#page=52]] |
| **Bitwise** unario | `~` NOT | un vettore | [[Lez007_Verilog01.pdf#page=52]] |
| **Uguaglianza** | `==` e `!=`: uguaglianza logica, **risultato sconosciuto** se gli operandi contengono X o Z. `===` e `!==`: *case equality*, **confronta anche i bit X e Z** | 1 bit | [[Lez007_Verilog01.pdf#page=53]] |
| **Condizionale** (ternario) | `Expression1 ? Expression2 : Expression3`: se Expression1 è vera restituisce Expression2, altrimenti Expression3 | un vettore | [[Lez007_Verilog01.pdf#page=54]] |
| **Concatenazione** | `{expression1, expression2, expression3, …}`: un vettore fatto **unendo i bit** di tutte le espressioni | un vettore | [[Lez007_Verilog01.pdf#page=55]] |
| **Replica** | `{ (expression1) {expression2}, expression3, …}`: expression2 **replicata expression1 volte**. Expression1 dev'essere una costante **non X, non Z, non negativa** | un vettore | [[Lez007_Verilog01.pdf#page=55]] |
| **Bit-select** | `Vector_name[<bit-index>]`, con l'indice dentro il range della dichiarazione | 1 bit | [[Lez007_Verilog01.pdf#page=56]] |
| **Part-select** | `Vector_name[<start>:<stop>]`, `Vector_name[<start> +: <n. bit>]`, `Vector_name[<start> -: <n. bit>]` | un sotto-vettore | [[Lez007_Verilog01.pdf#page=57]] |
| **Shift** | `<<` sinistra logico, `>>` destra logico (entrano 0); `<<<` sinistra aritmetico (entrano 0); `>>>` destra aritmetico: se il risultato è **unsigned** entrano 0, se è **signed** entrano copie dell'**MSB** | un vettore | [[Lez007_Verilog01.pdf#page=58]] |

Regole aggiuntive:
- **part-select:** **non inverte l'ordine dei bit**; nell'esempio il bit con indice 15 resta sempre il più a sinistra ([[Lez007_Verilog01.pdf#page=57]]);
- **shift:** l'operando destro è sempre trattato come **unsigned**; se contiene x o z il risultato è sconosciuto ([[Lez007_Verilog01.pdf#page=58]]).

![[lez007-verilog-p55-concatenazione.png]]
*Figura di [[Lez007_Verilog01.pdf#page=55]]: la sintassi di concatenazione e replica.*

![[lez007-verilog-p57-part-select.png]]
*Figura di [[Lez007_Verilog01.pdf#page=57]]: `assign Z = A[15:12];` e le forme equivalenti `A[12 +: 4]` e `A[15 -: 4]`.*

![[lez007-verilog-p58-shift.png]]
*Figura di [[Lez007_Verilog01.pdf#page=58]]: la tabella degli shift e l'esempio `myVector <<< 2`.*

## Derivazioni

### Derivazione — il numero -8'h1a
**Fonte:** [[Lez007_Verilog01.pdf#page=49]] (`assign y = -8'h1a;` «equivalente a» `-8'b0001_1010` e `-8'd26`, senza passaggi)
> 🧩 Derivazione mia

$$
\begin{aligned}
1a_{16} &= 1\cdot16 + 10 = 26 && \text{a = 10 in esadecimale}\\
26 &= 16 + 8 + 2 = 0001\,1010_2 && \text{su 8 bit (size = 8)}\\
\overline{0001\,1010} &= 1110\,0101 && \text{inverto i bit (complemento a 1)}\\
-26 &= 1110\,0101 + 1 = 1110\,0110_2 = E6_{16} && \text{complemento a 2 = complemento a 1 + 1}
\end{aligned}
$$

**Risultato:** y = 1110 0110 (E6 in esadecimale). Le tre scritture danno gli stessi 8 bit perché 1a₁₆ = 0001_1010₂ = 26₁₀.
**Sanity check:** con segno, $-2^7 + 2^6 + 2^5 + 2^2 + 2^1 = -128 + 64 + 32 + 4 + 2 = -26$ ✓. Senza segno vale $256 - 26 = 230$ ✓.
**Ipotesi:** complemento a 2 su 8 bit, come la dichiarazione `output wire [7:0] y`.

![[figura-verilog-numeri.svg]]
*🧩 Figura mia (`output/grafici/genera_figure_verilog.py`): il letterale `-8'h1a` scomposto in segno, size, apice, base e cifre; poi i passaggi bit per bit: 26 in binario, inversione dei bit, +1.*

Altre regole della slide ([[Lez007_Verilog01.pdf#page=49]]):
- il **trattino basso** `_` separa le cifre per leggibilità (`8'b0001_1010`);
- **cifre e base non distinguono** maiuscole e minuscole (`8'h1A` = `8'h1a`);
- la **size si può omettere** (numeri *unsized*) quando il numero di bit è definito dall'espressione, come qui: `assign y = -'d26`.

✍️ Appunti di [[Lez007_Verilog01.pdf#page=49]] (da verificare): sotto la base, «vedi cosa fanno»; sotto il `-` di `-'d26`, «cosa accade se non inserisco questo».

🧩 **Risposta alla domanda degli appunti:**
- **senza il segno meno,** `assign y = 'd26;` mette in y il valore +26, cioè 0001 1010;
- **senza la size,** `-'d26`: 📚 un numero *unsized* ha almeno 32 bit. $-26$ su 32 bit è 0xFFFF_FFE6; assegnato a y di 8 bit si tengono gli **8 bit meno significativi**, E6. È lo stesso risultato di `-8'h1a`.

![[lez007-verilog-p49-numeri-esempio.png]]
*Figura di [[Lez007_Verilog01.pdf#page=49]]: il modulo con `assign y = -8'h1a;` e le note nel commento.*

### Derivazione — part-select equivalenti
**Fonte:** [[Lez007_Verilog01.pdf#page=57]] (`A[15:12]`, `A[12 +: 4]`, `A[15 -: 4]` date come equivalenti)
> 🧩 Derivazione mia

$$
\begin{aligned}
A[12 \mathrel{+:} 4] &= A[12+4-1 : 12] = A[15:12] && \text{4 bit a salire da 12}\\
A[15 \mathrel{-:} 4] &= A[15 : 15-4+1] = A[15:12] && \text{4 bit a scendere da 15}
\end{aligned}
$$
**Risultato:** tutte e tre selezionano i 4 bit più significativi di A, che vanno in Z[3:0]. A[15] finisce in Z[3], senza inversione dell'ordine.

### Derivazione — esempi degli altri operatori
> 🧩 Esempi miei con A = 4'b1011 e B = 4'b0110, calcolati bit per bit (e verificati nello script della figura)

| Espressione | Calcolo | Risultato |
|---|---|---|
| `A & B` | 1&0, 0&1, 1&1, 1&0 | `4'b0010` |
| <code>A &#124; B</code> | 1\|0, 0\|1, 1\|1, 1\|0 | `4'b1111` |
| `A ^ B` | 1^0, 0^1, 1^1, 1^0 | `4'b1101` |
| `~A` | ogni bit invertito | `4'b0100` |
| `&A` | 1&0&1&1 | `1'b0` (c'è uno 0) |
| <code>&#124;A</code> | 1\|0\|1\|1 | `1'b1` |
| `^A` | 1^0^1^1: tre bit a 1 | `1'b1` (parità dispari) |
| `A && B` | A ≠ 0 e B ≠ 0 | `1'b1` |
| `!A` | A ≠ 0, quindi A è «vero» | `1'b0` |
| `{A, B}` | 1011 seguito da 0110 | `8'b1011_0110` |
| `{2{A}}` | A due volte | `8'b1011_1011` |
| `A[3:2]` | bit 3 = 1, bit 2 = 0 | `2'b10` |
| `A[3]` | bit-select: il bit 3 | `1'b1` |
| `A[1 +: 2]` | 2 bit a salire da 1 = A[2:1] | `2'b01` |
| `~&A` | NAND di riduzione = NOT di `&A` | `1'b1` |
| <code>~&#124;A</code> | NOR di riduzione = NOT di <code>&#124;A</code> | `1'b0` |
| `~^A` | XNOR di riduzione = NOT di `^A` | `1'b0` |
| `A ~^ B` | XNOR bit per bit = NOT di `A ^ B` = ~1101 | `4'b0010` |
| <code>A &#124;&#124; 4'b0000</code> | A è vero, quindi l'OR logico è vero | `1'b1` |
| `A != B` | 1011 diverso da 0110 | `1'b1` |
| `4'b10x1 != 4'b10x1` | contiene X | `x` |
| `4'b10x1 !== 4'b10x0` | differiscono nell'ultimo bit, anche contando X | `1` |
| `{2{2'b10}, 1'b1}` | replica + concatenazione: 10, 10, 1 | `5'b10101` |
| `4'b10x1 == 4'b10x1` | contiene X | `x` (sconosciuto) |
| `4'b10x1 === 4'b10x1` | confronta anche X | `1` |

**Shift** di V = 8'b1001_0110 di 2 posizioni:

| Espressione | Cosa succede | Risultato |
|---|---|---|
| `V << 2` | escono a sinistra i bit 1,0; entrano due 0 a destra | `8'b0101_1000` |
| `V >> 2` | escono a destra i bit 1,0; entrano due 0 a sinistra | `8'b0010_0101` |
| `V >>> 2`, V signed | entrano copie dell'MSB (1) | `8'b1110_0101` |
| `V >>> 2`, V unsigned | come `>>` | `8'b0010_0101` |

**Sanity check sul `>>>`:** V signed vale $-128 + 16 + 4 + 2 = -106$. Shift aritmetico di 2 = divisione per 4 arrotondata verso $-\infty$: $\lfloor -106/4 \rfloor = \lfloor -26.5 \rfloor = -27$. Il risultato 1110_0101 vale $-128 + 64 + 32 + 4 + 1 = -27$ ✓. Lo shift logico non conserva il segno: 0010_0101 = 37.

![[figura-verilog-operatori.svg]]
*🧩 Figura mia: gli esempi delle tabelle qui sopra, con i bit disegnati uno per uno. In azzurro i bit entrati con lo shift.*

## Spiegazione

### Logici, di riduzione, bitwise: la differenza
🧩 Gli stessi simboli fanno cose diverse a seconda di quanti operandi ci sono:
- **`&A`** (riduzione, unario): fa l'AND di **tutti i bit di A**, risultato 1 bit. È una **porta AND a n ingressi**.
- **`A & B`** (bitwise, binario): AND **bit per bit**, risultato a n bit. Sono **n porte AND a 2 ingressi** in parallelo.
- **`A && B`** (logico): «A è vero e B è vero», dove vero vuol dire diverso da zero; risultato 1 bit.

In hardware: `|A` è un OR di tutti i bit, cioè un **rivelatore di «diverso da zero»**; `^A` è un **generatore di parità**.

### L'operatore condizionale è un multiplexer
🧩 `assign Z = m ? T : S;` è il multiplexer del blocco aritmetico ([[module-items-verilog]]): se m = 1 esce T, altrimenti S. Nella demo di [[Lez007_Verilog01.pdf#page=59]] lo stesso operatore azzera l'uscita: `assign Y = sel ? mulY : {(16){1'b0}};` ([[verilog-modulo-e-testbench]]). Qui la replica `{(16){1'b0}}` produce 16 bit a zero.

### Bit-select e part-select in un modulo
> 📄 Fonte: [[Lez007_Verilog01.pdf#page=56]], [[Lez007_Verilog01.pdf#page=57]] (codice delle slide, con la porta corretta in Z)

```verilog
module myModule (A, Z);
  input  [15:0] A;
  output Z;
  assign Z = A[3];          // bit-select: il bit 3 di A
endmodule

module myModule2 (A, Z);
  input  [15:0] A;
  output [3:0] Z;
  assign Z = A[15:12];      // part-select: i 4 bit più significativi
  // assign Z = A[12 +: 4]; // stessa cosa: 4 bit a salire da 12
  // assign Z = A[15 -: 4]; // stessa cosa: 4 bit a scendere da 15
endmodule
```

### Demo in aula
> 📄 Fonte: [[Lez007_Verilog01.pdf#page=59]]

La [[Lez007_Verilog01.pdf#page=59]] ripete la tabella degli shift di [[Lez007_Verilog01.pdf#page=58]] con sopra una **foto** dello schermo durante la demo su EDA Playground. È trascritta e spiegata in [[verilog-modulo-e-testbench]].

> 🎯 Esame: leggere e convertire un numero Verilog (`-8'h1a`); differenza fra operatori logici, di riduzione e bitwise; `==` contro `===`; concatenazione e replica; part-select con `+:` e `-:`; shift logico e aritmetico.

## Perché importa

Gli operatori sono il modo in cui si scrive la logica combinatoria negli `assign`. Ognuno corrisponde a un pezzo di hardware: AND, OR, XOR, multiplexer, sommatori, moltiplicatori, fili riordinati. La concatenazione e la selezione di bit non costano porte: sono solo collegamenti.

## Connessioni

- [[tipi-di-dato-verilog]]: `signed` decide il comportamento di `>>>` e dell'aritmetica.
- [[module-items-verilog]]: le espressioni stanno a destra di `assign`.
- [[full-adder]]: `^` di riduzione su tre bit è la somma del full-adder, $s = a \oplus b \oplus c$.

## Fonti

- [[verilog-parte-1]]
- [[Lez007_Verilog01.pdf#page=48]] – [[Lez007_Verilog01.pdf#page=59]]

_Aggiornato: 2026-10-06 — creazione da ingest Lez007_Verilog01.pdf_
_Aggiornato: 2026-10-07 — esempi di codice per ogni definizione_
_Aggiornato: 2026-10-07 — corretto il carattere | nel codice delle tabelle_
