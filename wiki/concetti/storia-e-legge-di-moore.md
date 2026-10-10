---
tipo: concetto
importanza_esame: media
prerequisiti: ["sistemi-vlsi"]
fonti_pdf: ["Lez001-introduzione.pdf#page=13", "Lez001-introduzione.pdf#page=23"]
---

# Storia del circuito integrato, legge di Moore e nodi tecnologici

## Definizione

> 📄 Fonte: [[Lez001-introduzione.pdf#page=16]], [[Lez001-introduzione.pdf#page=18]]

- **Legge di Moore** (1965): Gordon Moore, allora a capo della R&D di Fairchild (nel 1969 co-fondatore di Intel), osservò il numero di componenti integrati fra il 1959 e il 1965. Ne dedusse che il numero di dispositivi integrati avrebbe continuato a crescere **in modo esponenziale**.
- **Nodo tecnologico:** la **minima distanza che separa due linee di interconnessione**. È il parametro più usato per descrivere e confrontare le tecnologie.

## Spiegazione

### I primi circuiti integrati
> 📄 Fonte: [[Lez001-introduzione.pdf#page=13]] – [[Lez001-introduzione.pdf#page=15]]

- Gli inventori: Jack Kilby; Andy Grove, Robert Noyce e Gordon Moore (Intel).
- Il circuito di Kilby: un die di semiconduttore con un dispositivo attivo e contatti elettrici.
- Anni '60: logica **bipolare**, per esempio una porta ECL a 3 ingressi di Motorola (1966).

![[lez001-intro-p14-kilby-ic.png]]
*Figura di p.14: il circuito integrato di Kilby.*

### Crescita esponenziale e nodi
> 📄 Fonte: [[Lez001-introduzione.pdf#page=16]] – [[Lez001-introduzione.pdf#page=20]]

- Il circuito integrato nasce nel **1958**. Da allora la produzione mondiale di transistori è più che raddoppiata ogni anno.
- La crescita è dovuta alla **progressiva riduzione delle dimensioni** dei dispositivi.
- In pochi decenni il nodo si è ridotto di **circa tre ordini di grandezza**, da alcuni µm a pochi nm.

![[lez001-intro-p17-legge-moore.png]]
*Figura di p.17: a sinistra il grafico dell'articolo originale (Electronics, 1965); a destra la legge applicata alle memorie DRAM.*

![[lez001-intro-p19-nodi-tecnologici.png]]
*Figura di p.19: nodo tecnologico in funzione dell'anno, da 10 µm a 14 nm.*

![[lez001-intro-p20-nodi-tsmc.png]]
*Figura di p.20 (dal sito TSMC): i nodi dal 1987 al 2020.*

### Vantaggi della riduzione delle dimensioni
> 📄 Fonte: [[Lez001-introduzione.pdf#page=21]]

1. **Più dispositivi** nello stesso chip, quindi funzioni più complesse.
2. Nodo più piccolo significa **lunghezza di canale minore**: i MOS commutano **più velocemente** e con **meno energia**.

### Dal 4004 a oggi
> 📄 Fonte: [[Lez001-introduzione.pdf#page=22]], [[Lez001-introduzione.pdf#page=23]]

| | Intel 4004 (1971) | Intel Core 10ª generazione |
|---|---|---|
| Transistori | 2300 MOS | — |
| Clock | 1 MHz | > 5 GHz |
| Core | 1 | 8 |
| Layout | progettato a mano | — |

![[lez001-intro-p22-intel-4004-vs-core.png]]
*Figura di p.22: il die del 4004 accanto a quello di un Core di 10ª generazione. A p.23 c'è parte dello schema del 4004.*

> 🎯 Esame: legge di Moore e sua causa; definizione di nodo tecnologico; vantaggi della riduzione delle dimensioni.

## Connessioni

- [[intel-4004]], [[nuove-generazioni-mos]] (i nodi più recenti), [[asic-full-custom]]

## Fonti

- [[introduzione-al-corso]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta, senza derivazioni_
