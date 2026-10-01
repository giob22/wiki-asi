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

## [2026-09-28] ingest | Electrical & logical effort (Lez005-effort.pdf + lezione5_appunti_a_mano.pdf) | pagine coperte: slide 1-40, appunti 1-2
- fonti: [[electrical-logical-effort]] (slide), [[appunti-lezione-5]] (appunti a mano, formato: appunti); informazioni unite nelle stesse pagine concetto con link a entrambi i PDF
- concetti creati (6): electrical-effort, logical-effort, ritardo-su-un-cammino, effort-complessivo, dimensionamento-ottimo, cammini-con-diramazioni
- entità create (1): addizionatore-ripple-carry; aggiornata full-adder (logical effort delle celle, percorso critico)
- esercizi creati (1): logical-effort-cammini (10 casi: esempi pp.9-10, cammino p.15, ottimo pp.16-26, catena e cammino da intercorso degli appunti, porta ABC+DE, ripple-carry, fili, reconvergent fanout)
- pagine Lez004 aggiornate con rimandi: fo4, modello-switch-level, capacita-di-carico, dimensionamento-dei-dispositivi, dimensionamento-porte-complesse, porte-cmos-complesse, tempi-di-salita-e-discesa, ritardo-di-propagazione
- figure: 32 pagine di slide in raw/assets/lez005-effort-pN-*.png, 10 ritagli degli appunti in raw/assets/lez005-appunti-pN-*.png
- schemi a transistori (🧩): output/grafici/genera_schemi_porte.py → 10 SVG (INV, NAND2, NAND3, NOR2, NOR3, 1x vs 3x, ABC+DE, fattorizzazione di A, cella carry, cella sum) con larghezze e calcolo di g
- grafici (🧩): output/grafici/genera_grafici_effort.py → tp/tp0 vs h (pendenza g), ripple-carry r+2/r, effort per stadio in 4 casi
- verifiche numeriche (scipy): FO4/4, 1.93, X=(1.16,1.34,2.59), fminsearch con fili (2.117, 2.682, 3.662; 10.53), reconvergent (16.455), sqrt2
- derivazioni espanse: tp = h tp0, Cgo = 3C'ox Wo L, tp0 = FO4/4, invarianza di tp0 e g col sizing, tabella g (NANDn, NORn), g per ingresso (carry, sum, ABC+DE, fattorizzazione), H telescopico, minimo a prodotto costante (n=3 e N generale), sizing a ritroso, condizioni di ottimo con fili, ripple-carry r = sqrt2
- refusi/incongruenze: slide p.25 9.93 → 9.33; p.9-10 arrotondamento 4/3→1.3 (19.0 ps, non 18); 3Ggo → 3Cgo; appunti: NAND «2W_N = 4Wo» → 2Wo, blocco 3x tp = tp0·X/3 (non tp0·X), segno di dS/df2
- corretto difetto dell'ingest precedente: caratteri di controllo al posto di «\a» (\approx, \alpha) in index.md, lezioni.md, pmos.md
- lezioni.md: Lezione 5 (due PDF) con percorso di lettura (11 passi) + 40 argomenti delle slide + 10 argomenti degli appunti
- revisione di copertura totale: tutte le 40 slide e le 2 pagine di appunti citate, nessun link rotto, nessuna pagina orfana

## [2026-10-01] ingest | Latch e Registri (Lez006-latch-registri.pdf) | pagine coperte: 1-44 (pp.2-6 appunti a mano, pp.7-44 slide 2-39)
- fonte: [[latch-e-registri]]
- concetti creati (12): latch-e-flip-flop, bistabile-e-metastabilita, latch-statico, parametri-di-timing-flip-flop, flip-flop-master-slave, reset-sincrono-e-asincrono, caricamento-condizionale, clock-overlap, latch-sram, latch-sris, registro-sense-amplifier, latch-impulsati
- rimandi aggiunti in: invertitore-cmos, correnti-di-leakage, ritardo-su-un-cammino, porta-logica-cmos
- figure: 33 slide in raw/assets/lez006-latch-pN-*.png, 12 ritagli degli appunti in raw/assets/lez006-appunti-pN-*.png
- grafici (🧩): output/grafici/genera_grafici_latch.py → caratteristica del bistabile, budget t_q + t_logica + t_s
- derivazioni espanse: t_s = 3t_i+t_m, t_q = t_i+t_m, t_h = 0 per percorsi; t_q > t_h e registri a scorrimento; instabilità del punto metastabile; NOR per il reset asincrono; logica a rapporto del latch SRAM; finestra del latch impulsato = 3t_i; logica embedded Q = AB
- refusi: slide 27 «Q = 0» → Q̄ = 0; slide 38 «I questa»; appunti «single face» → single-phase
- lezioni.md: Lezione 6 con percorso di lettura (13 passi) + 44 argomenti

## [2026-10-01] correzione | latch dinamico degli appunti Lez006 p.3
- il circuito intitolato «porta NMOS» è una porta di trasmissione (NMOS + PMOS in parallelo, CK/CK̄) con capacità sul nodo Q: corretti latch-statico, latch-e-registri, correnti-di-leakage; aggiunta nota 📚 sul perché servono due transistori (livelli pieni) e sul confronto con la cella DRAM 1T1C
