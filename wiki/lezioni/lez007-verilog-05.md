---
tipo: lezione
file_raw: "Lez007_Verilog05.pdf"
lezione: 11
pagine: "1-38"
---

# Lezione 11 — Verilog (parte 5): macchine a stati finiti

> PDF: [[Lez007_Verilog05.pdf]]. Le slide non sono numerate: i numeri sono le pagine del PDF. Le pp. 3, 9 e 38 sono pagine di appunti a mano; altre annotazioni a mano sono sulle slide (✍️, da verificare).

La lezione tratta le **macchine a stati finiti** (FSM, *Finite State Machines*):
- che cosa sono, i due tipi (**Moore** e **Mealy**) e come si rappresentano (grafo e tabella delle transizioni);
- come si realizzano in hardware: registri di stato più due funzioni combinatorie, F e G;
- come si **codificano gli stati** (binaria, one-hot, Gray, …);
- come si descrivono in **Verilog**, con tre o due blocchi procedurali, su due esempi completi;
- gli ingressi vettoriali e la **tolleranza ai guasti**.

---

## 1. Che cos'è una FSM (pp. 2–3)

Una FSM è un sistema **dinamico, discreto e invariante**:
- **dinamico:** il sistema ha uno **stato**, definito in modo univoco da un insieme di **variabili di stato**. Lo stato cambia in funzione degli **ingressi** e dello **stato attuale**;
- **discreto:** ingressi e variabili di stato sono **numeri discreti**;
- **invariante:** a parità di stato iniziale e di ingressi, lo stato **evolve sempre allo stesso modo**.

Una FSM ha un numero **finito** di ingressi, di uscite e di stati possibili.

✍️ Appunti di p.3:
- lo **schema di una macchina a stati finiti** è una **logica combinatoria** con un **registro** in retroazione: l'uscita del registro torna all'ingresso della logica;
- una FSM «consiste in un circuito che fa da **controllo** oppure **prende delle decisioni**»;
- esempio: un datapath con due registri, un moltiplicatore, un sommatore e un multiplexer che sceglie quale risultato va nel registro d'uscita. Il segnale che comanda il multiplexer è la «**decisione di controllo**», ed è la FSM a produrla.

![[lez007e-verilog-p3-appunti-schema-fsm.png]]
*Appunti p.3: lo schema della FSM e il datapath con la decisione di controllo.*

---

## 2. Moore e Mealy, grafo e tabella (pp. 4–7)

### Considerazioni (p.4)
- Per definizione **qualunque circuito digitale è una FSM**: ha un numero finito di stati, di ingressi e di uscite.
- La teoria delle FSM aiuta a progettare in modo efficiente i circuiti che realizzano **algoritmi** e **protocolli**.
- Ci sono due tipi di FSM:
  - **Mealy:** le uscite dipendono dallo **stato attuale e dagli ingressi**;
  - **Moore:** le uscite dipendono **solo dallo stato**.
- Una FSM si descrive con un **grafo** oppure con una **tabella delle transizioni**.

✍️ Appunti: le due macchine sono «**equivalenti tra loro**», ma «dal punto di vista circuitale ci sono differenze»: **prestazioni** e **affidabilità** (sezione 3).

### Il grafo (p.5)
- I **nodi** rappresentano gli **stati**: cerchi («bolle») con il nome dello stato.
- Gli **archi** rappresentano le **transizioni** possibili da uno stato all'altro, e hanno un **verso**.
- Ogni arco è etichettato con gli **ingressi** che fanno scattare la transizione.
- Le **uscite** si scrivono **dentro i nodi** in una macchina di **Moore**, **sugli archi** in una macchina di **Mealy**.

✍️ Appunto sulla Mealy: «sono le transizioni a determinare le uscite».

