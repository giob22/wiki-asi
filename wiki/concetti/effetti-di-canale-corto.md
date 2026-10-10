---
tipo: concetto
importanza_esame: alta
prerequisiti: ["modello-mos-primo-ordine"]
fonti_pdf: ["Lez003-MOS.pdf#page=9", "Lez003-MOS.pdf#page=12", "Lez003-MOS.pdf#page=20", "Lez003-MOS.pdf#page=21"]
---

# Effetti di canale corto

## Definizione

> 📄 Fonte: [[Lez003-MOS.pdf#page=9]] – [[Lez003-MOS.pdf#page=12]]

- Le caratteristiche dei dispositivi attuali sono **sensibilmente diverse** da quelle del [[modello-mos-primo-ordine]].
- Le differenze crescono quanto più **$L$ è piccola**. Il primo ordine vale per $L > 1$ µm, mentre oggi $L$ è di decine di nm o meno.

I fenomeni più rilevanti sono:
1. **saturazione della velocità** dei portatori → [[saturazione-della-velocita]];
2. **dipendenza della mobilità da $V_{GS}$** → [[degradazione-della-mobilita]];
3. **Drain Induced Barrier Lowering** → [[dibl]].

![[lez003-mos-p9-iv-45nm.png]]
*Figura di p.9: caratteristiche reali di un NMOS da 45 nm ($V_{DD}$ = 1.1 V).*

## Spiegazione

### Limitazioni del modello a canale lungo
> 📄 Fonte: [[Lez003-MOS.pdf#page=20]], [[Lez003-MOS.pdf#page=21]]

Sul dispositivo da 45 nm ($L$ = 45 nm, $W$ = 450 nm) si osserva:
- le curve **«saturano» prima** di $V_{GS}-V_T$, anche se la saturazione è poco evidente;
- le curve sono **quasi equispaziate**: in saturazione la corrente cresce **quasi linearmente** con $V_{GS}$.

![[lez003-mos-p20-limitazioni-canale-lungo.png]]
*Figura di p.20: le curve per $V_{GS}$ = 0.8, 0.9, 1.0 V sono circa equispaziate.*

![[lez003-mos-p21-id-vgs-lungo-vs-corto.png]]
*Figura di p.21: $I_D$ in funzione di $V_{GS}$ in saturazione. Canale lungo: andamento quadratico. Canale corto: andamento circa lineare.*

> 🎯 Esame: i tre effetti di canale corto e cosa cambiano: saturazione anticipata, dipendenza lineare da $V_{GS}$, corrente crescente in saturazione.

## Connessioni

- [[saturazione-della-velocita]], [[degradazione-della-mobilita]], [[dibl]], [[alpha-power-law]]

## Fonti

- [[caratteristiche-modelli-mos]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta, senza derivazioni_
