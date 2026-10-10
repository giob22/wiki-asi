---
tipo: concetto
importanza_esame: alta
prerequisiti: ["porta-logica-cmos"]
fonti_pdf: ["Lez004-Richiami CMOS.pdf#page=3", "Lez004-Richiami CMOS.pdf#page=12"]
---

# Invertitore CMOS e invertitore simmetrico

## Definizione

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=3]]

- Nell'invertitore CMOS il pull-up è **un solo PMOS** e il pull-down **un solo NMOS**.
- I livelli logici sono **$V_{OH} = V_{DD}$ e $V_{OL} = 0$**, qualunque siano le dimensioni dei dispositivi.
- Lo studio di una porta complessa si può **ricondurre a quello di un invertitore equivalente**.

![[lez004-cmos-p3-inverter.png]]
*Figura di p.3: l'invertitore CMOS.*

## Spiegazione

### Invertitore simmetrico
> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=12]]

- Conviene rendere simili $t_{pLH}$ e $t_{pHL}$, quindi **$R_P \approx R_N$** (con $t_{pLH} = 0.69\,R_PC$, $t_{pHL} = 0.69\,R_NC$).
- Le **lacune hanno mobilità minore** degli elettroni, quindi il PMOS deve avere un $W/L$ **maggiore**:
$$R_P \approx R_N \iff (W/L)_P \approx 2\,(W/L)_N$$
- Il fattore dipende dalla tecnologia. **Nel corso si usa 2.**

> ⚠️ La slide scrive «$(W/L)_P \approx 2\,(W/L)_P$»: è $2\,(W/L)_N$.

> 🎯 Esame: livelli logici dell'invertitore; perché il PMOS è largo il doppio.

## Connessioni

- [[modello-switch-level]], [[dimensionamento-dei-dispositivi]], [[pmos]]

## Fonti

- [[richiami-logiche-cmos]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta_
