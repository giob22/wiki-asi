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

Esempi nell'ultima colonna (🧩, miei) con **A = 4'b1011** (11) e **B = 4'b0110** (6). La fonte di ogni riga è il link accanto alla categoria.

| Categoria | Simboli | Risultato | Esempio |
|---|---|---|---|
| **Logici** [[Lez007_Verilog01.pdf#page=51]] | `!` negazione logica, `&&` AND logico, <code>&#124;&#124;</code> OR logico | **un solo bit** | `A && B` = 1: entrambi diversi da 0 · `!A` = 0: A è «vero» · <code>4'b0000 &#124;&#124; 4'b0000</code> = 0 |
| **Riduzione** (unari) [[Lez007_Verilog01.pdf#page=51]] | `&` AND, <code>&#124;</code> OR, `~&` NAND, <code>~&#124;</code> NOR, `^` XOR, `~^` o `^~` XNOR di riduzione | **un solo bit** | `&A` = 1&0&1&1 = 0 · <code>&#124;A</code> = 1&#124;0&#124;1&#124;1 = 1 · `^A` = 1 (tre 1, dispari) · <code>~&#124;A</code> = 0 (A non è zero) |
| **Bitwise** binari [[Lez007_Verilog01.pdf#page=52]] | `&` AND, <code>&#124;</code> OR, `^` XOR, `~^` o `^~` XNOR | **un vettore** | `A & B` = 0010 · <code>A &#124; B</code> = 1111 · `A ^ B` = 1101 · `A ~^ B` = 0010 |
| **Bitwise** unario [[Lez007_Verilog01.pdf#page=52]] | `~` NOT | un vettore | `~A` = 0100: ogni bit invertito |
| **Uguaglianza** [[Lez007_Verilog01.pdf#page=53]] | `==` e `!=`: uguaglianza logica, **risultato sconosciuto** se gli operandi contengono X o Z. `===` e `!==`: *case equality*, **confronta anche i bit X e Z** | 1 bit | `A == B` = 0 · `A != B` = 1 · `4'b10x1 == 4'b10x1` = x · `4'b10x1 === 4'b10x1` = 1 |
| **Condizionale** (ternario) [[Lez007_Verilog01.pdf#page=54]] | `Expression1 ? Expression2 : Expression3`: se Expression1 è vera restituisce Expression2, altrimenti Expression3 | un vettore | `(A > B) ? A : B` = 1011: 11 > 6, quindi restituisce A (il massimo dei due) |
| **Concatenazione** [[Lez007_Verilog01.pdf#page=55]] | `{expression1, expression2, expression3, …}`: un vettore fatto **unendo i bit** di tutte le espressioni | un vettore | `{A, B}` = 1011_0110 (8 bit) · `{A[1:0], 2'b00}` = 1100 |
| **Replica** [[Lez007_Verilog01.pdf#page=55]] | `{ (expression1) {expression2}, expression3, …}`: expression2 **replicata expression1 volte**. Expression1 dev'essere una costante **non X, non Z, non negativa** | un vettore | `{2{A}}` = 1011_1011 · `{4{1'b0}}` = 0000 · `{2{2'b10}, 1'b1}` = 10101 |
| **Bit-select** [[Lez007_Verilog01.pdf#page=56]] | `Vector_name[<bit-index>]`, con l'indice dentro il range della dichiarazione | 1 bit | `A[3]` = 1 · `A[2]` = 0 · `A[0]` = 1 |
| **Part-select** [[Lez007_Verilog01.pdf#page=57]] | `Vector_name[<start>:<stop>]`, `Vector_name[<start> +: <n. bit>]`, `Vector_name[<start> -: <n. bit>]` | un sotto-vettore | `A[3:2]` = 10 · `A[1 +: 2]` = A[2:1] = 01 · `A[3 -: 2]` = A[3:2] = 10 |
| **Shift** [[Lez007_Verilog01.pdf#page=58]] | `<<` sinistra logico, `>>` destra logico (entrano 0); `<<<` sinistra aritmetico (entrano 0); `>>>` destra aritmetico: se il risultato è **unsigned** entrano 0, se è **signed** entrano copie dell'**MSB** | un vettore | `A << 1` = 0110 · `A >> 1` = 0101 · `A >>> 1` = 1101 se A è signed (−5 → −3), 0101 se unsigned |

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
> 🧩 Spiegazione mia; esempi con A = 4'b1011 e B = 4'b0110

**1. Con gli operatori logici un vettore è UN valore booleano** ([[Lez007_Verilog01.pdf#page=50]]): è **falso** se **tutti** i bit sono 0, e **vero** se **almeno un** bit è 1, cioè se è diverso da zero. Per un vettore di 4 bit l'unico «falso» è `4'b0000`.
```verilog
!4'b0000              // 1: 0000 è falso, la negazione è vero
!4'b0100              // 0: 0100 è vero (c'è un 1)
4'b0100 && 4'b0010    // 1: vero AND vero
4'b0100 && 4'b0000    // 0: vero AND falso
!4'b00x0              // x: 📚 nessun 1 ma un bit sconosciuto, potrebbe essere 0000 o 0010
```

**2. Gli operatori di riduzione** prendono **un solo vettore** e ne combinano **tutti i bit** in **un bit** ([[Lez007_Verilog01.pdf#page=51]]):
```verilog
&A    // = A[3] & A[2] & A[1] & A[0] = 1&0&1&1 = 0     tutti 1?        no
|A    // = A[3] | A[2] | A[1] | A[0] = 1|0|1|1 = 1     almeno un 1?    sì
^A    // = A[3] ^ A[2] ^ A[1] ^ A[0] = 1^0^1^1 = 1     numero di 1 dispari? sì (tre)
~|A   // = NOT di |A = 0                               A è zero?       no
```

| Operatore | Vale 1 quando… | Domanda a cui risponde | Esempio (🧩) |
|---|---|---|---|
| `&A` | **tutti** i bit sono 1 | «A è tutto a uno?» | `&4'b1111` = 1 · `&4'b1011` = 0 |
| <code>&#124;A</code> | **almeno un** bit è 1 | «A è diverso da zero?» | <code>&#124;4'b0100</code> = 1 · <code>&#124;4'b0000</code> = 0 |
| `~&A` | non tutti sono 1 | NOT di `&A` | `~&4'b1011` = 1 · `~&4'b1111` = 0 |
| <code>~&#124;A</code> | **nessun** bit è 1 | «A è zero?» | <code>~&#124;4'b0000</code> = 1 · <code>~&#124;4'b0010</code> = 0 |
| `^A` | il numero di 1 è **dispari** | la parità di A | `^4'b1011` = 1 (tre 1) · `^4'b1001` = 0 (due 1) |

Usi tipici:
- **flag di zero:** `assign z = ~|risultato;` vale 1 quando il risultato dell'ALU è zero, come il flag **zero** del microcontrollore della Lez002 ([[Lez002-TecnicheDiProgetto.pdf#page=7]]);
- **contatore al massimo:** `assign fine = &conteggio;` vale 1 quando un contatore a 4 bit arriva a `1111`;
- **parità:** `assign p = ^dato;`. Su tre bit è la somma del full-adder, $s = a \oplus b \oplus c$ ([[full-adder]]).

**3. Riduzione e bitwise: stesso simbolo, numero di operandi diverso** ([[Lez007_Verilog01.pdf#page=51]], [[Lez007_Verilog01.pdf#page=52]]).
```verilog
|A      // riduzione: 1|0|1|1 = 1                          → 1 bit
A | B   // bitwise:   {1|0, 0|1, 1|1, 1|0} = 4'b1111        → 4 bit
```

| | <code>&#124;A</code> (riduzione) | <code>A &#124; B</code> (bitwise) |
|---|---|---|
| Operandi | 1 vettore | 2 vettori |
| L'operazione si fa fra… | i bit **dentro** A | i bit **corrispondenti** di A e B |
| Risultato | **1 bit** | vettore di **N bit** |
| Hardware | **1 porta** OR a N ingressi | **N porte** OR a 2 ingressi, una per bit |
| Domanda | «A ha almeno un 1?» | «in ogni posizione, A o B vale 1?» |

```
riduzione |A                      bitwise A | B
A[3] ─┐                           A[3] ─┐
A[2] ─┤                           B[3] ─┴─ OR ── Y[3]
A[1] ─┼─ OR ── |A  (1 bit)        A[2] ─┐
A[0] ─┘                           B[2] ─┴─ OR ── Y[2]
                                  ... una porta per ogni bit
```
La riduzione lavora **in orizzontale**, dentro un vettore; il bitwise lavora **in verticale**, accoppiando due vettori bit per bit. Lo stesso vale per `&` e `^`. Le negate `~&` e `~|` esistono solo come riduzione.

**4. Logico contro bitwise: il caso che inganna**
```verilog
4'b0100 &  4'b0010    // 4'b0000: nessuna posizione con due 1
4'b0100 && 4'b0010    // 1'b1:    i due vettori sono entrambi "veri"
```
Stessi operandi, risultati opposti. In hardware «A è vero» è `|A`, quindi `A && B` si realizza come `(|A) & (|B)`.

**5. Si possono combinare.** `assign y = |(A & B);` vale 1 se A e B hanno un 1 in almeno una stessa posizione: `A & B` = 0010, poi `|0010` = 1.
📚 Gli unari hanno precedenza più alta dei binari: `|A | B` vuol dire `(|A) | B`. Meglio mettere sempre le parentesi.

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

> 💡 Un uso reale di `[MSB -: N]`: nel neurone mostrato a fine lezione `outs[16 -: 10]` tiene i 10 bit alti di una somma a 17 bit, cioè divide per 128 ([[verilog-datapath-larghezza-dei-bit]]).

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
_Aggiornato: 2026-10-07 — tabella degli operatori con colonna di esempi; spiegazione di vettori booleani, riduzione e bitwise_
_Aggiornato: 2026-10-07 — colonna di esempi nelle tabelle_
_Aggiornato: 2026-10-08 — collegato l'esercizio sul neurone (codice di fine lezione)_
