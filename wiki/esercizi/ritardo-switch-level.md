---
tipo: esercizio
argomento: "Stima del ritardo di propagazione con il modello switch-level (R equivalente, capacità di carico, FO4)"
difficoltà: bassa
---

# Ritardo di propagazione con il modello switch-level

## Metodo

1. **Resistenza dell'invertitore di riferimento** (1x: NMOS $W_o$, PMOS $2W_o$): $R_N = V_{DD}/(1.4\,I_{satn})$. Con il PMOS doppio $R_P\simeq R_N$ ([[modello-switch-level]], [[invertitore-cmos]]).
2. **Resistenza di uno stadio $k$x:** $R = R_{1x}/k$ ($R\propto1/W$).
3. **Capacità d'ingresso** di un invertitore 1x: $C_{go} = C_{G,N}+C_{G,P} = 3\,C_{G,N}$; di un $k$x: $k\,C_{go}$ ([[capacita-di-carico]]).
4. **Carico di ogni stadio:** $C_L = C_W$ (interconnessioni) $+\ \sum$ capacità d'ingresso degli stadi pilotati.
5. **Ritardo:** $t_p\simeq0.69\,R\,C_L$ (con $R_P\simeq R_N$ vale sia per $t_{pLH}$ sia per $t_{pHL}$).
6. **Unità:** kΩ × fF = ps. Controllare l'ordine di grandezza: decine di ps ([[Lez004-Richiami CMOS.pdf#page=19]]).

## Formule usate

