---
tipo: concetto
importanza_esame: alta
prerequisiti: ["transistore-mos", "pmos"]
fonti_pdf: ["Lez004-Richiami CMOS.pdf#page=2"]
---

# Porta logica CMOS (pull-up / pull-down)

## Definizione

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=2]]

Una **porta CMOS** è formata da due reti di interruttori collegate all'uscita $Y$:
- una **rete di pull-up (PUN)**, fatta di **PMOS**, tra $V_{DD}$ e l'uscita. **Si attiva quando l'uscita deve andare a livello '1'**;
- una **rete di pull-down (PDN)**, fatta di **NMOS**, tra l'uscita e massa. **Si attiva quando l'uscita è '0'**.

**Regola fondamentale:** per **qualsiasi combinazione degli ingressi**, **una e una sola** delle due reti deve essere **in conduzione**, offrendo un cammino verso l'alimentazione o verso massa. **L'altra deve essere interdetta.**

**Ogni segnale di ingresso pilota sia la rete di pull-up sia la rete di pull-down.**

![[lez004-cmos-p2-porta-cmos-pun-pdn.png]]
*Figura di [[Lez004-Richiami CMOS.pdf#page=2]]: schema a blocchi. In alto il blocco azzurro «Rete di pull-up (PUN)», collegato a $V_{DD}$; in basso il blocco grigio «Rete di pull-down (PDN)», collegato a massa. I due blocchi si incontrano nel nodo di uscita $Y$. Gli stessi ingressi $A$, $B$, $C$ entrano in entrambi i blocchi.*

## Formule

Nessuna formula in questa slide. Le conseguenze quantitative della regola sono:
- livelli logici $V_{OH} = V_{DD}$ e $V_{OL} = 0$ (visti su [[invertitore-cmos]], [[Lez004-Richiami CMOS.pdf#page=3]]);
- potenza statica ridotta al solo leakage ([[conduzione-sottosoglia]]).

## Derivazioni

### Perché la regola garantisce uscita piena e potenza statica minima
**Fonte:** [[Lez004-Richiami CMOS.pdf#page=2]] (affermato: «questa condizione garantisce che l'uscita sia $V_{DD}$ oppure 0 e che la dissipazione di potenza statica sia minimizzata»)

> 🧩 Derivazione mia (ragionamento a regime, ingressi fermi):

1. **Una sola rete conduce.** Non esiste quindi un cammino conduttivo da $V_{DD}$ a massa, e a regime non scorre corrente, a parte il leakage dei MOS spenti ([[correnti-di-leakage]]).
2. **Corrente nulla ⇒ nessuna caduta** sulla rete che conduce. Se conduce la PUN, l'uscita è collegata a $V_{DD}$ senza caduta: $Y = V_{DD}$. Se conduce la PDN: $Y = 0$.
3. **Potenza statica** $P = V_{DD}\cdot I_{statica}$ con $I_{statica}\approx I_{OFF}$: è minima, anche se non nulla ([[Lez003-MOS.pdf#page=42]]).

**Casi vietati** (🧩): se conducessero **entrambe** le reti, l'uscita sarebbe un partitore resistivo tra $V_{DD}$ e massa (valore intermedio e corrente continua). Se non conducesse **nessuna**, l'uscita resterebbe flottante.

## Spiegazione

- **Perché PMOS in alto e NMOS in basso** (🧩): l'NMOS conduce con $V_{GS} > V_T$ e ha il source verso massa, quindi può scaricare l'uscita fino a 0. Il PMOS conduce con $V_{SG} > |V_{TP}|$ e ha il source verso $V_{DD}$, quindi può caricarla fino a $V_{DD}$ ([[transistore-mos]], [[pmos]]).
- **Perché ogni ingresso va a entrambe le reti**: lo stesso segnale deve accendere un MOS in una rete e spegnerne uno nell'altra. Un ingresso alto accende gli NMOS e spegne i PMOS, e viceversa. Così le due reti realizzano funzioni **complementari**.
- La porta più semplice è l'[[invertitore-cmos]] (un solo PMOS, un solo NMOS). Le porte più generali sono le [[porte-cmos-complesse]].

> 🎯 Esame: disegnare lo schema PUN/PDN, enunciare la regola «una e una sola rete in conduzione» e le due conseguenze (uscita $V_{DD}$ o 0, potenza statica minima).

## Perché importa

È la struttura di tutte le porte della lezione. Il ritardo di una porta dipende da quale rete carica o scarica il carico ([[ritardo-di-propagazione]]). Il dimensionamento si fa rete per rete ([[dimensionamento-porte-complesse]]).

## Connessioni

- [[invertitore-cmos]]: caso minimo (PUN = 1 PMOS, PDN = 1 NMOS).
- [[porte-cmos-complesse]]: come costruire PUN e PDN da una funzione logica.
- [[pmos]], [[transistore-mos]]: dispositivi delle due reti.
- [[conduzione-sottosoglia]]: la corrente statica residua è $I_{OFF}$ della rete spenta.
- [[latch-sram]]: controesempio, perché nel latch SRAM le due reti conducono insieme (logica a rapporto) ([[Lez006-latch-registri.pdf#page=30]]).

## Fonti

- [[richiami-logiche-cmos]]
- [[Lez004-Richiami CMOS.pdf#page=2]]

_Aggiornato: 2026-09-24 — creazione da ingest Lez004-Richiami CMOS.pdf_
_Aggiornato: 2026-10-01 — collegamenti alla Lez006 (latch e registri)_
