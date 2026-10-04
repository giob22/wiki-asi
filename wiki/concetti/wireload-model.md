---
tipo: concetto
importanza_esame: media
prerequisiti: ["flusso-di-progetto-semicustom", "capacita-di-carico"]
fonti_pdf: ["Lez002-TecnicheDiProgetto.pdf#page=25", "Lez002-TecnicheDiProgetto.pdf#page=26", "Lez002-TecnicheDiProgetto.pdf#page=27"]
---

# Wireload model

## Definizione

> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=25]]

Per **ridurre la probabilità di dover fare più iterazioni progettuali** ([[flusso-di-progetto-semicustom]]) bisogna stimare l'effetto delle interconnessioni **già in fase di sintesi**. L'approccio più semplice è il **wireload model**.

**Idea:** ipotizzare che la **lunghezza di un'interconnessione**, e quindi i suoi parametri parassiti, sia una **funzione crescente** di:
- il **fan-out** del driver dell'interconnessione;
- l'**area del blocco** a cui l'interconnessione appartiene.

Entrambe le ipotesi sono ragionevoli:
- un'interconnessione che collega l'uscita di una porta agli ingressi di **altre 6 porte** (fan-out = 6) è molto probabilmente **più lunga** di una con fan-out unitario;
- a parità di fan-out, un'interconnessione in un blocco di **200 µm × 200 µm** è molto probabilmente **più lunga** che in un blocco di 20 µm × 20 µm.

## Formule

> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=26]]

La **tabella del wireload** riporta il **carico capacitivo atteso** in funzione del **fan-out** e dell'**area del blocco**. I dati sono ottenuti **euristicamente** da **statistiche** su circuiti già piazzati e collegati.

| Size (mm²) \ Fanout | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 16 |
|---|---|---|---|---|---|---|---|---|---|
| 0.5×0.5 | 0.65 | 0.95 | 1.25 | 1.54 | 1.84 | 2.14 | 2.44 | 2.74 | 5.13 |
| 1×1 | 0.80 | 1.20 | 1.59 | 1.99 | 2.39 | 2.79 | 3.19 | 3.59 | 6.77 |
| 2×2 | 0.96 | 1.48 | 1.99 | 2.51 | 3.02 | 3.54 | 4.05 | 4.57 | 8.68 |
| 3×3 | 1.20 | 1.83 | 2.46 | 3.09 | 3.72 | 4.35 | 4.98 | 5.61 | 10.66 |
| 4×4 | 1.41 | 2.11 | 2.81 | 3.50 | 4.20 | 4.90 | 5.59 | 6.29 | 11.87 |
| 5×5 | 1.51 | 2.24 | 2.97 | 3.70 | 4.43 | 5.16 | 5.89 | 6.62 | 12.47 |
| 6×6 | 1.56 | 2.31 | 3.05 | 3.80 | 4.55 | 5.30 | 6.04 | 6.79 | 12.77 |

> ❓ L'unità delle capacità non è indicata nella slide.

![[lez002-progetto-p26-wireload-tabella.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=26]]: la tabella del wireload.*

## Derivazioni

### La tabella è quasi lineare nel fan-out
> 🧩 Analisi mia dei numeri della tabella

Per il blocco 1×1 mm²: passando da fan-out 1 a 2 la capacità sale di 0.40, poi di 0.39, 0.40, 0.40, 0.40, 0.40, 0.40 (fan-out 2 → 8). Ogni ingresso in più aggiunge circa la stessa quantità:
$$C_{wire}(FO) \approx C_0 + k\,(FO - 1),\qquad\text{1×1: } C_0 = 0.80,\ k \approx 0.40$$
Verifica a fan-out 16: $0.80 + 0.40\cdot15 = 6.80$ contro 6.77 in tabella ✓.
Lo stesso vale per gli altri blocchi, con pendenza crescente con l'area: $k \approx 0.30$ (0.5×0.5), $\approx 0.52$ (2×2), $\approx 0.75$ (6×6).

**Lettura:** un filo che deve raggiungere un ingresso in più è più lungo di un tratto medio, che dipende dalle dimensioni del blocco. Nei blocchi grandi le celle sono più lontane, quindi ogni ramo costa di più.

## Spiegazione

### I limiti
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=27]]

I valori della tabella danno **solo un'indicazione di massima** e possono essere **estremamente imprecisi** per alcune net. Esempio della slide:
- le net **A** e **B** hanno entrambe **fan-out unitario**, quindi il wireload model assegna loro **la stessa capacità parassita**. È un errore considerevole, perché la net B è molto più lunga: **$C_b \gg C_a$**;
- alla net **C**, con **fan-out 4**, viene assegnata una capacità $C_c$ **molto maggiore** di $C_b$, anche se le due interconnessioni hanno **lunghezza confrontabile**.

![[lez002-progetto-p27-wireload-esempio.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=27]]: un blocco ASIC a righe («row-based ASIC flexible block») con le celle logiche. La net A collega due celle vicine (FO = 1, filo corto, $C_a$); la net B collega celle lontane su più righe (FO = 1, filo lungo, $C_b$); la net C ha 4 destinazioni raggruppate (FO = 4, $C_c$).*

🧩 Il wireload model conosce solo **quanti** ingressi ci sono, non **dove** sono. Per questo i CAD moderni lo sostituiscono con la **sintesi fisica**, cioè un piazzamento di tentativo già in sintesi ([[flusso-di-progetto-semicustom]]).

> 🧩 **Esempio concreto** ([[esempio-guidato-dal-codice-al-chip]]). Nel riporto registrato, supponiamo un blocco di 0.5 × 0.5 mm².
> - La **net a** va a U1.A e U2.A (fan-out 2): la tabella dà **0.95**.
> - Le **net n1** (U1 → U4) e **d** (U4 → U5) hanno fan-out 1: la tabella dà **0.65** a entrambe, anche se U4 e U5 finissero lontane.
> - Se dopo il placement la net d risulta lunga, la sua capacità vera è molto maggiore della stima: è il caso della net B di p.27.

> 🎯 Esame: cos'è il wireload model e su quali ipotesi si basa; da dove vengono i dati della tabella; esempio dei suoi limiti (net A, B, C).

## Connessioni

- [[capacita-di-carico]]: la capacità di filo $C_W$ che si vuole stimare.
- [[flusso-di-progetto-semicustom]]: serve per ridurre le iterazioni di chiusura del timing.
- [[cammini-con-diramazioni]]: le capacità dei fili nel calcolo dei ritardi.

## Fonti

- [[tecniche-di-progetto-vlsi]]
- [[Lez002-TecnicheDiProgetto.pdf#page=25]], [[Lez002-TecnicheDiProgetto.pdf#page=26]], [[Lez002-TecnicheDiProgetto.pdf#page=27]]

_Aggiornato: 2026-10-02 — creazione da ingest Lez002-TecnicheDiProgetto.pdf_
_Aggiornato: 2026-10-03 — aggiunto esempio concreto (riporto registrato, [[esempio-guidato-dal-codice-al-chip]])_
