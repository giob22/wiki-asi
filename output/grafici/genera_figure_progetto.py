"""Figure didattiche della Lez002 (tecniche di progetto) sull'esempio guidato del riporto registrato.

Il circuito (y <- ab + ac + bc a ogni fronte di clock), i nomi delle celle (NAND2_X1, DFF_X1...)
e i layout sono esempi miei: disegni schematici, non in scala, che non riproducono figure delle slide.
Le formule e i numeri della figura sulla chiusura del timing vengono dalla derivazione nella pagina
wiki/concetti/esempio-guidato-dal-codice-al-chip.md (tabella NAND3 di Lez002 p.34, valori ipotetici).
Uso: python genera_figure_progetto.py   (nessuna dipendenza esterna; scrive SVG in questa cartella)
"""
from pathlib import Path

OUT = Path(__file__).parent
FONT = "Helvetica, Arial, sans-serif"
MONO = "Consolas, 'Courier New', monospace"
INK, INK2, BG, PANEL, ACC, ACC2 = "#1f1f1e", "#5f5e57", "#fcfcfb", "#f1f0ec", "#0f7c86", "#d3ecee"
BAD, GOOD = "#c2412f", "#2f8a4a"
L = dict(nwell="#d5ecd9", pdiff="#e8a25c", ndiff="#6f9ad8", poly="#d9534f", m1="#8a8f99",
         m2="#3f6fd1", m3="#9a4fc4", cont="#2d2d2d", rail="#7d8a93")


# ------------------------------------------------------------------ primitive
def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def R(x, y, w, h, fill, stroke="none", sw=0, op=1, rx=0, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(0, w):.1f}" height="{max(0, h):.1f}" rx="{rx}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{sw}" opacity="{op}"{d}/>')


def T(x, y, s, size=12, color=INK, anchor="middle", weight="normal", mono=False, italic=False):
    fam = MONO if mono else FONT
    st = ' font-style="italic"' if italic else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam}" font-size="{size}" fill="{color}" '
            f'text-anchor="{anchor}" font-weight="{weight}" xml:space="preserve"{st}>{esc(s)}</text>')


def Ln(x1, y1, x2, y2, color=INK, w=1.6, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{w}"{d}/>'


def PL(pts, color=INK, w=1.6, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linejoin="round"{d}/>'


def dot(x, y, r=3.2, c=INK):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}"/>'


def arrow(x1, y1, x2, y2, color=INK2, w=1.4):
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    h1 = (x2 - 9 * math.cos(a - .4), y2 - 9 * math.sin(a - .4))
    h2 = (x2 - 9 * math.cos(a + .4), y2 - 9 * math.sin(a + .4))
    return Ln(x1, y1, x2, y2, color, w) + f'<polygon points="{x2:.1f},{y2:.1f} {h1[0]:.1f},{h1[1]:.1f} {h2[0]:.1f},{h2[1]:.1f}" fill="{color}"/>'


def g(content, tx=0, ty=0, s=1):
    return f'<g transform="translate({tx},{ty}) scale({s})">{content}</g>'


def save(name, w, h, body, title=None):
    t = T(16, 26, title, 16, INK, "start", "bold") if title else ""
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
           f'<rect width="{w}" height="{h}" fill="{BG}"/>{t}{body}</svg>')
    assert chr(7) not in svg
    (OUT / name).write_text(svg, encoding="utf-8")
    print("scritto", name)


# ------------------------------------------------------------------ simboli di porta (x = bordo sinistro, y = centro)
def sym_nand(x, y, n=2, lab="", fill="#ffffff", stroke=INK):
    h = 70 if n == 3 else 50
    w = 75 if n == 3 else 65
    r = h / 2
    s = (f'<path d="M{x},{y - h / 2} H{x + w - r} A{r},{r} 0 0 1 {x + w - r},{y + h / 2} H{x} Z" fill="{fill}" stroke="{stroke}" stroke-width="1.8"/>'
         f'<circle cx="{x + w + 5}" cy="{y}" r="5" fill="{fill}" stroke="{stroke}" stroke-width="1.8"/>')
    if lab:
        s += T(x + 22, y + 4, lab, 11, INK)
    return s


def nand_pin(y, n, k):
    return y - 20 + 20 * k if n == 3 else y - 12 + 24 * k


def nand_out(x, n):
    return x + (75 if n == 3 else 65) + 10


def sym_and(x, y, h=44, fill="#ffffff"):
    w, r = 56, h / 2
    return f'<path d="M{x},{y - h / 2} H{x + w - r} A{r},{r} 0 0 1 {x + w - r},{y + h / 2} H{x} Z" fill="{fill}" stroke="{INK}" stroke-width="1.8"/>'


def sym_nor(x, y, h=50, fill="#ffffff", bubble=True):
    w = 66
    s = (f'<path d="M{x},{y - h / 2} Q{x + w * .55},{y - h / 2} {x + w},{y} Q{x + w * .55},{y + h / 2} {x},{y + h / 2} '
         f'Q{x + 14},{y} {x},{y - h / 2} Z" fill="{fill}" stroke="{INK}" stroke-width="1.8"/>')
    if bubble:
        s += f'<circle cx="{x + w + 5}" cy="{y}" r="5" fill="{fill}" stroke="{INK}" stroke-width="1.8"/>'
    return s


def sym_inv(x, y, fill="#ffffff"):
    return (f'<path d="M{x},{y - 22} L{x + 44},{y} L{x},{y + 22} Z" fill="{fill}" stroke="{INK}" stroke-width="1.8"/>'
            f'<circle cx="{x + 49}" cy="{y}" r="5" fill="{fill}" stroke="{INK}" stroke-width="1.8"/>')


def sym_dff(x, y, w=80, h=90, fill="#ffffff", lab="", stroke=INK):
    s = R(x, y, w, h, fill, stroke, 1.8)
    s += PL([(x, y + h - 28), (x + 12, y + h - 20), (x, y + h - 12)], INK, 1.6)
    s += T(x + 8, y + 40, "D", 11, INK, "start") + T(x + 18, y + h - 15, "CK", 11, INK, "start") + T(x + w - 8, y + 40, "Q", 11, INK, "end")
    if lab:
        s += T(x + w / 2, y - 8, lab, 11, INK2)
    return s


# ------------------------------------------------------------------ schema a porte del riporto registrato
RAIL = dict(a=120, b=160, c=200)
GS = dict(U1=(300, 110, 2), U2=(300, 200, 2), U3=(300, 290, 2), U4=(470, 200, 3))
FF = (610, 165, 80, 90)


def schematic(hl=(), show_cells=True, show_nets=True):
    s = ""
    for n, x in RAIL.items():
        s += Ln(x, 62, x, 318) + T(x, 54, n, 13)

    def br(x, gid, k):
        gx, gy, gn = GS[gid]
        py = nand_pin(gy, gn, k)
        return Ln(x, py, gx, py) + dot(x, py)

    s += br(RAIL["a"], "U1", 0) + br(RAIL["b"], "U1", 1) + br(RAIL["a"], "U2", 0) + br(RAIL["c"], "U2", 1)
    s += br(RAIL["b"], "U3", 0) + br(RAIL["c"], "U3", 1)
    x4, y4, _ = GS["U4"]
    s += PL([(nand_out(300, 2), 110), (415, 110), (415, nand_pin(y4, 3, 0)), (x4, nand_pin(y4, 3, 0))])
    s += Ln(nand_out(300, 2), 200, x4, 200)
    s += PL([(nand_out(300, 2), 290), (430, 290), (430, nand_pin(y4, 3, 2)), (x4, nand_pin(y4, 3, 2))])
    fx, fy, fw, fh = FF
    s += Ln(nand_out(x4, 3), 200, fx, 200) + Ln(fx + fw, 200, 760, 200) + T(766, 205, "y", 13, INK, "start")
    s += PL([(590, 340), (590, fy + fh - 20), (fx, fy + fh - 20)]) + T(590, 356, "clk", 12)
    for gid, (x, y, n) in GS.items():
        s += sym_nand(x, y, n, gid, ACC2 if gid in hl else "#ffffff", ACC if gid in hl else INK)
    s += sym_dff(fx, fy, fw, fh, ACC2 if "U5" in hl else "#ffffff", "U5 · DFF_X1" if show_cells else "U5", ACC if "U5" in hl else INK)
    if show_cells:
        for gid, (x, y, n) in GS.items():
            s += T(x + 30, y - (40 if n == 3 else 30), "NAND3_X1" if n == 3 else "NAND2_X1", 10, INK2)
    if show_nets:
        s += T(392, 102, "n1", 12, ACC, "start") + T(420, 193, "n2", 12, ACC, "start") + T(392, 284, "n3", 12, ACC, "start")
        s += T(575, 193, "d", 12, ACC, "start")
    return s


