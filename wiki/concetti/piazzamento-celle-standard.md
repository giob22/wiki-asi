---
tipo: concetto
importanza_esame: media
prerequisiti: ["celle-standard", "floorplanning"]
fonti_pdf: ["Lez002-TecnicheDiProgetto.pdf#page=35", "Lez002-TecnicheDiProgetto.pdf#page=42"]
---

# Piazzamento delle celle standard: livelli di metal e alimentazioni

## Definizione

> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=35]]

Nel back-end le celle si **piazzano in righe** e si **collegano**. Su una stessa riga le celle sono affiancate in modo da **condividere le linee di alimentazione** (VDD e GND). L'organizzazione dipende dal **numero di livelli di metal**.

## Spiegazione

### Due livelli di metal: i canali di routing
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=35]] – [[Lez002-TecnicheDiProgetto.pdf#page=37]]

- **metal1** per i fili **orizzontali**, **metal2** per quelli **verticali**; le **vie** collegano i due livelli.
- Fra una riga e la successiva si lascia un **canale di collegamento** per completare i fili.
- Esempio (p.36): collegare A-A, B-B, C-C fra due righe.
- **Problema:** con due soli metal i canali sono evidentissimi e **la maggior parte dell'area è occupata dai fili**. La **percentuale di utilizzo** (area delle gate / area totale) è **scadente**.

![[lez002-progetto-p36-routing-due-livelli.png]]
*Figura di p.36: routing nel canale con metal1 orizzontale e metal2 verticale.*

![[lez002-progetto-p37-layout-due-livelli.png]]
*Figura di p.37: blocco reale a due livelli di metal; i canali di routing occupano gran parte dell'area.*

### Molti livelli di metal: routing sopra le celle
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=38]] – [[Lez002-TecnicheDiProgetto.pdf#page=41]]

- Con più livelli di metal l'utilizzo **migliora notevolmente**.
- Le celle usano solo i **primi due livelli**; i fili usano i **livelli superiori** (per esempio da metal3 a metal8) e passano **sopra le celle**. L'area dei canali si riduce drasticamente.
- Le celle della riga adiacente sono **ruotate di 180°** e piazzate **senza canale** in mezzo.
- Oggi le tecnologie offrono **una decina** di livelli di metal.
- Esempio (p.40): A-A e B-B con metal3 verticale e metal4 orizzontale.
- Con **sette livelli** di metal le celle sono «nascoste» sotto i fili, e l'utilizzo **supera il 90 %**.

![[lez002-progetto-p39-piu-livelli-metal.png]]
*Figura di p.39: due righe a contatto, la seconda ribaltata.*

![[lez002-progetto-p41-sette-livelli-metal.png]]
*Figura di p.41: blocco a sette livelli di metal.*

### Alimentazioni
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=42]]

Le linee orizzontali di alimentazione delle righe sono collegate fra loro da **strisce verticali** (*power stripes*).

![[lez002-progetto-p42-alimentazioni.png]]
*Figura di p.42: a sinistra solo le power stripes, a destra il layout dopo il routing.*

> 🎯 Esame: righe e alimentazioni condivise; due livelli di metal contro molti livelli; percentuale di utilizzo; power stripes.

## Connessioni

- [[celle-standard]], [[channel-routing-left-edge]], [[maze-routing]]

## Fonti

- [[tecniche-di-progetto-vlsi]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta_
