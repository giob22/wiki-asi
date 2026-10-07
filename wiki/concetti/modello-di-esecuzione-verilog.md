---
tipo: concetto
importanza_esame: alta
prerequisiti: ["descrizione-procedurale-verilog", "assegnamento-bloccante-e-non-bloccante"]
fonti_pdf: ["Lez007_Verilog02.pdf#page=26", "Lez007_Verilog02.pdf#page=27", "Lez007_Verilog02.pdf#page=28", "Lez007_Verilog02.pdf#page=29", "Lez007_Verilog02.pdf#page=30", "Lez007_Verilog02.pdf#page=31", "Lez007_Verilog02.pdf#page=32", "Lez007_Verilog02.pdf#page=33", "Lez007_Verilog02.pdf#page=40"]
---

# Il modello di esecuzione di Verilog: eventi e code

## Definizione

> 📄 Fonte: [[Lez007_Verilog02.pdf#page=26]]

Per descrivere come viene eseguita la gerarchia, Verilog usa **3 oggetti**:

| Oggetto [[Lez007_Verilog02.pdf#page=26]] | Che cos'è | Esempio (🧩) |
|---|---|---|
| **Update event** (evento di aggiornamento) | **cambia un segnale** o il **tempo di simulazione** | a = 1 diventa a = 0; oppure il tempo passa da 0 a 10 dopo un `#10` |
| **Evaluation event** (evento di valutazione) | un evento di aggiornamento **richiede di rivalutare un processo** | a cambia, quindi va ricalcolato `assign y = a & b;` |
| **Process** (processo) | **moduli**, **continuous assign**, **blocchi procedurali**. Sono sensibili ai **segnali** (moduli, `assign`, `always @`) o al **controllo del tempo** (`initial`, `always`) | `assign y = a & b;` si risveglia quando cambia a o b; `initial #10 ...` si risveglia dopo 10 unità |

## Formule

### Le quattro code
> 📄 Fonte: [[Lez007_Verilog02.pdf#page=27]] – [[Lez007_Verilog02.pdf#page=30]]

Gli eventi sono conservati in **code non ordinate**. Il simulatore gestisce **4 code** e un valore di **«tempo di simulazione»**.

| Coda | Cosa contiene | Esempio (🧩) |
|---|---|---|
| **Active events** [[Lez007_Verilog02.pdf#page=28]] | gli eventi che si stanno **eseguendo** | il risveglio di `always @(posedge clk)` sul fronte |
| **Inactive events** [[Lez007_Verilog02.pdf#page=28]] | i **nuovi eventi** generati mentre si eseguono gli attivi | l'esecuzione di `a = 1;` cambia a, che risveglia `assign y = a & b;`: quel risveglio va qui |
| **Nonblocking events** [[Lez007_Verilog02.pdf#page=29]] | gli **aggiornamenti** prodotti dagli assegnamenti non bloccanti: contengono il **nuovo valore**, ma non vengono eseguiti subito, e la variabile **mantiene il valore precedente** | `q <= d;` con d = 1 deposita «q ← 1»; intanto q vale ancora 0 |
| **Monitor events** [[Lez007_Verilog02.pdf#page=30]] | eventi di aggiornamento o di valutazione creati da **alcune istruzioni**, di solito **system task** | `$monitor(...)` e `$strobe(...)` stampano da qui ([[system-task-verilog]]) |

**Il controllo del tempo** ([[Lez007_Verilog02.pdf#page=31]]): un evento come `#10;` crea un **nuovo insieme di code** con un **tempo di simulazione diverso** (sim time = 10).

### L'ordine di esecuzione
> 📄 Fonte: [[Lez007_Verilog02.pdf#page=28]], [[Lez007_Verilog02.pdf#page=32]], [[Lez007_Verilog02.pdf#page=33]]

1. Gli eventi vengono eseguiti dalla **coda attiva**. Se un'esecuzione genera un nuovo evento, questo va nella **coda inattiva**.
2. Quando la coda **attiva è vuota**, viene **riempita con gli eventi della coda inattiva**, e l'esecuzione riparte.
3. Quando **attiva e inattiva sono entrambe vuote**, si eseguono gli **eventi non bloccanti**.
4. Gli **eventi monitor** sono **gli ultimi** a essere eseguiti.
5. Quando **tutte le code sono vuote**, l'esecuzione passa al **tempo di simulazione successivo**.

🧩 Al punto 3 gli aggiornamenti non bloccanti cambiano dei segnali, quindi possono risvegliare altri processi: quei nuovi eventi finiscono di nuovo nella coda attiva (la freccia di p.33) e il ciclo 1–3 ricomincia **nello stesso istante**.

![[lez007b-verilog-p31-code-tempo.png]]
*Figura di [[Lez007_Verilog02.pdf#page=31]]: per sim time = 0 la coda attiva (verde) alimenta il blocco «Event Execution», che produce eventi nelle code inattiva (rossa), non bloccante (azzurra) e monitor (arancio). Un `#10` crea le stesse code per sim time = 10.*

![[lez007b-verilog-p33-code-nonblocking.png]]
*Figura di [[Lez007_Verilog02.pdf#page=33]]: quando attiva e inattiva sono vuote, gli eventi non bloccanti tornano nella coda attiva (freccia viola).*

![[figura-verilog2-code-eventi.svg]]
*🧩 Figura mia (`output/grafici/genera_figure_verilog2.py`): le 4 code, le regole (a)–(e) e la traccia del registro a scorrimento con `<=` al fronte di clk. Entrambi i lati destri vengono calcolati quando Q1 vale ancora 0, e gli aggiornamenti arrivano tutti insieme alla fine. Per questo Y prende il Q1 di prima del fronte, qualunque sia l'ordine dei due `always`.*

## Derivazioni

### Derivazione — perché <= descrive correttamente il registro a scorrimento
**Fonte:** [[Lez007_Verilog02.pdf#page=25]] («the verilog execution model ensures the correct update operation»)
> 🧩 Passaggi espliciti; prima del fronte I = 1, Q1 = 0, Y = 0

| Passo | Coda | Cosa succede | Q1 | Y |
|---|---|---|---|---|
| 1 | attiva | posedge clk risveglia le due procedure | 0 | 0 |
| 2 | attiva | `Q1 <= I`: legge I = 1, deposita «Q1 ← 1» nei non bloccanti | 0 | 0 |
| 3 | attiva | `Y <= Q1`: legge Q1 = **0**, deposita «Y ← 0» | 0 | 0 |
| 4 | non bloccanti | attiva e inattiva vuote: si applicano gli aggiornamenti | **1** | **0** |

Se i passi 2 e 3 vengono eseguiti nell'ordine opposto, `Y <= Q1` legge comunque Q1 = 0, perché nessun aggiornamento è ancora stato applicato. **Il risultato non dipende dall'ordine.**

Con `=` il passo 2 aggiornerebbe Q1 subito, e il passo 3 leggerebbe 1 o 0 a seconda dell'ordine ([[assegnamento-bloccante-e-non-bloccante]]).

## Spiegazione

### Le race condition
> 📄 Fonte: [[Lez007_Verilog02.pdf#page=40]]

```verilog
assign p = q;
initial
begin
  q = 1;
  #1;
  q = 0;
  $display(p);
end
```

**Le due istruzioni `q = 0` e `$display(p)` generano due eventi di valutazione concorrenti: il valore stampato è imprevedibile.**

🧩 Passo per passo, al tempo 1:
1. `q = 0` aggiorna q e genera la valutazione di `assign p = q`, che finisce nella coda **inattiva**;
2. `$display(p)` viene eseguito **subito**, nella stessa procedura.

A seconda di quando il simulatore valuta l'`assign`, p è ancora 1 (vecchio) o già 0. Lo standard non fissa l'ordine fra eventi della stessa coda, che sono «non ordinate» (p.27).

**Rimedi** (🧩):
- aspettare che il circuito sia stabile prima di leggere: `q = 0; #1; $display(p);` stampa sicuramente 0;
- usare `$strobe(p)`, che legge a fine istante, dopo tutte le code ([[system-task-verilog]]).

> 🎯 Esame: i 3 oggetti del modello; le 4 code e l'ordine in cui vengono svuotate; cosa crea un nuovo tempo di simulazione; perché `<=` è deterministico; cos'è una race condition, con l'esempio di p.40.

## Perché importa

È la «fisica» del simulatore: spiega perché il non bloccante riproduce il comportamento dei registri reali, che campionano tutti sullo stesso fronte ([[latch-e-flip-flop]]), e perché un testbench scritto male può dare risultati che cambiano da un simulatore all'altro.

## Connessioni

- [[assegnamento-bloccante-e-non-bloccante]]: la coda non bloccante.
- [[descrizione-procedurale-verilog]]: processi e controllo del tempo.
- [[system-task-verilog]]: la coda monitor; `$display` contro `$strobe`.
- [[module-items-verilog]]: anche `assign` e istanze sono processi.

## Fonti

- [[verilog-parte-2]]
- [[Lez007_Verilog02.pdf#page=26]] – [[Lez007_Verilog02.pdf#page=33]], [[Lez007_Verilog02.pdf#page=40]]

_Aggiornato: 2026-10-07 — creazione da ingest Lez007_Verilog02.pdf_
