---
tipo: concetto
importanza_esame: alta
prerequisiti: ["modello-switch-level", "capacita-di-carico", "dimensionamento-dei-dispositivi"]
fonti_pdf: ["Lez004-Richiami CMOS.pdf#page=18", "Lez004-Richiami CMOS.pdf#page=19"]
---

# FO4 (ritardo con fan-out 4)

## Definizione

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=18]]

Il **FO4** è il ritardo di un **invertitore driver che ha come fan-out 4 invertitori identici** a sé stesso. Si usa per avere una **stima sintetica dei ritardi in una data tecnologia**.

Per calcolarlo serve la capacità complessiva di carico «vista» dal driver:
$$C_L = 4\,C_{go}$$
dove $C_{go}$ è la **capacità di ingresso di ogni inverter** ([[capacita-di-carico]]). Non c'è capacità di interconnessione.

![[lez004-cmos-p18-fo4.png]]
*Figura di [[Lez004-Richiami CMOS.pdf#page=18]]: invertitore 1x ($2W_o/L$, $W_o/L$) la cui uscita $V_{out}$ si dirama verso gli ingressi di quattro invertitori 1x identici, disposti a scala. La freccia $C_L$ indica la capacità vista dal driver. La slide di p.19 ripete la stessa figura in formato ridotto.*

## Formule

> 🧮 Formula chiave ([[Lez004-Richiami CMOS.pdf#page=19]]):
> $$FO4 = t_p \simeq 0.69\,R_N\,C_L = 0.69\,R_N\cdot4\,C_{go}$$

Con i valori dell'esempio numerico ([[Lez004-Richiami CMOS.pdf#page=16]]): $C_L = 4\times0.36$ fF = 1.44 fF, $R_N$ = 7.1 kΩ ⇒ **FO4 ≈ 7.1 ps** ([[Lez004-Richiami CMOS.pdf#page=19]]).

## Derivazioni

### Derivazione — Valore numerico
**Fonte:** [[Lez004-Richiami CMOS.pdf#page=19]]
$$
\begin{aligned}
C_L &= 4\,C_{go} = 4\cdot0.36\ \text{fF} = 1.44\ \text{fF} && C_{go}\text{ di p.16}\\
FO4 &\simeq 0.69\,R_NC_L && t_{pHL}\approx t_{pLH}\text{ (invertitore simmetrico, p.17)}\\
    &= 0.69\cdot7.1\cdot10^{3}\ \Omega\cdot1.44\cdot10^{-15}\ \text{F} && \text{sostituzione}\\
    &= 0.69\cdot10.224\cdot10^{-12}\ \text{s} = 7.05\cdot10^{-12}\ \text{s}\approx7.1\ \text{ps} && \text{k}\Omega\cdot\text{fF} = 10^{-12}\ \text{s} = \text{ps}
\end{aligned}
$$
**Sanity check** (🧩): il carico è 1.44/4 = 0.36 volte quello di p.17 (4 fF, 19.6 ps), quindi $19.6\cdot0.36 = 7.06$ ps ✓. Che FO4 in ps ≈ $R_N$ in kΩ è una coincidenza numerica: $0.69\cdot1.44 = 0.994\approx1$.

### Derivazione — FO4 non dipende da $W_o$
**Fonte:** [[Lez004-Richiami CMOS.pdf#page=19]] (affermato: «se si aumentano le dimensioni di tutti i dispositivi si riduce $R_N$ ma si aumenta dello stesso fattore $C_L$, per cui il ritardo resta invariato»)
**Si parte da:** $R\propto1/W$ ([[modello-switch-level]]) e $C_G\propto W$ ([[capacita-di-carico]])

Si scalano tutte le larghezze di un fattore $k$ (driver e carichi):
$$
\begin{aligned}
R_N' &= \frac{R_N}{k} && R\propto 1/W\\
C_L' &= 4\,(k\,C_{go}) = k\,C_L && C_{go}\propto W\\
FO4' &= 0.69\,R_N'C_L' = 0.69\,\frac{R_N}{k}\,k\,C_L = FO4 && k \text{ si semplifica}
\end{aligned}
$$
🧩 Esplicitando i fattori: $FO4 = 0.69\cdot\dfrac{V_{DD}}{1.4\,I_{satn}}\cdot4\cdot3\,C_{G,N}$. Sia $I_{satn}$ sia $C_{G,N}$ sono proporzionali a $W_o$, quindi il rapporto $C_{G,N}/I_{satn}$ dipende solo dalla tecnologia ($V_{DD}$, $L_{min}$, $C'_{ox}$, parametri α-power).

**Conclusione della slide:** **FO4 è un parametro caratteristico della tecnologia.**

## Spiegazione

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=19]]

- **Il ritardo di una singola porta logica nelle tecnologie attuali è molto ridotto** (**decina di ps**).
- Il FO4 misura una tecnologia con un solo numero indipendente dal dimensionamento. Permette di confrontare nodi tecnologici diversi o di esprimere il ritardo di un circuito "in FO4" (🧩: l'uso come unità di misura è una lettura mia di «stima sintetica dei ritardi in una data tecnologia», p.18).
- La slide non spiega perché si scelgano proprio 4 invertitori.

> 🎯 Esame: definire il FO4; calcolarlo ($C_L = 4C_{go}$, $0.69R_NC_L$); dimostrare che non dipende da $W_o$ e dire perché è un parametro della tecnologia.

## Perché importa

È il riferimento di velocità della tecnologia. Qualunque dimensionamento "proporzionale" di una catena dà lo stesso ritardo, quindi le prestazioni si migliorano solo cambiando i **rapporti** tra le dimensioni degli stadi, o la tecnologia.

## Connessioni

- [[modello-switch-level]]: $t_p = 0.69RC$.
- [[capacita-di-carico]]: $C_L = 4C_{go}$, $C_{go} = 3C_{G,N}$.
- [[dimensionamento-dei-dispositivi]]: scalare tutto insieme non cambia il ritardo.
- [[ritardo-switch-level]]: esercizio con i numeri.
- [[electrical-effort]]: $t_{p0} = FO4/4$ ≈ 1.8 ps è il ritardo intrinseco del metodo a effort; il FO4 è un invertitore con $h = 4$ ([[Lez005-effort.pdf#page=4]]).

## Fonti

- [[richiami-logiche-cmos]]
- [[Lez004-Richiami CMOS.pdf#page=18]], [[Lez004-Richiami CMOS.pdf#page=19]]

_Aggiornato: 2026-09-24 — creazione da ingest Lez004-Richiami CMOS.pdf_
_Aggiornato: 2026-09-28 — collegamenti alla Lez005 (electrical & logical effort)_
