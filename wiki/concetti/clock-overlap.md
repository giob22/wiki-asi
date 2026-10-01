---
tipo: concetto
importanza_esame: media
prerequisiti: ["flip-flop-master-slave"]
fonti_pdf: ["Lez006-latch-registri.pdf#page=4", "Lez006-latch-registri.pdf#page=27", "Lez006-latch-registri.pdf#page=28"]
---

# Clock overlap e limiti del flip-flop a porte di trasmissione

## Definizione

> 📄 Fonte: [[Lez006-latch-registri.pdf#page=27]] (slide 22)

Nel registro master-slave a porte di trasmissione servono **ck** e **$\overline{ck}$**, e $\overline{ck}$ è generato da un invertitore. Per un breve intervallo attorno a ogni fronte i due segnali **si sovrappongono** (sono entrambi alti o entrambi bassi):
- **overlap 1-1:** **tutti gli NMOS** delle porte di trasmissione conducono contemporaneamente;
- **overlap 0-0:** **tutti i PMOS** delle porte di trasmissione conducono contemporaneamente.

**L'overlap deve essere minimizzato, e il flip-flop deve essere accuratamente simulato in tutte le condizioni operative per verificarne il corretto funzionamento.**

🧩 Perché è pericoloso: durante l'overlap le porte d'ingresso di master **e** slave conducono insieme (almeno in parte). Il registro diventa per un istante "trasparente": D può attraversarlo e arrivare a Q nello stesso fronte, violando il principio del flip-flop ([[latch-e-flip-flop]]).

![[lez006-latch-p27-clock-overlap.png]]
*Figura di [[Lez006-latch-registri.pdf#page=27]] (slide 22): registro master-slave, $\overline{ck}$ generato dall'invertitore e le forme d'onda CLK e $\overline{CLK}$ con le zone grigie di sovrapposizione («overlapping clock pairs»).*

## Spiegazione

### Dagli appunti
> 📄 Fonte: appunti [[Lez006-latch-registri.pdf#page=4]]

Il diagramma di ck e $\overline{ck}$ ha le zone di sovrapposizione cerchiate: «**tutti gli NMOS sono in conduzione**». Poi: «per evitare questi problemi: **true single phase flip-flop**» (TSPC, un solo clock senza la versione negata, [[latch-sram]]).

![[lez006-appunti-p4-overlap-tspc.png]]
*Appunti [[Lez006-latch-registri.pdf#page=4]]: ck e $\overline{ck}$ con l'overlap cerchiato («tutti gli NMOS sono in conduzione») e «per evitare questi problemi: true single phase flip-flop».*

### Limiti dei flip-flop a porte di trasmissione
> 📄 Fonte: [[Lez006-latch-registri.pdf#page=28]] (slide 23)

- **elevato tempo di setup** ($3t_i + t_m$, [[flip-flop-master-slave]]);
- **elevato carico capacitivo sul clock**: il clock pilota i gate di quattro porte di trasmissione più l'invertitore che genera $\overline{ck}$. Negli appunti: «ritardo capacitivo sul segnale di clock»;
- **clock overlap.**

**Altre architetture:** SRAM-based ([[latch-sram]], [[latch-sris]]), sense-amplifier ([[registro-sense-amplifier]]), latch pulsati ([[latch-impulsati]]).

> 🎯 Esame: cos'è il clock overlap (1-1, 0-0) e perché è un problema; i tre limiti del flip-flop a porte di trasmissione.

## Connessioni

- [[flip-flop-master-slave]]: il registro che soffre di overlap.
- [[latch-sram]]: registro TSPC, senza $\overline{ck}$.

## Fonti

- [[latch-e-registri]]
- [[Lez006-latch-registri.pdf#page=4]] (appunti), [[Lez006-latch-registri.pdf#page=27]], [[Lez006-latch-registri.pdf#page=28]] (slide 22–23)

_Aggiornato: 2026-10-01 — creazione da ingest Lez006-latch-registri.pdf_