### La tabella delle transizioni (p.6)
- Ogni **riga** corrisponde a un **ingresso** possibile, ogni **colonna** a uno **stato** possibile.
- Per ogni coppia (stato presente, ingresso) la tabella dà lo **stato successivo**.
- Le **uscite** si scrivono **insieme allo stato futuro** (Mealy) oppure **accanto allo stato presente**, nell'intestazione della colonna (Moore).

### Esempio (p.7)
Ingressi possibili I1, I2; uscite possibili U1, U2; stati possibili S1, S2.

**Moore:** l'uscita dipende solo dallo stato, quindi si scrive nello stato.

| Stato / ingresso | S1 / U1 | S2 / U2 |
|---|---|---|
| I1 | S2 | S2 |
| I2 | S1 | S1 |

Con I1 si va in S2, con I2 in S1, qualunque sia lo stato; in S1 l'uscita è U1, in S2 è U2.

**Mealy:** l'uscita dipende anche dall'ingresso, quindi si scrive sulla transizione.

| Stato / ingresso | S1 | S2 |
|---|---|---|
| I1 | S2 / U1 | S2 / U2 |
| I2 | S1 / U2 | S1 / U1 |

Per esempio, da S1 con I1 si va in S2 e intanto l'uscita è U1; da S2 con I2 si va in S1 con uscita U1.

![[lez007e-verilog-p7-esempi-moore-mealy.png]]
*p.7: i grafi e le tabelle delle due macchine. In alto Moore (uscita nei nodi), in basso Mealy (uscita sugli archi).*

---

## 3. Moore contro Mealy (pp. 8–9)

- Ogni sistema a stati finiti si può descrivere **sia come macchina di Moore sia come macchina di Mealy**:
  - le due rappresentazioni sono **equivalenti come funzionalità**;
  - **non** sono equivalenti come **prestazioni**.
- In un circuito digitale lo stato è definito dai suoi **flip-flop**.
- **La Mealy richiede meno stati:**
  - quindi meno memoria;
  - e **minore latenza**: l'uscita reagisce all'ingresso nello stesso ciclo, senza aspettare di entrare in un nuovo stato.
- **Gli ingressi di un circuito sono meno stabili degli stati dei flip-flop**, quindi la Mealy può dare uscite con più **glitch**: l'uscita segue direttamente l'ingresso, anche le sue variazioni spurie.

✍️ Appunti di p.8:
- la Mealy richiede **meno stati** per realizzare la stessa funzionalità della Moore;
- quindi **meno registri**. I registri dissipano potenza e sono il carico del segnale di clock;
- **minore latenza**, meno transizioni;
- però le Mealy **sono meno robuste**.

✍️ Appunti di p.9: Mealy contro Moore: **meno robuste**, per il **glitching**, cioè un «valore non stabile» sull'uscita.

![[lez007e-verilog-p8-moore-vs-mealy.png]]
*p.8: Moore contro Mealy, con le annotazioni.*

---

## 4. La realizzazione in hardware (pp. 10–14)

### Registri più logica combinatoria (pp. 10–12)
Una FSM è un **circuito sequenziale** fatto di:
- una **memoria per lo stato**: i registri;
- un **circuito combinatorio**, alimentato dagli **ingressi** e dallo **stato**, che calcola lo **stato successivo** e le **uscite**.

La memoria è **finita**, perché gli stati sono finiti. La macchina è **sincrona**: è il **clock** a far aggiornare lo stato.

La parte combinatoria realizza **due funzioni**:
- **F**, lo stato successivo: **F(ingressi, stato attuale)**;
- **G**, le uscite:
  - **G(ingressi, stato attuale)** nella Mealy;
  - **G(stato attuale)** nella Moore.

![[lez007e-verilog-p12-implementazione.png]]
*p.12: Mealy (in alto) e Moore (in basso). In entrambe la logica F calcola lo stato successivo, la memoria lo campiona sul clock, la logica G calcola le uscite. Nella Mealy l'ingresso arriva anche a G, attraverso il filo in alto.*

