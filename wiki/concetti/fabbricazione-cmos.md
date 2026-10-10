---
tipo: concetto
importanza_esame: media
prerequisiti: ["sistemi-vlsi"]
fonti_pdf: ["Lez001-introduzione.pdf#page=28", "Lez001-introduzione.pdf#page=31"]
---

# Fabbricazione CMOS: maschere, sezione e layout

## Definizione

> 📄 Fonte: [[Lez001-introduzione.pdf#page=28]]

- Un circuito CMOS si realizza con **numerosi passi fotolitografici**, quindi con **numerose maschere**: dalla maschera della **well** fino a quella dell'**ultimo livello di metal**.
- Il **layout** è la **rappresentazione grafica delle maschere**, ognuna con un colore diverso.
- Nelle tecnologie avanzate le maschere sono **molto costose**, per le tolleranze estremamente spinte ([[costi-dei-circuiti-integrati]]).

## Spiegazione

### Sezione, prospettiva e layout
> 📄 Fonte: [[Lez001-introduzione.pdf#page=29]] – [[Lez001-introduzione.pdf#page=31]]

![[lez001-intro-p29-cmos-sezione.png]]
*Figura di p.29, sezione. Nel substrato P ci sono:*
- *una **well N** con due diffusioni P: il PMOS;*
- *due diffusioni N: l'NMOS.*

*Sopra ci sono i gate e poi i livelli di metal (metal 1, 2, 3), collegati dalle via. «Le tecnologie attuali utilizzano fino a 10 livelli di metal.»*

![[lez001-intro-p30-cmos-prospettiva.png]]
*Figura di p.30: vista in prospettiva, con le linee di metal-1.*

![[lez001-intro-p31-cmos-layout-inverter.png]]
*Figura di p.31: layout di due invertitori, con regioni P (nella N-well) e N, gate in polisilicio, metal 1 e via.*

🧩 Nel layout un transistore è l'**incrocio** fra una striscia di polisilicio (il gate) e una diffusione. Lo spessore della striscia è la $L$, la larghezza della diffusione è la $W$.

### Come si fabbrica (spiegazione aggiuntiva)
> 📚 Fonte esterna: Weste-Harris §1.5. Nelle slide il processo è solo accennato.

Ogni strato del layout corrisponde a un ciclo:
1. deposizione oppure ossidazione;
2. **fotolitografia**: un resist sensibile alla luce viene illuminato **attraverso la maschera**;
3. incisione oppure impiantazione di droganti.

Per un invertitore, nell'ordine:
1. n-well;
2. isolamento fra i transistori;
3. ossido di gate e polisilicio (la maschera più critica: fissa la $L$);
4. impiantazioni n+ e p+ ai lati del gate;
5. contatti;
6. metal e via, livello per livello.

![[schema-fabbricazione-cmos.svg]]
*🧩 Schema qualitativo delle fasi in sezione.*

Animazione interattiva: [Dal wafer all'invertitore CMOS](https://claude.ai/artifact/JZUM6z2uEyyw1aZb7WEZ96) (copia in `output/animazione-fabbricazione-cmos.html`).

> 🎯 Esame: cosa sono le maschere e perché costano; cosa rappresenta il layout; leggere la sezione di p.29 e il layout di p.31.

## Connessioni

- [[costi-dei-circuiti-integrati]], [[livelli-di-astrazione]] (il layout è il livello più basso), [[transistore-mos]], [[pmos]]

## Fonti

- [[introduzione-al-corso]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta_
