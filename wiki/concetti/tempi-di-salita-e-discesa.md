---
tipo: concetto
importanza_esame: media
prerequisiti: ["ritardo-di-propagazione", "modello-switch-level"]
fonti_pdf: ["Lez004-Richiami CMOS.pdf#page=21", "Lez004-Richiami CMOS.pdf#page=22"]
---

# Tempi di salita e di discesa

## Definizione

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=22]]

- **Tempo di discesa $t_{FALL}$** di un segnale digitale: il tempo necessario perché il segnale **passi dal 90 % del valore massimo al 10 %**.
- **Tempo di salita $t_{RISE}$**: il tempo necessario perché il segnale **passi dal 10 % del valore massimo al 90 %**.

Con segnali CMOS il valore massimo è $V_{DD}$: le soglie sono $0.9\,V_{DD}$ e $0.1\,V_{DD}$.

![[lez004-cmos-p22-tempi-salita-discesa.png]]
*Figura di [[Lez004-Richiami CMOS.pdf#page=22]]: forma d'onda V(out1) della simulazione di p.21 (asse 0–630 ps). Linee verdi tratteggiate a $90\%\,V_{DD}$ (0.9 V) e $10\%\,V_{DD}$ (0.1 V). Il fronte di discesa iniziale è misurato da $t_{FALL}$, il fronte di salita intorno a 510–580 ps da $t_{RISE}$. 🧩 Lettura mia dalla griglia (±3 ps): $t_{FALL}\approx58$ ps (0.9 V a ~18 ps, 0.1 V a ~76 ps), $t_{RISE}\approx61$ ps.*

## Formule

Le slide danno solo le definizioni. Nel [[modello-switch-level]] i tempi si possono calcolare dall'esponenziale di [[Lez004-Richiami CMOS.pdf#page=9]]:
$$t_{RISE} = RC\ln9\approx2.2\,RC\qquad t_{FALL} = RC\ln9\approx2.2\,RC\quad(🧩)$$

## Derivazioni

### Derivazione — $t_{RISE}$ nel modello RC
> 🧩 Derivazione mia: applica la definizione di p.22 alla carica RC di p.9; serve a legare $t_{RISE}$ ai parametri già visti.

**Si parte da:** $v_O(t) = V_{DD}(1-e^{-t/RC})$ ([[Lez004-Richiami CMOS.pdf#page=9]])
$$
\begin{aligned}
0.1\,V_{DD} &= V_{DD}(1-e^{-t_{10}/RC}) \ \Rightarrow\ t_{10} = RC\ln\tfrac{1}{0.9} = RC\ln\tfrac{10}{9} = 0.105\,RC && \text{istante del 10 \%}\\
0.9\,V_{DD} &= V_{DD}(1-e^{-t_{90}/RC}) \ \Rightarrow\ t_{90} = RC\ln\tfrac{1}{0.1} = RC\ln10 = 2.303\,RC && \text{istante del 90 \%}\\
t_{RISE} &= t_{90}-t_{10} = RC\left(\ln10-\ln\tfrac{10}{9}\right) = RC\ln9 = 2.197\,RC && \text{differenza di logaritmi}
\end{aligned}
$$
Per la scarica $v_O = V_{DD}e^{-t/RC}$ i calcoli sono speculari e danno lo stesso $t_{FALL} = RC\ln9$.

**Numeri** (primo stadio di [[Lez004-Richiami CMOS.pdf#page=20]]: $R$ = 7.1 kΩ, $C_{L1}$ = 5.08 fF): $RC$ = 36.1 ps ⇒ $t_{FALL}\approx2.2\cdot36.1$ = 79 ps.
**Sanity check:** la simulazione (p.22) dà circa 58 ps. Stesso ordine di grandezza; il modello RC sovrastima. 🧩 Il motivo si vede nella figura: nella prima parte il fronte è quasi una **rampa lineare**, perché il MOS in saturazione eroga una corrente circa costante ([[ritardo-di-propagazione]]). Solo verso la fine compare la "coda" esponenziale. L'RC equivalente è tarato per dare il ritardo giusto a 50 %, non la forma d'onda intera.

## Spiegazione

### Perché i tempi di salita e discesa contano
> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=21]]

Nell'esempio a due stadi la simulazione mostra che il **secondo stadio è più lento del previsto**, perché **è pilotato da un segnale di ingresso non ideale, con tempi di salita e di discesa non trascurabili**. Questo **aumenta sensibilmente il ritardo** rispetto alla stima analitica, che suppone un gradino ([[ritardo-di-propagazione]], figura di p.21).

🧩 Intuizione: con un ingresso a rampa, all'attraversamento di $V_{DD}/2$ il MOS che deve condurre non ha ancora $|V_{GS}| = V_{DD}$ e quindi eroga meno corrente di $I_{sat}$. Inoltre il MOS opposto non è ancora spento e sottrae corrente. Entrambi gli effetti allungano la commutazione.

**Il modo in cui i tool di valutazione dei ritardi dei sistemi digitali tengono conto di questo fenomeno sarà visto più avanti nel corso** (p.21).

> 🎯 Esame: definire $t_{RISE}$ e $t_{FALL}$ (soglie 10 %/90 %); spiegare perché un ingresso lento aumenta il ritardo rispetto alla stima con ingresso a gradino.

## Perché importa

Il ritardo di una porta dipende anche dalla **pendenza del suo ingresso**, cioè dal $t_{RISE}$/$t_{FALL}$ prodotto dalla porta precedente. È il limite principale della stima $0.69RC$ per le catene di porte.

## Connessioni

- [[ritardo-di-propagazione]]: definizione a 50 % e limiti della stima.
- [[modello-switch-level]]: stesso transitorio RC ($t_p = 0.69RC$, $t_{RISE}\approx2.2RC$).
- [[ritardo-switch-level]]: esempio a due stadi (caso 4).
- [[ritardo-su-un-cammino]]: il metodo a effort ha lo stesso limite, cioè suppone ingressi che cambiano istantaneamente ([[Lez005-effort.pdf#page=11]]).
- [[celle-standard]]: le librerie caratterizzano il ritardo anche in funzione del tempo di salita dell'ingresso ($t_p = t_0 + k_CC + k_TT$, [[Lez002-TecnicheDiProgetto.pdf#page=34]]).

## Fonti

- [[richiami-logiche-cmos]]
- [[Lez004-Richiami CMOS.pdf#page=21]], [[Lez004-Richiami CMOS.pdf#page=22]]

_Aggiornato: 2026-09-24 — creazione da ingest Lez004-Richiami CMOS.pdf_
_Aggiornato: 2026-09-28 — collegamenti alla Lez005 (electrical & logical effort)_
_Aggiornato: 2026-10-02 — collegamenti alle Lez001/Lez002_