**Entrambe sono macchine sequenziali**: tutte e due hanno il registro di stato, e lo stato cambia solo sul fronte di clock. La differenza sta in **cosa arriva alla logica G**:
- **Mealy:** a G arrivano lo stato **e l'ingresso**, attraverso il filo in alto che salta F e la memoria. Esiste quindi un cammino **solo combinatorio** dall'ingresso all'uscita: se l'ingresso cambia, l'uscita cambia subito, senza aspettare il clock;
- **Moore:** a G arriva **solo lo stato**. Fra ingresso e uscita c'è sempre il registro: l'uscita può cambiare solo dopo un fronte di clock.

✍️ Gli appunti scrivono «macchina combinatoria» accanto alla Mealy e «macchina sequenziale» accanto alla Moore. Va letto in questo senso: nella Mealy l'**uscita** ha anche una dipendenza combinatoria dall'ingresso, mentre nella Moore è legata solo allo stato. La Mealy come macchina resta sequenziale.

### Il problema della Mealy (p.13)
Se una macchina di Mealy ne alimenta un'altra, i segnali di ingresso e uscita possono formare un **anello asincrono**, detto anche **anello combinatorio**. Tutto il circuito diventa asincrono: i segnali **non raggiungono mai uno stato stazionario**.

Nella figura:
- l'uscita **Req** della macchina A entra in B;
- l'uscita **Ack** di B torna in A.

In tutte e due le macchine l'uscita dipende **combinatoriamente** dall'ingresso. Il percorso Req → logica G di B → Ack → logica G di A → Req è quindi fatto **solo di logica combinatoria**, senza nessun registro a interromperlo: un anello che può oscillare.

![[lez007e-verilog-p13-problema-mealy.png]]
*p.13: le due macchine di Mealy collegate; i tratteggi rosso e verde mostrano l'anello combinatorio.*

### Mealy con uscite sincrone (p.14)
Rimedio: si mette un **registro sulle uscite** (*output pipeline*), dopo la logica G.
- Le uscite diventano **sincrone**, e quindi **robuste**, con meno glitch.
- In questo modo si ottiene una versione di **Moore non ottimizzata** di una macchina di Mealy già progettata: l'uscita ora dipende da un registro, ma la macchina non è stata riprogettata con gli stati di Moore.

![[lez007e-verilog-p14-uscite-sincrone.png]]
*p.14: la Mealy con il registro sulle uscite.*

---

## 5. La codifica degli stati (pp. 15–17)

- Ogni stato si codifica con una **parola binaria**, quella memorizzata nei registri.
- Le codifiche possibili sono **infinite**.
- Codifiche diverse permettono di **ridurre la potenza dissipata**.

✍️ Appunti di p.15: per dissipare meno servono **meno bit possibili** e **meno transizioni possibili** (meno bit che commutano).

| Codifica | Come funziona |
|---|---|
| **Binaria** | si usa il **minimo numero di bit** per rappresentare tutti gli stati: con S stati servono ⌈log₂ S⌉ bit |
| **One-hot** | si usano **tanti flip-flop quanti sono gli stati**. Ogni stato è una parola con **un solo bit a 1** |
| **Zero-one-hot** | come la one-hot, ma anche la parola **tutta a zero** è un codice valido |
| **Gray** | si cerca di **ridurre il numero di bit diversi** fra due stati collegati nel grafo: la transizione richiede **meno potenza** |
| **Output coding** | nelle macchine di **Moore**, ogni stato si codifica con la **sua uscita**: non serve realizzare la funzione G |

✍️ Appunti di p.16:
- **one-hot:** «nella transizione di stato ho solo l'inversione di 2 bit», quindi le singole transizioni sono piccole. Infatti si spegne il bit del vecchio stato e si accende quello del nuovo;
- **Gray:** «concettualmente è la più vantaggiosa, ma difficile da implementare».

![[lez007e-verilog-p16-codifiche.png]]
*p.16: le codifiche, con le annotazioni.*

