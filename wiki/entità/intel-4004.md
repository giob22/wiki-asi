---
tipo: entità
categoria: dispositivo
---

# Intel 4004

## Cos'è

> 📄 Fonte: [[Lez001-introduzione.pdf#page=22]], [[Lez001-introduzione.pdf#page=23]], [[Lez001-introduzione.pdf#page=55]]

Il **primo microprocessore su singolo chip** (**1971**):
- **2300 MOS**;
- **clock di 1 MHz**;
- **layout progettato manualmente**.

Nel corso compare in tre punti:
1. **Legge di Moore** (p.22): confronto con un Intel Core di 10ª generazione (clock **> 5 GHz**, **8 core**).
2. **Schema** (p.23): parte dello schema elettrico (registro indirizzi, incrementatore, registro indice), disponibile su 4004.com e intel.com/Assets/PDF/General/4004_schematic.pdf.
3. **Approccio custom** (p.55): esempio di progetto **full-custom**, con tutto il layout disegnato a mano.

![[lez001-intro-p22-intel-4004-vs-core.png]]
*Figura di [[Lez001-introduzione.pdf#page=22]]: die del 4004 accanto a quello di un Core di 10ª generazione.*

🧩 **Perché oggi non si fa più così:** con 2300 transistori un layout a mano è fattibile. Con miliardi di transistori ([[storia-e-legge-di-moore]]) serve l'approccio cell-based con CAD automatici ([[celle-standard]], [[livelli-di-astrazione]]); il full-custom resta solo per le parti più critiche ([[asic-full-custom]]).

## Link ai concetti correlati

- [[storia-e-legge-di-moore]], [[asic-full-custom]]

## Fonti

- [[introduzione-al-corso]]
- [[Lez001-introduzione.pdf#page=22]], [[Lez001-introduzione.pdf#page=23]], [[Lez001-introduzione.pdf#page=55]]

_Aggiornato: 2026-10-02 — creazione da ingest Lez001-introduzione.pdf_
