"""Schemi a transistori delle porte CMOS della lezione 5 (logical effort).

Ogni porta e' descritta come rete serie/parallelo di MOS (pull-up di PMOS,
pull-down di NMOS) con le larghezze in unita' di Wo. Lo script disegna lo
schema e un pannello di note con il calcolo della capacita' d'ingresso e del
logical effort g di ogni ingresso, ricavati dalle larghezze stesse.

Le topologie e le larghezze vengono da Lez005-effort.pdf (pp. 3, 6, 8, 13, 14),
da Lez004-Richiami CMOS.pdf e dagli appunti lezione5_appunti_a_mano.pdf.
Uso: python genera_schemi_porte.py   (nessuna dipendenza esterna)
"""
from fractions import Fraction as Fr
import re
from pathlib import Path

from genera_grafici_mos import rich, SURFACE, INK, INK_2, CAT

OUT = Path(__file__).parent
WCOL = "#1f8fd0"          # larghezze (azzurro come nelle slide)
PCOL = "#b04a1c"          # PMOS
NCOL = "#1a5cad"          # NMOS
FONT = "Helvetica, Arial, sans-serif"

TW, TH = 112, 62          # blocco transistore
SPINE = 62                # x del "dorso" (terminali) nel blocco
STUB = 12                 # tratti di collegamento dei paralleli
GAP = 8