### Esempio di codifica Gray (p.17)
Il grafo ha quattro stati in fila, S1 → S2 → S3 → S4 → S1 con l'ingresso I1; con I2 da S2, S3 e S4 si torna a S1.

| Stato | Codice |
|---|---|
| S1 | 00 |
| S2 | 01 |
| S3 | 11 |
| S4 | 10 |

Lungo il percorso con I1 (00 → 01 → 11 → 10 → 00) **ogni transizione cambia un solo bit**. I ritorni con I2 da S2 (01) e da S4 (10) cambiano un bit; solo quello da S3 (11) ne cambia due.

![[lez007e-verilog-p17-gray.png]]
*p.17: il grafo e la codifica Gray.*

---

## 6. La FSM in Verilog (pp. 18–22)

### Regole generali (p.18)
- I **codici degli stati** si definiscono con dei **parametri**.
- Si usano **blocchi procedurali** sia per i **registri** sia per le due funzioni **F** e **G**.
- Si possono usare **tre** o **due** blocchi procedurali.

### La codifica degli stati (p.19)
```verilog
parameter [n-1:0]
  <name state 1> = n'b<cod state 1>,
  <name state 2> = n'b<cod state 2>,
  ...
  <name state S> = n'b<cod state S>;
```
Con i parametri il codice usa i **nomi** degli stati (S0, S1, …) invece dei numeri, e per cambiare codifica basta cambiare i parametri.

### Descrizione con 3 blocchi (p.20)
1. un blocco per i **registri di stato**: ingressi **clock** e **reset asincrono**;
2. un blocco per lo **stato successivo**, la funzione **F**: ingressi **stato attuale** e **ingressi** della FSM;
3. un blocco per le **uscite**, la funzione **G**: ingressi **stato attuale**, più gli **ingressi** solo nella Mealy.

### Descrizione con 2 blocchi (p.21)
1. un blocco descrive **insieme** la memoria e il calcolo dello stato successivo (F): ingressi **clock** e **reset asincrono**;
2. un blocco descrive le **uscite** (G): ingressi **stato attuale**, più gli **ingressi** solo nella Mealy.

### Dentro i blocchi (p.22)
- **`case` annidati** per selezionare lo stato attuale: **elencare sempre tutti i casi possibili!**
- **`if-else`**, solo per migliorare la leggibilità: **elencare sempre tutti i casi possibili!**
- **Assegnamenti di valore** alle variabili: lo stato e le uscite.

Elencare tutti i casi è la regola della [[lez007-verilog-03|Lezione 9]]: un blocco combinatorio deve assegnare le uscite per **ogni** valore degli ingressi, altrimenti la sintesi inserisce una memoria.

---

## 7. Esempio 1: riconoscitore di sequenza, Moore (pp. 23–28)

### Le specifiche (p.23)
- Ingresso a **1 bit** (din), uscita a **1 bit** (dout).
- L'uscita vale **1 quando si ricevono 5 uni consecutivi**.
- Se si ricevono **meno di 4 uni** consecutivi e poi uno **0**, la FSM torna nello **stato iniziale**.
- Se si ricevono **4 uni** consecutivi e poi uno **0**, lo stato diventa quello corrispondente a **3 uni** ricevuti.
- Si usa una **macchina di Moore** con **codifica binaria**.

### La tabella delle transizioni (p.24)
Lo stato Sk significa «ho ricevuto k uni consecutivi». L'uscita è 1 solo in S5.

| Ingresso \ Stato / uscita | S0 / 0 | S1 / 0 | S2 / 0 | S3 / 0 | S4 / 0 | S5 / 1 |
| ------------------------- | ------ | ------ | ------ | ------ | ------ | ------ |
| **0**                     | S0     | S0     | S0     | S0     | **S3** | S0     |
| **1**                     | S1     | S2     | S3     | S4     | S5     | S0     |

