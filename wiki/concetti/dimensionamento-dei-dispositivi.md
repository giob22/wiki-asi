---
tipo: concetto
importanza_esame: alta
prerequisiti: ["modello-switch-level", "capacita-di-carico", "invertitore-cmos"]
fonti_pdf: ["Lez004-Richiami CMOS.pdf#page=14", "Lez004-Richiami CMOS.pdf#page=15"]
---

# Dimensionamento dei dispositivi (scelta di $L$ e $W$)

## Definizione

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=14]]

**Dimensionare** una porta significa scegliere $L$ e $W$ dei suoi MOS.
- **$L$ = valore minimo consentito dalla tecnologia.** Così si hanno **solo effetti positivi**:
  - si riduce la $R$ del driver;
  - si riduce la $C_G$ del fan-out;
  - si riducono le dimensioni.
- **$W$ è il grado di libertà** su cui agire nel **compromesso fra resistenza (corrente in conduzione), capacità e dimensioni**. Aumentando $W$ si riduce la $R$ del driver, ma al contempo **aumentano la $C_G$ offerta al circuito a monte e l'ingombro** della porta logica.

## Formule

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=15]]

Sia **$W_o$ il valore minimo di $W$** che si intende utilizzare. Un **invertitore $k$x** ha:
$$W_N = k\,W_o,\qquad W_P = 2k\,W_o\qquad(L = L_{min})$$
Esempi della slide: **1x** ($W_o$ / $2W_o$), **2x** ($2W_o$ / $4W_o$), **5x** ($5W_o$ / $10W_o$).

Conseguenze (🧩, da [[modello-switch-level]] e [[capacita-di-carico]]):
$$R_{kx} = \frac{R_{1x}}{k},\qquad C_{in,kx} = k\,C_{go},\qquad t_p = 0.69\,\frac{R_{1x}}{k}\,C_L$$

![[lez004-cmos-p15-invertitori-1x-2x-5x.png]]
*Figura di [[Lez004-Richiami CMOS.pdf#page=15]]: tre invertitori con le dimensioni in azzurro. 1x: PMOS $2W_o/L$, NMOS $W_o/L$. 2x: PMOS $4W_o/L$, NMOS $2W_o/L$. 5x: PMOS $10W_o/L$, NMOS $5W_o/L$. In tutti il PMOS è largo il doppio dell'NMOS ([[invertitore-cmos]]).*

## Derivazioni

### Derivazione — Perché $L$ minima dà solo vantaggi
**Fonte:** [[Lez004-Richiami CMOS.pdf#page=14]] (elenco senza passaggi)
**Si parte da:** $R\propto L/W$ ([[modello-switch-level]], [[Lez004-Richiami CMOS.pdf#page=10]]) e $C_G = WLC'_{ox}$ ([[Lez004-Richiami CMOS.pdf#page=13]])

| Grandezza | Dipendenza da $L$ | $L$ ↓ ⇒ |
|---|---|---|
| $R$ del driver | $\propto L/W$ | $R$ ↓ (driver più veloce) |
| $C_G$ offerta a monte | $\propto WL$ | $C_G$ ↓ (carico minore per lo stadio precedente) |
| area | $\propto WL$ | ingombro ↓ |

Tutte e tre migliorano insieme: non c'è compromesso, quindi $L = L_{min}$ (🧩: vale per le logiche viste qui; il limite è fissato dalla tecnologia).

### Derivazione — Perché su $W$ c'è un compromesso
**Fonte:** [[Lez004-Richiami CMOS.pdf#page=14]]

| Grandezza | Dipendenza da $W$ | $W$ ↑ ⇒ |
|---|---|---|
| $R$ del driver | $\propto 1/W$ | ↓ (bene) |
| $C_G$ offerta a monte | $\propto W$ | ↑ (male: rallenta lo stadio a monte) |
| area | $\propto W$ | ↑ (male) |

🧩 In formule: per un invertitore $k$x che pilota $C_L$ e che è pilotato da uno stadio di resistenza $R_{prec}$:
$$
t_{p,\text{questo}} = 0.69\,\frac{R_{1x}}{k}\,C_L\ \ (\downarrow \text{con } k),\qquad
t_{p,\text{a monte}} = 0.69\,R_{prec}\,(C_{W,prec} + k\,C_{go}+\dots)\ \ (\uparrow \text{con } k)
$$

![[grafico-tp-vs-carico-invertitori.svg]]
*🧩 Grafico mio: $t_p = 0.69\,(R_{1x}/k)\,C_L$ con $R_{1x}$ = 7.1 kΩ ([[Lez004-Richiami CMOS.pdf#page=16]]) per invertitori 1x, 2x, 3x, 5x. A parità di carico l'invertitore $k$x è $k$ volte più veloce, ma presenta a monte una capacità $k$ volte più grande (in legenda). I punti sono i casi della lezione: p.17 (4 fF, 1x), [[fo4]] (1.44 fF, 1x), p.20 stadio 1 (5.08 fF, 1x) e stadio 2 (12 fF, 3x).*

## Spiegazione

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=15]]

**Di una stessa porta logica** (ad esempio l'invertitore) **si avranno diverse versioni**, a seconda che si voglia **privilegiare la possibilità di pilotare efficacemente carichi elevati** (versioni grandi, $R$ piccola) **oppure minimizzare la capacità offerta alle logiche a monte** (versioni piccole). 🧩 Esempio della lezione: nello stadio 2 di [[Lez004-Richiami CMOS.pdf#page=20]] un invertitore 3x pilota $C_2$ = 12 fF con lo stesso ritardo (19.6 ps) che un 1x ha su 4 fF, ma "costa" al primo stadio $3C_{go}$ = 1.08 fF di carico in più ([[ritardo-switch-level]]).

La stessa logica si applica alle porte complesse: gate 1x, 2x, 4x ([[dimensionamento-porte-complesse]]).

> 🎯 Esame: perché $L$ minima (tre vantaggi); perché $W$ è il grado di libertà e quale compromesso governa; cosa significa invertitore $k$x.

## Perché importa

È la leva di progetto principale del corso: ogni scelta di $W$ sposta ritardo tra uno stadio e il precedente. Il [[fo4]] mostra che, scalando tutto insieme, il ritardo non cambia.

## Connessioni

- [[modello-switch-level]]: $R\propto L/W$.
- [[capacita-di-carico]]: $C_G\propto WL$.
- [[invertitore-cmos]]: fattore 2 del PMOS.
- [[transistore-mos]]: già in Lez003 $L$ minima e $W$ grado di libertà ([[Lez003-MOS.pdf#page=5]]).
- [[dimensionamento-porte-complesse]]: stessa regola sui cammini serie.
- [[dimensionamento-ottimo]]: il compromesso sulla $W$ risolto quantitativamente per un cammino: stadi con effort uguali $F^{1/N}$ ([[Lez005-effort.pdf#page=25]]).
- [[celle-standard]]: la larghezza delle celle di libreria dipende dalle $W$ dei MOS ([[Lez002-TecnicheDiProgetto.pdf#page=21]]).

## Fonti

- [[richiami-logiche-cmos]]
- [[Lez004-Richiami CMOS.pdf#page=14]], [[Lez004-Richiami CMOS.pdf#page=15]]

_Aggiornato: 2026-09-24 — creazione da ingest Lez004-Richiami CMOS.pdf_
_Aggiornato: 2026-09-28 — collegamenti alla Lez005 (electrical & logical effort)_
_Aggiornato: 2026-10-02 — collegamenti alle Lez001/Lez002_
