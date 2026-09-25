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

## [2026-09-24] ingest | Richiami sulle logiche CMOS (Lez004-Richiami CMOS.pdf) | pagine coperte: 1-36
- fonte: [[richiami-logiche-cmos]]
- concetti creati (10): porta-logica-cmos, invertitore-cmos, ritardo-di-propagazione, modello-switch-level, capacita-di-carico, dimensionamento-dei-dispositivi, fo4, tempi-di-salita-e-discesa, porte-cmos-complesse, dimensionamento-porte-complesse
- entità create (1): full-adder
- esercizi creati (2): ritardo-switch-level (casi pp.16-20), sintesi-dimensionamento-porte-cmos (casi pp.24-28, 31-34)
- pagine Lez003 aggiornate con rimandi: alpha-power-law, pmos, transistore-mos, conduzione-sottosoglia, caratteristiche-modelli-mos (domanda aperta sui ritardi)
- figure: 25 pagine estratte in raw/assets/lez004-cmos-pN-*.png (a 110 dpi con PyMuPDF), incorporate e descritte; pp.6/19/25/30 ripetono figure già estratte
- grafici: 3 SVG in output/grafici/ (genera_grafici_cmos.py, riusa genera_grafici_mos.py)
- derivazioni espanse: t_pLH a corrente costante, soluzione RC e ln2, R = VDD/(1.4 Isat), R ∝ L/W, simmetria (W/L)_P ≈ 2(W/L)_N, C_go = 3 C_G,N, esempi numerici pp.16-20, FO4 e indipendenza da Wo, t_RISE = RC ln9, regole AOI via De Morgan, cammino peggiore R/n, C_out e S del full-adder, semplificazione e autodualità delle celle
- refusi segnalati: p.12 (W/L)_P ≈ 2(W/L)_P → _N; p.20 C_L1 = 5.08 fF (non 5.05) → t_p1 = 24.9 ps; note su log(2) = ln2 (p.9) e V_T → V_TN (p.10)
- lezioni.md: Lezione 4 con percorso di lettura (15 passi) + 36 argomenti in ordine di PDF
- revisione di copertura totale: tutte le 36 pagine citate, nessun link rotto, nessuna pagina orfana