- Con un 1 si sale di uno stato; con uno 0 si torna a S0.
- L'eccezione è **S4 con 0**, che va in **S3**, come chiedono le specifiche.
- Da S5 si torna in ogni caso a S0.
- **6 stati, quindi 3 bit** (2³ = 8 ≥ 6).

✍️ Appunto: «vedi dove va il cerchietto».

![[lez007e-verilog-p24-es1-tabella.png]]
*p.24: la tabella delle transizioni.*

### Codifica degli stati e blocco dei registri (p.25)
```verilog
module FSM_moore (clk, reset, din, dout);
input clk, reset, din;
output dout;
wire clk, reset, din;
reg dout;

reg [2:0] ac_state, nx_state;     // declare present and next state

parameter [2:0]                   // Binary state coding
  S0=3'b000, S1=3'b001, S2=3'b010, S3=3'b011, S4=3'b100, S5=3'b101;

always @(posedge reset or posedge clk)   // state register
begin
  if (reset)
    ac_state <= S0;
  else
    ac_state <= nx_state;
end
```
- `ac_state` è lo **stato attuale**, `nx_state` lo **stato successivo**: entrambi a 3 bit.
- Il blocco è il **registro di stato**, con il modello della Lezione 9: reset asincrono a S0, altrimenti sul fronte di clock lo stato attuale prende lo stato successivo.

✍️ Appunto: «capisci perché sono reg». `dout`, `ac_state` e `nx_state` sono `reg` perché sono **assegnati dentro blocchi `always`**. Questo vale anche per `nx_state` e `dout`, che in hardware sono **logica combinatoria**: `reg` non vuol dire flip-flop.

### Blocco dello stato successivo (p.26)
```verilog
always @(ac_state, din)           // Moore logic for next state
begin
  case (ac_state)
    S0: nx_state <= (din) ? S1 : S0;
    S1: nx_state <= (din) ? S2 : S0;
    S2: nx_state <= (din) ? S3 : S0;
    S3: nx_state <= (din) ? S4 : S0;
    S4: nx_state <= (din) ? S5 : S3;
    S5: nx_state <= (din) ? S0 : S0;
    default: nx_state <= 3'bxxx;
  endcase
end
```
- È la **funzione F**: un blocco **combinatorio**, sensibile a **tutti** i suoi ingressi (stato attuale e din).
- Ogni riga del case è una **colonna della tabella**: per esempio `S4: (din) ? S5 : S3` significa «da S4, con 1 vai in S5, con 0 vai in S3».
- Il **`default`** copre i codici 110 e 111, che non corrispondono a nessuno stato. Assegna **x**, cioè «non importa»: il sintetizzatore può scegliere il valore che semplifica il circuito.

✍️ Appunto sul default: «**altrimenti non è combinatorio**». Senza default, nei codici non elencati nx_state non verrebbe assegnato, e la sintesi inserirebbe una memoria.

### Blocco delle uscite (p.27)
```verilog
always @(ac_state)                // Moore logic for output
begin
  case (ac_state)
    S0: dout <= 1'b0;
    S1: dout <= 1'b0;
    S2: dout <= 1'b0;
    S3: dout <= 1'b0;
    S4: dout <= 1'b0;
    S5: dout <= 1'b1;
    default: dout <= 1'bx;
  endcase
end
endmodule
```
È la **funzione G** di una Moore: dipende **solo dallo stato**, e infatti nella lista degli eventi c'è solo `ac_state`. L'uscita vale 1 solo in S5.

