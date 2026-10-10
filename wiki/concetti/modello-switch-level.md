---
tipo: concetto
importanza_esame: alta
prerequisiti: ["ritardo-di-propagazione"]
fonti_pdf: ["Lez004-Richiami CMOS.pdf#page=8", "Lez004-Richiami CMOS.pdf#page=11"]
---

# Modello switch-level

## Definizione

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=8]]

Il calcolo dei ritardi si semplifica molto considerando ogni MOS come la **serie di una resistenza equivalente e di un interruttore** ($R_N$ per l'NMOS, $R_P$ per il PMOS).

![[lez004-cmos-p8-switch-level.png]]
*Figura di p.8: il MOS come interruttore con resistenza in serie.*

## Formule

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=9]], [[Lez004-Richiami CMOS.pdf#page=10]]

Nella transizione basso → alto la capacità si carica attraverso $R_P$:
$$v_O(t) = V_{DD}\left(1 - e^{-t/(R_PC)}\right)$$

Imponendo $v_O = V_{DD}/2$ si ottiene $t_{pLH} = R_PC\ln 2$:

> 🧮 Formula chiave:
> $$t_{pLH} = 0.69\,R_PC,\qquad t_{pHL} = 0.69\,R_NC$$

Confrontando con le stime a corrente costante dell'α-power si ricavano le **resistenze equivalenti**:

> 🧮 Formula chiave:
> $$R_P \simeq \frac{V_{DD}}{1.4\,B_P\,(V_{DD}-|V_{TP}|)^{\alpha_P}} = \frac{V_{DD}}{1.4\,I_{satp}},\qquad R_N \simeq \frac{V_{DD}}{1.4\,I_{satn}}$$

Le $R$ sono **inversamente proporzionali a $B$**, quindi **inversamente proporzionali a $W/L$**.

![[lez004-cmos-p9-rc-carica.png]]
*Figura di p.9: carica del condensatore attraverso $R_P$.*

## Spiegazione

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=11]]

Per stimare i ritardi i MOS si possono trattare come **resistenze**, con valori **inversamente proporzionali a $W/L$**.

> 🎯 Esame: il modello; $t_p = 0.69\,RC$; $R = V_{DD}/(1.4\,I_{sat})$; $R \propto L/W$.

## Connessioni

- [[ritardo-di-propagazione]], [[invertitore-cmos]], [[capacita-di-carico]], [[electrical-effort]] (stesso modello nella Lez005)

## Fonti

- [[richiami-logiche-cmos]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta, senza derivazioni_