# --------------------------------------------------------------------------------------
# Reti serie / parallelo
# --------------------------------------------------------------------------------------
class T:
    """Singolo MOS: ingresso (lettera, '~X' = negato), larghezza in multipli di Wo."""
    def __init__(self, inp, w):
        self.inp, self.w = inp, Fr(w)

    def size(self):
        return TW, TH, SPINE

    def draw(self, x, y, pmos, k):
        el = []
        sx, cx, gx = x + SPINE, x + SPINE - 16, x + SPINE - 24
        col = PCOL if pmos else NCOL
        el.append(f'<path d="M{sx},{y} V{y+13} H{cx} M{cx},{y+49} H{sx} V{y+TH}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
        el.append(f'<line x1="{cx}" y1="{y+11}" x2="{cx}" y2="{y+51}" stroke="{col}" stroke-width="3"/>')
        el.append(f'<line x1="{gx}" y1="{y+15}" x2="{gx}" y2="{y+47}" stroke="{col}" stroke-width="3"/>')
        if pmos:
            el.append(f'<circle cx="{gx-5}" cy="{y+31}" r="4.5" fill="{SURFACE}" stroke="{col}" stroke-width="1.8"/>')
            el.append(f'<line x1="{gx-9.5}" y1="{y+31}" x2="{x+20}" y2="{y+31}" stroke="{INK}" stroke-width="1.6"/>')
        else:
            el.append(f'<line x1="{gx}" y1="{y+31}" x2="{x+20}" y2="{y+31}" stroke="{INK}" stroke-width="1.6"/>')
        el.append(label(x + 16, y + 36, self.inp, "end", 15, INK, bold=True))
        w = self.w * k
        ws = ("" if w == 1 else fmt(w)) + "W_{o}"
        el.append(f'<text x="{sx+7}" y="{y+37}" font-size="13.5" font-style="italic" fill="{WCOL}">{rich(ws)}</text>')
        return el

    def mos(self):
        return [self]


class S:
    """Serie (dall'alto verso il basso)."""
    def __init__(self, *ch):
        self.ch = ch

    def size(self):
        sz = [c.size() for c in self.ch]
        t = max(s[2] for s in sz)
        w = max(t - s[2] + s[0] for s in sz)
        return w, sum(s[1] for s in sz), t

    def draw(self, x, y, pmos, k):
        el, t = [], self.size()[2]
        for c in self.ch:
            cw, ch, ct = c.size()
            el += c.draw(x + t - ct, y, pmos, k)
            y += ch
        return el

    def mos(self):
        return [m for c in self.ch for m in c.mos()]


class P:
    """Parallelo (da sinistra a destra)."""
    def __init__(self, *ch):
        self.ch = ch

    def size(self):
        sz = [c.size() for c in self.ch]
        w = sum(s[0] for s in sz) + GAP * (len(sz) - 1)
        h = max(s[1] for s in sz) + 2 * STUB
        xs, x = [], 0
        for s in sz:
            xs.append(x + s[2])
            x += s[0] + GAP
        return w, h, (xs[0] + xs[-1]) / 2

    def draw(self, x, y, pmos, k):
        el = []
        w, h, t = self.size()
        hmax = h - 2 * STUB
        xs, xx = [], x
        for c in self.ch:
            cw, chh, ct = c.size()
            el += c.draw(xx, y + STUB, pmos, k)
            xs.append(xx + ct)
            if chh < hmax:
                el.append(f'<line x1="{xx+ct}" y1="{y+STUB+chh}" x2="{xx+ct}" y2="{y+STUB+hmax}" stroke="{INK}" stroke-width="1.6"/>')
            xx += cw + GAP
        for yy in (y + STUB, y + STUB + hmax):
            el.append(f'<line x1="{xs[0]}" y1="{yy}" x2="{xs[-1]}" y2="{yy}" stroke="{INK}" stroke-width="1.6"/>')
        el.append(f'<line x1="{x+t}" y1="{y}" x2="{x+t}" y2="{y+STUB}" stroke="{INK}" stroke-width="1.6"/>')
        el.append(f'<line x1="{x+t}" y1="{y+STUB+hmax}" x2="{x+t}" y2="{y+h}" stroke="{INK}" stroke-width="1.6"/>')
        return el

    def mos(self):
        return [m for c in self.ch for m in c.mos()]


def fmt(q):
    q = Fr(q)
    return str(q.numerator) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def label(x, y, s, anchor, size, color, bold=False):
    b = ' font-weight="bold"' if bold else ""
    if s.startswith("~"):
        inner = f'<tspan text-decoration="overline">{rich(s[1:])}</tspan>'
    else:
        inner = rich(s)
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{color}"{b}>{inner}</text>'


# --------------------------------------------------------------------------------------
# Porta completa
# --------------------------------------------------------------------------------------
def gate_body(pun, pdn, title, notes, k=1, out="Y", notes_w=430):
    """Restituisce (lista elementi SVG, larghezza, altezza) con origine (0,0)."""
    pw, ph, pt = pun.size()
    nw, nh, nt = pdn.size()
    X = max(pt, nt) + 18
    top = 46
    el = [f'<text x="10" y="24" font-size="15" font-weight="bold" fill="{INK}">{rich(title)}</text>']
    # VDD
    el.append(f'<line x1="{X-22}" y1="{top}" x2="{X+22}" y2="{top}" stroke="{INK}" stroke-width="2"/>')
    el.append(f'<text x="{X+28}" y="{top+5}" font-size="13" fill="{INK}">{rich("V_{DD}")}</text>')
    el.append(f'<line x1="{X}" y1="{top}" x2="{X}" y2="{top+10}" stroke="{INK}" stroke-width="1.6"/>')
    y = top + 10
    el += pun.draw(X - pt, y, True, k)
    y += ph
    yo = y + 18
    el.append(f'<line x1="{X}" y1="{y}" x2="{X}" y2="{yo+18}" stroke="{INK}" stroke-width="1.6"/>')
    right = X + max(pw - pt, nw - nt) + 14
    el.append(f'<line x1="{X}" y1="{yo}" x2="{right+26}" y2="{yo}" stroke="{INK}" stroke-width="1.6"/>')
    el.append(f'<circle cx="{X}" cy="{yo}" r="3.6" fill="{INK}"/>')
    el.append(label(right + 30, yo + 5, out, "start", 15, INK, bold=True))
    y = yo + 18
    el += pdn.draw(X - nt, y, False, k)
    y += nh
    el.append(f'<line x1="{X}" y1="{y}" x2="{X}" y2="{y+10}" stroke="{INK}" stroke-width="1.6"/>')
    for i, hw in enumerate((16, 10, 4)):
        el.append(f'<line x1="{X-hw}" y1="{y+10+i*5}" x2="{X+hw}" y2="{y+10+i*5}" stroke="{INK}" stroke-width="1.6"/>')
    h_circ = y + 26
    # pannello note
    nx = right + 70
    ny = top + 4
    plain = lambda t: re.sub(r"[_^]\{|\}", "", t)
    notes_w = max(notes_w, max(len(plain(t)) for t, _ in notes) * 6.9 + 28)
    el.append(f'<rect x="{nx-12}" y="{ny-18}" width="{notes_w}" height="{len(notes)*21+14}" rx="6" fill="#f3f2ec" stroke="#e4e3dc"/>')
    for i, (s, col) in enumerate(notes):
        el.append(f'<text x="{nx}" y="{ny+i*21}" font-size="13" fill="{col}">{rich(s)}</text>')
    width = nx - 12 + notes_w + 10
    height = max(h_circ, ny - 18 + len(notes) * 21 + 14) + 12
    return el, width, height


def cin_notes(pun, pdn, inputs, k=1, extra=()):
    """Note automatiche: capacita' d'ingresso e g di ogni ingresso."""
    notes = []
    for inp in inputs:
        wp = sum((m.w for m in pun.mos() if m.inp == inp), Fr(0)) * k
        wn = sum((m.w for m in pdn.mos() if m.inp == inp), Fr(0)) * k
        tot = wp + wn
        g = tot / (3 * k)
        name = "¬C_{out}" if inp == "~Cout" else inp
        nm = f"C_{{in,{name}}}"
        notes.append((f"{nm} = ({fmt(wp)} + {fmt(wn)}) W_{{o}} L C'_{{ox}} = {fmt(tot)} W_{{o}} L C'_{{ox}}", INK))
        notes.append((f"   g_{{{name}}} = {fmt(tot)} / {fmt(3*k)} = {fmt(g)}", CAT[1]))
    return notes


def save(name, parts, cols=1, gapx=30, gapy=20):
    rows = [parts[i:i + cols] for i in range(0, len(parts), cols)]
    body, W, Y = [], 0, 0
    for row in rows:
        X, hmax = 0, 0
        for el, w, h in row:
            body.append(f'<g transform="translate({X},{Y})">' + "".join(el) + "</g>")
            X += w + gapx
            hmax = max(hmax, h)
        W = max(W, X - gapx)
        Y += hmax + gapy
    H = Y - gapy
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}" width="{W:.0f}" height="{H:.0f}" '
           f'font-family="{FONT}"><rect width="100%" height="100%" fill="{SURFACE}"/>' + "".join(body) + "</svg>")
    (OUT / name).write_text(svg, encoding="utf-8")
    print("scritto", name)


