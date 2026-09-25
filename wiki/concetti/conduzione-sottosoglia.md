---
tipo: concetto
importanza_esame: alta
prerequisiti: ["correnti-di-leakage", "dibl", "modello-mos-primo-ordine"]
fonti_pdf: ["Lez003-MOS.pdf#page=39", "Lez003-MOS.pdf#page=40", "Lez003-MOS.pdf#page=41", "Lez003-MOS.pdf#page=42"]
---

# Conduzione sotto-soglia e corrente di OFF

## Definizione

> 📄 Fonte: [[Lez003-MOS.pdf#page=39]]

La **conduzione sotto-soglia** è il regime di **"debole inversione"**: per $V_{GS} < V_T$ il MOS non è completamente spento e conduce una corrente che dipende **esponenzialmente** da $V_{GS}$. È il meccanismo $I_2$ delle [[correnti-di-leakage]], il dominante nelle tecnologie attuali.

## Formule

### Corrente sottosoglia

> 🧮 Formula chiave ([[Lez003-MOS.pdf#page=39]]):
> $$I_D \approx I_{D0}\,e^{\frac{V_{GS}-V_T}{nV_{th}}}\left(1-e^{\frac{-V_{DS}}{V_{th}}}\right)$$

| Simbolo | Significato | Unità / valore |
|---|---|---|
| $V_T$ | tensione di soglia | V |
| $V_{th}$ | **tensione termica**, $V_{th} = kT/q$ | 26 mV a temperatura ambiente |
| $n$ | costante | adimensionale, tra 1 e 2 |
| $I_{D0}$ | corrente che scorre per $V_{GS} = V_T$ e $V_{DS}\gg V_{th}$ | A |

($k$ = costante di Boltzmann, $T$ = temperatura assoluta, $q$ = carica dell'elettrone.)

> ⚠️ Contraddizione (interna): qui $V_{th} = 26$ mV; in [[Lez003-MOS.pdf#page=43]] si usa $V_{th} = 25$ mV. $kT/q$ vale 25.85 mV a 300 K, quindi 26 mV è l'arrotondamento corretto. 25 mV è un arrotondamento di comodo che dà $S\approx60n$ mV (vedi [[subthreshold-slope]]). La differenza cambia $S$ del 4 %.

### Con DIBL ed effetto body

> 📄 Fonte: [[Lez003-MOS.pdf#page=40]]

Considerando la dipendenza della soglia da $V_{DS}$ ([[dibl]]) e da $V_{SB}$ (effetto body, [[modello-mos-primo-ordine]]):
$$I_D \approx I_{D0}\,e^{\frac{V_{GS}-V_{TO}+\eta V_{DS}-k_\gamma V_{SB}}{nV_{th}}}\left(1-e^{\frac{-V_{DS}}{V_{th}}}\right)$$
Se **$V_{DS}$ supera un centinaio di mV** il termine tra parentesi è circa **unitario** e:

> 🧮 Formula chiave ([[Lez003-MOS.pdf#page=40]]):
> $$I_D \approx I_{D0}\,e^{\frac{V_{GS}-V_{TO}+\eta V_{DS}-k_\gamma V_{SB}}{nV_{th}}}$$

### Corrente di OFF

> 📄 Fonte: [[Lez003-MOS.pdf#page=41]], [[Lez003-MOS.pdf#page=42]]

**La corrente che passa per $V_{GS} = 0$ si chiama OFF-current.**

> 🧮 Formula chiave ([[Lez003-MOS.pdf#page=42]]):
> $$I_{OFF} \approx I_{D0}\,e^{\frac{-V_{TO}+\eta V_{DS}-k_\gamma V_{SB}}{nV_{th}}}$$

**$I_{OFF}$ comporta una dissipazione di potenza statica non trascurabile!**

## Derivazioni

### Derivazione — Esponente con DIBL ed effetto body
**Fonte:** [[Lez003-MOS.pdf#page=40]] (risultato dato)
**Si parte da:** la formula di p.39 e $V_T \approx V_{TO}-\eta V_{DS}+k_\gamma V_{SB}$ (combinazione di [[Lez003-MOS.pdf#page=7]] e [[Lez003-MOS.pdf#page=22]])
$$
\begin{aligned}
V_{GS}-V_T &= V_{GS}-(V_{TO}-\eta V_{DS}+k_\gamma V_{SB}) && \text{sostituisco la soglia}\\
&= V_{GS}-V_{TO}+\eta V_{DS}-k_\gamma V_{SB} && \text{distribuisco il segno meno ✓}
\end{aligned}
$$
**Lettura dei segni:** $+\eta V_{DS}$: più tensione sul drain ⇒ soglia più bassa ⇒ **più** leakage. $-k_\gamma V_{SB}$: source sopra il substrato ⇒ soglia più alta ⇒ **meno** leakage.

### Derivazione — «Se $V_{DS}$ > 100 mV il termine in parentesi è circa 1»
**Fonte:** [[Lez003-MOS.pdf#page=40]] (affermato)
$$
\begin{aligned}
1-e^{-V_{DS}/V_{th}}\Big|_{V_{DS}=100\,\text{mV}} &= 1-e^{-100/26} = 1-e^{-3.85} = 1-0.0214 = 0.979 && V_{th} = 26\ \text{mV}\\
\Big|_{V_{DS}=V_{DD}\approx1\,\text{V}} &= 1-e^{-38.5}\approx 1-2\cdot10^{-17} && \text{del tutto trascurabile}
\end{aligned}
$$
**Risultato:** già a 100 mV l'errore è del 2 %. Nel MOS spento di una porta logica $V_{DS}$ vale tipicamente $V_{DD}$, quindi il fattore è 1 a tutti gli effetti.

![[grafico-sottosoglia-fattore-vds.svg]]
*🧩 Grafico mio del fattore $(1-e^{-V_{DS}/V_{th}})$ di [[Lez003-MOS.pdf#page=39]]. Sale come un transitorio RC con "costante" $V_{th}$ = 26 mV: vale 0.632 a $V_{DS} = V_{th}$ e 0.979 a 100 mV (≈ 4 $V_{th}$). Oltre è praticamente 1. Per questo a p.40 si può scartare.*

### Derivazione — $I_{OFF}$ da $I_D$
**Fonte:** [[Lez003-MOS.pdf#page=42]]
Si pone $V_{GS} = 0$ nella formula semplificata di p.40:
$$I_{OFF} = I_D\big|_{V_{GS}=0} \approx I_{D0}\,e^{\frac{0-V_{TO}+\eta V_{DS}-k_\gamma V_{SB}}{nV_{th}}} = I_{D0}\,e^{\frac{-V_{TO}+\eta V_{DS}-k_\gamma V_{SB}}{nV_{th}}}\ ✓$$
Senza DIBL e con source al potenziale del substrato ($\eta V_{DS}$ trascurato, $V_{SB}=0$) diventa la forma di [[Lez003-MOS.pdf#page=47]]: $I_{OFF}\approx I_{D0}e^{-V_T/(nV_{th})}$.

## Spiegazione

![[lez003-mos-p41-sottosoglia-semilog.png]]
*Figura di [[Lez003-MOS.pdf#page=41]]: $I_{ds}$ in funzione di $V_{gs}$ (0–1 V) in **scala semilogaritmica** (da 1 nA a 10 mA). A sinistra di $V_t$ (≈ 0.3 V) c'è la **Subthreshold region**, dove la curva è una **retta**, cioè la corrente è esponenziale in $V_{GS}$, con **Subthreshold Slope S = 100 mV/decade**. A destra della linea tratteggiata c'è la **Saturation Region** ($V_{ds}$ = 1.0 V), dove la curva si piega e cresce lentamente. In basso a sinistra la freccia **Off current** indica il valore a $V_{GS} = 0$, circa 10 nA.*

- **Perché la scala semilogaritmica** ([[Lez003-MOS.pdf#page=41]]): serve a vedere l'andamento di $I_D$ sotto la soglia. In scala lineare le correnti di nA sarebbero schiacciate sullo zero. In scala log un'esponenziale diventa una retta.
- **Sotto-soglia la corrente aumenta esponenzialmente con $V_{GS}$.** La **pendenza sottosoglia** (*subthreshold slope*, $S$) è **l'aumento da dare a $V_{GS}$ per moltiplicare $I_D$ di un fattore 10** → [[subthreshold-slope]].

![[grafico-sottosoglia-semilog.svg]]
*🧩 Grafico mio. Sotto soglia: formula di [[Lez003-MOS.pdf#page=40]] in base 10 ([[Lez003-MOS.pdf#page=44]]), con $V_T$ = 0.3 V e $I_{D0}$ = 10 µA letti dalla figura di [[Lez003-MOS.pdf#page=45]]. Sopra soglia ho raccordato a mano l'[[alpha-power-law]] con i parametri di p.27 a $V_{DS}$ = 1 V: è un raccordo illustrativo, non un modello del corso. Il triangolo mostra che +100 mV su $V_{GS}$ moltiplicano $I_D$ per 10. Con $S$ = 100 mV/decade la corrente scende di 3 decadi da $V_T$ a 0 e $I_{OFF}$ = 10 nA, come nella figura della slide. Con $S$ = 70 mV/decade (curva verde) $I_{OFF}$ scende a circa 0.5 nA a parità di $I_{D0}$. Tratteggio: l'esponenziale prolungata oltre $V_T$, dove la formula non vale più.*

![[lez003-mos-p42-ioff-inverter.png]]
*Figura di [[Lez003-MOS.pdf#page=42]]: a sinistra lo stesso grafico semilog, con l'**Off current** indicata a $V_{gs} = 0$. Sotto, un **inverter CMOS** (PMOS in alto verso l'alimentazione, NMOS in basso verso massa) con l'ingresso collegato a massa. La freccia rossa verso il basso attraversa l'NMOS.*

> 🧩 Lettura mia del circuito di p.42: con ingresso a 0 l'NMOS ha $V_{GS} = 0$ e dovrebbe essere spento; il PMOS è acceso e porta l'uscita a $V_{DD}$. L'NMOS spento ha quindi $V_{DS} = V_{DD}$ ai capi e conduce $I_{OFF}$ (freccia rossa), dall'alimentazione a massa attraverso il PMOS acceso. Questa corrente scorre **sempre**, anche senza commutazioni, e dissipa una potenza statica $P_{stat}\approx V_{DD}\,I_{OFF}$ per ogni porta. Moltiplicata per i milioni o miliardi di porte di un chip non è trascurabile. Con $V_{DS} = V_{DD}$ il DIBL ($+\eta V_{DD}$ all'esponente) peggiora ancora le cose.

> 🎯 Esame: scrivere la corrente sottosoglia e spiegare ogni simbolo; perché il fattore in parentesi si trascura; definire $I_{OFF}$ e dire perché causa potenza statica; ruolo di DIBL ed effetto body nell'esponente.

## Perché importa

Mostra che il MOS **non è un interruttore ideale**: la corrente di spegnimento dipende esponenzialmente da $V_T$, $n$, $T$ e $V_{DS}$. Ridurre $V_T$ per avere più corrente in conduzione fa esplodere $I_{OFF}$: è il compromesso che porta alle [[nuove-generazioni-mos]].

## Connessioni

- [[correnti-di-leakage]]: questa è la componente $I_2$, la dominante.
- [[subthreshold-slope]]: $S = nV_{th}\ln10$ e rapporto $I_{D0}/I_{OFF}$.
- [[dibl]]: termine $+\eta V_{DS}$.
- [[modello-mos-primo-ordine]]: effetto body $k_\gamma V_{SB}$; il level 1 prevede invece corrente nulla sotto soglia.
- [[dipendenza-dalla-temperatura]]: $V_{th}\propto T$ ⇒ $I_{OFF}$ cresce esponenzialmente con $T$.
- [[pmos]]: l'inverter CMOS di p.42.
- [[porta-logica-cmos]]: con una sola rete in conduzione la potenza statica si riduce al leakage della rete spenta ([[Lez004-Richiami CMOS.pdf#page=2]]).

## Fonti

- [[caratteristiche-modelli-mos]]
- [[Lez003-MOS.pdf#page=39]], [[Lez003-MOS.pdf#page=40]], [[Lez003-MOS.pdf#page=41]], [[Lez003-MOS.pdf#page=42]]

_Aggiornato: 2026-09-24 — creazione da ingest Lez003-MOS.pdf; revisione di copertura totale vs PDF_
_Aggiornato: 2026-09-24 — collegamenti alla Lez004 (logiche CMOS)_
