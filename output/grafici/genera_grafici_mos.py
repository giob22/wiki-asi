"""Grafici di funzione per la lezione "Caratteristiche e modelli per il transistore MOS".

Nessun grafico riproduce una figura delle slide: sono tutti generati dalle
formule presenti in Lez003-MOS.pdf (con i parametri dati nelle slide, o stimati
dalle figure delle slide quando indicato), come supporto alla comprensione.

Genera SVG senza matplotlib: serve solo numpy.
Uso: python genera_grafici_mos.py
"""
from pathlib import Path
import re

import numpy as np

OUT = Path(__file__).parent

# Palette validata (dataviz: categorical light + ordinal blue ramp) — uguale a wiki-tsd
SURFACE = "#fcfcfb"
INK = "#1f1f1e"
INK_2 = "#5f5e57"
GRID = "#e4e3dc"
CAT = ["#2a78d6", "#eb6834", "#1baf7a"]          # blu, arancio, acqua
ORD = ["#86b6ef", "#5a9be8", "#3a86dd", "#2a78d6", "#1a5cad", "#104281"]  # chiaro -> scuro
FONT = "Helvetica, Arial, sans-serif"


def rich(s):
    """Converte 'V_{GS}' / 'x^{2}' (anche annidati) in <tspan> SVG."""
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

    def parse(i, depth):
        out = []
        while i < len(s):
            c = s[i]
            if c in "_^" and i + 1 < len(s) and s[i + 1] == "{":
                inner, i = parse(i + 2, depth + 1)
                sh = "sub" if c == "_" else "super"
                out.append(f'<tspan baseline-shift="{sh}" font-size="{75 if depth == 0 else 90}%">{inner}</tspan>')
            elif c == "}" and depth > 0:
                return "".join(out), i + 1
            else:
                out.append(c)
                i += 1
        return "".join(out), i

    return parse(0, 0)[0]


