---
tipo: concetto
importanza_esame: alta
prerequisiti: ["costi-dei-circuiti-integrati"]
fonti_pdf: ["Lez001-introduzione.pdf#page=24", "Lez001-introduzione.pdf#page=38", "Lez001-introduzione.pdf#page=39", "Lez001-introduzione.pdf#page=61", "Lez001-introduzione.pdf#page=62", "Lez001-introduzione.pdf#page=63"]
---

# Tecniche di implementazione dei sistemi integrati digitali

## Definizione

> 📄 Fonte: [[Lez001-introduzione.pdf#page=39]]

Un sistema integrato digitale si può realizzare con **approcci diversi**, con caratteristiche diverse di **prestazioni** e **costi**:
- **FPGA** ([[fpga]]);
- **ASIC «strutturati»** (semicustom, [[structured-asic]]);
- **ASIC custom**, che a loro volta si dividono in **cell-based** ([[celle-standard]]) e **full-custom** ([[asic-full-custom]]).

![[lez001-intro-p39-tecniche-implementazione.png]]
*Figura di [[Lez001-introduzione.pdf#page=39]]: albero «tecniche di implementazione dei sistemi digitali» → FPGA, ASIC strutturati, ASIC custom → (cell-based, full-custom). Sotto cinque frecce: da sinistra (FPGA) a destra (full-custom) **aumentano** prestazioni, costi non ricorrenti e tempo di prototipazione; **diminuiscono** (frecce verso sinistra) costi ricorrenti e potenza dissipata. Lo stesso albero è ripreso alle pp. 40, 44, 53, 58 con il ramo trattato evidenziato in rosa.*

## Formule

Il confronto economico si fa con $C_1 = C_F/N + C_V$ ([[costi-dei-circuiti-integrati]]). 🧩 Fra due tecniche *a* (costi fissi bassi) e *b* (costi variabili bassi) il **volume di pareggio** si ha per $C_{1,a} = C_{1,b}$:
$$\frac{C_{F,a}}{N} + C_{V,a} = \frac{C_{F,b}}{N} + C_{V,b}\quad\Longrightarrow\quad N^* = \frac{C_{F,b} - C_{F,a}}{C_{V,a} - C_{V,b}}$$
Per $N < N^*$ conviene *a* (FPGA), per $N > N^*$ conviene *b* (ASIC). Sono le intersezioni (tratteggi verticali) del grafico di p.62.

## Spiegazione

### Le tendenze lungo l'albero
> 📄 Fonte: [[Lez001-introduzione.pdf#page=39]]

| | FPGA | ASIC strutturati | ASIC cell-based | ASIC full-custom |
|---|---|---|---|---|
| Prestazioni | ↓ | | | ↑ |
| Costi non ricorrenti ($C_F$) | ↓ | | | ↑ |
| Tempo di prototipazione | ↓ | | | ↑ |
| Costi ricorrenti ($C_V$) | ↑ | | | ↓ |
| Potenza dissipata | ↑ | | | ↓ |

### Confronto
> 📄 Fonte: [[Lez001-introduzione.pdf#page=61]], [[Lez001-introduzione.pdf#page=62]]

- **FPGA:** minimi costi non ricorrenti e minimi tempi di prototipazione; elevato utilizzo di area, prestazioni ridotte.
- **ASIC custom:** ottimizzazione di area, velocità e potenza; costi non ricorrenti elevati; l'approccio più popolare è il **cell-based**.
- **Le FPGA sono la scelta d'elezione quando i volumi di produzione sono ridotti.**
- **Quando i volumi sono molto elevati è indispensabile passare ad ASIC custom**, che minimizzano i costi ricorrenti.
- **Gli structured ASIC sono una via di mezzo.**
- Un sistema può essere sviluppato inizialmente su **FPGA**, per una prototipazione rapida e a basso costo, e poi passare a uno **structured ASIC** o a un **ASIC cell-based** al crescere del volume. Alcune aziende (Intel, ON Semiconductor, Baysand, …) offrono **servizi automatizzati di conversione da FPGA ad ASIC**.

![[lez001-intro-p62-confronto-costi-volume.png]]
*Figura di [[Lez001-introduzione.pdf#page=62]]: costo in funzione del volume di produzione. Tre rette: FPGA (parte bassa e sale ripida), semi-custom (intermedia), custom ASIC (parte alta e sale lentamente). Due tratteggi verticali segnano gli incroci: a sinistra conviene l'FPGA, al centro il semi-custom, a destra l'ASIC custom.*

> ℹ️ 🧩 Nel grafico di p.62 l'asse verticale è il **costo totale** della produzione ($C_F + N\,C_V$, una retta per tecnica: intercetta $C_F$ e pendenza $C_V$), non il costo per chip $C_1$. Le conclusioni sono le stesse: il grafico per chip, $C_F/N + C_V$, è nella pagina [[costi-dei-circuiti-integrati]].

### Tabella di confronto
> 📄 Fonte: [[Lez001-introduzione.pdf#page=63]]

|               | Standard cell ASIC                                                                                                                             | Structured ASIC                                                                             | FPGA                                                                                                                                                                                            |
| ------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Vantaggi**  | massime prestazioni: complessità fino a $10^9$ transistori, clock nell'ordine dei GHz; minima dissipazione di potenza; minimi costi ricorrenti | costi non ricorrenti relativamente ridotti; dal progetto al prototipo funzionante 6–9 mesi  | minimi costi non ricorrenti; tempo ridotto fino al prototipo (settimane o pochi mesi); possibilità di sistemi anche complessi con le FPGA più avanzate                                          |
| **Svantaggi** | elevati costi ~~ricorrenti~~ **non ricorrenti** (programmi CAD, maschere); elevato *time to market* (anche 18–24 mesi fino al prototipo)       | prestazioni non elevate come gli ASIC standard-cell; anche i costi ricorrenti sono maggiori | prestazioni limitate: milioni di porte equivalenti e clock fra decine e centinaia di MHz; elevata dissipazione; costo unitario elevato (fino a qualche migliaio di $ per le FPGA più complesse) |
| **Commenti**  | —                                                                                                                                              | usati spesso per migliorare le prestazioni di sistemi realizzati su FPGA                    | utilizzate in mercati con basso volume di produzione                                                                                                                                            |

> ⚠️ Refuso in [[Lez001-introduzione.pdf#page=63]]: fra gli svantaggi degli standard cell ASIC la slide scrive «elevati costi **ricorrenti** (programmi CAD, maschere)». CAD e maschere sono costi **non ricorrenti** ([[Lez001-introduzione.pdf#page=27]]), e la stessa tabella dà fra i vantaggi «minimi costi ricorrenti».

![[lez001-intro-p63-confronto-tabella.png]]
*Figura di [[Lez001-introduzione.pdf#page=63]]: la tabella di confronto.*

### Esempio: lo stesso circuito con le quattro tecniche
> 🧩 Esempio mio ([[esempio-guidato-dal-codice-al-chip]]); animazione: [Dal codice al chip](https://claude.ai/artifact/Wgj4KiCZDbdPXnM6tgCZjo), scheda «Quattro approcci» (copia locale `output/animazione-dal-codice-al-chip.html`)

Il circuito è il riporto registrato: $y \leftarrow ab+ac+bc$ a ogni fronte di clock.
- **FPGA:** il chip esiste già. 📚 La maggioranza a 3 ingressi entra in una LUT (8 bit di memoria) e il registro è il flip-flop dello stesso blocco logico. Si carica solo la configurazione.
- **Structured ASIC:** sul master wafer ci sono già porte e flip-flop non collegati. Se ne usano 4 NAND e un flip-flop, e si fabbricano solo i pochi livelli di metal che li collegano.
- **Celle standard:** si fabbricano tutte le maschere. NAND2_X1 ×3, NAND3_X1 e DFF_X1 vengono dalla libreria e il CAD le piazza e le collega.
- **Full-custom:** si disegnano a mano tutti i rettangoli della porta complessa della Lez004, 5 NMOS e 5 PMOS più l'invertitore ([[Lez004-Richiami CMOS.pdf#page=32]]).


![[figura-progetto-quattro-approcci.svg]]
*🧩 Figura mia (`output/grafici/genera_figure_progetto.py`): il riporto registrato con le quattro tecniche di [[Lez001-introduzione.pdf#page=39]].*
- ***FPGA:** il blocco logico evidenziato contiene una LUT (8 bit di SRAM con la tabella di verità 0 0 0 1 0 1 1 1, letti dal MUX comandato da a, b, c) e un flip-flop (📚 dettaglio da Weste-Harris).*
- ***Structured ASIC:** fra celle prefabbricate tutte uguali se ne collegano 5, solo con i fili.*
- ***Celle standard:** celle di libreria in riga, collegate su metal 3 e 4.*
- ***Full-custom:** la porta complessa del riporto disegnata rettangolo per rettangolo ([[Lez004-Richiami CMOS.pdf#page=32]]).*

> 🎯 Esame: classificare le tecniche (FPGA, structured ASIC, ASIC cell-based e full-custom); confrontarle per prestazioni, costi fissi e variabili, tempo di prototipazione, potenza; spiegare con $C_1 = C_F/N + C_V$ perché la scelta dipende dal volume.

## Perché importa

Il corso si concentra sul flusso **cell-based** ([[flusso-di-progetto-semicustom]]), che è la tecnica di progetto digitale prevalente. Tutta la Lez002 descrive come si progetta un ASIC a celle standard.

## Connessioni

- [[fpga]], [[structured-asic]], [[celle-standard]], [[asic-full-custom]]: le singole tecniche.
- [[costi-dei-circuiti-integrati]]: $C_F$, $C_V$, volume.
- [[idm-fabless-e-fonderie]]: chi fabbrica gli ASIC.
- [[system-on-chip-e-ip]]: cosa contiene un ASIC moderno.

## Fonti

- [[introduzione-al-corso]]
- [[Lez001-introduzione.pdf#page=24]], [[Lez001-introduzione.pdf#page=38]], [[Lez001-introduzione.pdf#page=39]], [[Lez001-introduzione.pdf#page=61]], [[Lez001-introduzione.pdf#page=62]], [[Lez001-introduzione.pdf#page=63]]

_Aggiornato: 2026-10-02 — creazione da ingest Lez001-introduzione.pdf_
_Aggiornato: 2026-10-03 — aggiunto esempio concreto (riporto registrato, [[esempio-guidato-dal-codice-al-chip]])_
_Aggiornato: 2026-10-03 — aggiunte figure (porte, celle, RTL, netlist, back-end) da `output/grafici/genera_figure_progetto.py`_
