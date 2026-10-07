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

| Tipo di item | Nota ([[Lez007_Verilog01.pdf#page=40]]) | Dettaglio | Fonte |
|---|---|---|---|
| **Continuous assign** | assegna un **driver** a una **net** | **va sempre preferito**. Descrive la funzionalità del circuito che pilota un nodo. **Solo per logica combinatoria** | [[Lez007_Verilog01.pdf#page=41]] |
| **Module instance** | aggiunge un **sotto-modulo** alla gerarchia | il sotto-circuito `b_op` si può definire in un altro file come modulo e usare nel modulo corrente come **istanza** | [[Lez007_Verilog01.pdf#page=42]] |
| **Procedural description** | l'**unico item usabile per i registri**; permette l'**assegnamento di valori alle variabili** | descrive una **sequenza di eventi**. A volte semplifica la descrizione della logica combinatoria. Si usa anche nel **testbench** per pilotare la simulazione | [[Lez007_Verilog01.pdf#page=43]] |
| **Gate and UDP instance** | **raramente** usato per la sintesi | come un'istanza di modulo, ma con **oggetti definiti dal linguaggio** | [[Lez007_Verilog01.pdf#page=44]] |
| **Generate constructs** | generazione di codice **parametrica** | progetto di architetture flessibili; «more in future lessons» | [[Lez007_Verilog01.pdf#page=45]] |

I tipi di item mostrati nel corso sono quindi **5**. ✍️ È probabilmente questo il «5 tipi» annotato per errore come «5 tipi di container» a [[Lez007_Verilog01.pdf#page=8]] ([[struttura-progetto-verilog]]).

![[lez007-verilog-p40-module-items.png]]
*Figura di [[Lez007_Verilog01.pdf#page=40]]: la tabella dei module item. ✍️ Annotazione sulla «Procedural description»: «viola(?) il funzionamento combinatorio di un circuito».*

> ❓ ✍️ L'annotazione di [[Lez007_Verilog01.pdf#page=40]] non è chiara: si legge «viola il funzionamento combinatorio di un circuito». 🧩 Una lettura possibile: la descrizione procedurale descrive una **sequenza di eventi** ([[Lez007_Verilog01.pdf#page=43]]), non una rete combinatoria in cui tutto avviene insieme. Per questo è l'item dei **registri**. Da chiarire con il docente.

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