class Plot:
    def __init__(self, xlim, ylim, w=720, h=400, xlog=False, ylog=False,
                 title="", xlabel="", ylabel="", ml=78, mr=24, mt=44, mb=54):
        self.xlim, self.ylim, self.w, self.h = xlim, ylim, w, h
        self.xlog, self.ylog = xlog, ylog
        self.ml, self.mr, self.mt, self.mb = ml, mr, mt, mb
        self.pw, self.ph = w - ml - mr, h - mt - mb
        self.el, self.over = [], []
        self.title, self.xlabel, self.ylabel = title, xlabel, ylabel
        self.legend_items = []

    # --- trasformazioni dati -> pixel
    def _t(self, v, lim, log):
        v = np.asarray(v, dtype=float)
        if log:
            return (np.log10(v) - np.log10(lim[0])) / (np.log10(lim[1]) - np.log10(lim[0]))
        return (v - lim[0]) / (lim[1] - lim[0])

    def X(self, x):
        return self.ml + self._t(x, self.xlim, self.xlog) * self.pw

    def Y(self, y):
        return self.mt + (1 - self._t(y, self.ylim, self.ylog)) * self.ph

    # --- primitive
    def ticks(self, xt, yt, xfmt=str, yfmt=str):
        for x in xt:
            px = self.X(x)
            self.el.append(f'<line x1="{px:.1f}" y1="{self.mt}" x2="{px:.1f}" y2="{self.mt+self.ph}" stroke="{GRID}" stroke-width="0.8"/>')
            self.el.append(f'<text x="{px:.1f}" y="{self.mt+self.ph+17}" text-anchor="middle" font-size="11" fill="{INK_2}">{rich(xfmt(x))}</text>')
        for y in yt:
            py = self.Y(y)
            self.el.append(f'<line x1="{self.ml}" y1="{py:.1f}" x2="{self.ml+self.pw}" y2="{py:.1f}" stroke="{GRID}" stroke-width="0.8"/>')
            self.el.append(f'<text x="{self.ml-7}" y="{py+4:.1f}" text-anchor="end" font-size="11" fill="{INK_2}">{rich(yfmt(y))}</text>')

    def line(self, xs, ys, color=CAT[0], width=2.2, dash=None, label=None, opacity=1):
        xs, ys = np.asarray(xs, float), np.asarray(ys, float)
        ok = np.isfinite(ys) & np.isfinite(xs)
        if self.ylog:
            ok &= ys > 0
        xs, ys = xs[ok], ys[ok]
        pts = " ".join(f"{self.X(x):.1f},{self.Y(y):.1f}" for x, y in zip(xs, ys))
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.el.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}" '
                       f'stroke-linejoin="round" stroke-linecap="round" opacity="{opacity}"{d}/>')
        if label:
            self.legend_items.append((label, color, dash))

    def band(self, xs, y1, y2, color, opacity=0.12):
        xs = np.asarray(xs, float)
        top = [f"{self.X(x):.1f},{self.Y(y):.1f}" for x, y in zip(xs, y2)]
        bot = [f"{self.X(x):.1f},{self.Y(y):.1f}" for x, y in zip(xs[::-1], np.asarray(y1)[::-1])]
        self.el.append(f'<polygon points="{" ".join(top + bot)}" fill="{color}" opacity="{opacity}"/>')

    def dot(self, x, y, color=INK, r=4.5):
        self.over.append(f'<circle cx="{self.X(x):.1f}" cy="{self.Y(y):.1f}" r="{r}" fill="{color}" stroke="{SURFACE}" stroke-width="1.5"/>')

    def text(self, x, y, s, color=INK, size=12, anchor="start", weight="normal", dx=0, dy=0, italic=False):
        st = ' font-style="italic"' if italic else ""
        self.over.append(f'<text x="{self.X(x)+dx:.1f}" y="{self.Y(y)+dy:.1f}" text-anchor="{anchor}" font-size="{size}" '
                         f'fill="{color}" font-weight="{weight}"{st}>{rich(s)}</text>')

    def seg(self, x1, y1, x2, y2, color=INK_2, width=1, dash=None, arrow=False):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        a = ' marker-end="url(#arr)"' if arrow else ""
        self.over.append(f'<line x1="{self.X(x1):.1f}" y1="{self.Y(y1):.1f}" x2="{self.X(x2):.1f}" y2="{self.Y(y2):.1f}" '
                         f'stroke="{color}" stroke-width="{width}"{d}{a}/>')

    def legend(self, x, y, anchor="start"):
        """Legenda in coordinate pixel relative all'area del grafico (0..1)."""
        px, py = self.ml + x * self.pw, self.mt + y * self.ph
        for i, (lab, c, dash) in enumerate(self.legend_items):
            yy = py + i * 19
            d = f' stroke-dasharray="{dash}"' if dash else ""
            self.over.append(f'<line x1="{px:.1f}" y1="{yy:.1f}" x2="{px+26:.1f}" y2="{yy:.1f}" stroke="{c}" stroke-width="2.4"{d}/>')
            self.over.append(f'<text x="{px+32:.1f}" y="{yy+4:.1f}" font-size="12" fill="{INK}">{rich(lab)}</text>')

    def save(self, name):
        axes = (f'<line x1="{self.ml}" y1="{self.mt+self.ph}" x2="{self.ml+self.pw}" y2="{self.mt+self.ph}" stroke="{INK_2}"/>'
                f'<line x1="{self.ml}" y1="{self.mt}" x2="{self.ml}" y2="{self.mt+self.ph}" stroke="{INK_2}"/>')
        labels = (f'<text x="{self.ml}" y="24" font-size="14" font-weight="bold" fill="{INK}">{rich(self.title)}</text>'
                  f'<text x="{self.ml+self.pw/2:.1f}" y="{self.h-12}" text-anchor="middle" font-size="12" fill="{INK}">{rich(self.xlabel)}</text>'
                  f'<text transform="translate(18,{self.mt+self.ph/2:.1f}) rotate(-90)" text-anchor="middle" font-size="12" fill="{INK}">{rich(self.ylabel)}</text>')
        clip = f'<clipPath id="c"><rect x="{self.ml}" y="{self.mt-2}" width="{self.pw+2}" height="{self.ph+4}"/></clipPath>'
        marker = (f'<marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
                  f'<path d="M0,0 L10,5 L0,10 z" fill="{INK_2}"/></marker>')
        grid = [e for e in self.el if 'stroke="' + GRID in e or "<text" in e]
        data = [e for e in self.el if e not in grid]
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" font-family="{FONT}">'
               f'<defs>{clip}{marker}</defs><rect width="100%" height="100%" fill="{SURFACE}"/>'
               + "".join(grid) + f'<g clip-path="url(#c)">' + "".join(data) + "</g>" + axes + labels
               + "".join(self.over) + "</svg>")
        (OUT / name).write_text(svg, encoding="utf-8")
        print("scritto", name)


