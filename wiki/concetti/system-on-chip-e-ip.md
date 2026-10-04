---
tipo: concetto
importanza_esame: media
prerequisiti: ["tecniche-di-implementazione"]
fonti_pdf: ["Lez001-introduzione.pdf#page=48", "Lez001-introduzione.pdf#page=49", "Lez001-introduzione.pdf#page=50", "Lez001-introduzione.pdf#page=51", "Lez001-introduzione.pdf#page=52"]
---

# System on Chip, Intellectual Property e co-design hardware-software

## Definizione

> 📄 Fonte: [[Lez001-introduzione.pdf#page=48]]

Gli ASIC possono includere **uno o più microprocessori o DSP**, **periferiche standard**, **coprocessori hardware** e **logica dedicata**: sono veri e propri **sistemi su silicio**, ***system on chip*, SoC**.

Per contenere i tempi di progetto, sistemi di questa complessità usano **macroblocchi**, spesso sviluppati **da terze parti**: le **proprietà intellettuali** (***intellectual property*, IP**).
- Esempi di IP: blocchi per operazioni aritmetiche particolari (come la **FFT**), **microprocessori**, **PLL** per la gestione del clock, **convertitori analogico-digitali e digitale-analogici**.
- **Una IP non è solo il macroblocco**: deve includere anche **modelli di predizione del timing**, **strumenti per il testing**, ecc.

## Spiegazione

### Soft IP e hard IP
> 📄 Fonte: [[Lez001-introduzione.pdf#page=49]]

| | Soft IP | Hard IP |
|---|---|---|
| Forma | descritta in un **linguaggio di descrizione dell'hardware** (HDL, [[livelli-di-astrazione]]) | fornita **a livello layout** |
| Portabilità | **facilmente riadattabile** da una tecnologia a un'altra (va risintetizzata) | **ottimizzata e utilizzabile solo per una tecnologia** costruttiva |
| Esempi | core di processore, blocchi aritmetici | blocchi con **elementi analogici**: convertitori A/D e D/A, PLL |

🧩 Perché gli analogici sono hard IP: un circuito analogico dipende dalle caratteristiche precise dei dispositivi della tecnologia (soglie, rapporti fra dispositivi), quindi va progettato e verificato a livello layout per quella specifica tecnologia, con approccio full-custom ([[asic-full-custom]]).

### Un esempio reale
> 📄 Fonte: [[Lez001-introduzione.pdf#page=50]], [[Lez001-introduzione.pdf#page=51]]

Il processore *baseband* GSM/EDGE di Lueftner et al. (90 nm CMOS, IEEE J. Solid-State Circuits, gennaio 2007).

![[lez001-intro-p50-ip-baseband.png]]
*Figura di [[Lez001-introduzione.pdf#page=50]]. Sinistra: il telefono come sistema (display, fotocamera, SDRAM, flash, transceiver RF 2G/3G, Bluetooth, A-GPS, WLAN, power management…); al centro, cerchiato, il «baseband processor» con il coprocessore 3G. Destra: lo schema a blocchi del chip: CPU Subsystem (ARM926EJ con cache), DSP Subsystem (TEAKLite), memorie, bus AHB, due domini di periferiche, uno Standby Domain, un Mixed Signal Subsystem e le alimentazioni separate.*

![[lez001-intro-p51-ip-die.png]]
*Figura di [[Lez001-introduzione.pdf#page=51]]: lo stesso schema a blocchi accanto alla foto del die: si riconoscono le regioni Mixed Signal Subsystem, ARM Subsystem, DSP Subsystem e Stand-by. Ogni sottosistema è un insieme di IP.*

### Hardware-software co-design
> 📄 Fonte: [[Lez001-introduzione.pdf#page=52]]

Un aspetto fondamentale nella progettazione di un SoC è la **scelta di realizzare le funzionalità richieste con blocchi hardware oppure in software**, sfruttando il microprocessore sul chip. La **partizione** del sistema fra componenti hardware e software si chiama ***hardware-software co-design***.

🧩 Il compromesso: in hardware dedicato una funzione è **più veloce** ed **efficiente in energia**, ma occupa area e non si può modificare dopo la fabbricazione. In software è **flessibile** e non costa area aggiuntiva, ma è più lenta e consuma di più.

> 🎯 Esame: cos'è un SoC; cos'è una IP e cosa deve includere oltre al blocco; differenza fra soft IP e hard IP, con esempi; cos'è il co-design HW-SW.

## Connessioni

- [[tecniche-di-implementazione]]: i SoC si realizzano come ASIC.
- [[livelli-di-astrazione]]: soft IP = descrizione RTL in HDL; hard IP = layout.
- [[floorplanning]]: memorie, IP e blocchi di celle standard si dispongono sul chip.
- [[progettazione-gerarchica]]: un SoC è una gerarchia di blocchi.

## Fonti

- [[introduzione-al-corso]]
- [[Lez001-introduzione.pdf#page=48]] – [[Lez001-introduzione.pdf#page=52]]

_Aggiornato: 2026-10-02 — creazione da ingest Lez001-introduzione.pdf_