### Con 2 blocchi (p.28)
Il blocco dei registri e quello dello stato successivo si possono **unire**:
```verilog
reg [2:0] ac_state;               // declare present state

parameter [2:0]                   // Binary state coding
  S0=3'b000, S1=3'b001, S2=3'b010, S3=3'b011, S4=3'b100, S5=3'b101;

always @(posedge reset or posedge clk)   // state register and logic for next state
begin
  if (reset)
    ac_state <= S0;
  else
    case (ac_state)
      S0: ac_state <= (din) ? S1 : S0;
      S1: ac_state <= (din) ? S2 : S0;
      S2: ac_state <= (din) ? S3 : S0;
      S3: ac_state <= (din) ? S4 : S0;
      S4: ac_state <= (din) ? S5 : S3;
      S5: ac_state <= (din) ? S0 : S0;
      default: ac_state <= 3'bxxx;
    endcase
end
```
- Non serve più `nx_state`: il case calcola lo stato successivo e lo assegna **direttamente** al registro, sul fronte di clock.
- Il blocco delle uscite resta quello di p.27.

---

## 8. Esempio 2: lo stesso con una macchina di Mealy (pp. 29–32)

### Tabella e codifica Gray (p.29)

| Ingresso \ Stato | S0 | S1 | S2 | S3 | S4 |
|---|---|---|---|---|---|
| **0** | S0 / 0 | S0 / 0 | S0 / 0 | S2 / 0 | S0 / 0 |
| **1** | S1 / 0 | S2 / 0 | S3 / 0 | S4 / 0 | **S0 / 1** |

| Stato | Codice Gray |
|---|---|
| S0 | 000 |
| S1 | 001 |
| S2 | 011 |
| S3 | 010 |
| S4 | 110 |

- La Mealy usa **5 stati** invece di 6: l'uscita 1 si produce **sulla transizione** da S4 con ingresso 1, quindi non serve uno stato S5. È il vantaggio di p.8: meno stati e minore latenza.
- La codifica è **Gray** lungo la sequenza S0 → S1 → S2 → S3 → S4: ogni passo cambia un solo bit (000 → 001 → 011 → 010 → 110).

> ⚠️ Con lo 0 la slide manda **S3 in S2** e **S4 in S0**. Secondo le specifiche dell'esempio 1 («4 uni seguiti da 0 → stato di 3 uni»), con k uni per lo stato Sk ci si aspetterebbe **S3 → S0** e **S4 → S3**. La tabella e il codice di p.31 sono coerenti fra loro, ma non con l'esempio 1.

![[lez007e-verilog-p29-es2-tabella-gray.png]]
*p.29: la tabella della Mealy e la codifica Gray.*

### Codifica degli stati (p.30)
```verilog
module FSM_mealy (clk, reset, din, dout);
input clk, reset, din;
output dout;

wire clk, reset, din;
reg dout;

reg [2:0] ac_state;               // declare present state

parameter [2:0]                   // Gray state coding
  S0=3'b000, S1=3'b001, S2=3'b011, S3=3'b010, S4=3'b110;
```

### Con 2 blocchi (pp. 31–32)
```verilog
always @(posedge reset or posedge clk)   // state register and logic for next state
begin
  if (reset)
    ac_state <= S0;
  else
    case (ac_state)
      S0: ac_state <= (din) ? S1 : S0;
      S1: ac_state <= (din) ? S2 : S0;
      S2: ac_state <= (din) ? S3 : S0;
      S3: ac_state <= (din) ? S4 : S2;
      S4: ac_state <= (din) ? S0 : S0;
      default: ac_state <= 3'bxxx;
    endcase
end

always @(ac_state, din)           // Comb. Mealy logic
begin
  case (ac_state)
    S0, S1, S2, S3: dout <= 1'b0;
    S4: dout <= (din) ? 1'b1 : 1'b0;
    default: dout <= 1'bx;
  endcase
end
endmodule
```
- Il primo blocco è uguale a quello della Moore, con 5 stati e i codici Gray.
- Il blocco delle uscite è la funzione **G di Mealy**: nella lista degli eventi c'è **anche `din`**, perché l'uscita dipende dall'ingresso. In S4 l'uscita **è** l'ingresso: va a 1 appena arriva il quinto 1, nello stesso ciclo.
- `S0, S1, S2, S3:` è una value list con più valori in OR (Lezione 9): in tutti questi stati l'uscita è 0.

