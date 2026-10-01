---
tipo: concetto
importanza_esame: media
prerequisiti: ["flip-flop-master-slave", "latch-sram"]
fonti_pdf: ["Lez006-latch-registri.pdf#page=43", "Lez006-latch-registri.pdf#page=44"]
---

# Latch impulsati

## Definizione

> 📄 Fonte: [[Lez006-latch-registri.pdf#page=43]] (slide 38)

Invece della configurazione master-slave, si può **concettualmente realizzare un flip-flop con un singolo latch**. Il clock passa attraverso un blocco che, **in corrispondenza dei fronti attivi, genera un brevissimo impulso** durante il quale il latch acquisisce il valore dell'ingresso.
- **Idealmente** l'intervallo di trasparenza dovrebbe avere **durata infinitesima**, per catturare D esattamente sul fronte del clock.
- **In pratica l'impulso deve avere una certa durata**, in modo da consentire il corretto funzionamento del latch.

![[lez006-latch-p43-latch-impulsati.png]]
*Figura di [[Lez006-latch-registri.pdf#page=43]] (slide 38): a sinistra il master-slave (L1 con clock negato, L2); a destra il latch impulsato (un solo latch L, il cui Clk arriva da un blocco generatore d'impulsi).*

## Spiegazione

### SRAM-latch pulsato
> 📄 Fonte: [[Lez006-latch-registri.pdf#page=44]] (slide 39)

È un latch SRAM ([[latch-sram]]) in cui ogni ramo di forzamento ha **due NMOS di clock in serie**: uno comandato da **clk** e uno da **clk'**, cioè clk ritardato e negato da **tre invertitori**.
- **Breve finestra di trasparenza dopo la commutazione da 0 a 1 del clock, di durata pari al ritardo di tre invertitori.**
- Annotazioni a mano: i tre invertitori sono l'«**impulsatore**», e «**i ritardi dovuti al flip-flop diventano irrilevanti**».

### Derivazione — larghezza della finestra
> 🧩 Passaggi espliciti dal diagramma della slide

I due NMOS in serie conducono insieme solo quando **clk = 1 e clk' = 1**.
- Prima del fronte: clk = 0 (e clk' = 1), il ramo è spento.
- Al fronte di salita clk va a 1, ma clk' resta a 1 ancora per il tempo che il fronte impiega ad attraversare i tre invertitori ($3t_i$): **finestra aperta**.
- Dopo $3t_i$ clk' scende a 0 e il ramo si spegne.

$$t_{finestra} = 3\,t_i$$
Il numero di invertitori deve essere **dispari**, perché clk' deve essere negato rispetto a clk.

🧩 Perché «i ritardi del flip-flop diventano irrilevanti»: c'è un solo latch, quindi il dato attraversa un solo stadio invece di due. Il setup non richiede più di stabilizzare l'anello del master ($3t_i + t_m$ nel master-slave, [[flip-flop-master-slave]]).

![[lez006-latch-p44-sram-latch-pulsati.png]]
*Figura di [[Lez006-latch-registri.pdf#page=44]] (slide 39): latch SRAM con due NMOS di clock in serie per ramo (clk e clk'), clk' ottenuto da tre invertitori in cascata (riquadro azzurro, annotato «impulsatore»); forme d'onda clk e clk' con la finestra di sovrapposizione dopo ogni fronte di salita. A mano: «i ritardi dovuti al flip-flop diventano irrilevanti».*

> 🎯 Esame: idea del latch impulsato; come si genera l'impulso; durata della finestra (tre invertitori) e perché non può essere infinitesima.

## Connessioni

- [[latch-sram]]: il latch che viene impulsato.
- [[flip-flop-master-slave]]: l'architettura a due latch che si evita.
- [[clock-overlap]]: qui la sovrapposizione fra clk e clk' è voluta.

## Fonti

- [[latch-e-registri]]
- [[Lez006-latch-registri.pdf#page=43]], [[Lez006-latch-registri.pdf#page=44]] (slide 38–39, con annotazioni a mano)

_Aggiornato: 2026-10-01 — creazione da ingest Lez006-latch-registri.pdf_
