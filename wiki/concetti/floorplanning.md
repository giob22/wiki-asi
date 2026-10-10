---
tipo: concetto
importanza_esame: media
prerequisiti: ["flusso-di-progetto-semicustom"]
fonti_pdf: ["Lez002-TecnicheDiProgetto.pdf#page=30", "Lez002-TecnicheDiProgetto.pdf#page=31"]
---

# Floorplanning

## Definizione

> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=30]]

Il piazzamento inizia con il **floorplanning**: si decide dove mettere i **macroblocchi** del sistema (memorie, IP, blocchi di celle standard, terminali di I/O), lasciando spazio fra i blocchi.

Durante il floorplan si decidono:
- l'organizzazione dei **blocchi** sul chip;
- la posizione dei **terminali di I/O**;
- posizione e numero dei **terminali di alimentazione**;
- il tipo di **distribuzione delle alimentazioni**;
- la **distribuzione del clock**.

**Obiettivi:** **minimizzare l'area** del chip e **minimizzare i ritardi**.

## Spiegazione

> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=31]]

![[lez002-progetto-p31-chip-planning.png]]
*Figura di p.31, chip planning:*
- *sul bordo i pad di I/O;*
- *attorno al core l'anello di alimentazione (core power ring), più una power stripe;*
- *le righe di celle standard;*
- *una macro RAM con il suo anello di alimentazione e l'halo di rispetto.*

> 🎯 Esame: cosa si decide nel floorplanning e con quali obiettivi; leggere un floorplan.

## Connessioni

- [[flusso-di-progetto-semicustom]], [[piazzamento-celle-standard]], [[system-on-chip-e-ip]]

## Fonti

- [[tecniche-di-progetto-vlsi]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta_