---

## 9. FSM con ingressi vettoriali (pp. 33–35)

- Gli esempi precedenti hanno un ingresso da 1 bit.
- Con **ingressi vettoriali** la struttura del file Verilog **resta la stessa**: per scegliere fra i possibili valori dell'ingresso si usa un **`case` annidato**.

```verilog
case (ac_state)
  S0: begin
        case (din)
          3'b000 : ac_state <= S2;
          ...
          3'b111 : ac_state <= S0;
          default: ac_state <= S0;
        endcase
      end
  S1: begin
        case (din)
          3'b000 : ac_state <= S3;
          ...
          3'b111 : ac_state <= S1;
          default: ac_state <= S0;
        endcase
      end
  ...
  default: ac_state <= 3'bxxx;
endcase
```
Il case esterno sceglie lo **stato**, quello interno l'**ingresso**: è la tabella delle transizioni letta colonna per colonna.

**Con if-else per la leggibilità (p.35):** quando in uno stato contano solo pochi bit dell'ingresso, si può usare l'operatore condizionale o un if-else invece di elencare tutti i valori.
```verilog
case (ac_state)
  S0: begin
        case ({write, read, error})
          3'b000 : ac_state <= S2;
          3'b001 : ac_state <= S3;
          ...
          3'b111 : ac_state <= S2;
          default: ac_state <= S0;
        endcase
      end
  S1: ac_state <= (read) ? S4 : S0;
  S2: begin
        if (write == 1'b1 & error == 1'b0)
          ac_state <= S5;
        else
          ac_state <= S3;
      end
  S3: ac_state <= ({write, read, error} == 3'b011) ? S2 : S0;
  default: ac_state <= 3'bxxx;
endcase
```
- L'ingresso è la **concatenazione** di tre segnali, `{write, read, error}`.
- In S1 conta solo `read`, in S2 solo `write` ed `error`: basta un `?:` o un if-else, purché **tutti i casi** abbiano uno stato successivo.

> ⚠️ Nella slide c'è `case {write,read,error}` senza le parentesi tonde e `ac state` senza il trattino basso: la sintassi corretta è `case ({write, read, error})` e `ac_state`.

---

## 10. Tolleranza ai guasti (pp. 36–37)

### Gli stati non validi (p.36)
- La codifica può lasciare dei **codici non validi**. Negli esempi precedenti c'erano **6 stati su 3 bit**, quindi **2 codici non validi** (110 e 111). Nell'esempio 2, con 5 stati, i codici non validi sono 3.
- Anche questi codici vanno **elencati** nella descrizione Verilog: stato futuro e uscite devono essere definiti **per ogni stato possibile**.
- Negli esempi lo si è fatto con il «non importa»: `default: ac_state <= 3'bxxx;`.

### Usare gli stati non validi per recuperare un guasto (p.37)
- Un **guasto** può portare la FSM in uno stato non valido: un picco o un calo dell'alimentazione, una radiazione, il *crosstalk* fra fili vicini, ecc.
- Se il default è x, da uno stato non valido la macchina potrebbe non uscire più.
- Si può allora usare lo stato non valido come **condizione di guasto**, e **riportare la macchina a uno stato noto**:

```verilog
always @(posedge clk)             // state register and logic for next state
begin
  if (reset)
    ac_state <= idle;             // il reset porta allo stato idle, non al codice 0
  else
    case (ac_state)
      idle:        ac_state <= (ready) ? decision : idle;
      ...
      check_write: ac_state <= (write_OK) ? idle : write;
      default:     ac_state <= idle;    // stati non definiti o non ammessi:
                                        // si torna nello stato idle
    endcase
end
```
- Il `default` non è più «non importa», ma **idle**: da qualunque codice non valido, al fronte successivo la macchina torna in idle.
- Il reset porta allo **stato idle**, che non è necessariamente il codice 000.

