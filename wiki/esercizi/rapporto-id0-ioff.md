---
tipo: esercizio
argomento: "Subthreshold slope, rapporto I_D0/I_OFF e corrente di OFF"
difficoltà: bassa
---

# Subthreshold slope e rapporto $I_{D0}/I_{OFF}$

## Metodo

1. **Se serve $S$** e sono dati $n$ e la temperatura: $S = nV_{th}\ln10$, con $V_{th} = kT/q$ (≈ 26 mV a temperatura ambiente; le slide usano anche 25 mV, cioè $S\approx60n$ mV) ([[subthreshold-slope]], [[Lez003-MOS.pdf#page=43]]).
2. **Semplificare la soglia** secondo le ipotesi della traccia: senza DIBL e con $V_{SB} = 0$ si ha $V_T = V_{T0}$. Altrimenti $V_T = V_{T0}-\eta V_{DS}+k_\gamma V_{SB}$ ([[Lez003-MOS.pdf#page=40]]).
3. **Numero di decadi** tra conduzione alla soglia e spegnimento: $V_T/S$.
4. **Rapporto:** $I_{D0}/I_{OFF} = 10^{V_T/S}$ ([[Lez003-MOS.pdf#page=45]]).
5. **Correnti assolute**, se è dato uno dei due valori: $I_{OFF} = I_{D0}\,10^{-V_T/S}$ oppure $I_{D0} = I_{OFF}\,10^{V_T/S}$ ([[Lez003-MOS.pdf#page=44]]). Per un $V_{GS}$ qualsiasi sotto soglia: $I_D = I_{D0}\,10^{(V_{GS}-V_T)/S}$.
6. **Verifica:** unità coerenti (mV con mV) e senso fisico: $S$ più piccola o $V_T$ più grande danno un rapporto più grande.

## Formule usate

- $S = nV_{th}\ln10$ — [[subthreshold-slope]] ([[Lez003-MOS.pdf#page=43]])
- $I_D \approx I_{D0}\,10^{(V_{GS}-V_T)/S}$, $I_{OFF} = I_{D0}10^{-V_T/S}$ — [[subthreshold-slope]] ([[Lez003-MOS.pdf#page=44]])
- $I_{D0}/I_{OFF} = 10^{V_T/S}$ — [[subthreshold-slope]] ([[Lez003-MOS.pdf#page=45]])
- $I_{OFF}\approx I_{D0}e^{(-V_{TO}+\eta V_{DS}-k_\gamma V_{SB})/(nV_{th})}$ — [[conduzione-sottosoglia]] ([[Lez003-MOS.pdf#page=42]])

## Casi svolti

### Caso 1 — Subthreshold slope di un CMOS standard
**Traccia** ([[Lez003-MOS.pdf#page=43]]): temperatura ambiente, $n\approx1.7$. Quanto vale $S$?

**Dati:** $V_{th} = 25$ mV (valore della slide), $n = 1.7$, $\ln10 = 2.3026$.
$$
\begin{aligned}
S &= nV_{th}\ln10 && \text{formula}\\
  &= 1.7\cdot25\ \text{mV}\cdot2.3026 && \text{sostituzione}\\
  &= 42.5\ \text{mV}\cdot2.3026 = 97.9\ \text{mV/decade} \approx 100\ \text{mV/decade} &&
\end{aligned}
$$
**Risultato:** $S\approx100$ mV/decade ✓ (slide: «$S\approx100$ mV»). Con $V_{th} = 26$ mV: 101.8 mV/decade, stessa conclusione.

### Caso 2 — Esempio di p.46, $S$ = 100 mV
**Traccia** ([[Lez003-MOS.pdf#page=46]]): dispositivo con $V_{T0}$ = 250 mV e $S$ = 100 mV. Si trascura l'effetto di $V_{DS}$ sulla soglia e il source è allo stesso potenziale del substrato. Calcolare $I_{D0}/I_{OFF}$.

**Passo 1 — soglia:** niente DIBL ($\eta V_{DS}$ trascurato) e $V_{SB} = 0$, quindi $V_T = V_{T0} = 250$ mV.
**Passo 2 — decadi:** $V_T/S = 250/100 = 2.5$.
**Passo 3 — rapporto:**
$$
\frac{I_{D0}}{I_{OFF}} = 10^{2.5} = 10^2\cdot10^{0.5} = 100\cdot3.162 = 316.2
$$
**Risultato:** $I_{D0}/I_{OFF}\approx316$. La slide scrive «$\simeq330$»: è un arrotondamento per eccesso (+4 %).
**Sanity check:** 2.5 decadi, cioè tra 100 (2 decadi) e 1000 (3 decadi) ✓.

### Caso 3 — Stesso dispositivo con $S$ = 70 mV
**Traccia** ([[Lez003-MOS.pdf#page=46]]): «Cosa accade se $S$ = 70 mV?»
$$
\begin{aligned}
\frac{V_T}{S} &= \frac{250}{70} = 3.571 && \text{decadi}\\
\frac{I_{D0}}{I_{OFF}} &= 10^{3.571} = 10^3\cdot10^{0.571} = 1000\cdot3.728 = 3728 \approx 3700 &&
\end{aligned}
$$
**Risultato:** $\approx3700$ ✓ come la slide.
**Confronto con il Caso 2:** $3728/316.2 = 11.8$, cioè $10^{3.571-2.5} = 10^{1.071}$. Passando da 100 a 70 mV/decade, **a parità di $I_{D0}$** (stessa corrente alla soglia, quindi circa la stessa conduzione), la corrente di OFF si riduce di circa **12 volte**. Da qui la conclusione della slide: *ridurre $S$ è molto importante per limitare il leakage a parità di corrente in conduzione*.

![[grafico-id0-ioff-vs-s.svg]]
*🧩 Il rapporto in funzione di $S$ con $V_T$ = 250 mV: i due casi sono i punti evidenziati.*

### Caso 4 — Coerenza dei valori della figura di p.45
**Traccia** ([[Lez003-MOS.pdf#page=45]], valori letti dalla figura): $I_{D0}\approx10\,\mu$A a $V_T\approx0.3$ V, $S$ = 100 mV/decade. Quanto vale $I_{OFF}$?
$$I_{OFF} = I_{D0}\,10^{-V_T/S} = 10\,\mu\text{A}\cdot10^{-300/100} = 10\,\mu\text{A}\cdot10^{-3} = 10\ \text{nA}$$
**Risultato:** 10 nA ✓ con la freccia «$I_{OFF}$» della figura.

## Trappole

- **Base del logaritmo:** $S$ è definita per un fattore **10**. Con la formula in base $e$ serve $nV_{th}$, con quella in base 10 serve $S$: non mescolarle ($nV_{th} = S/\ln10$, non $S$).
- **Unità:** $V_T$ e $S$ nella **stessa** unità (entrambe in mV o entrambe in V) prima di dividere.
- **Ipotesi sulla soglia:** se la traccia non dice di trascurarli, DIBL ed effetto body cambiano $V_T$. Il DIBL la **abbassa** ($-\eta V_{DS}$), aumentando $I_{OFF}$; l'effetto body la **alza**.
- **$V_{th}$ vs $V_T$:** $V_{th}$ = tensione **termica** (26 mV), $V_T$ = tensione di **soglia**. Hanno simboli quasi uguali.
- **Arrotondamenti della slide:** $10^{2.5} = 316$, non 330.

## Fonti

- [[subthreshold-slope]], [[conduzione-sottosoglia]]
- [[Lez003-MOS.pdf#page=43]], [[Lez003-MOS.pdf#page=44]], [[Lez003-MOS.pdf#page=45]], [[Lez003-MOS.pdf#page=46]]

_Aggiornato: 2026-09-24 — creazione da ingest Lez003-MOS.pdf_
