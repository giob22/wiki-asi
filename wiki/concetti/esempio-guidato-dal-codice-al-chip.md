---
tipo: concetto
importanza_esame: media
prerequisiti: ["livelli-di-astrazione", "flusso-di-progetto-semicustom", "celle-standard"]
fonti_pdf: ["Lez002-TecnicheDiProgetto.pdf#page=3", "Lez002-TecnicheDiProgetto.pdf#page=23"]
---

# Esempio guidato: dal codice al chip (il riporto registrato)

> 🧩 **Pagina di ripasso mia.** Il circuito, il codice e i nomi delle celle non vengono dalle slide. Serve a vedere su un caso concreto il flusso della Lezione 2.

## Definizione

Il circuito è il **riporto registrato**: a ogni fronte di clock il registro memorizza la maggioranza dei tre ingressi, cioè il riporto del full-adder ([[full-adder]]):
$$y \leftarrow ab + ac + bc$$

**Animazione interattiva:** [Dal codice al chip](https://claude.ai/artifact/Wgj4KiCZDbdPXnM6tgCZjo) (copia in `output/animazione-dal-codice-al-chip.html`). Ha due schede:
- le 10 fasi del flusso;
- lo stesso circuito con le quattro tecniche di implementazione.

## Spiegazione

### Le fasi

| Fase | Nel riporto registrato |
|---|---|
| **Specifiche** | «$y$ = 1 se almeno due fra $a$, $b$, $c$ valgono 1; clock ≥ 500 MHz». Non dice quanto vale $y$ all'accensione: è **incompleta** |
| **Comportamentale** | un programma C che restituisce `a+b+c >= 2`, provato sugli 8 vettori di test |
| **RTL** | <code>always @(posedge clk) y &lt;= (a &amp; b) &#124; (a &amp; c) &#124; (b &amp; c);</code> |
| **Sintesi** | 3 NAND2 (U1, U2, U3), 1 NAND3 (U4), 1 flip-flop D (U5) |
| **Floorplan e placement** | le 5 celle in una riga di celle standard |
| **Routing** | i fili in metal3 (verticali) e metal4 (orizzontali), sopra le celle |
| **Chiusura del timing** | se il filo fra U4 e U5 è più lungo del previsto, si allarga U4 o la si avvicina a U5 |
| **Tape-out** | i rettangoli vanno nelle maschere |

**Netlist:**
```
NAND2_X1 U1 (.A(a),  .B(b),  .Y(n1));
NAND2_X1 U2 (.A(a),  .B(c),  .Y(n2));
NAND2_X1 U3 (.A(b),  .B(c),  .Y(n3));
NAND3_X1 U4 (.A(n1), .B(n2), .C(n3), .Y(d));
DFF_X1   U5 (.D(d),  .CK(clk), .Q(y));
```

![[figura-progetto-livelli-riporto.svg]]
*🧩 Il circuito ai sei livelli di astrazione ([[Lez002-TecnicheDiProgetto.pdf#page=3]]).*

![[figura-progetto-netlist-gate.svg]]
*🧩 Lo schema a porte e la netlist.*

![[figura-progetto-riga-e-routing.svg]]
*🧩 Placement in una riga e routing su metal3 e metal4 ([[Lez002-TecnicheDiProgetto.pdf#page=40]]).*

### Porta, cella, istanza

| Termine | Cos'è | Nell'esempio |
|---|---|---|
| **Porta** | una funzione logica | «NAND a 2 ingressi» |
| **Cella** | il layout pronto di una porta in una dimensione | NAND2_X1 |
| **Istanza** | una copia di una cella nel circuito, con un nome | U1, U2, U3: tre istanze della stessa cella |
| **Net** | un collegamento: l'insieme dei pin da unire | n1 = {U1.Y, U4.A} |
| **Fan-out** | quanti ingressi pilota una net | a: 2; n1: 1 |

Il «gate» del MOS è un'altra cosa: la striscia di polisilicio che comanda un transistore.

![[figura-progetto-porte-logiche.svg]]
*🧩 I simboli delle porte logiche.*

### Le quattro tecniche
> 📄 Fonte delle tecniche: [[Lez001-introduzione.pdf#page=39]]

- **FPGA:** il chip esiste già. Si carica solo la configurazione.
- **Structured ASIC:** si scelgono 4 porte e un flip-flop fra le celle già presenti sul master wafer, e si disegnano solo i fili.
- **Celle standard:** si fabbricano tutte le maschere; il CAD piazza e collega le celle di libreria.
- **Full-custom:** si disegna a mano la porta complessa del riporto ([[Lez004-Richiami CMOS.pdf#page=32]]).

![[figura-progetto-quattro-approcci.svg]]
*🧩 Il riporto registrato con le quattro tecniche.*

## Connessioni

- [[livelli-di-astrazione]], [[flusso-di-progetto-semicustom]], [[celle-standard]], [[tecniche-di-implementazione]], [[full-adder]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta, senza derivazioni_