> ⚠️ Nella slide alcuni nomi hanno spazi (`ac _state`, `check write`, `write OK`): sono pseudo-codice. In Verilog servono nomi senza spazi, come `check_write` e `write_OK`.

![[lez007e-verilog-p37-fault-tolerance.png]]
*p.37: il default che riporta in idle.*

---

## 11. Esercizio dagli appunti: FSM di controllo di una catena audio (p.38)

✍️ La p.38 contiene un esercizio scritto a lezione, segnato come «**da fare per domani**». Il testo completo non c'è: quello che segue è ricostruito dal disegno.

**Il datapath:**
- un segnale entra in un blocco **GAIN** (amplificazione), che si può **saltare** con un multiplexer comandato da **SG**. GAIN ha un'abilitazione **ENG** e un ingresso **G** a 1 bit: «guadagno basso o alto»;
- il segnale passa poi in un blocco **AMP**, che misura la **media dell'ampiezza** e produce **A** a 1 bit: «1 → amplifica»;
- poi un blocco di **riduzione del rumore** (**NR**, *Noise Reduction*), con abilitazione ENG, che si può saltare con un secondo multiplexer comandato da **SNR**;
- un ultimo blocco produce un'informazione **NR** a 1 bit: «se la NR serve oppure no».

**La FSM** controlla la catena. Le **uscite** sono i comandi dei blocchi (SG, SNR, G, …). Per gli **ingressi** gli appunti scrivono «A, SNR», ma le frecce rosse sulle etichette degli archi indicano **A** e **NR**: dal disegno sembrano essere la misura A e l'informazione NR.

**Come scegliere gli stati:** negli appunti «**non esiste una tecnica** per definire gli stati da usare». «Spesso funziona: **valutare i casi delle uscite e associarli ad uno stato**». Gli stati disegnati sono:
- **SPASSIVO:** «tutto disattivato»;
- **SNRONLY:** solo la riduzione del rumore;
- **SGAINONLY_G0** e **SGAINONLY_G1:** solo il guadagno, basso o alto;
- **SALL_G0** e **SALL_G1:** guadagno e riduzione del rumore insieme, con guadagno basso o alto.

Gli archi sono etichettati con coppie di bit (0/0, 0/1, 1/0, 1/1). Le frecce rosse sulla prima etichetta indicano che il primo bit è **A** e il secondo **NR**: sono i valori degli ingressi che fanno scattare la transizione. I singoli archi del grafo non sono abbastanza leggibili per essere trascritti con certezza.

![[lez007e-verilog-p38-appunti-catena-audio.png]]
*Appunti p.38: la catena GAIN – AMP – NR con i multiplexer di bypass.*

![[lez007e-verilog-p38-appunti-grafo-fsm.png]]
*Appunti p.38: la FSM con i sei stati e gli archi etichettati con A e NR.*

---

## Domande da esame

- Che cos'è una FSM: dinamica, discreta, invariante; numero finito di ingressi, uscite e stati.
- Moore e Mealy: da cosa dipendono le uscite; dove si scrivono le uscite nel grafo e nella tabella.
- Moore contro Mealy: stati, memoria, latenza, glitch.
- Struttura hardware: registro di stato, funzioni F e G.
- Il problema della Mealy (anello combinatorio) e la soluzione con le uscite sincrone.
- Le codifiche degli stati: binaria, one-hot, zero-one-hot, Gray, output coding; perché influenzano la potenza.
- FSM in Verilog: parametri per gli stati, descrizione a 3 e a 2 blocchi, elencare tutti i casi, il default a x.
- Scrivere tabella e codice del riconoscitore di sequenza, in versione Moore e Mealy.
- Ingressi vettoriali con case annidati.
- Stati non validi e tolleranza ai guasti.

_Aggiornato: 2026-10-19 — ingest iniziale_