# --------------------------------------------------------------------------------------
# Modelli (formule delle slide)
# --------------------------------------------------------------------------------------
def id_level1(vgs, vds, vt, kn):
    """Modello del primo ordine, p.7."""
    vov = vgs - vt
    if vov <= 0:
        return np.zeros_like(vds)
    return np.where(vds < vov, kn * (vov * vds - vds**2 / 2), kn / 2 * vov**2)


def id_alpha(vgs, vds, vt, alpha, B, D, lam):
    """alpha-power law completa, p.26. Isat include (1+lambda*Vds) anche in triodo
    (scelta mia: rende Id continua in Vds = Vds,sat)."""
    vov = vgs - vt
    if vov <= 0:
        return np.zeros_like(vds)
    isat = B * vov**alpha * (1 + lam * vds)
    vdsat = D * vov**(alpha / 2)
    r = vds / vdsat
    return np.where(vds < vdsat, isat * (2 * r - r**2), isat)


# Parametri di p.27 (fit del dispositivo L=45nm, W=450nm)
P27 = dict(vt=0.36, alpha=1.16, B=5.9e-4, D=0.50, lam=0.76)
# Parametri stimati da me dalla figura di p.8 (vedi pagina modello-mos-primo-ordine)
P8 = dict(vt=0.35, kn=2.34e-4)


# 1. Modello level 1: Id-Vds con confine triodo/pinch-off (p.7-8)
def level1_id_vds():
    p = Plot((0, 2.5), (0, 600), title="Modello del primo ordine: I_{D}(V_{DS}) e confine triodo / pinch-off",
             xlabel="V_{DS} [V]", ylabel="I_{D} [µA]")
    p.ticks(np.arange(0, 2.51, 0.5), range(0, 601, 100), lambda v: f"{v:.1f}", lambda v: f"{v:g}")
    vds = np.linspace(0, 2.5, 400)
    bound = P8["kn"] / 2 * vds**2 * 1e6
    p.band(vds, np.zeros_like(vds), np.minimum(bound, 600), CAT[1], 0.07)
    for vgs, c in zip([1.0, 1.5, 2.0, 2.5], ORD[2:]):
        p.line(vds, id_level1(vgs, vds, **P8) * 1e6, c)
        p.text(2.47, id_level1(vgs, np.array([2.5]), **P8)[0] * 1e6, f"V_{{GS}} = {vgs:.1f} V", c, 11, "end", dy=-7)
        vov = vgs - P8["vt"]
        if vov <= 2.5:
            p.dot(vov, P8["kn"] / 2 * vov**2 * 1e6, CAT[1], 3.8)
    p.line(vds, bound, CAT[1], 1.6, "6 4")
    p.text(1.3, 118, "confine V_{DS} = V_{GS} − V_{T}", CAT[1], 12)
    p.text(0.33, 520, "TRIODO", INK_2, 12, weight="bold")
    p.text(2.45, 235, "PINCH-OFF (saturazione)", INK_2, 12, "end", weight="bold")
    p.text(2.47, 10, "V_{T} ≈ 0.35 V, K_{n} ≈ 234 µA/V^{2} (stimati dalla figura di p.8)", INK_2, 10.5, "end")
    p.save("grafico-level1-id-vds.svg")


# 2. Velocità dei portatori vs campo elettrico (p.15-17)
def velocita_campo():
    p = Plot((0, 4), (0, 1.6), title="Saturazione della velocità: |v| in funzione di E",
             xlabel="E / E_{c}", ylabel="|v| / v_{sat}")
    p.ticks(np.arange(0, 4.01, 1), np.arange(0, 1.61, 0.4), lambda v: f"{v:g}", lambda v: f"{v:.1f}")
    e = np.linspace(0, 4, 400)
    p.line(e, e, INK_2, 1.6, "5 4", label="|v| = µE (modello del primo ordine)")
    p.line(e, np.minimum(e, 1), CAT[1], 2.4, label="spezzata di p.17: µE se E < E_{c}, v_{sat} se E ≥ E_{c}")
    p.line(e, e / (1 + e**4) ** 0.25, CAT[0], 2.2, label="curva reale (qualitativa, forma illustrativa)")
    p.seg(1, 0, 1, 1, INK_2, 1, "3 3")
    p.text(1, 0.05, "E_{c}", INK, 12, dx=5)
    p.text(2.6, 1.0, "v = v_{sat} = costante", CAT[1], 11.5, dy=-10)
    p.text(0.35, 0.18, "zona lineare", INK_2, 11)
    p.legend(0.03, 0.08)
    p.save("grafico-velocita-vs-campo.svg")


