---
tipo: fonte
titolo: "Richiami sulle logiche CMOS"
file_raw: "Lez004-Richiami CMOS.pdf"
pagine: "1-36"
data_ingest: 2026-09-24
formato: slide-pdf
argomenti: [porta CMOS, invertitore, ritardo di propagazione, modello switch-level, invertitore simmetrico, capacità di carico, dimensionamento, FO4, tempi di salita e discesa, porte complesse, full-adder]
---

# Richiami sulle logiche CMOS — [[Lez004-Richiami CMOS.pdf]]

## Sommario

La lezione richiama la porta CMOS (pull-up e pull-down) e insegna a stimarne il ritardo:
- prima con il modello α-power a corrente costante;
- poi con il **modello switch-level**: ogni MOS è una resistenza, e $t_p = 0.69\,RC$.

Seguono:
- dimensionamento e capacità di carico;
- un esempio numerico completo con il FO4;
- la sintesi e il dimensionamento delle porte complesse;
- il full-adder ottimizzato.

## Punti chiave

1. Porta CMOS: in ogni istante conduce una sola rete fra pull-up e pull-down (pp. 2–3).
2. $t_p = (t_{pLH} + t_{pHL})/2$, misurato a $V_{DD}/2$ (p.4).
3. Corrente costante: $t_{pLH} \simeq C\,(V_{DD}/2)/[B_P(V_{DD}-|V_{TP}|)^{\alpha_P}]$ (pp. 5–7).
4. Switch-level: $t_p = 0.69\,RC$, con $R = V_{DD}/(1.4\,I_{sat})$, inversamente proporzionale a $W/L$ (pp. 8–11).
5. Invertitore simmetrico: $(W/L)_P \approx 2\,(W/L)_N$ (p.12).
6. Carico = fili + gate pilotati; $L$ minima, $W$ come compromesso (pp. 13–15).
7. Esempio: $R$ = 7.1 kΩ, $C_{go}$ = 0.36 fF, FO4 ≈ 7.1 ps; ingressi lenti rallentano lo stadio (pp. 16–22).
8. Porte complesse per ispezione; dimensionamento sul cammino peggiore (pp. 23–28).
9. Full-adder: cella del riporto e della somma ottimizzate (pp. 29–36).

## Concetti introdotti

[[porta-logica-cmos]] · [[invertitore-cmos]] · [[ritardo-di-propagazione]] · [[modello-switch-level]] · [[capacita-di-carico]] · [[dimensionamento-dei-dispositivi]] · [[fo4]] · [[tempi-di-salita-e-discesa]] · [[porte-cmos-complesse]] · [[dimensionamento-porte-complesse]] · entità: [[full-adder]] · esercizi: [[ritardo-switch-level]], [[sintesi-dimensionamento-porte-cmos]]

## Note

- Refusi:
  - p.12: «$(W/L)_P \approx 2\,(W/L)_P$» → $2\,(W/L)_N$;
  - p.20: $4 + 3\times0.36 = 5.08$ fF, non 5.05 fF.

## Domande da esame

- Struttura della porta CMOS; definizione del ritardo.
- Stima a corrente costante e modello switch-level; $R = V_{DD}/(1.4\,I_{sat})$.
- Invertitore simmetrico; capacità di carico; dimensionamento; FO4.
- Sintesi e dimensionamento di una porta complessa; il full-adder.

_Aggiornato: 2026-10-10 — riscritta in forma compatta, senza derivazioni_
