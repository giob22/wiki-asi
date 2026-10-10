---
tipo: concetto
importanza_esame: media
prerequisiti: ["flusso-di-progetto-semicustom"]
fonti_pdf: ["Lez002-TecnicheDiProgetto.pdf#page=25", "Lez002-TecnicheDiProgetto.pdf#page=27"]
---

# Wireload model

## Definizione

> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=25]]

Per ridurre le iterazioni di progetto ([[flusso-di-progetto-semicustom]]) bisogna stimare l'effetto dei fili **già in sintesi**. Il metodo più semplice è il **wireload model**.

**Idea:** la lunghezza di un'interconnessione, e quindi i suoi parassiti, è una **funzione crescente** di:
- il **fan-out** del driver;
- l'**area del blocco** a cui appartiene.

Entrambe le ipotesi sono ragionevoli:
- un filo con fan-out 6 è probabilmente più lungo di uno con fan-out 1;
- a parità di fan-out, un filo in un blocco di 200 µm × 200 µm è probabilmente più lungo che in uno di 20 µm × 20 µm.

## Spiegazione

### La tabella
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=26]]

La tabella dà il **carico capacitivo atteso** in funzione del fan-out e dell'area del blocco. I valori sono ottenuti **euristicamente**, da statistiche su circuiti già piazzati e collegati.

![[lez002-progetto-p26-wireload-tabella.png]]
*Figura di p.26: la tabella del wireload. Righe: dimensione del blocco, da 0.5×0.5 a 6×6 mm². Colonne: fan-out da 1 a 16. L'unità non è indicata.*

### I limiti
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=27]]

I valori sono solo **indicativi** e per alcune net possono essere **molto imprecisi**:
- le net **A** e **B** hanno entrambe fan-out 1, quindi ricevono la **stessa capacità**. È un errore grande, perché B è molto più lunga: $C_b \gg C_a$;
- la net **C** ha fan-out 4, quindi riceve una capacità $C_c$ molto maggiore di $C_b$, anche se le due net hanno **lunghezza confrontabile**.

![[lez002-progetto-p27-wireload-esempio.png]]
*Figura di p.27: un blocco a righe con le net A (corta), B (lunga) e C (fan-out 4).*

> 🎯 Esame: ipotesi del wireload model; da dove vengono i dati; esempio dei limiti (net A, B, C).

## Connessioni

- [[flusso-di-progetto-semicustom]] (la sintesi fisica lo supera), [[capacita-di-carico]]

## Fonti

- [[tecniche-di-progetto-vlsi]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta, senza derivazioni_
