---
tipo: concetto
importanza_esame: alta
prerequisiti: ["assegnamento-bloccante-e-non-bloccante"]
fonti_pdf: ["Lez007_Verilog02.pdf#page=26", "Lez007_Verilog02.pdf#page=33", "Lez007_Verilog02.pdf#page=40"]
---

# Il modello di esecuzione di Verilog

## Definizione

> 📄 Fonte: [[Lez007_Verilog02.pdf#page=26]]

Verilog descrive l'esecuzione con 3 oggetti:
- **update event:** cambia un segnale o il tempo di simulazione;
- **evaluation event:** un aggiornamento richiede di **rivalutare un processo**;
- **processo:** moduli, continuous assign, blocchi procedurali. Sono sensibili ai segnali (moduli, `assign`, `always @`) o al tempo (`initial`, `always`).

## Spiegazione

### Le 4 code
> 📄 Fonte: [[Lez007_Verilog02.pdf#page=27]] – [[Lez007_Verilog02.pdf#page=33]]

Gli eventi stanno in **code non ordinate**. Per ogni tempo di simulazione il simulatore ha:

| Coda | Contiene |
|---|---|
| **attivi** | gli eventi in esecuzione |
| **inattivi** | i nuovi eventi generati durante l'esecuzione |
| **non bloccanti** | gli aggiornamenti dei `<=`: il nuovo valore è calcolato, ma la variabile **tiene il vecchio** finché non tocca a questa coda |
| **monitor** | eventi creati da alcune istruzioni, di solito system task (`$monitor`, `$strobe`) |

**Ordine di esecuzione:**
1. si eseguono gli eventi **attivi**; quelli nuovi vanno negli **inattivi**;
2. attivi vuoti → gli inattivi passano negli attivi, e si riparte;
3. attivi e inattivi vuoti → si eseguono i **non bloccanti** (che possono generare nuovi eventi attivi);
4. per ultimi i **monitor**;
5. tutte le code vuote → si passa al **tempo successivo**. Un `#10` crea le code di un altro tempo di simulazione.

![[figura-verilog2-code-eventi.svg]]
*🧩 Figura mia: le 4 code e la traccia del registro a scorrimento con `<=`. I lati destri vengono letti tutti prima degli aggiornamenti, per questo Y riceve il Q1 di prima del fronte.*

### Race condition
> 📄 Fonte: [[Lez007_Verilog02.pdf#page=40]]

```verilog
assign p = q;
initial begin
  q = 1;
  #1;
  q = 0;
  $display(p);    // valore imprevedibile
end
```
`q = 0` e `$display(p)` generano due eventi di valutazione concorrenti: non si sa se `$display` legga p prima o dopo l'aggiornamento di `assign`. 🧩 Rimedio: leggere quando il circuito è stabile, per esempio con `#1` prima della stampa oppure con `$strobe`.

> 🎯 Esame: eventi e processi; le 4 code e il loro ordine; perché `<=` non dipende dall'ordine; race condition.

## Connessioni

- [[assegnamento-bloccante-e-non-bloccante]], [[system-task-verilog]]

## Fonti

- [[verilog-parte-2]]

_Aggiornato: 2026-10-08 — riscritta in forma compatta_
