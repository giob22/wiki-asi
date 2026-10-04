---
tipo: concetto
importanza_esame: bassa
prerequisiti: ["costi-dei-circuiti-integrati"]
fonti_pdf: ["Lez001-introduzione.pdf#page=46", "Lez001-introduzione.pdf#page=47"]
---

# IDM, aziende fabless e fonderie di silicio

## Definizione

> 📄 Fonte: [[Lez001-introduzione.pdf#page=46]], [[Lez001-introduzione.pdf#page=47]]

Non tutte le aziende di microelettronica hanno strutture di produzione. Esistono tre modelli:

| Modello | Chi è | Esempi (slide) |
|---|---|---|
| **IDM** (*Integrated Device Manufacturer*) | progetta e vende i propri chip, **realizzandoli in linee di fabbricazione interne** | Intel, Samsung, STMicroelectronics, Infineon, NXP (ex Philips) |
| **Fabless** («prive di fabbriche») | non ha impianti di produzione; si dedica **solo a progettazione, marketing e vendita**. I chip sono realizzati da aziende terze | Qualcomm, Broadcom, NVIDIA, MediaTek, AMD, Xilinx |
| **Fonderia di silicio** (*silicon foundry*) | ha proprie linee di *wafer processing* e **offre il servizio alle aziende fabless** | TSMC, UMC, GlobalFoundries |

## Spiegazione

- **Oggi solo poche compagnie** offrono la possibilità di realizzare dispositivi nelle tecnologie più spinte, a causa degli **enormi costi delle linee di produzione**.
- Esiste un **modello ibrido**: aziende IDM che si affidano anche a fonderie quando serve **più capacità produttiva** o quando **non hanno una specifica tecnologia in casa**. Questo approccio sta guadagnando popolarità per gli elevati costi degli impianti nelle tecnologie più spinte.

🧩 Collegamento: è la stessa logica dei costi fissi ([[costi-dei-circuiti-integrati]]) applicata alle fabbriche. Un impianto per i nodi più avanzati ha costi fissi così alti che solo chi produce volumi enormi, servendo molti clienti, riesce ad ammortizzarlo. Le fonderie concentrano la domanda di tante aziende fabless. È anche il motivo per cui le librerie di celle standard sono spesso fornite dalla fonderia ([[celle-standard]], [[Lez001-introduzione.pdf#page=56]]).

> 🎯 Esame: differenza fra IDM, fabless e fonderia; perché il modello fabless e ibrido è diffuso.

## Connessioni

- [[tecniche-di-implementazione]]: le aziende fabless progettano ASIC che le fonderie fabbricano.
- [[celle-standard]]: le librerie pre-caratterizzate dalla fonderia.
- [[storia-e-legge-di-moore]]: immagine dei nodi presa dal sito di TSMC, una fonderia.

## Fonti

- [[introduzione-al-corso]]
- [[Lez001-introduzione.pdf#page=46]], [[Lez001-introduzione.pdf#page=47]]

_Aggiornato: 2026-10-02 — creazione da ingest Lez001-introduzione.pdf_
