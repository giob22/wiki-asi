---
tipo: concetto
importanza_esame: media
prerequisiti: ["channel-routing-left-edge"]
fonti_pdf: ["Lez002-TecnicheDiProgetto.pdf#page=60", "Lez002-TecnicheDiProgetto.pdf#page=61", "Lez002-TecnicheDiProgetto.pdf#page=62", "Lez002-TecnicheDiProgetto.pdf#page=63"]
---

# Routing multi-layer, area routing e maze routing (algoritmo di Lee)

## Definizione

> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=60]], [[Lez002-TecnicheDiProgetto.pdf#page=61]]

**Routing multi-layer.** Il caso più comune è quello in cui **si riserva una direzione a ogni layer**: per esempio **metal2 e metal4** per i collegamenti **orizzontali**, **metal3 e metal5** per quelli **verticali**. In alcuni casi si può **rimuovere questo vincolo** per ottimizzare ancora di più il routing.

**Area routing.** Esistono molti algoritmi per il routing di **regioni che non hanno la semplice forma di un canale rettangolare**. L'**algoritmo di Lee** (***maze routing***) trova il **cammino più breve fra due pin anche in presenza di ostacoli**.

![[lez002-progetto-p60-routing-multilayer.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=60]]: un canale con tratti verticali (grigi) e orizzontali (neri) su layer diversi, collegati da vie; un tratto tratteggiato indica un layer aggiuntivo.*

![[lez002-progetto-p61-area-routing.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=61]]: una griglia con ostacoli (rettangoli bianchi = blocchi, quadratini grigi = pin), il punto di partenza S e quello di arrivo T.*

## Spiegazione

### L'algoritmo di Lee: propagazione e ri-tracciamento
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=62]]

Si vuole un cammino da **S** a **T**. L'algoritmo ha **due fasi**:
1. **Propagazione (*filling*, *wave propagation*).** Si parte da S e si scrive **1** nelle celle libere adiacenti (sopra, sotto, a destra, a sinistra), poi **2** nelle celle libere adiacenti a quelle con 1, e così via: un'**onda** che si espande attorno agli ostacoli. Ogni cella riceve la sua **distanza minima da S**. Ci si ferma quando l'onda raggiunge T.
2. **Ri-tracciamento (*retrace*).** Da T si torna indietro passando ogni volta a una cella adiacente con numero **inferiore di 1**, fino a S. Il percorso trovato è un **cammino minimo**.

![[lez002-progetto-p62-maze-routing.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=62]]. Sinistra «Filling (Wave propagation)»: le celle numerate da 1 (accanto a S) fino a 8, che aggirano i blocchi; T è raggiunto con il valore 8 (la cella numerata accanto a T vale 7). Destra «Retrace»: il cammino da T a S evidenziato in rosso (7, 6, 5, 4, 3, 2, 1) e in verde un altro cammino della stessa lunghezza.*

🧩 **Perché trova il cammino più breve:** l'onda visita le celle in ordine di distanza crescente da S (📚 è una ricerca in ampiezza, *breadth-first search*). La prima volta che raggiunge T lo fa con la distanza minima. Nel ri-tracciamento ogni passo scende di 1, quindi la lunghezza del cammino è proprio quel minimo. Se ci sono più vicini con il valore giusto, i cammini minimi sono più d'uno (rosso e verde nella figura).

🧩 **Costo:** la propagazione può visitare tutta la griglia, quindi tempo e memoria crescono con l'area della regione. È il prezzo della garanzia di ottimalità.

### L'ordine delle net
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=63]]

Nel maze routing **l'ordine con cui si scelgono le net da collegare influenza il risultato**. **Le net collegate per prime sono privilegiate**; le altre vedono i collegamenti già fatti come **ostacoli aggiuntivi**. Nell'esempio si è collegata prima la net **a**: il collegamento della net **b** è risultato **molto più lungo**.

![[lez002-progetto-p63-ordine-net.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=63]]. Sinistra: i pin a, a′ (blu) e b, b′ (neri) sulla griglia. Destra: a-a′ collegata per prima con un cammino a L; il collegamento b-b′ deve aggirarla con un lungo percorso a U.*

🧩 Il maze routing trova il cammino minimo **per una net alla volta**, non il miglior insieme di cammini per tutte le net. Per questo i router reali usano euristiche sull'ordine (per esempio prima le net critiche per il timing) e ripercorrono le net che danno fastidio (*rip-up and reroute*, 📚).

> 🎯 Esame: cosa significa riservare una direzione per layer; le due fasi dell'algoritmo di Lee e perché trova il cammino minimo; l'effetto dell'ordine delle net.

## Connessioni

- [[channel-routing-left-edge]]: routing dentro canali rettangolari.
- [[piazzamento-celle-standard]]: routing sopra le celle con molti livelli di metal.
- [[flusso-di-progetto-semicustom]]: il routing nel back-end.

## Fonti

- [[tecniche-di-progetto-vlsi]]
- [[Lez002-TecnicheDiProgetto.pdf#page=60]] – [[Lez002-TecnicheDiProgetto.pdf#page=63]]

_Aggiornato: 2026-10-02 — creazione da ingest Lez002-TecnicheDiProgetto.pdf_
