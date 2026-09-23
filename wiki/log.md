# Log — Architettura dei Sistemi Integrati

Formato entry: `## [YYYY-MM-DD] <operazione> | <dettaglio>`
Filtra ultimi 10: `grep "^## " wiki/log.md | tail -10`

---

## [2026-09-23] setup | Wiki asi inizializzato (struttura vuota, nessuna fonte)

## [2026-09-24] ingest | Caratteristiche e modelli per il transistore MOS (Lez003-MOS.pdf) | pagine coperte: 1-57
- fonte: [[caratteristiche-modelli-mos]]
- concetti creati (13): transistore-mos, modello-mos-primo-ordine, effetti-di-canale-corto, degradazione-della-mobilita, saturazione-della-velocita, dibl, alpha-power-law, pmos, dipendenza-dalla-temperatura, correnti-di-leakage, conduzione-sottosoglia, subthreshold-slope, nuove-generazioni-mos
- entità create (4): strained-silicon, utb-soi, finfet, gaafet
- esercizi: rapporto-id0-ioff (esempio p.46 + casi S e p.45)
- figure: 29 pagine estratte in raw/assets/lez003-mos-pN-*.png, incorporate e descritte
- grafici: 9 SVG in output/grafici/ (genera_grafici_mos.py, solo numpy: matplotlib non disponibile)
- derivazioni espanse: C_G, raccordo triodo/pinch-off, V_sat = E_c L, I_sat lineare con v_sat, riscrittura α-power ≡ level 1, raccordo 2x−x², verifica numerica fit p.27, sostituzioni PMOS, esponente con DIBL/body, fattore (1−e^{−Vds/Vth}), S = nVth ln10, base 10, I_D0/I_OFF, esempio p.46, I_OFF(T)
- refusi segnalati: p.3 verso corrente NMOS, p.4 body NMOS, p.29 segno V_TP, p.32 condizione triodo PMOS, p.39/43 Vth 26 vs 25 mV, p.46 10^2.5 ≈ 316 (non 330)
- lezioni.md: Lezione 3 con percorso di lettura (18 file in ordine di PDF) + 57 argomenti
- revisione di copertura totale: tutte le 57 pagine citate, nessun link rotto
