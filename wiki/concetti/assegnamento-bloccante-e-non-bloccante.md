---
tipo: concetto
importanza_esame: alta
prerequisiti: ["descrizione-procedurale-verilog", "latch-e-flip-flop"]
fonti_pdf: ["Lez007_Verilog02.pdf#page=19", "Lez007_Verilog02.pdf#page=25", "Lez007_Verilog02.pdf#page=40"]
---

# Assegnamento bloccante (=) e non bloccante (<=)

## Definizione

> 📄 Fonte: [[Lez007_Verilog02.pdf#page=19]], [[Lez007_Verilog02.pdf#page=20]]

Nelle procedure si usa solo l'**assegnamento di valore**: a sinistra una **variabile**, a destra un'espressione. Gli altri tipi di assegnamento ammessi da Verilog sono cattiva pratica.

| | **Bloccante `=`** | **Non bloccante `<=`** |
|---|---|---|
| Quando cambia la variabile | **subito** | il nuovo valore si calcola subito, l'aggiornamento avviene **dopo** ([[modello-di-esecuzione-verilog]]) |
| Per descrivere circuiti | **non adatto** | **da usare sempre** |

## Spiegazione

### Il registro a scorrimento
> 📄 Fonte: [[Lez007_Verilog02.pdf#page=21]] – [[Lez007_Verilog02.pdf#page=25]]

Il circuito voluto sono due flip-flop in cascata, I → Q1 → Y.

**Con il bloccante:**
```verilog
always @ (posedge clk)
begin
  Q1 = I;      // Q1 aggiornato subito
  Y  = Q1;     // Y prende il Q1 appena aggiornato
end
```
Il primo flip-flop campiona il valore di **prima** del fronte, il secondo quello di **dopo**: Y = Q1, cioè **un solo registro**.

Con due procedure separate va **peggio**:
- le procedure sono concorrenti e il loro ordine di esecuzione è **sconosciuto**;
- il risultato dipende dall'ordine.

L'assegnamento bloccante genera eventi che cambiano lo stato. Per descrivere un circuito sincrono bisogna invece **programmare** la valutazione degli effetti degli eventi.

**Con il non bloccante:**
```verilog
always @ (posedge clk) Q1 <= I;
always @ (posedge clk) Y  <= Q1;
```
I nuovi valori di Q1 e Y vengono **calcolati** ma non aggiornati subito: Y riceve il Q1 di **prima** del fronte, in qualunque ordine. Sono **due registri**.

![[figura-verilog2-shiftreg-bloccante-vs-non.svg]]
*🧩 Figura mia: gli stessi ingressi nelle due versioni. Con `=` Q1 e Y coincidono, con `<=` Y è Q1 ritardato di un ciclo.*

### Buone pratiche
> 📄 Fonte: [[Lez007_Verilog02.pdf#page=40]]

- **Usare sempre il non bloccante per descrivere circuiti.** Il bloccante va bene negli `initial` e nelle procedure non sintetizzabili.
- In simulazione, dare gli ingressi e controllare le uscite **quando il circuito è stabile**.

> ⚠️ L'esempio di p.19 scrive un invertitore come `B = ~A;` (bloccante), mentre p.40 chiede di usare sempre `<=`: nel corso conviene seguire p.40.

> 🎯 Esame: `=` e `<=`; perché il registro a scorrimento con `=` diventa un solo flip-flop; quale usare dove.

## Connessioni

- [[modello-di-esecuzione-verilog]], [[latch-e-flip-flop]], [[flip-flop-master-slave]]

## Fonti

- [[verilog-parte-2]]

_Aggiornato: 2026-10-08 — riscritta in forma compatta_