- $t_{pLH} = 0.69R_PC$, $t_{pHL} = 0.69R_NC$ — [[modello-switch-level]] ([[Lez004-Richiami CMOS.pdf#page=9]])
- $R = V_{DD}/(1.4\,I_{sat})$ — [[modello-switch-level]] ([[Lez004-Richiami CMOS.pdf#page=10]])
- $C_G = \sum_iW_iL_iC'_{ox}$ — [[capacita-di-carico]] ([[Lez004-Richiami CMOS.pdf#page=13]])
- $FO4 = 0.69R_N\cdot4C_{go}$ — [[fo4]] ([[Lez004-Richiami CMOS.pdf#page=19]])

## Casi svolti

**Dati comuni** ([[Lez004-Richiami CMOS.pdf#page=16]]): ipotetica tecnologia con $L_{min}$ = 32 nm, $V_{DD}$ = 1 V; $W_o$ = 64 nm; NMOS $W/L$ = 64 nm/32 nm con $I_{satn}$ = 100 µA; PMOS con $W$ doppia per avere la stessa corrente massima; $C_{G,N} = 0.12\cdot10^{-15}$ F = 0.12 fF.

![[lez004-cmos-p16-esempio-invertitore.png]]
*Figura di [[Lez004-Richiami CMOS.pdf#page=16]]: invertitore 1x (PMOS $2W_o/L$, NMOS $W_o/L$) con il calcolo di $R_N$ e $R_P\simeq R_N$.*

### Caso 1 — Resistenza equivalente e capacità d'ingresso dell'invertitore 1x
**Traccia** ([[Lez004-Richiami CMOS.pdf#page=16]]): calcolare $R_N$, $R_P$ e $C_{go}$.

$$
\begin{aligned}
R_N &= \frac{V_{DD}}{1.4\,I_{satn}} && \text{p.10}\\
    &= \frac{1\ \text{V}}{1.4\cdot100\cdot10^{-6}\ \text{A}} = \frac{1}{1.4\cdot10^{-4}}\ \Omega && \text{sostituzione}\\
    &= 7142.9\ \Omega\approx7.1\ \text{k}\Omega && \\
R_P &\simeq R_N && W_P = 2W_o \Rightarrow I_{satp} = I_{satn}\\
C_{go} &= 3\,C_{G,N} = 3\cdot0.12\ \text{fF} = 0.36\ \text{fF} && C_{G,P} = 2C_{G,N}\ (W_P = 2W_o)
\end{aligned}
$$
**Risultato:** $R_N\approx R_P\approx7.1$ kΩ, $C_{go}$ = 0.36 fF ✓ (slide).

### Caso 2 — Ritardo con carico di 4 fF
**Traccia** ([[Lez004-Richiami CMOS.pdf#page=17]]): invertitore 1x con capacità di carico complessiva $C_L = 4\cdot10^{-15}$ F = 4 fF.

![[lez004-cmos-p17-esempio-carico-4ff.png]]
*Figura di [[Lez004-Richiami CMOS.pdf#page=17]]: invertitore 1x con $C_L$ verso massa sull'uscita.*

$$
\begin{aligned}
t_{pHL}\simeq t_{pLH} &\simeq 0.69\,R_NC_L && R_P\simeq R_N\\
&= 0.69\cdot7.1\cdot10^3\ \Omega\cdot4\cdot10^{-15}\ \text{F} && \text{sostituzione}\\
&= 0.69\cdot28.4\cdot10^{-12}\ \text{s} = 19.596\cdot10^{-12}\ \text{s}\approx19.6\ \text{ps} &&
\end{aligned}
$$
**Risultato:** $t_p\approx19.6$ ps ✓.
**Sanity check:** stima a corrente costante $C(V_{DD}/2)/I_{sat} = 4\,\text{fF}\cdot0.5\,\text{V}/100\,\mu\text{A} = 20$ ps, coerente ([[ritardo-di-propagazione]]).

### Caso 3 — FO4
**Traccia** ([[Lez004-Richiami CMOS.pdf#page=18]]–[[Lez004-Richiami CMOS.pdf#page=19]]): invertitore 1x che pilota 4 invertitori 1x identici.
$$
\begin{aligned}
C_L &= 4\,C_{go} = 4\cdot0.36\ \text{fF} = 1.44\ \text{fF} && \text{nessuna } C_W\\
FO4 &\simeq 0.69\cdot7.1\ \text{k}\Omega\cdot1.44\ \text{fF} = 0.69\cdot10.22\ \text{ps} = 7.05\ \text{ps}\approx7.1\ \text{ps} &&
\end{aligned}
$$
**Risultato:** FO4 ≈ 7.1 ps ✓. Non dipende da $W_o$ ([[fo4]]).

### Caso 4 — Catena di due invertitori con interconnessioni
**Traccia** ([[Lez004-Richiami CMOS.pdf#page=20]]): invertitore 1x ($2W_o$/$W_o$) che pilota un invertitore 3x ($6W_o$/$3W_o$). Capacità delle interconnessioni: $C_1$ = 4 fF all'uscita del primo stadio, $C_2$ = 12 fF all'uscita del secondo. Calcolare carichi, resistenze e ritardi dei due stadi.

![[lez004-cmos-p20-esempio-due-stadi.png]]
*Figura di [[Lez004-Richiami CMOS.pdf#page=20]]: primo stadio 1x con uscita caricata da $C_1$ = 4 fF e dall'ingresso del secondo stadio. Secondo stadio con le larghezze in rosso ($6W_o$, $3W_o$: un 3x) e uscita su $C_2$ = 12 fF. Le frecce $C_{L1}$ e $C_{L2}$ indicano i carichi visti dai due stadi.*

**Stadio 1:**
$$
\begin{aligned}
C_{L1} &= C_1 + C'' && C'' = \text{capacità d'ingresso del 3x}\\
       &= 4\ \text{fF} + 3\cdot0.36\ \text{fF} && C'' = 3\,C_{go}\\
       &= 4 + 1.08 = 5.08\ \text{fF} && \text{(slide: 5.05 fF, vedi ⚠️)}\\
R_1 &= 7.1\ \text{k}\Omega && \text{invertitore 1x}\\
t_{p1} &= 0.69\cdot7.1\ \text{k}\Omega\cdot5.08\ \text{fF} = 0.69\cdot36.07\ \text{ps} = 24.9\ \text{ps} && \text{(slide: 24.7 ps con 5.05 fF)}
\end{aligned}
$$
> ⚠️ Refuso in [[Lez004-Richiami CMOS.pdf#page=20]]: $4 + 3\times0.36 = 5.08$ fF, non 5.05 fF. Il ritardo della slide (24.7 ps) è coerente con 5.05 fF ($0.69\cdot7.1\cdot5.05 = 24.74$); con il valore corretto si ottiene 24.9 ps. La differenza è dello 0.6 % e non cambia le conclusioni.

**Stadio 2:**
$$
\begin{aligned}
C_{L2} &= C_2 = 12\ \text{fF} && \text{nessuna porta a valle}\\
R_2 &= \frac{7.1\ \text{k}\Omega}{3} = 2.37\ \text{k}\Omega && \text{3x} \Rightarrow R/3\\
t_{p2} &= 0.69\cdot2.367\ \text{k}\Omega\cdot12\ \text{fF} = 0.69\cdot28.4\ \text{ps} = 19.6\ \text{ps} &&
\end{aligned}
$$
**Risultato:** $t_{p1}\approx24.9$ ps (slide 24.7), $t_{p2}\approx19.6$ ps; stima totale ≈ 44.5 ps.
**Sanity check** (🧩): $R_2C_{L2} = (R/3)(12\ \text{fF}) = R\cdot4\ \text{fF}$, quindi lo stadio 2 ha lo stesso ritardo del Caso 2 ✓. Allargare di 3 volte lo stadio 2 compensa esattamente il suo carico triplo, al prezzo di +1.08 fF sul carico dello stadio 1.
**Confronto con la simulazione** ([[Lez004-Richiami CMOS.pdf#page=21]]): il secondo stadio risulta **più lento** del primo (🧩 lettura mia: ~28 ps e ~39 ps), perché è pilotato da un ingresso con tempo di discesa non trascurabile ([[tempi-di-salita-e-discesa]]).

## Trappole

- **Capacità d'ingresso:** va contato **anche il PMOS**. Con $W_P = 2W_N$: $C_{go} = 3\,C_{G,N}$, non $C_{G,N}$ né $2C_{G,N}$.
- **Il carico di uno stadio include l'ingresso dello stadio successivo** ($C''$ nel Caso 4), ma **non** la capacità d'ingresso dello stadio stesso.
- **Stadio $k$x:** $R$ si **divide** per $k$, la capacità d'ingresso si **moltiplica** per $k$.
- **0.69 è $\ln2$**, non $\log_{10}2$.
- **Unità:** kΩ·fF = $10^3\cdot10^{-15}$ s = ps.
- **1.4 al denominatore di $R$** ($2\cdot0.69$), da non confondere con lo 0.69 del ritardo.
- **Limite del metodo:** con ingressi lenti (stadi interni di una catena) la stima è ottimistica.

## Fonti

- [[richiami-logiche-cmos]]
- [[Lez004-Richiami CMOS.pdf#page=16]], [[Lez004-Richiami CMOS.pdf#page=17]], [[Lez004-Richiami CMOS.pdf#page=18]], [[Lez004-Richiami CMOS.pdf#page=19]], [[Lez004-Richiami CMOS.pdf#page=20]], [[Lez004-Richiami CMOS.pdf#page=21]]

_Aggiornato: 2026-09-24 — creazione da ingest Lez004-Richiami CMOS.pdf_
