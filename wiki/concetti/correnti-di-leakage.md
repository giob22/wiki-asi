---
tipo: concetto
importanza_esame: alta
prerequisiti: ["transistore-mos"]
fonti_pdf: ["Lez003-MOS.pdf#page=34", "Lez003-MOS.pdf#page=38"]
---

# Correnti di leakage

## Definizione

> 📄 Fonte: [[Lez003-MOS.pdf#page=35]]

In un MOS **interdetto** la corrente **non è nulla**: passano delle **correnti di perdita** (*leakage*). I meccanismi sono tre:
- **$I_1$**: leakage delle **giunzioni pn** polarizzate in inversa;
- **$I_2$**: corrente **sottosoglia** (*subthreshold*);
- **$I_3$**: **corrente di gate**, dovuta fra l'altro al **tunneling** attraverso l'ossido.

**Nelle tecnologie attuali la componente predominante è quella sottosoglia.**

![[lez003-mos-p35-leakage-meccanismi.png]]
*Figura di p.35: i tre meccanismi di leakage in un NMOS.*

## Spiegazione

> 📄 Fonte: [[Lez003-MOS.pdf#page=36]] – [[Lez003-MOS.pdf#page=38]]

| Meccanismo | Descrizione |
|---|---|
| $I_1$ — giunzioni | le giunzioni source-substrato e drain-substrato sono diodi in inversa, in cui scorre comunque una debole corrente inversa. **In genere trascurabile** |
| $I_3$ — gate | anche se il gate è isolato dall'ossido, passa corrente per **effetto tunnel**. Cresce **esponenzialmente** al ridursi di $t_{ox}$, e diventa apprezzabile nelle tecnologie più spinte. Si riduce $t_{ox}$ per aumentare $K_p \propto \varepsilon_{ox}/t_{ox}$; nei processi avanzati si usano ossidi con **costante dielettrica elevata**, che aumentano $K_p$ senza ridurre $t_{ox}$ |
| $I_2$ — sottosoglia | la corrente fra drain e source **non si azzera** quando $V_{GS}$ scende sotto $V_T$. È la componente **predominante** ([[conduzione-sottosoglia]]) |

> 🎯 Esame: i tre meccanismi di leakage; quale domina; perché si usano ossidi ad alta costante dielettrica.

## Connessioni

- [[conduzione-sottosoglia]], [[subthreshold-slope]], [[utb-soi]] (elimina $I_1$)

## Fonti

- [[caratteristiche-modelli-mos]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta_
