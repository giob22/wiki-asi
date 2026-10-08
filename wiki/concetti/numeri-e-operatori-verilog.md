---
tipo: concetto
importanza_esame: alta
prerequisiti: ["tipi-di-dato-verilog"]
fonti_pdf: ["Lez007_Verilog01.pdf#page=48", "Lez007_Verilog01.pdf#page=59"]
---

# Numeri e operatori in Verilog

## Definizione

### Numeri
> 📄 Fonte: [[Lez007_Verilog01.pdf#page=48]], [[Lez007_Verilog01.pdf#page=49]]

```
<sign> <size> ' <representation base> <digits>
```
- **sign:** `-` oppure omesso.
- **size:** il **numero di bit**.
- **base:** `d`, `b`, `o`, `h`.
- `_` separa le cifre; cifre e base non distinguono maiuscole e minuscole.
- La size si può **omettere** quando la decide l'espressione.

```verilog
module myModule (y);
output wire [7:0] y;
assign y = -8'h1a;     // equivale a -8'b0001_1010 e a -8'd26
endmodule
```

**Derivazione** (🧩) di −8'h1a:
1. 1a₁₆ = 1·16 + 10 = 26, cioè 0001_1010.
2. Complemento a 2: si invertono i bit (1110_0101) e si aggiunge 1, quindi **1110_0110** = E6₁₆.
3. Verifica: −128 + 64 + 32 + 4 + 2 = −26 ✓.

✍️ Appunti di p.49: «cosa accade se non inserisco questo» (il segno meno). 🧩 Senza il meno y vale +26 = 0001_1010.

![[figura-verilog-numeri.svg]]
*🧩 Figura mia: il letterale scomposto e i passaggi bit per bit.*

### Categorie di operatori
> 📄 Fonte: [[Lez007_Verilog01.pdf#page=50]]

Unari, binari o ternari: aritmetici (`+ - * / ** %`), relazionali (`> >= < <=`), logici, di riduzione, bitwise, di uguaglianza, condizionale, concatenazione/replica, bit-select e part-select, shift.

## Formule

> 📄 Fonte: [[Lez007_Verilog01.pdf#page=51]] – [[Lez007_Verilog01.pdf#page=58]]

Esempi (🧩) con **A = 4'b1011** e **B = 4'b0110**:

| Categoria | Simboli | Risultato | Esempio |
|---|---|---|---|
| **Logici** | `!`, `&&`, <code>&#124;&#124;</code> | 1 bit: un vettore è vero se diverso da zero | `A && B` = 1 · `!A` = 0 |
| **Riduzione** (unari) | `&`, <code>&#124;</code>, `^`, `~&`, <code>~&#124;</code>, `~^` | 1 bit: l'operazione fra **tutti i bit** di A | `&A` = 0 · <code>&#124;A</code> = 1 · `^A` = 1 (tre 1) |
| **Bitwise** | `&`, <code>&#124;</code>, `^`, `~^` (binari); `~` (unario) | un vettore: bit per bit | `A & B` = 0010 · `A ^ B` = 1101 · `~A` = 0100 |
| **Uguaglianza** | `==`, `!=` (sconosciuto se ci sono x/z); `===`, `!==` (confrontano anche x e z) | 1 bit | `4'b10x1 == 4'b10x1` = x · `4'b10x1 === 4'b10x1` = 1 |
| **Condizionale** | `c ? e2 : e3` | e2 se c è vero, altrimenti e3 | `(A > B) ? A : B` = 1011 |
| **Concatenazione / replica** | `{e1, e2}` · `{n{e}}`, con n costante non negativa | un vettore | `{A, B}` = 1011_0110 · `{2{A}}` = 1011_1011 |
| **Bit-select / part-select** | `V[i]` · `V[a:b]` · `V[a +: n]` · `V[a -: n]` | bit o sotto-vettore, **senza invertire l'ordine** | `A[3]` = 1 · `A[3:2]` = 10 · `A[1 +: 2]` = A[2:1] = 01 |
| **Shift** | `<<`, `>>` (entrano 0); `<<<` (entrano 0); `>>>` (signed: entra l'MSB) | un vettore; operando destro sempre unsigned | con V = 1001_0110: `V >> 2` = 0010_0101; `V >>> 2` signed = 1110_0101 |

Esempio della slide di part-select ([[Lez007_Verilog01.pdf#page=57]]): `assign Z = A[15:12];` equivale a `A[12 +: 4]` e ad `A[15 -: 4]`.

![[figura-verilog-operatori.svg]]
*🧩 Figura mia: gli esempi della tabella bit per bit.*

## Spiegazione

🧩 **Riduzione e bitwise usano lo stesso simbolo, ma con un numero diverso di operandi.**
- `|A` è **una** porta OR a 4 ingressi, che vale 1 se A ha almeno un 1.
- `A | B` sono **quattro** porte OR a 2 ingressi, una per bit.
- Usi tipici: `~|risultato` è il flag di zero, `^dato` è la parità.

**Attenzione:** `4'b0100 & 4'b0010` = 0000, mentre `4'b0100 && 4'b0010` = 1.

> 🎯 Esame: leggere `-8'h1a`; logici, riduzione e bitwise; `==` e `===`; part-select; shift logico e aritmetico.

## Connessioni

- [[module-items-verilog]]: le espressioni stanno negli `assign`.
- [[verilog-datapath-larghezza-dei-bit]]: un uso reale di `[16 -: 10]`.

## Fonti

- [[verilog-parte-1]]

_Aggiornato: 2026-10-08 — riscritta in forma compatta_
