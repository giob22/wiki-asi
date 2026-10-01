---
tipo: concetto
importanza_esame: alta
prerequisiti: ["transistore-mos"]
fonti_pdf: ["Lez003-MOS.pdf#page=34", "Lez003-MOS.pdf#page=35", "Lez003-MOS.pdf#page=36", "Lez003-MOS.pdf#page=37", "Lez003-MOS.pdf#page=38"]
---

# Correnti di leakage

## Definizione

> 📄 Fonte: [[Lez003-MOS.pdf#page=34]], [[Lez003-MOS.pdf#page=35]]

Purtroppo **in un MOS in interdizione la corrente non è nulla**: passano **correnti di perdita**, dette **leakage**. Esistono **diversi meccanismi di leakage** in un dispositivo MOS:
- **$I_1$**: leakage dovuto alle **giunzioni pn inversamente polarizzate**;
- **$I_2$**: leakage dovuto alle **correnti sotto-soglia** (*subthreshold*);
- **$I_3$**: **corrente di gate**, dovuta a diversi meccanismi, tra cui il **tunneling attraverso l'ossido**.

> 🧮 **La componente di leakage predominante nelle attuali tecnologie è quella dovuta alle correnti sottosoglia** ($I_2$) ([[Lez003-MOS.pdf#page=35]], ribadito in [[Lez003-MOS.pdf#page=38]]).

![[lez003-mos-p35-leakage-meccanismi.png]]
*Figura di [[Lez003-MOS.pdf#page=35]], ripetuta a pp. 36–38 evidenziando ogni volta un meccanismo: NMOS con Source, Gate, Drain, regioni $n^+$, substrato p e contatto di substrato. $I_1$ scende obliquamente dalla giunzione di drain verso il substrato; $I_2$ scorre orizzontalmente sotto il gate, dal drain verso il source; $I_3$ attraversa verticalmente l'ossido dal gate verso il canale/substrato.*

La sezione del PDF si apre con il titolo «Correnti di leakage» ([[Lez003-MOS.pdf#page=34]]). Dopo le caratteristiche in conduzione ([[effetti-di-canale-corto]]) si passa al MOS **spento**.

## I₁ — Giunzioni pn polarizzate inversamente

> 📄 Fonte: [[Lez003-MOS.pdf#page=36]]

Le giunzioni **Source-Substrato** e **Drain-Substrato** sono **diodi polarizzati inversamente** (per come si collega il body, [[transistore-mos]]). In essi scorre comunque una **debole corrente di saturazione inversa**. **Questa componente è generalmente trascurabile.**

Nei dispositivi SOI questa componente **si azzera**, perché il canale poggia su un isolante e non ci sono giunzioni con il substrato ([[utb-soi]], [[Lez003-MOS.pdf#page=52]]).

## I₃ — Corrente di gate

> 📄 Fonte: [[Lez003-MOS.pdf#page=37]]

- Anche se il gate è separato dal canale da uno strato isolante di ossido, passa corrente di gate per **effetto tunnel**.
- **La corrente di gate aumenta esponenzialmente al ridursi dello spessore dell'ossido $t_{ox}$** e può diventare apprezzabile nelle tecnologie più spinte.
- Motivo: si tende a **ridurre $t_{ox}$ per aumentare il fattore $K_p$** dei dispositivi, perché $K_p \propto \varepsilon_{ox}/t_{ox}$.
- **Nei processi più avanzati si usano ossidi con elevate costanti dielettriche** (*high-k*), per **aumentare $K_p$ senza ridurre $t_{ox}$**.

> 📌 Qui $K_p$ indica il fattore di corrente in generale (la $K'$ di [[Lez003-MOS.pdf#page=7]], $K' = \mu C'_{ox} = \mu\varepsilon_{ox}/t_{ox}$), non specificamente quello del PMOS.

### Derivazione — Perché un ossido high-k risolve il compromesso
> 🧩 Derivazione mia, da $K'\propto C'_{ox} = \varepsilon_{ox}/t_{ox}$ ([[Lez003-MOS.pdf#page=6]], [[Lez003-MOS.pdf#page=37]])

Obiettivo: raddoppiare $C'_{ox}$, e quindi $K'$ e la corrente.
- **Strada 1:** dimezzare $t_{ox}$ con lo stesso materiale. $C'_{ox} = \varepsilon_{ox}/(t_{ox}/2) = 2\varepsilon_{ox}/t_{ox}$ ✓, ma il tunneling cresce **esponenzialmente** al calare di $t_{ox}$ e $I_3$ esplode.
- **Strada 2:** usare un ossido con $\varepsilon'_{ox} = 2\varepsilon_{ox}$ e lo stesso $t_{ox}$. $C'_{ox} = 2\varepsilon_{ox}/t_{ox}$ ✓, **stessa capacità** della strada 1, ma lo spessore fisico (quello che conta per il tunneling) resta invariato.

## I₂ — Leakage sottosoglia

> 📄 Fonte: [[Lez003-MOS.pdf#page=38]]

- La **corrente sottosoglia** è la **componente predominante** nelle attuali tecnologie.
- **La corrente tra drain e source non si azzera completamente quando $V_{GS}$ scende al di sotto della tensione di soglia $V_T$.**

Modello, $I_{OFF}$ e subthreshold slope → [[conduzione-sottosoglia]], [[subthreshold-slope]].

> 🎯 Esame: elencare i tre meccanismi con il loro nome ($I_1$, $I_2$, $I_3$), dire quale domina oggi, perché $I_3$ cresce assottigliando l'ossido e cosa sono gli ossidi high-k.

## Perché importa

Il leakage non si ferma quando il circuito non commuta: produce **dissipazione di potenza statica non trascurabile** ([[Lez003-MOS.pdf#page=42]]). Contenerlo è uno degli scopi dichiarati delle [[nuove-generazioni-mos]] ([[Lez003-MOS.pdf#page=48]]).

## Connessioni

- [[conduzione-sottosoglia]]: modello quantitativo di $I_2$.
- [[subthreshold-slope]]: parametro che controlla $I_2$.
- [[transistore-mos]]: giunzioni pn (per $I_1$) e ossido di gate (per $I_3$).
- [[utb-soi]], [[finfet]]: soluzioni tecnologiche contro il leakage.
- [[dipendenza-dalla-temperatura]]: $I_{OFF}$ cresce con $T$.
- [[latch-statico]]: il latch dinamico (porta di trasmissione + capacità) perde il dato per le correnti di leakage ([[Lez006-latch-registri.pdf#page=3]]).

## Fonti

- [[caratteristiche-modelli-mos]]
- [[Lez003-MOS.pdf#page=34]], [[Lez003-MOS.pdf#page=35]], [[Lez003-MOS.pdf#page=36]], [[Lez003-MOS.pdf#page=37]], [[Lez003-MOS.pdf#page=38]]

_Aggiornato: 2026-09-24 — creazione da ingest Lez003-MOS.pdf; revisione di copertura totale vs PDF_
_Aggiornato: 2026-10-01 — collegamenti alla Lez006 (latch e registri)_