# 3. Corrente di saturazione vs Vgs: canale lungo (alpha=2) vs corto (p.21, p.25, p.27)
def isat_vs_vgs():
    p = Plot((0, 1.0), (0, 1.05), title="I_{sat} in funzione di V_{GS}: quadratica (canale lungo) vs quasi lineare (canale corto)",
             xlabel="V_{GS} [V]", ylabel="I_{sat} / I_{sat}(V_{GS} = 1 V)")
    p.ticks(np.arange(0, 1.01, 0.2), np.arange(0, 1.01, 0.2), lambda v: f"{v:.1f}", lambda v: f"{v:.1f}")
    vgs = np.linspace(0, 1, 400)
    vt = P27["vt"]
    vov = np.clip(vgs - vt, 0, None)
    for a, c, lab, dash in [(2, CAT[1], "α = 2 — canale lungo (primo ordine)", None),
                            (1.16, CAT[0], "α = 1.16 — fit di p.27 (L = 45 nm)", None),
                            (1, CAT[2], "α = 1 — velocità completamente saturata", "6 4")]:
        p.line(vgs, vov**a / (1 - vt)**a, c, 2.3, dash, label=lab)
    for v in [0.8, 0.9, 1.0]:
        p.dot(v, ((v - vt) / (1 - vt))**1.16, CAT[0], 3.8)
    p.seg(vt, 0, vt, 0.25, INK_2, 1, "3 3")
    p.text(vt, 0.27, "V_{T} = 0.36 V", INK_2, 11, "middle")
    p.text(0.62, 0.02, "stessa V_{T}, curve normalizzate a 1 in V_{GS} = 1 V", INK_2, 10.5)
    p.legend(0.03, 0.08)
    p.save("grafico-isat-vs-vgs-alpha.svg")