# --------------------------------------------------------------------------------------
# Porte
# --------------------------------------------------------------------------------------
REF = ("Riferimento: invertitore 1x, C_{go} = 3 W_{o} L C'_{ox}, R = R_{o}", INK_2)


def inv(k=1):
    pun, pdn = T("A", 2), T("A", 1)
    notes = [("Y = ¬A — invertitore simmetrico " + ("ad area minima" if k == 1 else f"{k}x"), INK),
             ("PUN: 1 PMOS 2W_{o} (lacune ≈ metà mobilità) → R_{o}" if k == 1 else f"tutte le W ×{k} → R = R_{{o}}/{k}", INK_2),
             ("PDN: 1 NMOS W_{o} → R_{o}" if k == 1 else f"C_{{in}} = {3*k} W_{{o}} L C'_{{ox}} = {k} C_{{go}}", INK_2)]
    notes += cin_notes(pun, pdn, ["A"], k)
    notes.append(("L'invertitore è il riferimento: g = 1 per definizione", INK_2))
    return pun, pdn, notes


def nand(n, k=1):
    ins = "ABC"[:n]
    pun, pdn = P(*[T(c, 2) for c in ins]), S(*[T(c, n) for c in ins])
    notes = [(f"Y = ¬({'·'.join(ins)}) — NAND{n}" + (f" {k}x" if k != 1 else ""), INK),
             (f"PDN: {n} NMOS in serie → R/{n} ciascuno → {n}W_{{o}}", INK_2),
             ("PUN: PMOS in parallelo; caso peggiore 1 solo acceso → R → 2W_{o}", INK_2)]
    notes += cin_notes(pun, pdn, ins[:1], k)
    notes.append((f"(tutti gli ingressi uguali: g = {fmt(Fr(n+2,3))})", INK_2))
    return pun, pdn, notes


