---
tipo: concetto
importanza_esame: media
prerequisiti: ["latch-e-flip-flop"]
fonti_pdf: ["Lez006-latch-registri.pdf#page=25", "Lez006-latch-registri.pdf#page=26"]
---

# Caricamento condizionale (enable) e clock gating

## Definizione

> 📄 Fonte: [[Lez006-latch-registri.pdf#page=25]] (slide 20)

Spesso serve un segnale di abilitazione **enable** che, se attivo, consente di **caricare il registro**; altrimenti il registro mantiene il suo valore.

## Spiegazione

### Soluzione intuitiva: clock gating (richiede particolare attenzione)
> 📄 Fonte: [[Lez006-latch-registri.pdf#page=25]] (slide 20)

Il clock del registro passa per una AND con *en*: $ck' = ck\cdot en$. Problemi:
- **il registro può acquisire i dati in corrispondenza delle commutazioni di en, invece che del clock!** 🧩 Per esempio: se *en* sale mentre ck = 1, $ck'$ ha un fronte di salita in un istante qualsiasi.
- **Si introduce un ritardo sul clock (clock skew)**, cioè il ritardo della AND, che può compromettere il corretto funzionamento di un sistema sequenziale (da vedere più avanti).

D'altra parte **il clock gating è utile per ridurre la dissipazione di potenza**: verrà studiato in quel contesto.

### Soluzione semplice e «robusta»: multiplexer
> 📄 Fonte: [[Lez006-latch-registri.pdf#page=26]] (slide 21)

Un multiplexer davanti a D sceglie fra $D_{in}$ (en = 1) e l'uscita Q stessa (en = 0). Il clock arriva al registro senza modifiche. Quando en = 0 il registro ricarica a ogni fronte il proprio valore.

![[lez006-latch-p25-clock-gating.png]]
*Figura di [[Lez006-latch-registri.pdf#page=25]] (slide 20): AND fra ck ed en che produce ck' per il flip-flop, con i problemi in rosso.*

![[lez006-latch-p26-enable-mux.png]]
*Figura di [[Lez006-latch-registri.pdf#page=26]] (slide 21): mux con selezione en (0: Q riportato indietro; 1: $D_{in}$) davanti al D del flip-flop, clock diretto.*

> 🎯 Esame: perché il clock gating è rischioso (fronti spuri, clock skew) e la soluzione con il mux.

## Connessioni

- [[reset-sincrono-e-asincrono]]: anche il reset sincrono usa un mux davanti a D.
- [[parametri-di-timing-flip-flop]]: il mux allunga il cammino prima di D (si somma alla logica).

## Fonti

- [[latch-e-registri]]
- [[Lez006-latch-registri.pdf#page=25]], [[Lez006-latch-registri.pdf#page=26]] (slide 20–21)

_Aggiornato: 2026-10-01 — creazione da ingest Lez006-latch-registri.pdf_
