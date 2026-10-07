---
tipo: concetto
importanza_esame: alta
prerequisiti: ["livelli-di-astrazione", "flusso-di-progetto-semicustom", "celle-standard", "full-adder"]
fonti_pdf: ["Lez002-TecnicheDiProgetto.pdf#page=4", "Lez002-TecnicheDiProgetto.pdf#page=5", "Lez002-TecnicheDiProgetto.pdf#page=6", "Lez002-TecnicheDiProgetto.pdf#page=8", "Lez002-TecnicheDiProgetto.pdf#page=9", "Lez002-TecnicheDiProgetto.pdf#page=20", "Lez002-TecnicheDiProgetto.pdf#page=21", "Lez002-TecnicheDiProgetto.pdf#page=22", "Lez002-TecnicheDiProgetto.pdf#page=23", "Lez002-TecnicheDiProgetto.pdf#page=24", "Lez002-TecnicheDiProgetto.pdf#page=26", "Lez002-TecnicheDiProgetto.pdf#page=28", "Lez002-TecnicheDiProgetto.pdf#page=30", "Lez002-TecnicheDiProgetto.pdf#page=34", "Lez002-TecnicheDiProgetto.pdf#page=40", "Lez001-introduzione.pdf#page=39", "Lez004-Richiami CMOS.pdf#page=30", "Lez004-Richiami CMOS.pdf#page=32"]
---

# Esempio guidato: dal codice al chip (il riporto registrato)

> 🧩 **Pagina di esempi miei.** Il circuito, il codice, i nomi delle celle e i numeri indicati come «di esempio» **non** vengono dalle slide. Servono a vedere su un caso concreto i concetti della Lez002, e ognuno di quei concetti porta il link alla sua pagina PDF.

## Definizione

