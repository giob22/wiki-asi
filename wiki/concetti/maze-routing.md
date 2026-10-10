---
tipo: concetto
importanza_esame: media
prerequisiti: ["channel-routing-left-edge"]
fonti_pdf: ["Lez002-TecnicheDiProgetto.pdf#page=60", "Lez002-TecnicheDiProgetto.pdf#page=63"]
---

# Routing multi-layer e maze routing (algoritmo di Lee)

## Definizione

> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=60]], [[Lez002-TecnicheDiProgetto.pdf#page=61]]

- **Routing multi-layer:** di solito si riserva **una direzione per ogni layer**, per esempio metal2 e metal4 orizzontali, metal3 e metal5 verticali. A volte si toglie questo vincolo per ottimizzare di più.
- **Area routing:** esistono algoritmi per regioni che **non sono un semplice canale rettangolare**. L'**algoritmo di Lee** (*maze routing*) trova il **cammino più breve fra due pin anche con ostacoli**.

## Spiegazione

### Propagazione e ri-tracciamento
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=62]]

Per andare da S a T l'algoritmo ha due passi:
1. **Propagazione:** da S si scrive 1 nelle celle libere vicine, 2 in quelle vicine alle celle con 1, e così via. È un'onda che aggira gli ostacoli; ci si ferma quando raggiunge T.
2. **Ri-tracciamento:** da T si torna a S passando ogni volta a una cella con numero **inferiore di 1**.

![[lez002-progetto-p62-maze-routing.png]]
*Figura di p.62: a sinistra la propagazione, a destra il ri-tracciamento (due cammini minimi, rosso e verde).*

### L'ordine delle net
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=63]]

L'**ordine** in cui si collegano le net **influenza il risultato**. Le net collegate per prime sono **privilegiate**; le altre trovano i fili già fatti come **ostacoli aggiuntivi**. Nell'esempio si collega prima la net *a*, e il collegamento della net *b* diventa molto più lungo.

![[lez002-progetto-p63-ordine-net.png]]
*Figura di p.63: collegando prima a-a′, la net b-b′ deve fare un lungo giro.*

> 🎯 Esame: una direzione per layer; propagazione e ri-tracciamento; effetto dell'ordine delle net.

## Connessioni

- [[channel-routing-left-edge]], [[routing-left-edge-e-maze]]

## Fonti

- [[tecniche-di-progetto-vlsi]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta_
