---
tipo: concetto
importanza_esame: alta
prerequisiti: ["modello-mos-primo-ordine"]
fonti_pdf: ["Lez003-MOS.pdf#page=9", "Lez003-MOS.pdf#page=10", "Lez003-MOS.pdf#page=11", "Lez003-MOS.pdf#page=12", "Lez003-MOS.pdf#page=20", "Lez003-MOS.pdf#page=21"]
---

# Effetti di canale corto

## Definizione

> 📄 Fonte: [[Lez003-MOS.pdf#page=9]], [[Lez003-MOS.pdf#page=10]], [[Lez003-MOS.pdf#page=12]]

Gli **effetti di canale corto** sono i fenomeni fisici che, nei dispositivi con $L$ piccola, rendono le caratteristiche del MOS **sensibilmente diverse** da quelle del [[modello-mos-primo-ordine]]. Il modello del primo ordine vale per dispositivi a **"canale lungo"** con $L > 1\,\mu\text{m}$. I dispositivi attuali hanno $L$ di **decine di nm o anche meno**, e **le differenze sono tanto più marcate quanto più piccola è $L$** ([[Lez003-MOS.pdf#page=9]]).

Per descrivere i limiti del modello del primo ordine bisogna accennare a questi fenomeni e alla loro influenza sulle caratteristiche ([[Lez003-MOS.pdf#page=10]]). La sezione del PDF si intitola **«Caratteristiche in conduzione»** ([[Lez003-MOS.pdf#page=11]]): gli effetti descritti riguardano il MOS **acceso**. Il MOS spento è trattato in [[correnti-di-leakage]].

I **fenomeni più rilevanti** rispetto al modello elementare sono ([[Lez003-MOS.pdf#page=12]]):
1. **saturazione della velocità dei portatori** → [[saturazione-della-velocita]];
2. **dipendenza della mobilità da $V_{GS}$** → [[degradazione-della-mobilita]];
3. **Drain Induced Barrier Lowering (DIBL)** → [[dibl]].

I primi due sono le due facce della **degradazione della mobilità** ([[Lez003-MOS.pdf#page=14]]): $\mu$ cala al crescere di $V_{DS}$ (saturazione della velocità) e al crescere di $V_{GS}$.

## Caratteristiche di un dispositivo reale (45 nm)

> 📄 Fonte: [[Lez003-MOS.pdf#page=9]]

![[lez003-mos-p9-iv-45nm.png]]
*Figura di [[Lez003-MOS.pdf#page=9]]: caratteristiche $I_D$–$V_{DS}$ di un NMOS da 45 nm con $V_{DD} = 1.1$ V, $L = 45$ nm, $W = 450$ nm. $V_{DS}$ va da 0 a 1.0 V, $I_D$ da 0 a 600 µA (tacche ogni 60 µA). Sono etichettate le curve $V_{GS}$ = 1.0 V (la più alta), 0.8 V e 0.6 V. Le curve intermedie, da quelle etichette, sono a passi di 0.1 V. Le curve più basse corrispondono a $V_{GS}$ vicine o inferiori alla soglia.*

Rispetto al level 1 ([[Lez003-MOS.pdf#page=8]]) si notano subito tre cose:
- non c'è un ginocchio netto fra triodo e saturazione: la transizione è graduale;
- in "saturazione" la corrente **continua a crescere** con $V_{DS}$ (pendenza marcata);
- le curve sono circa **equispaziate** invece che sempre più distanti.

## Sintesi: limitazioni del modello a canale lungo

> 📄 Fonte: [[Lez003-MOS.pdf#page=20]]

![[lez003-mos-p20-limitazioni-canale-lungo.png]]
*Figura di [[Lez003-MOS.pdf#page=20]]: le stesse caratteristiche ($L = 45$ nm, $W = 450$ nm) con le etichette $V_{GS}$ = 1.0, 0.9, 0.8 V sulle tre curve più alte. Le frecce rosse verticali tra curve consecutive hanno lunghezze circa uguali.*

La slide annota due osservazioni:
1. **le curve "saturano" prima di $V_{GS}-V_T$** (la "saturazione" è poco evidente in questo esempio): è l'effetto della [[saturazione-della-velocita]], con $V_{sat} < V_{GS}-V_T$;
2. **le curve sono all'incirca equispaziate**: in saturazione la corrente cresce **quasi linearmente con $V_{GS}$**. È l'effetto combinato della [[degradazione-della-mobilita]] con $V_{GS}$ e della saturazione della velocità.

### Derivazione — Perché l'equispaziatura indica dipendenza lineare
> 🧩 Derivazione mia (l'osservazione è in [[Lez003-MOS.pdf#page=20]])

Se $I_{sat} \propto (V_{GS}-V_T)^\alpha$, il rapporto tra due salti consecutivi a passi uguali $\Delta V_{GS}$ vale
$$
\frac{I(V_3)-I(V_2)}{I(V_2)-I(V_1)} = \frac{(V_3-V_T)^\alpha - (V_2-V_T)^\alpha}{(V_2-V_T)^\alpha - (V_1-V_T)^\alpha}
$$
È 1 (curve equispaziate) **solo per $\alpha = 1$**. Per $\alpha > 1$ è maggiore di 1 e le curve si allargano salendo.
**Numeri** con $V_T = 0.36$ V ([[Lez003-MOS.pdf#page=27]]) e $V_{GS}$ = 0.8, 0.9, 1.0 V:
- $\alpha = 2$ (canale lungo): $\dfrac{0.64^2-0.54^2}{0.54^2-0.44^2} = \dfrac{0.118}{0.098} = 1.20$, cioè salti crescenti del 20 %;
- $\alpha = 1.16$ (fit di p.27): $\dfrac{0.64^{1.16}-0.54^{1.16}}{0.54^{1.16}-0.44^{1.16}} = 1.03$, cioè salti quasi uguali ✓ con la figura.

## Caratteristiche in saturazione: $I_D$ in funzione di $V_{GS}$

> 📄 Fonte: [[Lez003-MOS.pdf#page=21]]

![[lez003-mos-p21-id-vgs-lungo-vs-corto.png]]
*Figura di [[Lez003-MOS.pdf#page=21]]: circuito di misura (generatore $V_{GS}$ in ingresso al transistore MN, drain collegato a $V_{DS} = V_{DD}$, quindi il MOS è in saturazione) e due grafici $I_D$–$V_{GS}$ per $V_{GS}$ da 0 a 1 V. **Dispositivo a canale lungo**: andamento **quadratico**, con la curva che si incurva verso l'alto. **Dispositivo a canale corto**: andamento **all'incirca lineare** oltre la soglia.*

![[grafico-isat-vs-vgs-alpha.svg]]
*🧩 Grafico mio dalle formule dell'[[alpha-power-law]] ([[Lez003-MOS.pdf#page=25]]) con $V_T = 0.36$ V. La curva arancione ($\alpha = 2$) è la parabola del canale lungo. Quella blu ($\alpha = 1.16$, il fit del dispositivo da 45 nm di p.27) è già quasi una retta. Quella verde ($\alpha = 1$) è il limite di velocità completamente saturata. I tre punti blu ($V_{GS}$ = 0.8, 0.9, 1.0 V) sono quasi allineati: è l'equispaziatura di p.20.*

> 🎯 Esame: elencare i tre fenomeni di canale corto e, per ciascuno, l'effetto sulle caratteristiche: saturazione anticipata, dipendenza lineare da $V_{GS}$, corrente crescente in saturazione. Saper leggere la figura di p.20.

## Perché importa

I circuiti CMOS attuali usano $L$ di decine di nm: calcolare ritardi e correnti con il modello quadratico darebbe errori grandi. Questi fenomeni motivano un modello più adatto, l'[[alpha-power-law]], che li cattura con pochi parametri.

## Connessioni

- [[modello-mos-primo-ordine]]: il modello di cui si studiano le limitazioni.
- [[saturazione-della-velocita]], [[degradazione-della-mobilita]], [[dibl]]: i tre fenomeni.
- [[alpha-power-law]]: modello empirico che li riassume ($\alpha < 2$ e termine $1+\lambda V_{DS}$).
- [[nuove-generazioni-mos]]: i nuovi dispositivi nascono anche per recuperare il controllo del gate sul canale.

## Fonti

- [[caratteristiche-modelli-mos]]
- [[Lez003-MOS.pdf#page=9]], [[Lez003-MOS.pdf#page=10]], [[Lez003-MOS.pdf#page=11]], [[Lez003-MOS.pdf#page=12]], [[Lez003-MOS.pdf#page=20]], [[Lez003-MOS.pdf#page=21]]

_Aggiornato: 2026-09-24 — creazione da ingest Lez003-MOS.pdf; revisione di copertura totale vs PDF_