Un **esempio unico** che attraversa tutto il flusso di progetto a celle standard ([[flusso-di-progetto-semicustom]], [[Lez002-TecnicheDiProgetto.pdf#page=23]]). Lo stesso circuito viene poi realizzato con le quattro tecniche di implementazione ([[tecniche-di-implementazione]], [[Lez001-introduzione.pdf#page=39]]).

**Il circuito: il riporto registrato.** Tre ingressi $a$, $b$, $c$, un clock $clk$ e un'uscita $y$. A ogni fronte di salita del clock il registro memorizza il **riporto del full-adder**, cioè la funzione di **maggioranza** ([[full-adder]], [[Lez004-Richiami CMOS.pdf#page=30]]):
$$y \leftarrow C_{out}(a,b,c) = ab + ac + bc$$

È stato scelto perché è piccolo, ma contiene i due ingredienti dell'RTL: logica combinatoria (la maggioranza) e un registro ([[Lez002-TecnicheDiProgetto.pdf#page=6]]). In più il corso lo ha già visto a livello transistore (Lez004).

### Animazione
- 🧩 **Animazione interattiva** [Dal codice al chip](https://claude.ai/artifact/Wgj4KiCZDbdPXnM6tgCZjo), con due schede:
  - **«Il flusso, fase per fase»**: 10 fasi (specifiche, comportamentale, RTL con forme d'onda, sintesi, netlist, floorplan, placement, routing, estrazione e chiusura del timing, tape-out);
  - **«Quattro approcci»**: lo stesso circuito su FPGA, structured ASIC, celle standard e full-custom.
  - In fondo c'è un glossario illustrato (cella, gate, istanza, pin, net, fan-out…).
  - Copia locale: `output/animazione-dal-codice-al-chip.html`.
- Per la fabbricazione vera e propria, dopo il tape-out: [[fabbricazione-cmos]] § Animazione e video.

## Formule

| Formula | Significato | Fonte |
|---|---|---|
| $C_{out} = ab + ac + bc$ | riporto = maggioranza dei tre ingressi | [[Lez004-Richiami CMOS.pdf#page=30]] |
| $C_{out} = \overline{\overline{ab}\cdot\overline{ac}\cdot\overline{bc}}$ | la stessa funzione in forma NAND-NAND (3 NAND2 + 1 NAND3) | 🧩 derivazione sotto |
| $T = 1/f_{clk}$ | periodo di clock: con $f_{clk}$ = 500 MHz (valore di esempio) si ha $T$ = 2 ns | 🧩 |
| $t_p = t_0 + k_C\,C + k_T\,T_{in}$ | ritardo di una cella di libreria (NAND3 ST); qui $T_{in}$ è il tempo di salita/discesa dell'ingresso, chiamato $T$ nella slide | [[Lez002-TecnicheDiProgetto.pdf#page=34]], [[celle-standard]] |

Simboli: $a, b, c$ ingressi logici (0/1); $C$ capacità di carico della cella; $t_0$ ritardo intrinseco; $k_C$, $k_T$ coefficienti della tabella. Le unità della tabella NAND3 non sono indicate nella slide: come in [[celle-standard]] si usano per ipotesi ns e pF.

## Derivazioni

### Derivazione — Forma NAND-NAND del riporto
**Fonte:** $C_{out} = ab+ac+bc$ da [[Lez004-Richiami CMOS.pdf#page=30]]
> 🧩 Derivazione mia: è la sintesi che produrrebbe un programma con una libreria di sole NAND

$$
\begin{aligned}
C_{out} &= ab + ac + bc && \text{somma di prodotti, Lez004 p.30} \\
&= \overline{\overline{ab + ac + bc}} && \text{doppia negazione} \\
&= \overline{\overline{ab}\cdot\overline{ac}\cdot\overline{bc}} && \text{De Morgan: } \overline{X+Y+Z} = \overline X\,\overline Y\,\overline Z \\
&= \mathrm{NAND3}\big(\mathrm{NAND2}(a,b),\ \mathrm{NAND2}(a,c),\ \mathrm{NAND2}(b,c)\big) && \overline{ab} = \mathrm{NAND2}(a,b)
\end{aligned}
$$

**Sanity check** su due righe della tabella di verità ([[full-adder]]):
- $a=1, b=1, c=0$: le NAND2 danno $\overline{1\cdot1}=0$, $\overline{1\cdot0}=1$, $\overline{1\cdot0}=1$. La NAND3 dà $\overline{0\cdot1\cdot1}=1$ ✓ (due ingressi a 1).
- $a=1, b=0, c=0$: le NAND2 danno 1, 1, 1. La NAND3 dà $\overline{1\cdot1\cdot1}=0$ ✓ (un solo ingresso a 1).

**Quanti transistori.**
- Versione NAND-NAND: una NAND a $n$ ingressi ha $n$ PMOS in parallelo e $n$ NMOS in serie, cioè $2n$ MOS ([[porta-logica-cmos]]). In totale $3\cdot4 + 6 = 18$ MOS.
- Versione a porta complessa della Lez004 ([[Lez004-Richiami CMOS.pdf#page=32]]): PDN = [A serie B] ‖ [C serie (A ‖ B)], quindi $2+1+2 = 5$ NMOS; la PUN ha la stessa forma, 5 PMOS; più l'invertitore (2 MOS). In totale $5+5+2 = 12$ MOS.

**Ipotesi:** logica CMOS statica complementare; libreria che contiene NAND2 e NAND3.

### Derivazione — Capacità stimata dal wireload model
**Fonte:** tabella di [[Lez002-TecnicheDiProgetto.pdf#page=26]] ([[wireload-model]])
> 🧩 Lettura della tabella con il nostro circuito; l'area del blocco è un'ipotesi

Supponiamo che il riporto registrato faccia parte di un blocco di 0.5 × 0.5 mm².
- **Net a:** collega l'ingresso a U1.A e U2.A, quindi ha fan-out 2. Riga 0.5×0.5, colonna 2: capacità stimata **0.95**.
- **Net n1:** collega U1.Y a U4.A, quindi ha fan-out 1. Riga 0.5×0.5, colonna 1: capacità stimata **0.65**.

L'unità non è indicata nella slide. Il wireload assegna 0.65 anche alla net d (fan-out 1), qualunque sia la distanza fra U4 e U5. È proprio il limite della slide 27: conta **quanti** pin, non **dove** sono ([[Lez002-TecnicheDiProgetto.pdf#page=27]]).

### Derivazione — Perché la chiusura del timing può fallire (ritardo di U4)
**Fonte:** tabella NAND3 di [[Lez002-TecnicheDiProgetto.pdf#page=34]], In1 → $t_{pHL}$ a 1.2 V e 125 °C: $t_{pHL} = 0.069 + 8.43\,C + 0.364\,T_{in}$
> 🧩 Esempio numerico mio: le capacità e la pendenza d'ingresso sono valori **ipotetici**

**Dati di esempio:** $T_{in}$ = 0.1 ns. Capacità della net d stimata in sintesi: $C_{stima}$ = 0.02 pF. Capacità estratta dopo il routing, con un filo più lungo del previsto: $C_{vera}$ = 0.06 pF.

$$
\begin{aligned}
t_{pHL,\,stima} &= 0.069 + 8.43\cdot0.02 + 0.364\cdot0.1 && \text{sostituisco } C_{stima},\ T_{in} \\
&= 0.069 + 0.169 + 0.036 = 0.274\ \text{ns} \\
t_{pHL,\,vera} &= 0.069 + 8.43\cdot0.06 + 0.364\cdot0.1 && \text{sostituisco } C_{vera} \\
&= 0.069 + 0.506 + 0.036 = 0.611\ \text{ns} \\
\Delta t &= 8.43\cdot(0.06 - 0.02) = 0.337\ \text{ns} && \text{cambia solo il termine } k_C\,C
\end{aligned}
$$

Lo stesso cammino, che in sintesi sembrava in regola, dopo il routing può sforare il periodo. È la ragione delle iterazioni verso la **chiusura del timing** ([[Lez002-TecnicheDiProgetto.pdf#page=24]]).

**La correzione: in-place optimization** ([[Lez002-TecnicheDiProgetto.pdf#page=28]]). Il CAD sostituisce U4 con una versione 2x (NAND3_X2). La tabella della versione 2x non è nelle slide, quindi la stimo con il [[dimensionamento-dei-dispositivi]]: W doppie ⇒ $R$ dimezzata ⇒ $k_C = 0.69\,R$ dimezzato, $k_C \approx 4.2$. Assumo $t_0$ e $k_T$ invariati: $t_0$ è dovuto alle capacità interne, che raddoppiano mentre $R$ si dimezza.
$$
t_{pHL,\,X2} \approx 0.069 + 4.215\cdot0.06 + 0.036 = 0.069 + 0.253 + 0.036 = 0.358\ \text{ns}
$$

**Sanity check:** il guadagno è $0.611 - 0.358 = 0.253$ ns, cioè la metà del termine di carico ($0.506/2 = 0.253$) ✓.


![[figura-progetto-chiusura-timing.svg]]
*🧩 Figura mia (`output/grafici/genera_figure_progetto.py`): i tre ritardi calcolati qui sopra, scomposti nei tre termini della tabella NAND3 di [[Lez002-TecnicheDiProgetto.pdf#page=34]]. Ritardo intrinseco $t_0$ in grigio, termine di carico $k_C C$ in verde acqua, termine di pendenza $k_T T$ in arancio. Cambia quasi solo il termine di carico: in sintesi il filo d è sottostimato; la NAND3_X2 dimezza $k_C$ e recupera metà del termine.*

**Il prezzo:** U4 in versione 2x presenta a U1 una capacità d'ingresso doppia, quindi U1 rallenta un poco. È il compromesso sulla $W$ della [[Lez004-Richiami CMOS.pdf#page=14]], e la ragione per cui la Lez005 dimensiona tutto il cammino e non una porta sola ([[dimensionamento-ottimo]]).

**Ipotesi:** unità ns e pF (non indicate nella slide); $C_{stima}$, $C_{vera}$, $T_{in}$ di esempio; versione 2x ottenuta raddoppiando tutte le $W$.

## Spiegazione

### Le fasi sul nostro circuito

![[figura-progetto-livelli-riporto.svg]]
*🧩 Figura mia (`output/grafici/genera_figure_progetto.py`): lo stesso circuito ai sei livelli di [[Lez002-TecnicheDiProgetto.pdf#page=3]]. (1) Specifiche in linguaggio naturale. (2) Programma C provato sugli 8 vettori. (3) RTL: blocco combinatorio davanti al registro e la riga di Verilog. (4) Gate: 3 NAND2 + 1 NAND3 + flip-flop D. (5) Transistor: la NAND2 con 2 PMOS in parallelo e 2 NMOS in serie. (6) Layout: celle in riga collegate da fili di metal.*

| # | Fase | Cosa è, concretamente, nel nostro circuito | Fonte |
|---|---|---|---|
| 1 | **Specifiche** | «A ogni fronte del clock $y$ = 1 se almeno due fra $a$, $b$, $c$ valgono 1; clock ≥ 500 MHz; area minima». In linguaggio naturale, ed è **incompleta**: non dice quanto vale $y$ all'accensione | [[Lez002-TecnicheDiProgetto.pdf#page=4]] |
| 2 | **Comportamentale** | un programma C, `maggioranza(a,b,c)` restituisce `a+b+c >= 2`, provato sugli 8 vettori di test (000 → 0, …, 011 → 1, …, 111 → 1). Non ci sono clock né porte | [[Lez002-TecnicheDiProgetto.pdf#page=5]] |
| 3 | **RTL** | in Verilog: <code>always @(posedge clk) y &lt;= (a &amp; b) &#124; (a &amp; c) &#124; (b &amp; c);</code>. Un registro più la logica davanti al suo ingresso D; il comportamento è noto ciclo per ciclo | [[Lez002-TecnicheDiProgetto.pdf#page=6]] |
| 4 | **Sintesi logica** | dalla libreria escono 3 istanze di NAND2_X1 (U1, U2, U3), una di NAND3_X1 (U4) e una di DFF_X1 (U5) | [[Lez002-TecnicheDiProgetto.pdf#page=8]], [[Lez002-TecnicheDiProgetto.pdf#page=9]] |
| 5 | **Netlist** | 5 righe, una per istanza, per esempio `NAND2_X1 U1 (.A(a), .B(b), .Y(n1));`. Le net sono a, b, c, n1, n2, n3, d, clk, y | [[Lez002-TecnicheDiProgetto.pdf#page=8]] |
| 6 | **Floorplanning** | il circuito finisce in una riga di celle standard, vicino ai pad di a, b, c. Accanto c'è una RAM, che è una macro e non si costruisce con le celle | [[Lez002-TecnicheDiProgetto.pdf#page=30]], [[Lez002-TecnicheDiProgetto.pdf#page=31]] |
| 7 | **Placement** | U1 U2 U3 U4 U5 affiancate nella riga; i binari VDD/GND diventano continui da soli. U4 accanto a U5 per accorciare d | [[Lez002-TecnicheDiProgetto.pdf#page=21]] |
| 8 | **Routing** | ogni net diventa fili: per esempio la net a è un tratto orizzontale in metal4 su una traccia sopra la riga, più due tratti verticali in metal3 fino ai pin A di U1 e U2 | [[Lez002-TecnicheDiProgetto.pdf#page=40]] |
| 9 | **Estrazione e chiusura del timing** | la net d risulta più capacitiva del previsto; U4 viene sostituita da NAND3_X2 (derivazione sopra) | [[Lez002-TecnicheDiProgetto.pdf#page=24]], [[Lez002-TecnicheDiProgetto.pdf#page=28]] |
| 10 | **Tape-out** | i rettangoli delle 5 celle e dei fili finiscono, strato per strato, nelle maschere | [[Lez002-TecnicheDiProgetto.pdf#page=23]], [[Lez001-introduzione.pdf#page=28]] |

**Le forme d'onda dell'RTL** (🧩, mostrate nell'animazione): $y$ cambia **solo** sui fronti di salita del clock e assume la maggioranza dei valori che $a$, $b$, $c$ avevano in quell'istante. Prima del primo fronte $y$ è indefinito: è la lacuna delle specifiche. In un progetto vero si aggiungerebbe un reset ([[reset-sincrono-e-asincrono]]).


![[figura-progetto-rtl-riporto.svg]]
*🧩 Figura mia (`output/grafici/genera_figure_progetto.py`), il livello RTL ([[Lez002-TecnicheDiProgetto.pdf#page=6]]).*
- *In alto il codice Verilog e lo schema a blocchi: logica combinatoria ($ab+ac+bc$) davanti all'ingresso D del registro.*
- *Sotto le forme d'onda: y cambia **solo sui fronti di salita** del clock e prende la maggioranza dei valori campionati in quell'istante (scritti sotto ogni fronte).*
- *Prima del primo fronte y è indefinito (zona tratteggiata).*

![[lez002-progetto-p7-microcontrollore-rtl.png]]
*Un RTL vero e più grande, da [[Lez002-TecnicheDiProgetto.pdf#page=7]]: il microcontrollore a 16 bit. Contiene gli stessi due ingredienti, registri (Data, Op, accum, PC) e logica combinatoria (ALU, mux, controllo) ([[livelli-di-astrazione]]).*

> 💡 Il Verilog qui sotto usa lo stile «ANSI», con direzione e tipo nella lista delle porte. La Lez007 usa lo stile con le dichiarazioni dopo l'intestazione; sono equivalenti ([[modulo-verilog]]). `y` è `reg` perché tiene lo stato del registro; le descrizioni procedurali (`always`) sono l'unico item usabile per i registri ([[tipi-di-dato-verilog]], [[module-items-verilog]]).

**Il codice RTL completo** (🧩, Verilog di esempio):
```verilog
module riporto_reg(input clk, a, b, c,
                   output reg y);
  always @(posedge clk)
    y <= (a & b) | (a & c) | (b & c);
endmodule
```

**La netlist completa** (🧩, nomi delle celle di esempio):
```
NAND2_X1 U1 (.A(a),  .B(b),  .Y(n1));
NAND2_X1 U2 (.A(a),  .B(c),  .Y(n2));
NAND2_X1 U3 (.A(b),  .B(c),  .Y(n3));
NAND3_X1 U4 (.A(n1), .B(n2), .C(n3), .Y(d));
DFF_X1   U5 (.D(d),  .CK(clk), .Q(y));
```


![[figura-progetto-netlist-gate.svg]]
*🧩 Figura mia (`output/grafici/genera_figure_progetto.py`), il livello gate ([[Lez002-TecnicheDiProgetto.pdf#page=8]]).*
- *Sopra lo schema: le rotaie a, b, c portano gli ingressi alle tre NAND2; le loro uscite n1, n2, n3 entrano nella NAND3 U4; la sua uscita d va all'ingresso D del flip-flop U5.*
- *Sotto la netlist corrispondente, una riga per istanza, e il riepilogo di istanze, celle, net e fan-out.*

### Cella, porta, istanza, gate: cosa sono davvero
> 🧩 Glossario applicato all'esempio; le definizioni sono ancorate alle slide indicate

| Termine | Cos'è | Nel nostro circuito | Fonte |
|---|---|---|---|
| **Porta logica** (gate) | una funzione logica elementare (INV, NAND, NOR, AOI…), senza forma né dimensioni | «una NAND a 2 ingressi» | [[Lez002-TecnicheDiProgetto.pdf#page=8]] |
| **Gate del MOS** | stessa parola, altra cosa: il terminale di controllo di un transistore, la striscia di polisilicio | dentro la cella NAND2 ci sono 2 strisce di poly; ognuna è il gate di un NMOS e di un PMOS | [[Lez001-introduzione.pdf#page=29]], [[transistore-mos]] |
| **Cella** (standard cell) | il layout già disegnato, verificato e caratterizzato di una porta **in una certa dimensione**: altezza fissa, pin in posizione nota, tabella di ritardi e potenza | NAND2_X1, NAND3_X1, DFF_X1 | [[Lez002-TecnicheDiProgetto.pdf#page=20]], [[Lez002-TecnicheDiProgetto.pdf#page=33]] |
| **Libreria** | l'insieme delle celle di una tecnologia, pre-caratterizzato dalla fonderia; la stessa funzione esiste in più dimensioni | INV_X1, NAND2_X1, NAND2_X2, NAND3_X1, NOR2_X1, AOI21_X1, DFF_X1… | [[Lez002-TecnicheDiProgetto.pdf#page=8]], [[Lez002-TecnicheDiProgetto.pdf#page=20]] |
| **Istanza** | una copia di una cella usata nel progetto, con un nome. La cella è il timbro, l'istanza l'impronta | U1, U2, U3 sono tre istanze della **stessa** cella NAND2_X1 | 🧩 su [[Lez002-TecnicheDiProgetto.pdf#page=8]] («le celle elementari utilizzate») |
| **Pin** | un terminale della cella, in posizione nota per il routing | A, B, Y di U1; D, CK, Q di U5 | [[Lez002-TecnicheDiProgetto.pdf#page=33]], [[Lez002-TecnicheDiProgetto.pdf#page=34]] |
| **Net** | un collegamento elettrico: l'insieme dei pin da unire | n1 = {U1.Y, U4.A}; a = {ingresso a, U1.A, U2.A} | [[Lez002-TecnicheDiProgetto.pdf#page=27]] |
| **Fan-out** | quanti ingressi pilota una net | a: 2; n1: 1; d: 1 | [[Lez002-TecnicheDiProgetto.pdf#page=25]] |
| **Netlist** | l'elenco delle istanze e delle loro connessioni | le 5 righe sopra | [[Lez002-TecnicheDiProgetto.pdf#page=8]] |
| **Riga** | una fila di celle affiancate con i binari VDD e GND in comune | U1…U5 | [[Lez002-TecnicheDiProgetto.pdf#page=21]] |
| **Traccia** | una corsia orizzontale su cui si allinea un filo | a, b, c, d, clk sopra la riga; n1, n2, n3, y sotto | [[Lez002-TecnicheDiProgetto.pdf#page=44]] |
| **Feedthrough** | una cella vuota che lascia passare un filo verticale attraverso una riga | non serve con molti livelli di metal: il filo passa sopra le celle | [[Lez001-introduzione.pdf#page=57]] |
| **Macro / IP** | un blocco grande già pronto, piazzato a parte | la RAM del floorplan | [[Lez002-TecnicheDiProgetto.pdf#page=30]] |


![[figura-progetto-porte-logiche.svg]]
*🧩 Figura mia (`output/grafici/genera_figure_progetto.py`): i simboli delle porte con la loro funzione: INV, NAND2, NOR2, NAND3, AOI21 (AND dei primi due ingressi, poi NOR con il terzo) e il flip-flop D. Il simbolo dice solo **cosa** calcola la porta, non com'è fatta: è il livello gate di [[Lez002-TecnicheDiProgetto.pdf#page=8]].*

![[figura-progetto-cella-nand2-layout.svg]]
*🧩 Figura mia (`output/grafici/genera_figure_progetto.py`), layout schematico di una cella NAND2 in due versioni.*
- *In alto e in basso i **binari VDD e GND** in metal 1: tutte le celle hanno la stessa altezza, così affiancandole i binari si uniscono ([[Lez002-TecnicheDiProgetto.pdf#page=21]]).*
- *Nella **n-well** (verde chiaro) c'è la **diffusione p** con i 2 PMOS in parallelo; sotto, la **diffusione n** con i 2 NMOS in serie.*
- *Le due **strisce di poly** sono i gate dei MOS, cioè gli ingressi A e B. L'uscita **Y** in metal 1 unisce i drain.*
- ***NAND2_X2:** ogni MOS è ripiegato in due «dita» (A B B A). La W raddoppia, l'altezza resta uguale e la cella si allarga ([[dimensionamento-dei-dispositivi]]).*

![[lez002-progetto-p34-nand3-standard-cell.png]]
*Una cella vera, da [[Lez002-TecnicheDiProgetto.pdf#page=34]]: la NAND3 della libreria STMicroelectronics. Si riconoscono gli stessi elementi della figura sopra: binari VDD e GND, tre strisce rosse di poly (gli ingressi), i pin di I/O indicati dalle frecce.*

![[lez001-intro-p31-cmos-layout-inverter.png]]
*Il layout di un invertitore CMOS, da [[Lez001-introduzione.pdf#page=31]]: una striscia di poly in comune fa da gate al PMOS (in alto, nella n-well) e all'NMOS (in basso). È la cella più semplice di una libreria ([[fabbricazione-cmos]]).*

![[figura-progetto-cella-vs-istanza.svg]]
*🧩 Figura mia (`output/grafici/genera_figure_progetto.py`): a sinistra la libreria, dove NAND2_X1 compare **una volta**. Al centro le **tre istanze** U1, U2, U3 usate nel riporto, ognuna con i suoi ingressi e la sua net d'uscita. A destra cosa c'è dentro la cella: lo stesso layout per tutte e tre le istanze.*

**Una porta non è una cella:**
- **una porta corrisponde a più celle**: la NAND2 esiste come NAND2_X1, NAND2_X2… con $W$ diverse e larghezze diverse ([[dimensionamento-dei-dispositivi]], [[Lez002-TecnicheDiProgetto.pdf#page=21]]);
- **una cella può contenere più porte**: la DFF è un registro master-slave fatto di più latch ([[flip-flop-master-slave]]), ma per il CAD è una sola cella;
- **una stessa funzione si può ottenere con celle diverse**: il riporto con 3 NAND2 + 1 NAND3 (18 MOS), oppure, se la libreria la contiene, con una cella complessa come quella della Lez004 (12 MOS). Sceglie la sintesi, in base ai vincoli.

### Dal floorplan al routing, in figura
> 🧩 Fasi 6–8 della tabella; fonti: [[Lez002-TecnicheDiProgetto.pdf#page=31]], [[Lez002-TecnicheDiProgetto.pdf#page=40]]

![[figura-progetto-floorplan.svg]]
*🧩 Figura mia (`output/grafici/genera_figure_progetto.py`), versione semplificata del chip planning di [[Lez002-TecnicheDiProgetto.pdf#page=31]].*
- *Sul bordo i pad di I/O (fra cui a, b, c, clk, y) e l'anello di alimentazione del core.*
- *Una macro RAM con il suo halo e le righe di celle standard attraversate da una power stripe.*
- *Il riporto registrato occupa un tratto della riga evidenziata.*

![[figura-progetto-riga-e-routing.svg]]
*🧩 Figura mia (`output/grafici/genera_figure_progetto.py`).*
- ***Sopra, il placement:** le 5 istanze affiancate in una riga, larghe in proporzione ai loro transistori. La DFF è la più larga; i binari VDD e GND diventano continui.*
- ***Sotto, il routing con molti livelli di metal:** orizzontali in metal 4 e verticali in metal 3, come in [[Lez002-TecnicheDiProgetto.pdf#page=40]], con le vie (■) nei punti di cambio di livello.*
- *Le net a, b, c, d e clk corrono sopra la riga; n1, n2, n3 e y sotto.*

![[lez002-progetto-p40-routing-piu-livelli.png]]
*La versione delle slide, [[Lez002-TecnicheDiProgetto.pdf#page=40]]: collegamenti A-A e B-B fatti sopra le celle con metal3 verticale e metal4 orizzontale.*

### Lo stesso circuito con le quattro tecniche
> 📄 Fonte: [[Lez001-introduzione.pdf#page=39]], [[Lez001-introduzione.pdf#page=63]]; l'applicazione al circuito è 🧩

| Tecnica | Cosa diventa il riporto registrato | Cosa si personalizza | Fino al prototipo |
|---|---|---|---|
| **FPGA** ([[fpga]]) | 📚 una LUT a 3 ingressi (8 bit di memoria con la tabella di verità 0 0 0 1 0 1 1 1) e il flip-flop dello stesso blocco logico; gli interruttori programmabili portano i segnali ai pin | nessuna maschera: si carica la configurazione nel chip già fatto ([[Lez001-introduzione.pdf#page=41]]) | settimane o pochi mesi ([[Lez001-introduzione.pdf#page=63]]) |
| **Structured ASIC** ([[structured-asic]]) | 4 porte NAND e un flip-flop scelti fra le celle primitive del master wafer, collegati solo dai fili | pochi livelli di metal e le vie ([[Lez001-introduzione.pdf#page=58]]) | 6–9 mesi ([[Lez001-introduzione.pdf#page=63]]) |
| **Celle standard** ([[celle-standard]]) | NAND2_X1 ×3, NAND3_X1, DFF_X1 in una riga, collegate dal router | tutte le maschere | anche 18–24 mesi ([[Lez001-introduzione.pdf#page=63]]) |
| **Full-custom** ([[asic-full-custom]]) | la porta complessa della Lez004, 5 NMOS ($2W_o$) e 5 PMOS ($4W_o$), più l'invertitore, ogni rettangolo disegnato a mano ([[Lez004-Richiami CMOS.pdf#page=32]]) | tutte le maschere, disegnate a mano | il più lungo: «elevato tempo di progetto» ([[Lez001-introduzione.pdf#page=54]]) |

> 📚 Fonte esterna: la LUT (*look-up table*) come elemento base dei blocchi logici delle FPGA a SRAM è descritta in Weste-Harris, *CMOS VLSI Design*, sezione sulle logiche programmabili. Le slide dicono solo che si programmano i «blocchi logici» e le interconnessioni ([[Lez001-introduzione.pdf#page=41]]).


![[figura-progetto-quattro-approcci.svg]]
*🧩 Figura mia (`output/grafici/genera_figure_progetto.py`): il riporto registrato con le quattro tecniche di [[Lez001-introduzione.pdf#page=39]].*
- ***FPGA:** il blocco logico evidenziato contiene una LUT (8 bit di SRAM con la tabella di verità 0 0 0 1 0 1 1 1, letti dal MUX comandato da a, b, c) e un flip-flop (📚 dettaglio da Weste-Harris).*
- ***Structured ASIC:** fra celle prefabbricate tutte uguali se ne collegano 5, solo con i fili.*
- ***Celle standard:** celle di libreria in riga, collegate su metal 3 e 4.*
- ***Full-custom:** la porta complessa del riporto disegnata rettangolo per rettangolo ([[Lez004-Richiami CMOS.pdf#page=32]]).*

![[lez001-intro-p41-fpga-virtex.png]]
*Il die di una FPGA vera, da [[Lez001-introduzione.pdf#page=41]] (Xilinx Virtex-II Pro): il «fabric» di blocchi logici programmabili occupa gran parte del chip.*

![[lez001-intro-p55-intel-4004-custom.png]]
*Un chip full-custom vero, da [[Lez001-introduzione.pdf#page=55]]: l'Intel 4004, con il layout disegnato tutto a mano ([[intel-4004]]).*

**La lettura della LUT** (🧩): con l'indirizzo $abc$ letto come numero binario, la cella $k$ contiene $C_{out}$ della riga $k$ della tabella di verità ([[full-adder]]). Le righe 011, 101, 110, 111 hanno almeno due 1, quindi contengono 1: 0 0 0 1 0 1 1 1.

### I ritorni bottom-up sul nostro circuito
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=15]] – [[Lez002-TecnicheDiProgetto.pdf#page=17]] ([[flussi-top-down-bottom-up]]); esempi 🧩

- **Ritorno al layout** (poco sforzo, poco guadagno): avvicinare U4 a U5 per accorciare la net d.
- **Ritorno al gate** (più sforzo, nuovo layout): usare la cella complessa del riporto al posto delle 4 NAND, oppure stringere i vincoli di sintesi.
- **Ritorno all'RTL** (molto sforzo, molto guadagno): se il riporto fa parte di un addizionatore, cambiare architettura, per esempio lasciare il ripple-carry, il cui ritardo cresce con il numero di bit ([[addizionatore-ripple-carry]]).

### La gerarchia sul nostro circuito
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=18]], [[Lez002-TecnicheDiProgetto.pdf#page=19]] ([[progettazione-gerarchica]]); esempio 🧩

ALU → sommatore → full-adder → cella del riporto → transistori. Ogni livello si progetta e si verifica da solo. Il riporto registrato è una foglia piccola dello stesso albero dell'ALU di p.19.

> 🎯 Esame: saper raccontare il flusso su un esempio piccolo (cosa entra e cosa esce da ogni fase); distinguere porta, cella e istanza; spiegare con un caso perché il timing va richiuso dopo il routing; dire come lo stesso circuito si realizzerebbe con FPGA, structured ASIC, celle standard e full-custom.

## Perché importa

Le slide della Lez002 descrivono le fasi una per una; l'esempio mostra **cosa passa da una fase all'altra**. Collega la Lez002 con il resto del corso: il riporto e il suo dimensionamento sono della Lez004, il ritardo in funzione del carico della Lez004–Lez005, il registro della Lez006.

## Connessioni

- [[livelli-di-astrazione]]: le fasi 1–4 sono i livelli specifiche, comportamentale, RTL, gate.
- [[flusso-di-progetto-semicustom]]: front-end (fasi 1–5) e back-end (fasi 6–10).
- [[celle-standard]]: NAND3 della p.34 e tabella dei ritardi usate nella derivazione.
- [[wireload-model]]: stima della net a e della net d.
- [[floorplanning]], [[piazzamento-celle-standard]], [[channel-routing-left-edge]], [[maze-routing]]: le fasi del back-end.
- [[full-adder]]: da dove viene la funzione del riporto e la porta complessa da 12 MOS.
- [[tecniche-di-implementazione]]: il confronto delle quattro tecniche.
- [[parametri-di-timing-flip-flop]]: il periodo deve coprire anche il setup di U5.

## Fonti

- [[tecniche-di-progetto-vlsi]], [[introduzione-al-corso]]
- [[Lez002-TecnicheDiProgetto.pdf#page=4]] – [[Lez002-TecnicheDiProgetto.pdf#page=9]], [[Lez002-TecnicheDiProgetto.pdf#page=15]] – [[Lez002-TecnicheDiProgetto.pdf#page=34]], [[Lez002-TecnicheDiProgetto.pdf#page=40]], [[Lez002-TecnicheDiProgetto.pdf#page=44]]
- [[Lez001-introduzione.pdf#page=39]], [[Lez001-introduzione.pdf#page=41]], [[Lez001-introduzione.pdf#page=54]], [[Lez001-introduzione.pdf#page=57]], [[Lez001-introduzione.pdf#page=58]], [[Lez001-introduzione.pdf#page=63]]
- [[Lez004-Richiami CMOS.pdf#page=14]], [[Lez004-Richiami CMOS.pdf#page=30]], [[Lez004-Richiami CMOS.pdf#page=32]]

_Aggiornato: 2026-10-03 — creazione: esempio guidato della Lez002 su richiesta, con l'animazione «Dal codice al chip»_
_Aggiornato: 2026-10-03 — aggiunte figure (porte, celle, RTL, netlist, back-end) da `output/grafici/genera_figure_progetto.py`_
_Aggiornato: 2026-10-06 — collegamenti alla Lez007 (Verilog)_
_Aggiornato: 2026-10-07 — corretto il carattere | nel codice delle tabelle_