# 4. alpha-power law: Id-Vds con i parametri di p.27, effetto di lambda (DIBL)
def alpha_power_id_vds():
    p = Plot((0, 1.0), (0, 650), title="α-power law con i parametri di p.27 (L = 45 nm, W = 450 nm)",
             xlabel="V_{DS} [V]", ylabel="I_{D} [µA]")
    p.ticks(np.arange(0, 1.01, 0.1), range(0, 651, 100), lambda v: f"{v:.1f}", lambda v: f"{v:g}")
    vds = np.linspace(0, 1, 500)
    vgs_list = [0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
    for vgs, c in zip(vgs_list, ORD):
        p.line(vds, id_alpha(vgs, vds, **P27) * 1e6, c, 2.2)
        p.text(1.0, id_alpha(vgs, np.array([1.0]), **P27)[0] * 1e6, f"{vgs:.1f} V", c, 11, "end", dy=-6)
    q = dict(P27, lam=0.0)
    for vgs, c in [(1.0, ORD[5])]:
        p.line(vds, id_alpha(vgs, vds, **q) * 1e6, c, 1.6, "6 4")
    # luogo dei punti Vds = Vds,sat
    vg = np.linspace(0.37, 1.0, 100)
    vdsat = P27["D"] * (vg - P27["vt"])**(P27["alpha"] / 2)
    isat = P27["B"] * (vg - P27["vt"])**P27["alpha"] * (1 + P27["lam"] * vdsat)
    p.line(vdsat, isat * 1e6, CAT[1], 1.5, "2 3")
    for vgs in vgs_list:
        vov = vgs - P27["vt"]
        vs = P27["D"] * vov**(P27["alpha"] / 2)
        p.dot(vs, P27["B"] * vov**P27["alpha"] * (1 + P27["lam"] * vs) * 1e6, CAT[1], 3.5)
    p.text(0.2, 470, "luogo V_{DS} = V_{DS,sat}", CAT[1], 11.5, "end")
    p.text(0.02, 588, "tratteggio: V_{GS} = 1.0 V con λ = 0", INK_2, 11)
    p.text(0.02, 566, "(saturazione piatta, senza DIBL)", INK_2, 11)
    p.text(1.0, 22, "V_{T}=0.36 V · α=1.16 · B=5.9·10^{-4} · D=0.50 · λ=0.76 V^{-1}", INK_2, 10.5, "end")
    p.save("grafico-alpha-power-id-vds.svg")


# 5. Vds,sat: canale lungo vs alpha-power (p.18, p.25)
def vdsat_confronto():
    p = Plot((0.36, 1.0), (0, 0.7), title="Tensione di saturazione V_{DS,sat}: la corrente satura prima nel canale corto",
             xlabel="V_{GS} [V]", ylabel="V_{DS,sat} [V]")
    p.ticks(np.arange(0.4, 1.01, 0.1), np.arange(0, 0.71, 0.1), lambda v: f"{v:.1f}", lambda v: f"{v:.1f}")
    vgs = np.linspace(0.36, 1.0, 300)
    vov = vgs - P27["vt"]
    p.line(vgs, vov, CAT[1], 2.3, label="primo ordine: V_{DS,sat} = V_{GS} − V_{T}")
    p.line(vgs, P27["D"] * vov**(P27["alpha"] / 2), CAT[0], 2.3,
           label="α-power (p.27): V_{DS,sat} = D (V_{GS} − V_{T})^{α/2}")
    p.dot(1.0, 0.64, CAT[1]); p.text(1.0, 0.64, "0.64 V", CAT[1], 11, "end", dx=-8, dy=-6)
    vs = P27["D"] * 0.64**0.58
    p.dot(1.0, vs, CAT[0]); p.text(1.0, vs, f"{vs:.2f} V", CAT[0], 11, "end", dx=-8, dy=-8)
    p.legend(0.03, 0.08)
    p.save("grafico-vdsat-lungo-vs-corto.svg")


# 6. Sottosoglia in scala semilogaritmica (p.39-45)
def sottosoglia_semilog():
    p = Plot((0, 1.0), (1e-10, 1e-2), ylog=True,
             title="I_{D}(V_{GS}) in scala semilogaritmica: sottosoglia esponenziale",
             xlabel="V_{GS} [V]", ylabel="I_{D} [A]")
    labels = {1e-10: "100p", 1e-9: "1n", 1e-8: "10n", 1e-7: "100n", 1e-6: "1µ", 1e-5: "10µ", 1e-4: "100µ", 1e-3: "1m", 1e-2: "10m"}
    p.ticks(np.arange(0, 1.01, 0.1), list(labels), lambda v: f"{v:.1f}", lambda v: labels[v])
    vt, id0 = 0.3, 1e-5
    B = P27["B"] * (1 + P27["lam"] * 1.0)     # Vds = 1 V
    vgs = np.linspace(0, 1, 600)
    for S, c, lab in [(0.100, CAT[0], "S = 100 mV/decade"), (0.070, CAT[2], "S = 70 mV/decade")]:
        sub = id0 * 10 ** ((vgs - vt) / S)
        above = id0 + B * np.clip(vgs - vt, 0, None) ** P27["alpha"]
        p.line(vgs, np.where(vgs < vt, sub, above), c, 2.4, label=lab)
        p.line(vgs[vgs >= vt], sub[vgs >= vt], c, 1.3, "4 4", opacity=0.6)
        ioff = id0 * 10 ** (-vt / S)
        p.dot(0, ioff, c)
    p.seg(vt, 1e-10, vt, 1e-2, INK_2, 1, "3 3")
    p.text(vt, 3e-3, "V_{T} = 0.3 V", INK_2, 11, dx=5)
    p.dot(vt, id0, INK)
    p.text(vt, id0, "I_{D0} = 10 µA", INK, 11.5, dx=8, dy=16)
    p.text(0.45, 3.5e-10, "I_{OFF} (V_{GS} = 0): 10 nA con S = 100 mV, ≈ 0.5 nA con S = 70 mV", INK, 10.5)
    # triangolo della pendenza: +100 mV -> x10
    x1, x2 = 0.1, 0.2
    y1 = id0 * 10 ** ((x1 - vt) / 0.1)
    p.seg(x1, y1, x2, y1, INK, 1.2); p.seg(x2, y1, x2, y1 * 10, INK, 1.2)
    p.text(0.15, y1, "S", INK, 11, "middle", dy=15)
    p.text(x2, y1 * 3, "×10", INK, 11, dx=5)
    p.text(0.45, 4e-8, "tratteggio: esponenziale prolungata", INK_2, 10.5)
    p.text(0.45, 1.6e-8, "oltre V_{T} (non vale più)", INK_2, 10.5)
    p.legend(0.45, 0.8)
    p.save("grafico-sottosoglia-semilog.svg")


# 7. Rapporto ID0/IOFF in funzione di S (p.45-46)
def rapporto_vs_s():
    p = Plot((55, 130), (10, 2e4), ylog=True, title="I_{D0} / I_{OFF} = 10^{V_{T}/S} in funzione della pendenza sottosoglia (V_{T} = 250 mV)",
             xlabel="S [mV/decade]", ylabel="I_{D0} / I_{OFF}")
    p.ticks(range(60, 131, 10), [10, 100, 1000, 10000], lambda v: f"{v}", lambda v: f"{v:g}")
    s = np.linspace(55, 130, 300)
    p.line(s, 10 ** (250 / s), CAT[0], 2.4)
    for S, c in [(100, CAT[1]), (70, CAT[2])]:
        r = 10 ** (250 / S)
        p.dot(S, r, c)
        p.text(S, r, f"S = {S} mV → {r:.0f}", c, 12, dx=10, dy=-6)
    p.seg(60, 10, 60, 2e4, INK_2, 1, "3 3")
    p.text(60, 20, "S ≈ 60 mV (n = 1)", INK_2, 11, dx=5)
    p.text(80, 25, "S più piccola ⇒ interruttore migliore", INK_2, 11.5)
    p.save("grafico-id0-ioff-vs-s.svg")


# 8. Fattore (1 - e^{-Vds/Vth}) (p.39-40)
def fattore_vds():
    vth = 26.0
    p = Plot((0, 300), (0, 1.05), title="Fattore (1 − e^{−V_{DS}/V_{th}}) della corrente sottosoglia (V_{th} = 26 mV)",
             xlabel="V_{DS} [mV]", ylabel="1 − e^{−V_{DS}/V_{th}}")
    p.ticks(range(0, 301, 50), np.arange(0, 1.01, 0.2), lambda v: f"{v:g}", lambda v: f"{v:.1f}")
    v = np.linspace(0, 300, 400)
    p.line(v, 1 - np.exp(-v / vth), CAT[0], 2.4)
    f100 = 1 - np.exp(-100 / vth)
    p.dot(100, f100, CAT[1])
    p.text(100, f100, f"V_{{DS}} = 100 mV → {f100:.3f}", CAT[1], 12, dx=8, dy=22)
    p.dot(26, 1 - np.exp(-1), INK_2)
    p.text(26, 1 - np.exp(-1), "V_{DS} = V_{th} → 0.632", INK_2, 11, dx=8, dy=4)
    p.save("grafico-sottosoglia-fattore-vds.svg")


# 9. IOFF in funzione della temperatura (p.47): solo effetto della Vth nell'esponente
def ioff_temperatura():
    k_q = 8.617e-5   # V/K
    p = Plot((250, 400), (0.05, 10), ylog=True, title="I_{OFF}(T) / I_{OFF}(300 K) — solo effetto di V_{th} = kT/q",
             xlabel="T [K]", ylabel="I_{OFF}(T) / I_{OFF}(300 K)")
    p.ticks(range(250, 401, 25), [0.1, 0.2, 0.5, 1, 2, 5, 10], lambda v: f"{v}", lambda v: f"{v:g}")
    T = np.linspace(250, 400, 300)
    for vt, c in [(0.25, CAT[0]), (0.35, CAT[1])]:
        n = 1.7
        r = np.exp(-vt / (n * k_q * T)) / np.exp(-vt / (n * k_q * 300))
        p.line(T, r, c, 2.4, label=f"V_{{T}} = {vt*1000:.0f} mV, n = 1.7 (V_{{T}} costante)")
        r400 = np.exp(-vt / (n * k_q * 400)) / np.exp(-vt / (n * k_q * 300))
        p.dot(400, r400, c)
        p.text(400, r400, f"×{r400:.1f}", c, 12, "end", dx=-8, dy=-6)
    p.seg(300, 0.05, 300, 10, INK_2, 1, "3 3")
    p.text(300, 0.07, "300 K", INK_2, 11, dx=5)
    p.text(252, 7.5, "la riduzione di V_{T} con T (p.47) aumenterebbe ancora I_{OFF}", INK_2, 10.5)
    p.legend(0.03, 0.2)
    p.save("grafico-ioff-vs-temperatura.svg")


if __name__ == "__main__":
    level1_id_vds()
    velocita_campo()
    isat_vs_vgs()
    alpha_power_id_vds()
    vdsat_confronto()
    sottosoglia_semilog()
    rapporto_vs_s()
    fattore_vds()
    ioff_temperatura()