# ------------------------------------------------------------------ layout schematico di una cella NAND2
def cell_nand2(x0, y0, fold=1, H=230, labels=True):
    """fold=1: NAND2_X1; fold=2: NAND2_X2 (transistori ripiegati in due dita, W doppia)."""
    RW, PW, M = 30, 12, 14
    npoly = 2 * fold
    nreg = npoly + 1
    W = 2 * M + nreg * RW + npoly * PW
    rx = [x0 + M + i * (RW + PW) for i in range(nreg)]          # bordo sinistro delle regioni di diffusione
    px = [x0 + M + RW + i * (RW + PW) for i in range(npoly)]     # bordo sinistro dei poly
    pd = (y0 + 36, 58)          # diffusione p: y, altezza
    nd = (y0 + 146, 34)         # diffusione n
    s = R(x0, y0, W, H, "#ffffff", INK2, 1)
    s += R(x0, y0, W, 112, L["nwell"])
    s += R(x0 + M - 4, pd[0], W - 2 * M + 8, pd[1], L["pdiff"], op=.9)
    s += R(x0 + M - 4, nd[0], W - 2 * M + 8, nd[1], L["ndiff"], op=.9)
    # funzione delle regioni: X1  p: VDD Y VDD   n: GND - Y
    #                         X2  p: VDD Y VDD Y VDD   n: GND - Y - GND
    if fold == 1:
        pfun, nfun, pin_of = ["V", "Y", "V"], ["G", "-", "Y"], ["A", "B"]
    else:
        pfun, nfun, pin_of = ["V", "Y", "V", "Y", "V"], ["G", "-", "Y", "-", "G"], ["A", "B", "B", "A"]
    # poly
    for i, x in enumerate(px):
        s += R(x, y0 + 26, PW, H - 52, L["poly"], op=.9)
    if fold == 2:
        s += R(px[1], y0 + 24, px[2] + PW - px[1], 9, L["poly"], op=.9)   # ponte di poly fra le due dita B
    # metal 1: binari
    s += R(x0, y0, W, 18, L["m1"]) + R(x0, y0 + H - 18, W, 18, L["m1"])
    # contatti e collegamenti ai binari
    for i, f in enumerate(pfun):
        cx = rx[i] + RW / 2
        if f == "V":
            s += R(cx - 5, y0 + 10, 10, pd[0] + 22 - (y0 + 10), L["m1"])
        s += R(cx - 4, pd[0] + 22, 8, 8, L["cont"])
    for i, f in enumerate(nfun):
        cx = rx[i] + RW / 2
        if f == "G":
            s += R(cx - 5, nd[0] + 12, 10, y0 + H - 10 - (nd[0] + 12), L["m1"])
        if f != "-":
            s += R(cx - 4, nd[0] + 13, 8, 8, L["cont"])
    # uscita Y in metal 1
    ymid = y0 + 112
    ys = [rx[i] + RW / 2 for i, f in enumerate(pfun) if f == "Y"]
    yn = [rx[i] + RW / 2 for i, f in enumerate(nfun) if f == "Y"]
    for cx in ys:
        s += R(cx - 4, pd[0] + 22, 8, ymid - pd[0] - 22 + 4, L["m1"], op=.95)
    xs = ys + yn
    s += R(min(xs) - 4, ymid - 4, max(xs) - min(xs) + 8, 8, L["m1"], op=.95)
    for cx in yn:
        s += R(cx - 4, ymid - 4, 8, nd[0] + 17 - ymid + 4, L["m1"], op=.95)
    # pin d'ingresso
    pin_y = y0 + 134
    if fold == 1:
        for i, x in enumerate(px):
            s += R(x - 1, pin_y - 7, PW + 2, 14, L["m1"]) + R(x + 2, pin_y - 4, 8, 8, L["cont"])
    else:
        # A: dita 0 e 3 unite in metal 2; B: pin sul poly 1 (le dita B sono unite dal ponte di poly)
        for i in (0, 3):
            s += R(px[i] + 2, pin_y - 4, 8, 8, L["cont"])
        s += R(px[0] - 2, pin_y - 5, px[3] - px[0] + PW + 4, 10, L["m2"], op=.85)
        s += R(px[1] - 1, y0 + 189, PW + 2, 14, L["m1"]) + R(px[1] + 2, y0 + 192, 8, 8, L["cont"])
    if labels:
        if fold == 1:
            s += T(px[0] + PW / 2, y0 + H + 16, "A", 12, INK, weight="bold") + T(px[1] + PW / 2, y0 + H + 16, "B", 12, INK, weight="bold")
        else:
            s += (T(px[0] + PW / 2, y0 + H + 16, "A", 12, INK, weight="bold") + T(px[1] + PW / 2, y0 + H + 16, "B", 12, INK, weight="bold")
                  + T(px[2] + PW / 2, y0 + H + 16, "B", 12, INK, weight="bold") + T(px[3] + PW / 2, y0 + H + 16, "A", 12, INK, weight="bold"))
        s += T(max(xs) + 14, ymid + 4, "Y", 12, INK, "start", "bold")
        s += T(x0 + W / 2, y0 + 13, "VDD", 10, "#ffffff", weight="bold") + T(x0 + W / 2, y0 + H - 5, "GND", 10, "#ffffff", weight="bold")
    return s, W


# ------------------------------------------------------------------ riga di celle stilizzata (come nell'animazione)
CELLS = [("U1", "NAND2_X1", 70, [("A", .3), ("B", .55), ("Y", .82)], [.3, .55]),
         ("U2", "NAND2_X1", 70, [("A", .3), ("B", .55), ("Y", .82)], [.3, .55]),
         ("U3", "NAND2_X1", 70, [("A", .3), ("B", .55), ("Y", .82)], [.3, .55]),
         ("U4", "NAND3_X1", 95, [("A", .22), ("B", .42), ("C", .62), ("Y", .85)], [.22, .42, .62]),
         ("U5", "DFF_X1", 210, [("D", .08), ("CK", .2), ("Q", .92)], [.08, .2, .3, .4, .5, .6, .7, .8])]
RY0, RY1, RPIN = 150, 270, 210


def row_geom(u4w=95):
    ws = [u4w if c[0] == "U4" else c[2] for c in CELLS]
    x = round((800 - sum(ws)) / 2) - 10
    geo = {}
    for c, w in zip(CELLS, ws):
        geo[c[0]] = dict(x=x, w=w, type=c[1], pins={n: round(x + f * w) for n, f in c[3]}, poly=c[4])
        x += w
    return geo


def draw_row(geo, hl=(), labels=True):
    s = ""
    for cid, c in geo.items():
        x, w = c["x"], c["w"]
        s += R(x, RY0, w, RY1 - RY0, ACC2 if cid in hl else "#f4f6f7", ACC if cid in hl else "#8d9aa3", 1.2)
        s += R(x, RY0, w, 11, L["rail"]) + R(x, RY1 - 11, w, 11, L["rail"])
        s += R(x + 5, RY0 + 20, w - 10, 26, L["pdiff"], op=.55) + R(x + 5, RY1 - 46, w - 10, 20, L["ndiff"], op=.55)
        for f in c["poly"]:
            s += R(x + f * w - 3, RY0 + 14, 6, RY1 - RY0 - 28, L["poly"], op=.85)
        for n, px in c["pins"].items():
            s += R(px - 5, RPIN - 5, 10, 10, L["cont"])
        if labels:
            s += T(x + w / 2, RY1 + 16, cid, 11, INK) + T(x + w / 2, RY1 + 29, c["type"], 10, INK2)
    return s


