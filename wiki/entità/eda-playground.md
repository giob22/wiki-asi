---
tipo: entità
categoria: strumento
---

# EDA Playground

## Cos'è

> 📄 Fonte: appunti [[Lez007_Verilog01.pdf#page=2]], foto [[Lez007_Verilog01.pdf#page=59]]

Un sito (edaplayground.com) per scrivere e **simulare Verilog/SystemVerilog dal browser**, usato a lezione. ✍️ Appunti: «sito edaplayground → mail universitaria», per la registrazione.

## Come si usa nel corso

- Due riquadri: **`testbench.sv`** (simulazione) e **`design.sv`** (circuito). Pulsante **Run**; in basso il **Log** con gli errori.
- Si sceglie il simulatore a sinistra; nelle schermate delle lezioni compaiono Cadence Xcelium, Aldec Riviera e Synopsys VCS.
- **Forme d'onda:**
  1. scrivere nel testbench `$dumpfile("dump.vcd"); $dumpvars;`;
  2. spuntare **«Open EPWave after run»**;
  3. in EPWave cliccare «Get Signals» e aggiungere i segnali.

  Se la finestra non si apre, va consentito l'apertura di popup per edaplayground.com.

![[lez007-verilog-p59-foto-edaplayground.png]]
*Foto di Lez007_Verilog01 p.59: la demo con il testbench `tb_LU`, il modulo `LU` e un errore nel log ([[verilog-modulo-e-testbench]]).*

## Link ai concetti correlati

- [[verilog]], [[struttura-progetto-verilog]]

## Fonti

- [[verilog-parte-1]]

_Aggiornato: 2026-10-08 — riscritta in forma compatta_
