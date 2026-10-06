---
tipo: concetto
importanza_esame: alta
prerequisiti: ["verilog", "struttura-progetto-verilog"]
fonti_pdf: ["Lez007_Verilog01.pdf#page=10", "Lez007_Verilog01.pdf#page=11", "Lez007_Verilog01.pdf#page=12", "Lez007_Verilog01.pdf#page=14", "Lez007_Verilog01.pdf#page=15", "Lez007_Verilog01.pdf#page=16", "Lez007_Verilog01.pdf#page=17", "Lez007_Verilog01.pdf#page=18", "Lez007_Verilog01.pdf#page=19", "Lez007_Verilog01.pdf#page=20", "Lez007_Verilog01.pdf#page=21", "Lez007_Verilog01.pdf#page=22", "Lez007_Verilog01.pdf#page=37"]
---

# Il modulo Verilog

## Definizione

> 📄 Fonte: [[Lez007_Verilog01.pdf#page=10]], [[Lez007_Verilog01.pdf#page=11]]

Il **`module`** è il container Verilog che descrive un blocco di circuito; può essere sintetizzabile ([[struttura-progetto-verilog]]). Struttura di riferimento:

```verilog
module <name> ( <I/O ports list> );
<parameters declaration>
<I/O ports declaration>
<internal signals declaration>
<task/functions/variables>

<module item 1>
<module item 2>
…

endmodule
```

- In rosso grassetto la slide mette le **parole riservate** (`module`, `endmodule`) e la punteggiatura obbligatoria (le parentesi e il `;` della prima riga).
- **Dopo `endmodule` non va il `;`** ([[Lez007_Verilog01.pdf#page=11]]).

✍️ Appunti, [[Lez007_Verilog01.pdf#page=13]] (da verificare): «devo descrivere il circuito con le regole del linguaggio».

## Spiegazione

### L'esempio delle slide: il blocco aritmetico dell'ALU
> 📄 Fonte: [[Lez007_Verilog01.pdf#page=12]]

Tutte le slide sul modulo usano lo stesso schema, che è il **blocco aritmetico (Aritm) dell'ALU** del microcontrollore della Lez002 ([[progettazione-gerarchica]], [[Lez002-TecnicheDiProgetto.pdf#page=19]]).
- **T** = A × B: un moltiplicatore fra A e B, 16 bit.
- **S** = A + B1 + c: un sommatore, con B1 a 16 bit e il riporto c.
- **B1**: lo produce il blocco **`b_op`** a partire da B, con i comandi `zero` e `invert`.
- **Z**: un multiplexer comandato da **m** sceglie fra T (ingresso 1) e S (ingresso 0).

✍️ Appunti di [[Lez007_Verilog01.pdf#page=12]] (da verificare): «unità di calcolo di un calcolatore».

![[lez007-verilog-p12-module-porte-io.png]]
*Figura di [[Lez007_Verilog01.pdf#page=12]]: a sinistra la struttura del modulo, a destra lo schema del blocco aritmetico. Il riquadro spiega le porte I/O: «i segnali usati per collegare il modulo ad altri moduli; nell'esempio A, B, Z, zero, invert, c, m».*

### Le parti del modulo, una per una

| Parte | Cosa contiene | Nell'esempio | Fonte |
|---|---|---|---|
| **lista delle porte** e **dichiarazione delle porte I/O** | i **segnali che collegano il modulo agli altri moduli**. La dichiarazione aggiunge i dettagli: **direzione**, **numero di bit**, **informazione aritmetica** (per esempio `signed`) | A, B, Z, zero, invert, c, m | [[Lez007_Verilog01.pdf#page=12]], [[Lez007_Verilog01.pdf#page=14]] |
| **dichiarazione dei segnali interni** | i segnali **calcolati dentro il modulo**. **Nessuna direzione**; numero di bit e informazione aritmetica sì | B1, T, S | [[Lez007_Verilog01.pdf#page=15]] |
| **module item** | la **circuiteria interna**: descrive la funzionalità dei blocchi interni e come sono collegati ai segnali | moltiplicatore, `b_op`, sommatore, MUX | [[Lez007_Verilog01.pdf#page=16]] – [[Lez007_Verilog01.pdf#page=17]] |
| **parametri** | permettono di cambiare il **numero di bit** dei segnali, il **numero di livelli di pipeline**, l'**uso selettivo** di un module item, ecc. Si possono **cambiare quando il modulo viene usato** in un livello superiore della gerarchia | — | [[Lez007_Verilog01.pdf#page=19]] |
| **task / funzioni / variabili** | **di solito non sintetizzabili**, si usano per la **simulazione** | — | [[Lez007_Verilog01.pdf#page=20]] |

✍️ Appunti (da verificare):
- [[Lez007_Verilog01.pdf#page=14]]: la dichiarazione delle porte è «ciò che si dichiara dei segnali in ingresso e uscita». Su `b_op`: «altro modulo visto come scatola».
- [[Lez007_Verilog01.pdf#page=18]], accanto ai parametri: «definire dei parametri che mi permettono di configurare il circuito ma non modificare l'architettura».
- [[Lez007_Verilog01.pdf#page=20]], su task/funzioni: «esistono per simulare il circuito → non sono da utilizzare per descrivere il circuito, è un approccio scorretto».

> ⚠️ Possibile contraddizione: l'appunto di [[Lez007_Verilog01.pdf#page=18]] dice che i parametri «non modificano l'architettura», ma la slide [[Lez007_Verilog01.pdf#page=19]] dice che possono cambiare il **numero di livelli di pipeline** e l'**uso selettivo** di un item, cioè la struttura del circuito. 🧩 Il senso più probabile: il parametro non cambia il **codice** del modulo, ma può cambiare il circuito generato.

![[lez007-verilog-p19-module-parametri.png]]
*Figura di [[Lez007_Verilog01.pdf#page=19]]: la freccia dai parametri al riquadro: «Can be used to change: the number of bits of signals, number of pipeline levels, selective use of a module item, etc. Can be changed when the module is used within the project hierarchy».*

### I module item sono istruzioni concorrenti
> 📄 Fonte: [[Lez007_Verilog01.pdf#page=18]]

**L'ordine in cui si descrivono gli item NON deve cambiare la funzionalità del circuito: sono istruzioni concorrenti.**

🧩 **Perché.** In C le istruzioni si eseguono una dopo l'altra. In un circuito tutti i blocchi funzionano **nello stesso momento**: il moltiplicatore e il sommatore calcolano in parallelo. Ogni item descrive un pezzo di hardware sempre presente, quindi scrivere prima il sommatore o prima il moltiplicatore produce lo stesso circuito. Per esempio queste due righe sono equivalenti in qualunque ordine:
```verilog
assign T = A * B;        // moltiplicatore
assign Z = m ? T : S;    // multiplexer: usa T anche se T è "definito" sopra o sotto
```

### Il modulo dell'esempio, dichiarazioni comprese
> 📄 Fonte: [[Lez007_Verilog01.pdf#page=37]]

```verilog
module myModule ( A,B,c,zero,invert,m ,Z);
input signed [15:0] A, B;
input zero, invert, c, m;
output [15:0] Z;
wire [15:0] B1;
wire signed [15:0] S, T;
<module item 1>
<module item 2>
…
endmodule
```

Le regole della dichiarazione sono in [[tipi-di-dato-verilog]].

![[figura-verilog-modulo-e-schema.svg]]
*🧩 Figura mia (`output/grafici/genera_figure_verilog.py`): a sinistra il codice di [[Lez007_Verilog01.pdf#page=37]] e [[Lez007_Verilog01.pdf#page=46]], a destra lo schema di [[Lez007_Verilog01.pdf#page=12]], con lo stesso colore per lo stesso ruolo. Blu: le porte d'ingresso. Arancio: la porta d'uscita Z. Verde: i segnali interni B1, T, S, che collegano un blocco all'altro. Viola: i blocchi, cioè i module item. Le slide scrivono un solo item, `assign T = A * B;` ([[module-items-verilog]]).*

> 📚 Fonte esterna (Verilog-2001): esiste anche lo stile «ANSI», in cui direzione e tipo stanno nella lista delle porte, per esempio `module riporto_reg(input clk, a, b, c, output reg y);`. È quello usato in [[esempio-guidato-dal-codice-al-chip]]. Le slide usano lo stile con la lista dei nomi seguita dalle dichiarazioni: sono equivalenti.

### Commenti, spazi, maiuscole
> 📄 Fonte: [[Lez007_Verilog01.pdf#page=21]], [[Lez007_Verilog01.pdf#page=22]]

- **Commenti** molto simili al C: `//` per una riga, `/* … */` per un blocco su più righe.
- Verilog è un linguaggio a **formato libero**: spazi, tabulazioni, a capo e salti pagina vengono **ignorati**.
- Verilog permette la **dichiarazione implicita** dei segnali, con parametri di default.
- Verilog è **case-sensitive**: `A` e `a` sono due segnali diversi. **Controllare sempre le dichiarazioni**, per evitare comportamenti imprevedibili.

🧩 **Perché la dichiarazione implicita è pericolosa:** un errore di battitura in un nome può creare un segnale nuovo invece di dare un errore. 📚 Lo standard crea implicitamente net a 1 bit solo in certi contesti, per esempio nelle connessioni delle porte. In altri casi un nome non dichiarato è un errore, come nella demo di [[Lez007_Verilog01.pdf#page=59]], dove `s` era scritto al posto di `sel` ([[verilog-modulo-e-testbench]]).

> 🎯 Esame: struttura di un modulo; differenza fra porte e segnali interni; a cosa servono i parametri; perché task e funzioni non si usano per descrivere il circuito; perché l'ordine dei module item non conta.

## Perché importa

Il modulo è l'unità della gerarchia: ogni blocco dello schema RTL diventa un modulo o un item di un modulo ([[progettazione-gerarchica]]). È ciò che il programma di sintesi trasforma in netlist ([[flusso-di-progetto-semicustom]]).

## Connessioni

- [[struttura-progetto-verilog]]: il modulo come container.
- [[tipi-di-dato-verilog]]: come si dichiarano porte e segnali interni.
- [[module-items-verilog]]: cosa si scrive dopo le dichiarazioni.
- [[progettazione-gerarchica]]: lo schema dell'esempio viene dalla Lez002 p.19.
- [[livelli-di-astrazione]]: il modulo è una descrizione a livello RTL.

## Fonti

- [[verilog-parte-1]]
- [[Lez007_Verilog01.pdf#page=10]] – [[Lez007_Verilog01.pdf#page=22]], [[Lez007_Verilog01.pdf#page=37]]

_Aggiornato: 2026-10-06 — creazione da ingest Lez007_Verilog01.pdf_