def nor(n, k=1):
    ins = "ABC"[:n]
    pun, pdn = S(*[T(c, 2 * n) for c in ins]), P(*[T(c, 1) for c in ins])
    notes = [(f"Y = ¬({'+'.join(ins)}) — NOR{n}" + (f" {k}x" if k != 1 else ""), INK),
             (f"PUN: {n} PMOS in serie → R/{n} ciascuno → {n}·2W_{{o}} = {2*n}W_{{o}}", INK_2),
             ("PDN: NMOS in parallelo; caso peggiore 1 solo → R → W_{o}", INK_2)]
    notes += cin_notes(pun, pdn, ins[:1], k)
    notes.append((f"(tutti gli ingressi uguali: g = {fmt(Fr(2*n+1,3))})", INK_2))
    return pun, pdn, notes


def build(fn, name, title, *a, **kw):
    pun, pdn, notes = fn(*a, **kw)
    notes = [REF] + notes
    return gate_body(pun, pdn, title, notes, kw.get("k", 1))


def main():
    # 1. porte elementari della tabella di p.8
    save("schema-invertitore.svg", [build(inv, "", "Invertitore 1x (riferimento, Lez005 p.3)")])
    save("schema-nand2.svg", [build(nand, "", "NAND2 1x (Lez005 p.6)", 2)])
    save("schema-nand3.svg", [build(nand, "", "NAND3 1x (tabella di Lez005 p.8)", 3)])
    save("schema-nor2.svg", [build(nor, "", "NOR2 1x (tabella di p.8, appunti p.1)", 2)])
    save("schema-nor3.svg", [build(nor, "", "NOR3 1x (tabella di p.8)", 3)])

    # 2. indipendenza di g dal dimensionamento: 1x vs 3x
    parts = []
    for fn, a, k, t in [(inv, (), 1, "Invertitore 1x"), (nand, (2,), 1, "NAND2 1x"),
                        (inv, (), 3, "Invertitore 3x"), (nand, (2,), 3, "NAND2 3x")]:
        pun, pdn, notes = fn(*a, k=k)
        if fn is nand and k == 3:
            notes = notes[:1] + [("W ×3 ⇒ R = R_{o}/3; l'invertitore con la stessa R è il 3x", INK_2),
                                 ("C_{in} del 3x di riferimento = 9 W_{o} L C'_{ox} = 3 C_{go}", INK_2)] + notes[3:5] + \
                    [("⇒ g = 12/9 = 4/3: numeratore e denominatore ×3", CAT[2])]
        parts.append(gate_body(pun, pdn, t, notes, k, notes_w=440))
    save("schema-g-indipendente-sizing.svg", parts, cols=2)

    # 3. porta complessa degli appunti: Y = not(ABC + DE)
    pun = S(P(T("D", 4), T("E", 4)), P(T("A", 4), T("B", 4), T("C", 4)))
    pdn = P(S(T("D", 2), T("E", 2)), S(T("A", 3), T("B", 3), T("C", 3)))
    notes = [REF, ("Y = ¬(ABC + DE) — appunti p.2", INK),
             ("PDN: ramo A-B-C (3 in serie → 3W_{o}) ∥ ramo D-E (2 in serie → 2W_{o})", INK_2),
             ("PUN: (D∥E) in serie a (A∥B∥C): cammino peggiore 2 PMOS → R/2 → 4W_{o}", INK_2)]
    notes += cin_notes(pun, pdn, ["A", "D"])
    notes.append(("B, C come A; E come D. Ogni ingresso ha il suo g!", INK_2))
    save("schema-porta-abc-de.svg", [gate_body(pun, pdn, "Porta complessa ¬(ABC+DE) (appunti p.2)", notes, notes_w=520)])

    # 4. ¬(AB+AC) vs ¬(A(B+C)): mettere in evidenza A
    pun1 = S(P(T("A", 4), T("B", 4)), P(T("A", 4), T("C", 4)))
    pdn1 = P(S(T("A", 2), T("B", 2)), S(T("A", 2), T("C", 2)))
    n1 = [REF, ("Y = ¬(AB + AC) non fattorizzata", INK), ("A compare in 4 MOS (2 PMOS + 2 NMOS)", INK_2)]
    n1 += cin_notes(pun1, pdn1, ["A", "B"])
    pun2 = P(T("A", 2), S(T("B", 4), T("C", 4)))
    pdn2 = S(T("A", 2), P(T("B", 2), T("C", 2)))
    n2 = [REF, ("Y = ¬(A(B + C)) — A in evidenza (appunti p.2)", INK), ("A compare in 2 MOS soli", INK_2)]
    n2 += cin_notes(pun2, pdn2, ["A", "B"])
    n2.append(("g_{A}: 4 → 4/3, ingresso A 3 volte più «leggero»", CAT[2]))
    save("schema-fattorizzazione-a.svg", [gate_body(pun1, pdn1, "Prima: ¬(AB+AC)", n1, notes_w=420),
                                          gate_body(pun2, pdn2, "Dopo: ¬(A(B+C))", n2, notes_w=420)], cols=1)

    # 5. cella carry (Lez005 p.13 = Lez004 p.32)
    pun = P(S(T("B", 4), T("A", 4)), S(P(T("A", 4), T("B", 4)), T("C", 4)))
    pdn = P(S(T("A", 2), T("B", 2)), S(T("C", 2), P(T("A", 2), T("B", 2))))
    notes = [REF, ("¬C_{out} = ¬(c(a+b) + ab) — cella carry (Lez005 p.13)", INK),
             ("max 2 MOS in serie → NMOS 2W_{o}, PMOS 4W_{o}", INK_2)]
    notes += cin_notes(pun, pdn, ["A", "B", "C"])
    notes.append(("C (riporto entrante) è vicino all'uscita e ha g minimo:", INK_2))
    notes.append(("è l'ingresso «privilegiato» del cammino critico c → C_{out}", INK_2))
    save("schema-cella-carry.svg", [gate_body(pun, pdn, "Cella carry del full-adder (Lez005 p.13)", notes, out="~C_{out}", notes_w=470)])

    # 6. cella sum (Lez005 p.14 = Lez004 p.34)
    pun = P(S(P(T("A", 4), T("B", 4), T("C", 4)), T("~Cout", 4)), S(T("C", 6), T("B", 6), T("A", 6)))
    pdn = P(S(T("~Cout", 2), P(T("A", 2), T("B", 2), T("C", 2))), S(T("A", 3), T("B", 3), T("C", 3)))
    notes = [REF, ("¬S con S = ¬C_{out}(a+b+c) + abc — cella sum (Lez005 p.14)", INK),
             ("rami da 2 MOS → 2W_{o} / 4W_{o}; rami da 3 MOS → 3W_{o} / 6W_{o}", INK_2)]
    notes += cin_notes(pun, pdn, ["A", "~Cout"])
    notes.append(("B e C come A: g_{A} = g_{B} = g_{C} = 5", INK_2))
    save("schema-cella-sum.svg", [gate_body(pun, pdn, "Cella sum del full-adder (Lez005 p.14)", notes, out="~S", notes_w=500)])


if __name__ == "__main__":
    main()