def routes(geo):
    P = lambda i, n: geo[i]["pins"][n]
    py = RPIN
    return [
        ("a", [[(30, 60), (P("U2", "A"), 60)], [(P("U1", "A"), 60), (P("U1", "A"), py)], [(P("U2", "A"), 60), (P("U2", "A"), py)]]),
        ("b", [[(30, 80), (P("U3", "A"), 80)], [(P("U1", "B"), 80), (P("U1", "B"), py)], [(P("U3", "A"), 80), (P("U3", "A"), py)]]),
        ("c", [[(30, 100), (P("U3", "B"), 100)], [(P("U2", "B"), 100), (P("U2", "B"), py)], [(P("U3", "B"), 100), (P("U3", "B"), py)]]),
        ("n1", [[(P("U1", "Y"), py), (P("U1", "Y"), 315), (P("U4", "A"), 315), (P("U4", "A"), py)]]),
        ("n2", [[(P("U2", "Y"), py), (P("U2", "Y"), 335), (P("U4", "B"), 335), (P("U4", "B"), py)]]),
        ("n3", [[(P("U3", "Y"), py), (P("U3", "Y"), 355), (P("U4", "C"), 355), (P("U4", "C"), py)]]),
        ("d", [[(P("U4", "Y"), py), (P("U4", "Y"), 120), (P("U5", "D"), 120), (P("U5", "D"), py)]]),
        ("clk", [[(30, 135), (P("U5", "CK"), 135), (P("U5", "CK"), py)]]),
        ("y", [[(P("U5", "Q"), py), (P("U5", "Q"), 375), (770, 375)]]),
    ]


def draw_routes(geo, hl=(), labels=True):
    s = ""
    for net, segs in routes(geo):
        for seg in segs:
            for (x1, y1), (x2, y2) in zip(seg, seg[1:]):
                hor = abs(y1 - y2) < .5
                col = ACC if net in hl else (L["m2"] if hor else L["m3"])
                s += Ln(x1, y1, x2, y2, col, 4)
            for (x, y) in seg[1:]:
                s += R(x - 3.5, y - 3.5, 7, 7, L["cont"])
    if labels:
        P = lambda i, n: geo[i]["pins"][n]
        for net, y in (("a", 55), ("b", 75), ("c", 95), ("clk", 130)):
            s += T(32, y, net, 12, ACC, "start")
        s += T((P("U1", "Y") + P("U4", "A")) / 2, 311, "n1", 12, ACC) + T((P("U2", "Y") + P("U4", "B")) / 2, 331, "n2", 12, ACC)
        s += T((P("U3", "Y") + P("U4", "C")) / 2, 351, "n3", 12, ACC) + T((P("U4", "Y") + P("U5", "D")) / 2, 115, "d", 12, ACC)
        s += T(776, 379, "y", 12, ACC, "start")
    return s


def legend(x, y, items, size=11):
    s, cx = "", x
    for lab, col in items:
        s += R(cx, y - 9, 14, 10, col) + T(cx + 19, y, lab, size, INK2, "start")
        cx += 26 + len(lab) * size * .55
    return s


LEG_LAYOUT = [("n-well", L["nwell"]), ("diffusione p (PMOS)", L["pdiff"]), ("diffusione n (NMOS)", L["ndiff"]),
              ("polisilicio (gate dei MOS)", L["poly"]), ("metal 1", L["m1"]), ("contatto", L["cont"])]


