---
tipo: concetto
importanza_esame: alta
prerequisiti: ["latch-e-flip-flop", "bistabile-e-metastabilita"]
fonti_pdf: ["Lez006-latch-registri.pdf#page=3", "Lez006-latch-registri.pdf#page=11"]
---

# Latch statico a porte di trasmissione (e latch dinamico)

## Definizione

> 📄 Fonte: [[Lez006-latch-registri.pdf#page=11]] (slide 6)

Il **latch statico** è un bistabile ([[bistabile-e-metastabilita]]) il cui anello di retroazione si apre e si chiude con **porte di trasmissione** comandate dal clock:
- **ingresso:** invertitore d'ingresso → porta di trasmissione comandata da ck/$\overline{ck}$ → invertitore d'uscita;
- **retroazione:** invertitore di ritorno → seconda porta di trasmissione comandata in modo opposto.

**Il circuito si riconfigura in due modi diversi a seconda del valore del clock:**
- **ck = 1, fase trasparente:** la porta d'ingresso conduce e quella di retroazione è **aperta**. D attraversa due invertitori (Q = D) e l'anello è spezzato;
- **ck = 0, fase di hold:** la porta d'ingresso è aperta e l'ingresso è scollegato. La retroazione si chiude e i due invertitori in anello mantengono il dato.

![[lez006-latch-p11-latch-statico.png]]
*Figura di [[Lez006-latch-registri.pdf#page=11]] (slide 6): sopra lo schema (invertitore, porta di trasmissione con $\overline{ck}$ sul PMOS e ck sull'NMOS, invertitore d'uscita; retroazione con invertitore e porta comandata in modo complementare). Sotto le due configurazioni: ck = 1 «fase trasparente» con la «porta di trasmissione aperta» sulla retroazione; ck = 0 «fase di hold» con l'ingresso scollegato e l'anello chiuso.*

## Spiegazione

### Dagli appunti: due modi di costruire un latch
> 📄 Fonte: appunti [[Lez006-latch-registri.pdf#page=3]] («costruzione di un latch»)

**I) Latch dinamico a porta di trasmissione.** Negli appunti è intitolato «porta NMOS», ma il disegno è una **porta di trasmissione**: un **NMOS e un PMOS in parallelo**, con CK sul gate dell'NMOS e $\overline{CK}$ sul gate del PMOS (il simbolo con il pallino in alto, lo stesso di [[Lez006-latch-registri.pdf#page=11]]). Il dato è memorizzato sulla capacità verso massa del nodo Q:
- **CK = 1:** NMOS e PMOS conducono, Q segue D e la capacità si carica (trasparenza);
- **CK = 0:** entrambi spenti, Q resta appeso alla carica (memorizzazione).

Proprietà annotate:
- È il principio delle **memorie DRAM**.
- È un'**architettura non robusta**: è un **circuito dinamico**, nessun driver tiene il nodo, quindi **il nodo Q è flottante** e **potrebbe scaricarsi per via delle correnti di leakage** ([[correnti-di-leakage]], [[conduzione-sottosoglia]]).

> 📚 Fonte esterna (proprietà standard degli interruttori MOS, non nelle slide): servono due transistori perché un NMOS da solo trasferisce bene lo 0 ma porta un 1 solo fino a circa $V_{DD} - V_{Tn}$. Il PMOS fa il contrario: trasferisce bene l'1 ma porta uno 0 solo fino a circa $|V_{Tp}|$. In parallelo trasferiscono entrambi i livelli pieni. La cella DRAM (1 transistore + 1 condensatore) usa invece il solo NMOS e accetta l'1 degradato, che viene recuperato in lettura. La porta di trasmissione risolve il problema dei **livelli**, non quello della **memoria**: il nodo resta flottante.

**II) Meccanismo di feedback.** Due invertitori in anello: il bistabile mantiene il dato finché è alimentato (statico). Per poter **modificare a piacimento lo stato** bisogna **agire sulla retroazione, cioè tagliarla quando si va in memorizzazione**. Da qui lo schema con le due porte di trasmissione, uguale a quello della slide 6.

**Nota degli appunti:** «non si crea una cella con ingresso diretto sul source o drain; si preferisce una capacità prima». Il dato entra nel **gate** di un invertitore, non direttamente nella diffusione della porta di trasmissione: è il motivo dell'invertitore d'ingresso.
🧩 Spiegazione mia: così chi pilota D vede solo una capacità di gate, e il nodo interno del latch è pilotato da un invertitore "proprio", non dal circuito esterno attraverso la porta di trasmissione. Nel flip-flop questo invertitore serve anche a garantire $t_h = 0$ ([[flip-flop-master-slave]]).

![[lez006-appunti-p3-latch-dinamico.png]]
*Appunti [[Lez006-latch-registri.pdf#page=3]]: «I) porta NMOS», disegnata come porta di trasmissione ($\overline{CK}$ sul PMOS in alto, CK sull'NMOS in basso) con la capacità sul nodo Q: «memorie DRAM», «architettura non robusta», «è un circuito dinamico, non insiste alcun driver ⇒ nodo Q è flottante → potrebbe scaricarsi per via di correnti di leakage».*

![[lez006-appunti-p3-latch-feedback-tg.png]]
*Appunti [[Lez006-latch-registri.pdf#page=3]]: «devo far in modo di modificare a piacimento lo stato ⇒ devo agire sulla retroazione, ovvero tagliarla quando si va in memorizzazione»; schema invertitore → porta di trasmissione (CK/$\overline{CK}$) → invertitore → Q, con la retroazione attraverso invertitore e porta comandata in modo opposto; «non si crea una cella con ingresso diretto sul source o drain, si preferisce una capacità prima».*

> 🎯 Esame: disegnare il latch a porte di trasmissione e spiegare le due configurazioni; differenza fra latch dinamico (porta di trasmissione + capacità: nodo flottante, leakage) e statico (bistabile); perché la porta di trasmissione usa NMOS e PMOS in parallelo.

## Perché importa

Due latch di questo tipo, trasparenti su livelli opposti del clock, formano il flip-flop master-slave ([[flip-flop-master-slave]]).

## Connessioni

- [[bistabile-e-metastabilita]]: l'anello di due invertitori.
- [[flip-flop-master-slave]]: cascata di due latch statici.
- [[correnti-di-leakage]]: perché il latch dinamico perde il dato.
- [[latch-sram]]: alternativa senza porte di trasmissione.

## Fonti

- [[latch-e-registri]]
- [[Lez006-latch-registri.pdf#page=3]] (appunti), [[Lez006-latch-registri.pdf#page=11]] (slide 6)

_Aggiornato: 2026-10-01 — creazione da ingest Lez006-latch-registri.pdf_
_Aggiornato: 2026-10-01 — il latch dinamico degli appunti è a porta di trasmissione (NMOS + PMOS), non a singolo NMOS_
