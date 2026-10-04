"""Sezioni schematiche delle fasi di fabbricazione di un invertitore CMOS (n-well su substrato p).

Disegno didattico e qualitativo (proporzioni non in scala), costruito sulla vista in sezione
di Lez001-introduzione.pdf p.29 e sul flusso di processo standard descritto nei testi del corso
(Weste-Harris, cap. 1 e 3; Rabaey, cap. 2): non riproduce una figura delle slide.
Uso: python genera_fabbricazione_cmos.py   (nessuna dipendenza esterna)
"""
from pathlib import Path

OUT = Path(__file__).parent
FONT = "Helvetica, Arial, sans-serif"
INK, INK2, BG = "#1f1f1e", "#5f5e57", "#fcfcfb"
C = dict(psub="#cfe8d6", nwell="#9fd1a9", oxide="#e9e5d6", sti="#d9d4c0", gox="#f2c14e",
         poly="#d9534f", nplus="#5b8fd6", pplus="#e08a3c", resist="#b48ad8", metal="#8a8f99",
         contact="#3d3d3d")

PW, PH = 420, 228          # dimensioni di un pannello
SY = 142                   # quota della superficie del silicio nel pannello
X0, X1 = 20, PW - 20       # estremi orizzontali del wafer
NW = (215, 395)            # estensione della n-well