# ================================================================== FIGURE
def fig_porte():
    body = ""
    items = [
        ("INV", "Y = ¬A", lambda x, y: sym_inv(x, y), 1),
        ("NAND2", "Y = ¬(A·B)", lambda x, y: sym_nand(x, y, 2), 2),
        ("NOR2", "Y = ¬(A+B)", lambda x, y: sym_nor(x, y), 2),
        ("NAND3", "Y = ¬(A·B·C)", lambda x, y: sym_nand(x, y, 3), 3),
        ("AOI21", "Y = ¬(A·B + C)", None, 3),
        ("DFF", "Q ← D sul fronte di CK", None, 0),
    ]
    for i, (name, fn, draw, nin) in enumerate(items):
        cx = 30 + (i % 3) * 300
        cy = 60 + (i // 3) * 190
        body += R(cx, cy, 280, 170, PANEL, "none", 0, 1, 8)
        body += T(cx + 14, cy + 24, name, 15, INK, "start", "bold") + T(cx + 266, cy + 24, fn, 13, ACC, "end")
        x, y = cx + 100, cy + 95
        if name == "AOI21":
            body += sym_and(x - 20, y - 18, 40) + sym_nor(x + 50, y, 60)
            body += Ln(x - 50, y - 28, x - 20, y - 28) + Ln(x - 50, y - 8, x - 20, y - 8) + T(x - 56, y - 24, "A", 12, INK, "end") + T(x - 56, y - 4, "B", 12, INK, "end")
            body += PL([(x + 16, y - 18), (x + 40, y - 18), (x + 40, y - 12), (x + 56, y - 12)])
            body += PL([(x - 50, y + 22), (x + 40, y + 22), (x + 40, y + 12), (x + 56, y + 12)]) + T(x - 56, y + 26, "C", 12, INK, "end")
            body += Ln(x + 121, y, x + 150, y) + T(x + 156, y + 4, "Y", 12, INK, "start")
        elif name == "DFF":
            body += sym_dff(x - 10, y - 50, 90, 96)
            body += Ln(x - 50, y - 10, x - 10, y - 10) + T(x - 56, y - 6, "D", 12, INK, "end")
            body += Ln(x - 50, y + 26, x - 10, y + 26) + T(x - 56, y + 30, "CK", 12, INK, "end")
            body += Ln(x + 80, y - 10, x + 120, y - 10) + T(x + 126, y - 6, "Q", 12, INK, "start")
        else:
            body += draw(x, y)
            if name == "INV":
                pins, xo = [y], x + 54
            elif name == "NOR2":
                pins, xo = [y - 12, y + 12], x + 76
            else:
                pins, xo = [nand_pin(y, nin, k) for k in range(nin)], nand_out(x, nin)
            for k, py in enumerate(pins):
                xin = x + (6 if name == "NOR2" else 0)
                body += Ln(x - 40, py, xin, py) + T(x - 46, py + 4, "ABC"[k], 12, INK, "end")
            body += Ln(xo, y, xo + 36, y) + T(xo + 42, y + 4, "Y", 12, INK, "start")
    body += T(30, 448, "Una porta logica è una funzione booleana: il simbolo non dice nulla su dimensioni, transistori o forma sul silicio.", 12, INK2, "start")
    body += T(30, 466, "La stessa porta (per esempio NAND2) esiste in libreria in più celle: NAND2_X1, NAND2_X2, NAND2_X4…", 12, INK2, "start")
    save("figura-progetto-porte-logiche.svg", 930, 480, body, "Porte logiche: simbolo e funzione")


def fig_cella():
    body = ""
    s1, w1 = cell_nand2(40, 70, 1)
    s2, w2 = cell_nand2(330, 70, 2)
    body += s1 + s2
    body += T(40 + w1 / 2, 60, "NAND2_X1 (4 MOS)", 14, INK, weight="bold") + T(330 + w2 / 2, 60, "NAND2_X2 (8 MOS, a dita)", 14, INK, weight="bold")
    # quote
    body += arrow(24, 185, 24, 72, INK2) + arrow(24, 185, 24, 298, INK2) + '<text x="14" y="185" font-family="Helvetica, Arial, sans-serif" font-size="11" fill="#5f5e57" text-anchor="middle" transform="rotate(-90 14 185)">altezza fissa (uguale per tutte le celle)</text>'
    body += arrow(40 + w1 / 2, 338, 40, 338, INK2) + arrow(40 + w1 / 2, 338, 40 + w1, 338, INK2) + T(40 + w1 / 2, 354, f"larghezza 1x", 11, INK2)
    body += arrow(330 + w2 / 2, 338, 330, 338, INK2) + arrow(330 + w2 / 2, 338, 330 + w2, 338, INK2) + T(330 + w2 / 2, 354, "larghezza ≈ 1.6×", 11, INK2)
    # note a destra
    nx = 610
    notes = [
        ("Cosa contiene una cella", True),
        ("• binari VDD e GND in metal 1, sopra e sotto:", False),
        ("  affiancando celle uguali in altezza, si uniscono", False),
        ("• in alto la n-well con la diffusione p: i 2 PMOS", False),
        ("  in parallelo (contatti VDD – Y – VDD)", False),
        ("• in basso la diffusione n: i 2 NMOS in serie", False),
        ("  (GND – nodo interno – Y)", False),
        ("• ogni striscia di poly è il gate di un PMOS", False),
        ("  e di un NMOS: è l'ingresso A o B", False),
        ("• l'uscita Y in metal 1 unisce i drain", False),
        ("• i pin A, B, Y sono in posizione nota", False),
        ("", False),
        ("Versione 2x", True),
        ("• W doppia ottenuta ripiegando ogni MOS in", False),
        ("  due «dita» (A B B A): l'altezza resta uguale,", False),
        ("  la cella si allarga", False),
        ("• le dita A si uniscono in metal 2, le dita B", False),
        ("  con un ponte di poly", False),
        ("• R dimezzata, capacità d'ingresso doppia", False),
    ]
    for i, (t, b) in enumerate(notes):
        body += T(nx, 84 + i * 15.5, t, 12 if not b else 13, INK if b else INK2, "start", "bold" if b else "normal")
    body += legend(40, 392, LEG_LAYOUT[:4]) + legend(40, 412, LEG_LAYOUT[4:] + [("metal 2", L["m2"])])
    body += T(40, 438, "Layout schematico, non in scala e senza regole di progetto: mostra la struttura, non un disegno reale.", 11, INK2, "start", italic=True)
    save("figura-progetto-cella-nand2-layout.svg", 930, 450, body, "Cella standard: la NAND2 in versione 1x e 2x (layout schematico)")


def fig_cella_istanza():
    body = ""
    # scaffale della libreria
    body += R(20, 50, 230, 400, PANEL, "none", 0, 1, 8) + T(135, 74, "libreria della fonderia", 13, INK, weight="bold")
    lib = ["INV_X1", "NAND2_X1", "NAND2_X2", "NAND3_X1", "NOR2_X1", "AOI21_X1", "DFF_X1"]
    for i, n in enumerate(lib):
        hl = n == "NAND2_X1"
        body += R(40, 88 + i * 50, 190, 40, ACC2 if hl else "#ffffff", ACC if hl else "#9aa3a8", 1.4 if hl else 1, 1, 5)
        body += T(135, 113 + i * 50, n, 13, ACC if hl else INK, mono=True, weight="bold" if hl else "normal")
    body += T(135, 440, "una sola NAND2_X1", 12, ACC)
    # istanze
    gx = 470
    for k, (uid, a, b, out) in enumerate([("U1", "a", "b", "n1"), ("U2", "a", "c", "n2"), ("U3", "b", "c", "n3")]):
        y = 130 + k * 115
        body += arrow(232, 160, gx - 70, y, ACC, 1.4)
        body += sym_nand(gx, y, 2, uid, ACC2, ACC)
        body += Ln(gx - 50, y - 12, gx, y - 12) + Ln(gx - 50, y + 12, gx, y + 12) + T(gx - 56, y - 8, a, 13, INK, "end") + T(gx - 56, y + 16, b, 13, INK, "end")
        body += Ln(nand_out(gx, 2), y, nand_out(gx, 2) + 40, y) + T(nand_out(gx, 2) + 46, y + 4, out, 13, ACC, "start")
        body += T(gx + 30, y - 32, f"istanza {uid} della cella NAND2_X1", 11, INK2)
    cs, cw = cell_nand2(0, 0, 1)
    body += R(700, 70, 180, 330, PANEL, "none", 0, 1, 8) + T(790, 94, "dentro NAND2_X1", 13, INK, weight="bold")
    body += g(cs, 790 - cw * .9 / 2, 112, .9) + T(790, 348, "il layout già disegnato:", 11, INK2) + T(790, 364, "lo stesso per U1, U2, U3", 11, INK2)
    body += T(450, 448, "cella = il modello in libreria (layout, pin, ritardi), disegnato e caratterizzato una volta", 12, INK2)
    body += T(450, 466, "istanza = ogni copia usata nel circuito, con il suo nome e le sue net", 12, INK2)
    save("figura-progetto-cella-vs-istanza.svg", 900, 485, body, "Una cella, tre istanze")


def fig_rtl():
    body = R(16, 44, 470, 170, PANEL, "none", 0, 1, 8) + T(30, 66, "riporto_reg.v", 11, INK2, "start", mono=True)
    code = ["module riporto_reg(input clk, a, b, c,", "                   output reg y);", "  always @(posedge clk)",
            "    y <= (a & b) | (a & c) | (b & c);", "endmodule"]
    for i, c in enumerate(code):
        body += T(30, 94 + i * 23, c, 13, INK, "start", mono=True)
    # schema a blocchi
    for i, n in enumerate("abc"):
        body += T(522, 82 + i * 30, n, 13, INK, "end") + Ln(528, 78 + i * 30, 570, 78 + i * 30)
    body += R(570, 52, 130, 108, ACC2, ACC, 2, 1, 10) + T(635, 98, "logica", 13, ACC, weight="bold") + T(635, 116, "combinatoria", 13, ACC, weight="bold")
    body += T(635, 176, "ab + ac + bc", 12, ACC)
    body += Ln(700, 106, 742, 106) + T(721, 99, "D", 11, INK2) + sym_dff(742, 66, 70, 80) + Ln(812, 106, 860, 106) + T(866, 110, "y", 13, INK, "start")
    body += PL([(730, 200), (730, 134), (742, 134)]) + T(730, 214, "clk", 11, INK2)
    body += T(777, 58, "registro", 11, INK2)
    # forme d'onda
    X0, CW, top = 130, 170, 250
    vals = [(1, 1, 0), (0, 1, 0), (1, 0, 1), (0, 0, 1)]
    init = (0, 0, 1)
    maj = lambda v: 1 if sum(v) >= 2 else 0
    for i, r in enumerate(["clk", "a", "b", "c", "y"]):
        body += T(76, top + 26 + i * 44, r, 13, ACC if r == "y" else INK, "end", "bold" if r == "y" else "normal")
    ck = [(X0 - 40, top + 36)]
    for k in range(4):
        x = X0 + k * CW
        ck += [(x, top + 36), (x, top + 14), (x + CW / 2, top + 14), (x + CW / 2, top + 36)]
    ck += [(X0 + 4 * CW, top + 36), (X0 + 4 * CW, top + 14), (X0 + 4 * CW + 20, top + 14)]
    body += PL(ck)
    for j in range(3):
        yb = top + 44 * (j + 1)
        hi, lo = yb + 14, yb + 36
        pts = [(X0 - 40, hi if init[j] else lo)]
        for k in range(4):
            x = X0 + k * CW + 20
            pts += [(x, pts[-1][1]), (x, hi if vals[k][j] else lo)]
        pts.append((X0 + 4 * CW + 20, pts[-1][1]))
        body += PL(pts)
    yb = top + 176
    hi, lo = yb + 14, yb + 36
    body += f'<defs><pattern id="h" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="7" stroke="{INK2}" stroke-width="1"/></pattern></defs>'
    body += R(X0 - 40, hi, 50, lo - hi, "url(#h)") + T(X0 - 15, yb + 30, "?", 13, BAD, weight="bold")
    samp = [init] + vals
    ypts = []
    for k in range(5):
        x = X0 + k * CW + 10
        v = hi if maj(samp[k]) else lo
        if ypts:
            ypts.append((x, ypts[-1][1]))
        ypts.append((x, v))
    ypts.append((X0 + 4 * CW + 25, ypts[-1][1]))
    body += PL(ypts, ACC, 2.6)
    for k in range(5):
        body += Ln(X0 + k * CW, top + 6, X0 + k * CW, yb + 42, INK2, 1, "4 4")
        lab = "".join(map(str, samp[k]))
        body += T(X0 + k * CW + (6 if k < 4 else 24), yb + (58 if k % 2 == 0 else 72), f"campiona abc={lab} → y={maj(samp[k])}", 10, INK2, "start" if k < 4 else "end")
    body += T(16, 522, "RTL = registri + logica combinatoria fra un registro e l'altro; il comportamento è definito ciclo per ciclo: y cambia solo sui fronti di salita.", 12, INK2, "start")
    body += T(16, 540, "Prima del primo fronte y è indefinito (?): le specifiche non dicevano il valore iniziale, in un progetto vero si aggiunge un reset.", 12, INK2, "start")
    save("figura-progetto-rtl-riporto.svg", 900, 552, body, "Livello RTL: codice Verilog, schema a blocchi e forme d'onda")


def fig_netlist():
    body = g(schematic(), 0, 20)
    nl = ["NAND2_X1 U1 (.A(a),  .B(b),  .Y(n1));", "NAND2_X1 U2 (.A(a),  .B(c),  .Y(n2));", "NAND2_X1 U3 (.A(b),  .B(c),  .Y(n3));",
          "NAND3_X1 U4 (.A(n1), .B(n2), .C(n3), .Y(d));", "DFF_X1   U5 (.D(d),  .CK(clk), .Q(y));"]
    body += R(20, 392, 760, 112, PANEL, "none", 0, 1, 8) + T(34, 412, "netlist (riporto_reg.v sintetizzato)", 11, INK2, "start")
    for i, l in enumerate(nl):
        body += T(34, 434 + i * 16, l, 13, INK, "start", mono=True)
    body += T(560, 434, "istanze: U1…U5", 12, ACC, "start") + T(560, 452, "celle: NAND2_X1, NAND3_X1, DFF_X1", 12, ACC, "start")
    body += T(560, 470, "net: a b c n1 n2 n3 d clk y", 12, ACC, "start") + T(560, 488, "fan-out: a = 2, n1 = 1, d = 1", 12, ACC, "start")
    save("figura-progetto-netlist-gate.svg", 800, 515, body, "Livello gate: lo schema e la sua netlist")


def fig_riga_routing():
    geo = row_geom()
    top = draw_row(geo) + R(40, RY0, 720, 11, L["rail"], op=.35) + R(40, RY1 - 11, 720, 11, L["rail"], op=.35)
    top += T(36, RY0 + 10, "VDD", 11, INK2, "end") + T(36, RY1 - 1, "GND", 11, INK2, "end")
    top += T(400, 120, "placement: le 5 istanze affiancate in una riga; i binari VDD e GND diventano continui", 13, INK)
    body = g(top, 0, -60)
    body += g(draw_row(geo) + draw_routes(geo), 0, 250)
    body += T(400, 294, "routing: ogni net diventa fili; orizzontali in metal 4, verticali in metal 3, vie (■) fra i livelli; fili su livelli diversi si incrociano senza toccarsi", 12, INK)
    body += legend(60, 662, [("metal 4 (orizzontale)", L["m2"]), ("metal 3 (verticale)", L["m3"]), ("via / pin", L["cont"]),
                             ("binari VDD, GND", L["rail"]), ("poly", L["poly"]), ("diff. p", L["pdiff"]), ("diff. n", L["ndiff"])])
    save("figura-progetto-riga-e-routing.svg", 800, 675, body, "Back-end: placement in riga e routing su più livelli di metal")


def fig_floorplan():
    b = R(80, 40, 640, 400, "#ffffff", INK2, 1, 1, 4)
    for i in range(12):
        b += R(100 + i * 50, 46, 22, 22, PANEL, INK2, 1) + R(100 + i * 50, 412, 22, 22, PANEL, INK2, 1)
    for i in range(7):
        b += R(86, 92 + i * 46, 22, 22, PANEL, INK2, 1) + R(692, 92 + i * 46, 22, 22, PANEL, INK2, 1)
    for n, y in (("a", 107), ("b", 153), ("c", 199), ("clk", 245), ("y", 291)):
        b += T(97, y, n, 11, ACC, weight="bold")
    b += R(130, 88, 540, 306, "none", BAD, 5) + R(140, 98, 520, 286, "none", L["m2"], 5)
    b += T(400, 84, "anello di alimentazione del core (VDD / GND)", 11, INK2)
    b += R(478, 114, 168, 150, "none", INK2, 1.2, dash="5 4") + R(488, 124, 148, 130, PANEL, INK2, 1.2)
    b += T(562, 184, "RAM", 18, INK, weight="bold") + T(562, 204, "macro (IP)", 11, INK2) + T(562, 280, "halo", 11, INK2)
    for i in range(8):
        b += R(160, 118 + i * 32, 290, 24, ACC2 if i == 2 else "#f4f6f7", ACC if i == 2 else "#8d9aa3", 1.6 if i == 2 else 1)
    b += R(302, 106, 6, 268, L["rail"]) + T(318, 114, "power stripe", 11, INK2, "start")
    b += T(230, 377, "righe di celle standard", 11, INK2)
    b += arrow(455, 194, 520, 316, ACC) + R(470, 318, 220, 44, ACC2, ACC, 1.5, 1, 4)
    b += T(580, 337, "il riporto registrato:", 12, ACC) + T(580, 354, "5 celle in questa riga", 12, ACC)
    save("figura-progetto-floorplan.svg", 800, 460, b, "Floorplan: dove finisce il circuito nel chip")


def fig_timing():
    # dalla derivazione: t = t0 + kC*C + kT*Tin  (ns, pF ipotetici)
    cases = [("stima in sintesi\n(C = 0.02 pF, NAND3_X1)", [0.069, 8.43 * 0.02, 0.364 * 0.1]),
             ("dopo l'estrazione\n(C = 0.06 pF, NAND3_X1)", [0.069, 8.43 * 0.06, 0.364 * 0.1]),
             ("in-place optimization\n(C = 0.06 pF, NAND3_X2)", [0.069, 4.215 * 0.06, 0.364 * 0.1])]
    cols = [("ritardo intrinseco t₀", "#8d9aa3"), ("termine di carico k_C·C", ACC), ("pendenza d'ingresso k_T·T", "#e8a25c")]
    X, SC, b = 250, 900, ""
    for v in (0, .1, .2, .3, .4, .5, .6, .7):
        x = X + v * SC
        b += Ln(x, 60, x, 300, "#dddbd3", 1) + T(x, 318, f"{v:.1f}", 11, INK2)
    b += T(X + .35 * SC, 338, "t_pHL di U4 (ns)", 12, INK2)
    for i, (lab, seg) in enumerate(cases):
        y = 80 + i * 75
        l1, l2 = lab.split("\n")
        b += T(X - 12, y + 16, l1, 12, INK, "end", "bold") + T(X - 12, y + 32, l2, 11, INK2, "end")
        x = X
        for v, (_, c) in zip(seg, cols):
            b += R(x, y, v * SC, 36, c)
            x += v * SC
        tot = sum(seg)
        b += T(x + 8, y + 23, f"{tot:.3f} ns", 13, BAD if i == 1 else INK, "start", "bold")
    b += legend(X, 365, [(n, c) for n, c in cols])
    b += T(20, 392, "Tabella NAND3 di Lez002 p.34 (In1, t_pHL, 1.2 V, 125 °C): t = 0.069 + 8.43·C + 0.364·T. Unità ns e pF ipotizzate; C e T = 0.1 ns sono valori d'esempio.", 11, INK2, "start")
    b += T(20, 408, "Per NAND3_X2 si assume k_C dimezzato (R dimezzata) e t₀, k_T invariati. Cambia solo il termine di carico: è il filo che decide.", 11, INK2, "start")
    save("figura-progetto-chiusura-timing.svg", 920, 420, b, "Chiusura del timing: il ritardo di U4 prima e dopo il routing")


def fig_approcci():
    W, H = 450, 300
    b = ""
    titles = [("FPGA", "chip già fatto: si carica la configurazione"), ("Structured ASIC", "celle prefabbricate: si aggiungono solo i fili"),
              ("ASIC a celle standard", "celle di libreria piazzate e collegate dal CAD"), ("Full-custom", "ogni rettangolo disegnato a mano")]
    for k, (t, sub) in enumerate(titles):
        ox, oy = 16 + (k % 2) * (W + 16), 44 + (k // 2) * (H + 16)
        b += R(ox, oy, W, H, PANEL, "none", 0, 1, 8) + T(ox + 14, oy + 24, t, 15, INK, "start", "bold") + T(ox + 14, oy + 42, sub, 11, INK2, "start")
    # FPGA
    ox, oy = 16, 44
    p = ""
    for r in range(3):
        for c in range(3):
            x, y = ox + 20 + c * 62, oy + 70 + r * 66
            hl = (r, c) == (1, 1)
            p += R(x, y, 44, 44, ACC2 if hl else "#ffffff", ACC if hl else "#9aa3a8", 1.4, 1, 3) + ("" if hl else T(x + 22, y + 27, "BL", 10, INK2))
            p += f'<rect x="{x + 49}" y="{y + 49}" width="8" height="8" transform="rotate(45 {x + 53} {y + 53})" fill="#c9c6bc"/>'
    p += PL([(ox + 6, oy + 150), (ox + 82, oy + 150)], ACC, 2.4) + T(ox + 8, oy + 130, "a b c", 10, ACC, "start")
    lx, ly = ox + 230, oy + 60
    bits = [0, 0, 0, 1, 0, 1, 1, 1]
    for i, v in enumerate(bits):
        p += T(lx, ly + 16 + i * 25, f"{i >> 2 & 1}{i >> 1 & 1}{i & 1}", 10, INK2, "end", mono=True) + R(lx + 6, ly + i * 25, 24, 22, ACC2, ACC, 1) + T(lx + 18, ly + 16 + i * 25, v, 12, ACC, weight="bold")
    p += f'<polygon points="{lx + 46},{ly} {lx + 82},{ly + 30} {lx + 82},{ly + 170} {lx + 46},{ly + 200}" fill="#ffffff" stroke="{INK}" stroke-width="1.5"/>'
    p += T(lx + 64, ly + 104, "MUX", 10, INK) + T(lx + 64, ly + 216, "a b c", 10, INK)
    p += Ln(lx + 82, ly + 100, lx + 108, ly + 100) + R(lx + 108, ly + 80, 40, 40, "#ffffff", INK, 1.5) + T(lx + 128, ly + 104, "FF", 10, INK)
    p += Ln(lx + 148, ly + 100, lx + 172, ly + 100) + T(lx + 176, ly + 104, "y", 12, INK, "start")
    p += T(lx + 140, ly + 40, "LUT a 3 ingressi:", 10, INK2) + T(lx + 140, ly + 54, "8 bit di SRAM + MUX", 10, INK2) + T(ox + 112, oy + 290, "BL = blocco logico · ◆ = interruttore", 10, INK2)
    b += p
    # structured ASIC
    ox = 16 + W + 16
    pick = {(1, 1): "U1", (1, 2): "U2", (2, 1): "U3", (2, 2): "U4", (2, 3): "U5"}
    pos = lambda r, c: (ox + 24 + c * 82, oy + 62 + r * 56)
    for r in range(4):
        for c in range(5):
            x, y = pos(r, c)
            uid = pick.get((r, c))
            kind = "FF" if uid == "U5" else ("NAND" if uid else ("FF" if (r + c) % 3 == 2 else "NAND"))
            b += R(x, y, 60, 38, ACC2 if uid else "#ffffff", ACC if uid else "#9aa3a8", 1.4, 1, 3) + T(x + 30, y + 16, kind, 10, ACC if uid else INK2)
            if uid:
                b += T(x + 30, y + 30, uid, 10, ACC, weight="bold")
    (x11, y11), (x12, y12), (x21, y21), (x22, y22), (x23, y23) = pos(1, 1), pos(1, 2), pos(2, 1), pos(2, 2), pos(2, 3)
    wires = [[(x11 + 60, y11 + 19), (x11 + 71, y11 + 19), (x11 + 71, y22 + 10), (x22, y22 + 10)],
             [(x12 + 30, y12 + 38), (x12 + 30, y12 + 47), (x22 + 30, y22)],
             [(x21 + 60, y21 + 28), (x22, y22 + 28)], [(x22 + 60, y22 + 19), (x23, y23 + 19)]]
    for w in wires:
        for (a1, b1), (a2, b2) in zip(w, w[1:]):
            b += Ln(a1, b1, a2, b2, L["m2"] if abs(b1 - b2) < .5 else L["m3"], 3.4)
    b += T(ox + W / 2, oy + 290, "solo i fili (pochi livelli di metal) sono del progetto; le altre celle restano inutilizzate", 10, INK2)
    # celle standard
    ox, oy = 16, 44 + H + 16
    geo = row_geom()
    b += g(draw_row(geo, labels=False) + draw_routes(geo, labels=False), ox + 4, oy + 40, .55)
    b += T(ox + W / 2, oy + 290, "NAND2_X1 ×3, NAND3_X1, DFF_X1 in una riga, fili su metal 3 e metal 4", 10, INK2)
    # full-custom
    ox = 16 + W + 16
    fc = ""
    sx, sy = ox + 30, oy + 60
    fc += R(sx, sy, 390, 12, L["m1"]) + R(sx, sy + 196, 390, 12, L["m1"])
    fc += R(sx + 30, sy + 34, 230, 46, L["pdiff"], op=.9) + R(sx + 30, sy + 136, 230, 24, L["ndiff"], op=.9)
    for i, n in enumerate("abcab"):
        x = sx + 56 + i * 44
        fc += R(x, sy + 22, 10, 156, L["poly"], op=.9) + T(x + 5, sy + 192, n, 11, INK, weight="bold")
    fc += R(sx + 300, sy + 34, 60, 46, L["pdiff"], op=.9) + R(sx + 300, sy + 136, 60, 24, L["ndiff"], op=.9) + R(sx + 326, sy + 22, 10, 156, L["poly"], op=.9)
    fc += T(sx + 331, sy + 192, "inv", 10, INK, weight="bold")
    fc += R(sx + 36, sy + 8, 8, 34, L["m1"]) + R(sx + 36, sy + 150, 8, 50, L["m1"])
    fc += R(sx + 268, sy + 50, 8, 100, L["m1"]) + R(sx + 268, sy + 98, 64, 8, L["m1"]) + R(sx + 352, sy + 50, 8, 100, L["m1"])
    fc += T(sx + 195, sy + 224, "arancio: PMOS 4W₀ · blu: NMOS 2W₀ · rosso: poly · grigio: metal 1", 10, INK2)
    fc += T(sx + 368, sy + 104, "Cout", 10, INK, "start", "bold")
    b += fc + T(ox + W / 2, oy + 294, "porta complessa del riporto (Lez004 p.32): 5 NMOS + 5 PMOS + invertitore", 10, INK2)
    save("figura-progetto-quattro-approcci.svg", 2 * W + 48, 2 * H + 76, b, "Lo stesso circuito (riporto registrato) con le quattro tecniche")


def fig_livelli():
    W, H = 300, 230
    b = ""
    panels = ["1 · Specifiche", "2 · Comportamentale", "3 · RTL", "4 · Gate (netlist)", "5 · Transistor", "6 · Layout"]
    for k, t in enumerate(panels):
        ox, oy = 16 + (k % 3) * (W + 14), 44 + (k // 3) * (H + 14)
        b += R(ox, oy, W, H, PANEL, "none", 0, 1, 8) + T(ox + 12, oy + 22, t, 14, INK, "start", "bold")
        cx, cy = ox + 14, oy + 46
        if k == 0:
            for i, l in enumerate(["«A ogni fronte del clock y = 1", " se almeno due fra a, b, c", " valgono 1.", "Clock ≥ 500 MHz, area minima.»",
                                   "", "linguaggio naturale,", "può essere incompleta"]):
                b += T(cx, cy + 10 + i * 20, l, 12, INK if i < 4 else ACC, "start")
        elif k == 1:
            for i, l in enumerate(["int maggioranza(int a,", "                int b, int c)", "{ return a + b + c >= 2; }", "",
                                   "prova sugli 8 vettori:", "000→0  011→1  101→1", "110→1  111→1  …"]):
                b += T(cx, cy + 10 + i * 20, l, 11.5, INK if i < 3 else ACC, "start", mono=i < 3)
        elif k == 2:
            for i, n in enumerate("abc"):
                b += T(cx + 8, cy + 30 + i * 22, n, 12, INK, "end") + Ln(cx + 12, cy + 26 + i * 22, cx + 40, cy + 26 + i * 22)
            b += R(cx + 40, cy + 6, 96, 86, ACC2, ACC, 1.6, 1, 8) + T(cx + 88, cy + 46, "logica", 12, ACC) + T(cx + 88, cy + 62, "combinatoria", 11, ACC)
            b += Ln(cx + 136, cy + 49, cx + 166, cy + 49) + sym_dff(cx + 166, cy + 14, 56, 70) + Ln(cx + 222, cy + 49, cx + 260, cy + 49) + T(cx + 264, cy + 53, "y", 12, INK, "start")
            b += T(cx, cy + 128, "y <= (a&b)|(a&c)|(b&c);", 11.5, INK, "start", mono=True) + T(cx, cy + 150, "registri + logica, ciclo per ciclo", 11, ACC, "start")
        elif k == 3:
            b += g(schematic(show_cells=False, show_nets=False), cx - 30, cy - 18, .36)
            b += T(cx, cy + 128, "3 × NAND2_X1 + NAND3_X1 + DFF_X1", 11, ACC, "start") + T(cx, cy + 150, "istanze di celle di libreria", 11, ACC, "start")
        elif k == 4:
            # NAND2 a transistori, essenziale
            x0, y0 = cx + 40, cy + 2
            b += Ln(x0, y0, x0 + 100, y0) + T(x0 + 106, y0 + 4, "VDD", 10, INK2, "start")
            for j, xx in enumerate((x0 + 20, x0 + 80)):
                b += Ln(xx, y0, xx, y0 + 14) + R(xx - 9, y0 + 14, 18, 22, "#ffffff", L["pdiff"], 2) + T(xx - 14, y0 + 30, "AB"[j], 11, INK, "end") + Ln(xx, y0 + 36, xx, y0 + 50)
            b += Ln(x0 + 20, y0 + 50, x0 + 80, y0 + 50) + Ln(x0 + 50, y0 + 50, x0 + 50, y0 + 64) + Ln(x0 + 50, y0 + 56, x0 + 140, y0 + 56) + T(x0 + 146, y0 + 60, "Y", 11, INK, "start")
            for j in range(2):
                yy = y0 + 64 + j * 36
                b += R(x0 + 41, yy, 18, 22, "#ffffff", L["ndiff"], 2) + T(x0 + 36, yy + 16, "AB"[j], 11, INK, "end") + Ln(x0 + 50, yy + 22, x0 + 50, yy + 36)
            b += Ln(x0 + 30, y0 + 136, x0 + 70, y0 + 136) + T(x0 + 80, y0 + 140, "GND", 10, INK2, "start")
            b += T(cx, cy + 162, "NAND2: 2 PMOS in parallelo, 2 NMOS in serie", 11, ACC, "start")
        else:
            geo = row_geom()
            b += g(draw_row(geo, labels=False) + draw_routes(geo, labels=False), cx - 22, cy - 34, .38)
            b += T(cx, cy + 150, "celle in riga + fili di metal → maschere", 11, ACC, "start")
    b += T(16, 2 * H + 82, "Scendendo di livello la descrizione diventa più dettagliata e le stime di area, ritardo e potenza più precise (Lez002 pp.3–12).", 12, INK2, "start")
    save("figura-progetto-livelli-riporto.svg", 3 * W + 44, 2 * H + 96, b, "Il riporto registrato a ogni livello di astrazione")


def fig_canali():
    """Due significati di «canale»: canale del MOSFET (Lez003) e canale di routing (Lez002 p.43-44)."""
    b = ""
    # ---------------- pannello sinistro: MOSFET in sezione
    ox, oy, W, H = 16, 44, 440, 430
    b += R(ox, oy, W, H, PANEL, "none", 0, 1, 8)
    b += T(ox + 14, oy + 26, "Canale del MOSFET (Lez003)", 15, INK, "start", "bold")
    b += T(ox + 14, oy + 44, "vista in sezione di UN transistore", 11, INK2, "start")
    sy = oy + 200                                    # superficie del silicio
    b += R(ox + 20, sy, W - 40, 150, "#cfe8d6", INK2, .8) + T(ox + 70, sy + 136, "substrato p", 11, INK2)
    b += R(ox + 50, sy, 110, 40, L["ndiff"], INK2, .8) + T(ox + 105, sy + 25, "source n+", 11, "#ffffff", weight="bold")
    b += R(ox + W - 160, sy, 110, 40, L["ndiff"], INK2, .8) + T(ox + W - 105, sy + 25, "drain n+", 11, "#ffffff", weight="bold")
    b += R(ox + 160, sy - 6, W - 320, 6, "#f2c14e")                     # ossido di gate
    b += R(ox + 160, sy - 46, W - 320, 40, L["poly"], INK2, .8) + T(ox + W / 2, sy - 21, "gate (poly)", 12, "#ffffff", weight="bold")
    b += T(ox + W - 156, sy - 1, "← ossido di gate", 10, INK2, "start")
    # canale: strato sottile sotto l'ossido
    b += R(ox + 160, sy, W - 320, 9, ACC, op=.9)
    for i in range(9):
        b += dot(ox + 170 + i * 12.5, sy + 4.5, 2.2, "#ffffff")
    b += arrow(ox + W / 2 - 50, sy + 26, ox + W / 2 + 50, sy + 26, ACC, 1.8) + T(ox + W / 2, sy + 44, "corrente I_D", 11, ACC)
    b += arrow(ox + W / 2 + 10, sy + 80, ox + W / 2, sy + 12, ACC, 1.4)
    b += T(ox + W / 2 + 14, sy + 92, "CANALE: strato sottilissimo di silicio", 12, ACC, "middle", "bold")
    b += T(ox + W / 2 + 14, sy + 108, "sotto il gate, fra source e drain", 12, ACC)
    # quota L
    b += arrow(ox + W / 2, sy - 64, ox + 160, sy - 64, INK2) + arrow(ox + W / 2, sy - 64, ox + W - 160, sy - 64, INK2)
    b += T(ox + W / 2, sy - 70, "L = lunghezza di canale", 11, INK2)
    notes = ["• è dentro il silicio, in ogni singolo transistore",
             "• lo crea la tensione sul gate (V_GS > V_T)",
             "• ci scorrono le cariche (elettroni nell'NMOS)",
             "• la sua lunghezza L è la minima della tecnologia (nm)"]
    for i, t in enumerate(notes):
        b += T(ox + 20, oy + 64 + i * 17, t, 11.5, INK2, "start")
    # ---------------- pannello destro: canale di routing visto dall'alto
    ox2 = ox + W + 16
    W2 = 520
    b += R(ox2, oy, W2, H, PANEL, "none", 0, 1, 8)
    b += T(ox2 + 14, oy + 26, "Canale di routing (Lez002 pp.43–44)", 15, INK, "start", "bold")
    b += T(ox2 + 14, oy + 44, "vista dall'alto di un pezzo di blocco a celle standard", 11, INK2, "start")
    x0, x1 = ox2 + 30, ox2 + W2 - 20
    top0, top1 = oy + 62, oy + 140          # riga di celle superiore
    bot0, bot1 = oy + 300, oy + 378         # riga di celle inferiore
    widths = [70, 95, 60, 110, 80, 55]
    def row(y0, y1, flip):
        out, x = "", x0
        for w in widths:
            w = min(w, x1 - x)
            if w <= 10:
                break
            out += R(x, y0, w, y1 - y0, "#ffffff", "#8d9aa3", 1)
            out += R(x, y0 if not flip else y1 - 8, w, 8, L["rail"])
            out += R(x + 6, y0 + (14 if not flip else 22), w - 12, 16, L["pdiff"], op=.45)
            out += R(x + 6, y0 + (40 if not flip else 48), w - 12, 12, L["ndiff"], op=.45)
            x += w
        return out
    b += row(top0, top1, False) + row(bot0, bot1, True)
    b += T(x0 - 6, (top0 + top1) / 2 + 4, "riga", 10, INK2, "end") + T(x0 - 6, (bot0 + bot1) / 2 + 4, "riga", 10, INK2, "end")
    # il canale
    cy0, cy1 = top1, bot0
    b += R(x0, cy0, x1 - x0, cy1 - cy0, ACC2, ACC, 1.2, .55)
    tracks = [cy0 + 40, cy0 + 80, cy0 + 120]
    for k, ty in enumerate(tracks):
        b += Ln(x0, ty, x1, ty, ACC, 1, "6 5") + T(x1 - 4, ty - 4, f"traccia {k + 1}", 10, ACC, "end")
    # pin sui bordi del canale (colonne)
    cols = [x0 + 40 + i * 52 for i in range(9)]
    toppins = {1: "a", 3: "b", 6: "a", 7: "c"}
    botpins = {0: "b", 4: "c", 5: "a", 8: "c"}
    for i, n in toppins.items():
        b += R(cols[i] - 4, cy0 - 4, 8, 8, L["cont"]) + T(cols[i], cy0 - 8, n, 11, INK, weight="bold")
    for i, n in botpins.items():
        b += R(cols[i] - 4, cy1 - 4, 8, 8, L["cont"]) + T(cols[i], cy1 + 16, n, 11, INK, weight="bold")
    # fili: orizzontali (metal 1) su una traccia, verticali (metal 2) dai pin
    nets = {"a": (tracks[0], [(1, "t"), (6, "t"), (5, "b")]),
            "b": (tracks[1], [(3, "t"), (0, "b")]),
            "c": (tracks[2], [(7, "t"), (4, "b"), (8, "b")])}
    for n, (ty, pins) in nets.items():
        xs = [cols[i] for i, _ in pins]
        b += Ln(min(xs), ty, max(xs), ty, L["m2"], 3.4)
        for i, side in pins:
            yp = cy0 if side == "t" else cy1
            b += Ln(cols[i], yp, cols[i], ty, L["m3"], 3.4) + R(cols[i] - 3.5, ty - 3.5, 7, 7, L["cont"])
    # quota altezza del canale
    b += arrow(ox2 + 16, (cy0 + cy1) / 2, ox2 + 16, cy0 + 2, INK2) + arrow(ox2 + 16, (cy0 + cy1) / 2, ox2 + 16, cy1 - 2, INK2)
    b += f'<text x="{ox2 + 10}" y="{(cy0 + cy1) / 2}" font-family="{FONT}" font-size="10" fill="{INK2}" text-anchor="middle" transform="rotate(-90 {ox2 + 10} {(cy0 + cy1) / 2})">altezza del canale</text>'
    b += T(ox2 + W2 / 2, oy + 400, "CANALE: striscia vuota fra due righe di celle, dove corrono i fili", 12, ACC, "middle", "bold")
    b += T(ox2 + W2 / 2, oy + 416, "orizzontali (blu) su una traccia, verticali (viola) fino ai pin, vie ■ nei punti di contatto", 11, INK2)
    # ---------------- collegamento fra le due scale
    b += T(ox + W + 8, oy + H + 30, "Stessa parola, due cose diverse: il canale del MOSFET sta DENTRO ogni transistore, quindi dentro le celle (scala dei nm);", 12, INK, "middle")
    b += T(ox + W + 8, oy + H + 48, "il canale di routing è lo spazio FUORI dalle celle, fra una riga e l'altra (scala delle righe di celle, migliaia di transistori).", 12, INK, "middle")
    save("figura-progetto-due-canali.svg", ox2 + W2 + 16, oy + H + 64, b, "«Canale»: due significati diversi")


def fig_intervalli():
    """Intervalli delle net nel left-edge, sull'esempio di Lez002 pp.46-57."""
    top = {2: "N1", 3: "N4", 4: "N5", 5: "N1", 6: "N6", 7: "N7", 9: "N4", 10: "N9", 11: "N10", 12: "N10"}
    bot = {1: "N2", 2: "N3", 3: "N5", 4: "N3", 5: "N5", 6: "N2", 7: "N6", 8: "N8", 9: "N9", 10: "N8", 11: "N7", 12: "N9"}
    nets = [f"N{i}" for i in range(1, 11)]
    cols = {n: sorted([c for c, m in top.items() if m == n] + [c for c, m in bot.items() if m == n]) for n in nets}
    itv = {n: (min(v), max(v)) for n, v in cols.items()}
    assert itv["N4"] == (3, 9) and itv["N9"] == (9, 12) and itv["N2"] == (1, 6)
    X0, CW = 170, 58
    x = lambda c: X0 + (c - 1) * CW
    b = ""
    # ---------- A: il canale e l'intervallo di una net
    b += T(16, 58, "① Il canale: pin sopra e sotto, colonne 1–12", 14, INK, "start", "bold")
    ya, yb = 96, 196
    b += R(x(1) - 26, ya, 12 * CW - 6, yb - ya, ACC2, ACC, 1, .5)
    for c in range(1, 13):
        b += T(x(c), 80, str(c), 11, INK2)
        if c in top:
            hl = top[c] == "N4"
            b += R(x(c) - 18, ya - 2, 36, 18, ACC if hl else "#ffffff", ACC if hl else INK2, 1, 1, 3) + T(x(c), ya + 11, top[c], 10, "#ffffff" if hl else INK, weight="bold" if hl else "normal")
        if c in bot:
            b += R(x(c) - 18, yb - 16, 36, 18, "#ffffff", INK2, 1, 1, 3) + T(x(c), yb - 3, bot[c], 10, INK)
    b += T(x(1) - 34, ya + 11, "sopra", 10, INK2, "end") + T(x(1) - 34, yb - 3, "sotto", 10, INK2, "end")
    b += Ln(x(3), ya + 16, x(3), 150, ACC, 3) + Ln(x(9), ya + 16, x(9), 150, ACC, 3) + Ln(x(3), 150, x(9), 150, ACC, 4)
    b += dot(x(3), 150, 4, ACC) + dot(x(9), 150, 4, ACC)
    b += T((x(3) + x(9)) / 2, 168, "la net N4 ha pin nelle colonne 3 e 9: il suo tratto orizzontale va da 3 a 9", 11.5, ACC, weight="bold")
    b += T(x(12) + 36, 140, "intervallo di N4", 11, ACC, "start") + T(x(12) + 36, 155, "= [3, 9]", 11, ACC, "start")
    # ---------- B: tutti gli intervalli e la densità
    b += T(16, 246, "② Gli intervalli di tutte le net: dalla colonna più a sinistra a quella più a destra dei loro pin", 14, INK, "start", "bold")
    y0, RH = 266, 26
    b += R(x(3) - 14, y0 - 6, 28, 10 * RH + 8, "#f6d9d3")
    for c in range(1, 13):
        b += Ln(x(c), y0 - 6, x(c), y0 + 10 * RH + 2, "#dddbd3", 1) + T(x(c), y0 + 10 * RH + 18, str(c), 11, INK2)
    for i, n in enumerate(nets):
        yy = y0 + i * RH + 9
        a, z = itv[n]
        hit = a <= 3 <= z
        col = BAD if hit else INK2
        b += T(X0 - 60, yy + 4, n, 12, INK, "end", "bold") + T(X0 - 30, yy + 4, f"{a}–{z}", 11, INK2, "middle")
        b += Ln(x(a), yy, x(z), yy, col, 6)
        for c in cols[n]:
            b += dot(x(c), yy, 4.5, INK)
    b += T(x(3), y0 + 10 * RH + 36, "colonna 3: la attraversano 5 intervalli (N1, N2, N3, N4, N5)", 11.5, BAD, "start", "bold")
    b += T(x(3), y0 + 10 * RH + 52, "→ lì servono 5 tracce diverse: densità del canale = 5 = numero minimo di tracce", 11.5, BAD, "start")
    b += T(x(12) + 26, y0 + 30, "● = pin della net", 10.5, INK2, "start") + T(x(12) + 26, y0 + 46, "barra = intervallo", 10.5, INK2, "start")
    # ---------- C: tracce
    yc = y0 + 10 * RH + 90
    b += T(16, yc, "③ Sulla stessa traccia solo intervalli che NON si sovrappongono (risultato del left-edge, pp.53–57)", 14, INK, "start", "bold")
    tracks = [["N1", "N10"], ["N4"], ["N5", "N7"], ["N3", "N6", "N9"], ["N2", "N8"]]
    tcol = [ACC, "#3f6fd1", "#9a4fc4", "#e08a3c", GOOD]
    for t, ns in enumerate(tracks):
        yy = yc + 30 + t * 30
        b += T(X0 - 60, yy + 4, f"traccia {t + 1}", 12, INK, "end", "bold")
        b += Ln(x(1) - 20, yy, x(12) + 20, yy, "#dddbd3", 1, "4 4")
        for n in ns:
            a, z = itv[n]
            b += Ln(x(a), yy, x(z), yy, tcol[t], 8) + T((x(a) + x(z)) / 2, yy - 8, f"{n} ({a}–{z})", 10.5, tcol[t], weight="bold")
    yn = yc + 30 + 5 * 30 + 10
    b += T(16, yn, "• N1 (2–5) e N10 (11–12) non hanno colonne in comune → stanno sulla stessa traccia 1.", 12, INK2, "start")
    b += T(16, yn + 18, "• N1 (2–5) e N4 (3–9) si sovrappongono nelle colonne 3, 4, 5 → sulla stessa traccia i due fili si toccherebbero: N4 va sulla traccia 2.", 12, INK2, "start")
    b += T(16, yn + 36, "• Anche toccarsi in una sola colonna è sovrapposizione: N4 (3–9) e N9 (9–12) condividono la colonna 9.", 12, INK2, "start")
    save("figura-progetto-intervalli-left-edge.svg", 1000, yn + 52, b, "Gli intervalli nel left-edge (esempio di Lez002 pp.46–57)")


if __name__ == "__main__":
    fig_livelli()
    fig_porte()
    fig_cella()
    fig_cella_istanza()
    fig_rtl()
    fig_netlist()
    fig_riga_routing()
    fig_floorplan()
    fig_timing()
    fig_approcci()
    fig_canali()
    fig_intervalli()
