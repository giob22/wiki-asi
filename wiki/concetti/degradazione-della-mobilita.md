---
tipo: concetto
importanza_esame: alta
prerequisiti: ["modello-mos-primo-ordine"]
fonti_pdf: ["Lez003-MOS.pdf#page=13", "Lez003-MOS.pdf#page=14", "Lez003-MOS.pdf#page=19"]
---

# Degradazione della mobilità

## Definizione

> 📄 Fonte: [[Lez003-MOS.pdf#page=13]], [[Lez003-MOS.pdf#page=14]]

Quando il MOS conduce, la sua corrente è proporzionale al **fattore $K$**:
$$K = C'_{ox}\,\frac{W}{L}\,\mu$$
dove $\mu$ è la **mobilità**, il parametro che lega la **velocità media $v$** dei portatori (**elettroni** nell'NMOS, **lacune** nel PMOS) al **campo elettrico $E$**:
$$|v| = \mu\cdot E, \qquad E \approx \frac{V_{DS}}{L}$$
dove $E$ è il campo elettrico tra Drain e Source.

La **degradazione della mobilità** è il fatto che **$\mu$ non è una costante**: è influenzata da **due fenomeni**, ognuno dei quali la **riduce** rispetto a quanto ipotizzato nel modello del primo ordine ([[Lez003-MOS.pdf#page=14]]):
1. **primo fenomeno: la mobilità tende a ridursi al crescere di $V_{DS}$** → trattato come [[saturazione-della-velocita]] ([[Lez003-MOS.pdf#page=15]]);
2. **secondo fenomeno: la mobilità tende a ridursi al crescere di $V_{GS}$** → trattato qui sotto ([[Lez003-MOS.pdf#page=19]]).

## Formule

| Formula | Significato | Pagina |
|---|---|---|
| $K = C'_{ox}(W/L)\mu$ | fattore di corrente; $\mu$ in m²/(V·s), $K$ in A/V² | [[Lez003-MOS.pdf#page=13]] |
| $\lvert v\rvert = \mu E$ | legge lineare velocità-campo; $v$ in m/s, $E$ in V/m | [[Lez003-MOS.pdf#page=13]] |
| $E \approx V_{DS}/L$ | campo medio longitudinale (V/m) | [[Lez003-MOS.pdf#page=13]] |

### Derivazione — Unità della mobilità
> 🧩 Derivazione mia
$$[\mu] = \frac{[v]}{[E]} = \frac{\text{m/s}}{\text{V/m}} = \frac{\text{m}^2}{\text{V·s}}$$
Controllo su $K$: $[C'_{ox}][\mu] = \dfrac{\text{F}}{\text{m}^2}\cdot\dfrac{\text{m}^2}{\text{V·s}} = \dfrac{\text{F}}{\text{V·s}} = \dfrac{\text{C/V}}{\text{V·s}} = \dfrac{\text{A}}{\text{V}^2}$ ✓, coerente con $I_D = \tfrac12K(V_{GS}-V_T)^2$ in ampere.

### Derivazione — Perché $E\approx V_{DS}/L$ fa crescere il campo nei dispositivi corti
> 🧩 Derivazione mia (conseguenza di [[Lez003-MOS.pdf#page=13]], usata in [[Lez003-MOS.pdf#page=18]])

Con $V_{DS} = 1$ V: se $L = 1\,\mu$m, $E \approx 10^6$ V/m; se $L = 45$ nm, $E \approx 1/(45\cdot10^{-9}) \approx 2.2\cdot10^7$ V/m, cioè circa 22 volte di più. Le tensioni di alimentazione sono scese molto meno delle dimensioni (1.1 V a 45 nm, [[Lez003-MOS.pdf#page=9]]), quindi nei dispositivi corti i campi sono molto più intensi e la legge lineare $|v| = \mu E$ smette di valere ([[saturazione-della-velocita]]).

## Secondo fenomeno: riduzione di $\mu$ al crescere di $V_{GS}$

> 📄 Fonte: [[Lez003-MOS.pdf#page=19]]

**Meccanismo:** aumentando $V_{GS}$ aumenta il **campo elettrico verticale** che attrae i portatori verso l'**interfaccia tra canale e ossido di gate**. Questo ostacola il moto tra source e drain e riduce la velocità media dei portatori, quindi $\mu$ efficace diminuisce.

**Conseguenze:**
- la corrente del MOS **cresce meno sensibilmente al crescere di $V_{GS}$** rispetto al modello semplificato;
- in particolare, **in saturazione $I_D$ dipende in modo pressoché lineare da $V_{GS}$**: non si vede la dipendenza quadratica del modello semplificato.

> 🧩 Derivazione mia — perché la dipendenza si "abbassa" di grado: nel level 1 $I_{sat} = \tfrac12 K'\tfrac WL (V_{GS}-V_T)^2$ con $\mu$ costante. Se $\mu$ decresce al crescere di $V_{GS}$, uno dei due fattori $(V_{GS}-V_T)$ viene in parte compensato dal calo di $\mu$, e la crescita complessiva è meno che quadratica. L'[[alpha-power-law]] lo modella con un esponente $\alpha < 2$ ([[Lez003-MOS.pdf#page=26]]).

> 💡 Connessione: i due fenomeni hanno **lo stesso effetto visibile** sulla dipendenza da $V_{GS}$. Anche la saturazione della velocità, da sola, porta a $I_{sat}$ lineare in $V_{GS}-V_T$ ([[Lez003-MOS.pdf#page=25]], vedi [[saturazione-della-velocita]]). Per questo nelle caratteristiche reali ([[Lez003-MOS.pdf#page=20]], [[Lez003-MOS.pdf#page=21]]) si osserva una dipendenza quasi lineare.

![[lez003-mos-p21-id-vgs-lungo-vs-corto.png]]
*Figura di [[Lez003-MOS.pdf#page=21]]: $I_D$–$V_{GS}$ in saturazione. Andamento quadratico nel canale lungo, circa lineare nel canale corto.*

> 🎯 Esame: «Cos'è la mobilità? Quali due fenomeni la degradano e con quale effetto sulle caratteristiche?» Risposta attesa: $\mu$ cala con $V_{DS}$, per cui la corrente satura prima; $\mu$ cala con $V_{GS}$, per cui $I_{sat}$ è quasi lineare in $V_{GS}$.

## Perché importa

$\mu$ moltiplica direttamente la corrente, quindi la capacità di caricare/scaricare le capacità e in definitiva la velocità dei circuiti. È anche il motivo per cui si introduce lo **strained silicon**, che aumenta la mobilità ([[strained-silicon]], [[Lez003-MOS.pdf#page=49]]). Anche la temperatura riduce la mobilità ([[dipendenza-dalla-temperatura]]).

## Connessioni

- [[saturazione-della-velocita]]: primo fenomeno ($V_{DS}$).
- [[effetti-di-canale-corto]]: quadro generale.
- [[alpha-power-law]]: $\alpha<2$ riassume l'effetto sulla dipendenza da $V_{GS}$.
- [[strained-silicon]]: tecnica per aumentare $\mu$.
- [[dipendenza-dalla-temperatura]]: $\mu$ diminuisce anche al crescere della temperatura.

## Fonti

- [[caratteristiche-modelli-mos]]
- [[Lez003-MOS.pdf#page=13]], [[Lez003-MOS.pdf#page=14]], [[Lez003-MOS.pdf#page=19]]

_Aggiornato: 2026-09-24 — creazione da ingest Lez003-MOS.pdf; revisione di copertura totale vs PDF_