def rect(x, y, w, h, fill, stroke="none", sw=0, op=1, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" opacity="{op}"{d}/>'


def text(x, y, s, size=11, color=INK, anchor="middle", weight="normal"):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>'


def base(stage):
    """Elementi presenti a partire da una certa fase (stage = indice della fase)."""
    el = [rect(X0, SY, X1 - X0, PH - SY - 22, C["psub"], INK2, 0.8)]
    el.append(text(70, PH - 30, "substrato p", 10, INK2))
    if stage >= 1:
        el.append(rect(NW[0], SY, NW[1] - NW[0], 48, C["nwell"], INK2, 0.6))
        el.append(text((NW[0] + NW[1]) / 2, SY + 42, "n-well", 10, INK2))
    if stage >= 2:      # isolamento (STI)
        for x in (X0, 196, X1 - 14):
            el.append(rect(x, SY - 4, 14 if x != 196 else 38, 22, C["sti"], INK2, 0.6))
    if stage >= 4:      # diffusioni n+ (NMOS)
        for x in (52, 140):
            el.append(rect(x, SY, 34, 12, C["nplus"], INK2, 0.6))
    if stage >= 5:      # diffusioni p+ (PMOS)
        for x in (250, 338):
            el.append(rect(x, SY, 34, 12, C["pplus"], INK2, 0.6))
    if stage >= 3:      # ossido di gate + polisilicio
        for x in (86, 284):
            el.append(rect(x, SY - 3, 54, 3, C["gox"]))
            el.append(rect(x, SY - 17, 54, 14, C["poly"], INK2, 0.6))
    if stage >= 6:      # ossido isolante + contatti
        el.append(rect(X0, SY - 45, X1 - X0, 41, C["oxide"], INK2, 0.5, 0.6))
        for x in (64, 158, 262, 356, 108, 306):
            top = SY - 45
            bot = SY - (17 if x in (108, 306) else 0)
            el.append(rect(x, top, 10, bot - top, C["contact"]))
    if stage >= 7:      # metal 1
        for x, w, lab in [(46, 40, "GND"), (150, 122, "out"), (344, 40, "V<tspan baseline-shift='sub' font-size='70%'>DD</tspan>"),
                          (100, 18, ""), (298, 18, "")]:
            el.append(rect(x, SY - 57, w, 12, C["metal"], INK2, 0.6))
            if lab:
                el.append(text(x + w / 2, SY - 61, lab, 10, INK))
        el.append(f'<path d="M109,{SY-57} V{SY-75} H307 V{SY-57}" fill="none" stroke="{C["metal"]}" stroke-width="5"/>')
        el.append(text(208, SY - 79, "in (gate comuni)", 10, INK))
    return el


STEPS = [
    ("1. Wafer di partenza", "silicio monocristallino drogato p (dal lingotto, Lez001 p.12)", [], 0),
    ("2. N-well (maschera 1)", "fotolitografia + impiantazione di donatori: la «vasca» n per i PMOS", ["resist_nw"], 1),
    ("3. Isolamento (STI)", "trincee riempite di ossido: separano i transistori vicini", [], 2),
    ("4. Ossido di gate + polisilicio", "ossido sottilissimo (t_ox, Lez003 p.6) e gate in poly, sagomati con una maschera", [], 3),
    ("5. Impiantazione n+ (NMOS)", "source/drain dell'NMOS; il gate fa da maschera: S/D auto-allineati", ["resist_n"], 4),
    ("6. Impiantazione p+ (PMOS)", "source/drain del PMOS nella n-well, con un'altra maschera", ["resist_p"], 5),
    ("7. Ossido isolante + contatti", "fori nel dielettrico sopra diffusioni e gate (maschera contatti)", [], 6),
    ("8. Metal 1", "linee di alluminio/rame: GND, V_DD, uscita, ingresso. Poi via e altri metal (Lez001 p.29)", [], 7),
]


def panel(i, title, sub, extra, stage):
    el = [rect(0, 0, PW, PH, BG, "#e4e3dc", 1, 1)]
    el.append(text(12, 20, title, 13, INK, "start", "bold"))
    el.append(text(12, 36, sub.replace("V_DD", "V<tspan baseline-shift='sub' font-size='70%'>DD</tspan>").replace("t_ox", "t<tspan baseline-shift='sub' font-size='70%'>ox</tspan>"), 9.6, INK2, "start"))
    el += base(stage)
    if "resist_nw" in extra:
        el.append(rect(X0, SY - 14, NW[0] - X0, 14, C["resist"], INK2, 0.6))
        el.append(text(110, SY - 18, "resist (protegge)", 9.5, INK2))
        for x in range(225, 395, 22):
            el.append(f'<line x1="{x}" y1="{SY-40}" x2="{x}" y2="{SY-4}" stroke="{INK}" stroke-width="1.2" marker-end="url(#ar)"/>')
        el.append(text(305, SY - 44, "ioni donatori (P, As)", 9.5, INK2))
    if "resist_n" in extra:
        el.append(rect(196, SY - 30, X1 - 196, 12, C["resist"], INK2, 0.6))
        for x in range(40, 186, 18):
            el.append(f'<line x1="{x}" y1="{SY-50}" x2="{x}" y2="{SY-22}" stroke="{INK}" stroke-width="1.2" marker-end="url(#ar)"/>')
        el.append(text(110, SY - 54, "ioni n+ (As)", 9.5, INK2))
    if "resist_p" in extra:
        el.append(rect(X0, SY - 30, 196 - X0, 12, C["resist"], INK2, 0.6))
        for x in range(236, 392, 18):
            el.append(f'<line x1="{x}" y1="{SY-50}" x2="{x}" y2="{SY-22}" stroke="{INK}" stroke-width="1.2" marker-end="url(#ar)"/>')
        el.append(text(310, SY - 54, "ioni p+ (B)", 9.5, INK2))
    if stage >= 5:
        el.append(text(113, PH - 8, "NMOS", 10.5, INK, weight="bold"))
        el.append(text(311, PH - 8, "PMOS", 10.5, INK, weight="bold"))
    return el


def legend(y):
    items = [("substrato p", "psub"), ("n-well", "nwell"), ("isolamento (STI)", "sti"), ("ossido di gate", "gox"),
             ("polisilicio (gate)", "poly"), ("diffusione n+", "nplus"), ("diffusione p+", "pplus"),
             ("fotoresist", "resist"), ("dielettrico", "oxide"), ("contatto", "contact"), ("metal", "metal")]
    el = []
    for k, (lab, key) in enumerate(items):
        x = 20 + (k % 6) * 145
        yy = y + (k // 6) * 22
        el.append(rect(x, yy - 10, 14, 12, C[key], INK2, 0.6))
        el.append(text(x + 20, yy, lab, 11, INK, "start"))
    return el


def main():
    cols, gap = 2, 16
    W = cols * PW + (cols + 1) * gap
    rows = (len(STEPS) + cols - 1) // cols
    H = 60 + rows * (PH + gap) + 60
    body = [text(gap, 32, "Fabbricazione di un invertitore CMOS (processo n-well) — sezioni schematiche, non in scala", 16, INK, "start", "bold")]
    for i, (t, s, e, st) in enumerate(STEPS):
        r, c = divmod(i, cols)
        x, y = gap + c * (PW + gap), 50 + r * (PH + gap)
        body.append(f'<g transform="translate({x},{y})">' + "".join(panel(i, t, s, e, st)) + "</g>")
    body += legend(50 + rows * (PH + gap) + 18)
    marker = (f'<marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto">'
              f'<path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{FONT}">'
           f'<defs>{marker}</defs><rect width="100%" height="100%" fill="#ffffff"/>' + "".join(body) + "</svg>")
    (OUT / "schema-fabbricazione-cmos.svg").write_text(svg, encoding="utf-8")
    print("scritto schema-fabbricazione-cmos.svg")


if __name__ == "__main__":
    main()
