---
tipo: entità
categoria: dispositivo
---

# Strained silicon

## Cos'è

> 📄 Fonte: [[Lez003-MOS.pdf#page=49]]

Tecnica di processo che **induce stress meccanici all'interno del cristallo di silicio** per **migliorare la mobilità dei portatori nel canale**.
- **NMOS:** si genera una **trazione** nel canale, usando un **film di materiale che circonda la gate** (*High-Stress Film*).
- **PMOS:** si genera una **compressione** nel canale, **impiantando silicio-germanio (SiGe) nelle regioni di Source e Drain**.

![[lez003-mos-p49-strained-silicon.png]]
*Figura di [[Lez003-MOS.pdf#page=49]], sezioni al microscopio elettronico. **(a) NMOS:** Poly Gate con Silicide in cima, High-Stress Film che avvolge il gate, canale di 35 nm (*35nm Channel*) tra source e drain $n^+$ su p-substrate; le frecce *Strain* indicano la trazione verso l'esterno. **(b) PMOS:** Poly Gate con Silicide, source e drain $p^+$ in **SiGe**, n-well; le frecce *Strain* sul *Channel* puntano verso il centro: il canale è compresso.*

## Come si usa nel corso

È la prima delle soluzioni elencate in [[nuove-generazioni-mos]] ([[Lez003-MOS.pdf#page=48]]). Agisce sul fattore $\mu$ di $K = C'_{ox}(W/L)\mu$ ([[Lez003-MOS.pdf#page=13]]) e quindi aumenta la corrente a parità di dimensioni e tensioni. In parte compensa la [[degradazione-della-mobilita]].

> 🧩 Perché trazione per l'NMOS e compressione per il PMOS: i due dispositivi usano portatori diversi (elettroni e lacune), e la loro mobilità migliora con deformazioni del reticolo di segno opposto. La slide dà la regola ma non il meccanismo fisico, che è fuori dallo scopo del corso ([[Lez003-MOS.pdf#page=2]]: «senza velleità di studiare la derivazione fisica»).

## Concetti correlati

- [[degradazione-della-mobilita]]
- [[nuove-generazioni-mos]]
- [[pmos]], [[transistore-mos]]

## Fonti

- [[caratteristiche-modelli-mos]] — [[Lez003-MOS.pdf#page=48]], [[Lez003-MOS.pdf#page=49]]

_Aggiornato: 2026-09-24 — creazione da ingest Lez003-MOS.pdf_
