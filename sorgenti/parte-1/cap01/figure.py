"""Figure del Capitolo 1. Ogni funzione restituisce un <svg>; nel testo si richiama con <!--FIG:nome-->.

Colori fissi in tutto il capitolo: A blu (f1), B giallo (f2), risultato verde (f4), caso escluso rosso (f3).
"""
import math

MENO = "\u2212"


def n(v):
    return str(v).replace("-", MENO).replace(".", ",")


def svg(w, h, parts, label):
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}">' + "".join(parts) + "</svg>"


def text(x, y, s, cls="", anchor="middle"):
    return f'<text class="{cls}" x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}">{s}</text>'


def line(x1, y1, x2, y2, cls="tick"):
    return f'<line class="{cls}" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>'


def rect(x, y, w, h, cls="f0", r=0):
    return f'<rect class="{cls}" x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}"/>'


def circle(x, y, r, cls):
    return f'<circle class="{cls}" cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}"/>'


class Venn:
    """Due cerchi A e B dentro un universo U; le regioni si calcolano dalle intersezioni vere."""

    def __init__(self, x, y, w, h, r, d):
        self.x, self.y, self.w, self.h, self.r = x, y, w, h, r
        self.cy = y + h / 2
        self.ax, self.bx = x + w / 2 - d / 2, x + w / 2 + d / 2
        mx, k = x + w / 2, math.sqrt(r * r - d * d / 4)
        su, giu, a = f"{mx:.2f} {self.cy - k:.2f}", f"{mx:.2f} {self.cy + k:.2f}", f"A{r} {r} 0"
        unione = f"M{su}{a} 1 0 {giu}{a} 1 0 {su}Z"
        self.regioni = {
            "entrambi": f"M{su}{a} 0 1 {giu}{a} 0 1 {su}Z",
            "solo_a": f"M{su}{a} 1 0 {giu}{a} 0 1 {su}Z",
            "solo_b": f"M{su}{a} 1 1 {giu}{a} 0 0 {su}Z",
            "fuori": f"M{x} {y}h{w}v{h}h{-w}Z{unione}",
        }

    def disegna(self, verdi, nomi=True):
        p = [rect(self.x, self.y, self.w, self.h, "f0")]
        for v in verdi:
            p.append(f'<path class="res" fill-rule="evenodd" d="{self.regioni[v]}"/>')
        p += [circle(self.ax, self.cy, self.r, "ca"), circle(self.bx, self.cy, self.r, "cb")]
        if nomi:
            p += [text(self.ax - self.r * 0.55, self.cy + 5, "A", "t1"), text(self.bx + self.r * 0.55, self.cy + 5, "B", "t2")]
        return "".join(p)


def insiemi_numerici():
    p = [rect(6, 6, 348, 188, "f0", 14), rect(20, 40, 250, 140, "f2", 12), rect(34, 72, 170, 96, "f1", 10),
         rect(48, 104, 96, 52, "f4", 8)]
    p += [text(340, 28, "R", "big", "end"), text(258, 62, "Q", "big", "end"), text(194, 94, "Z", "big", "end"),
          text(136, 124, "N", "big", "end")]
    p += [text(84, 144, "0, 1, 7"), text(174, 136, "\u22123"), text(174, 156, "\u221212"),
          text(237, 104, "1/2"), text(237, 132, "\u22120,75"), text(312, 92, "\u221a2"), text(312, 124, "\u03c0")]
    return svg(360, 200, p, "Quattro insiemi uno dentro l'altro: i naturali N dentro gli interi Z, dentro i razionali Q, dentro i reali R. "
                            "Meno 3 sta in Z ma non in N, un mezzo in Q ma non in Z, radice di 2 e pi greco in R ma non in Q.")


def albero():
    p = [text(8, 62, "a?", "t1", "start"), text(8, 112, "b?", "t1", "start"), text(8, 162, "c?", "t1", "start")]
    foglie = [30 + 22 + i * 40 for i in range(8)]
    liv = [[sum(foglie) / 8], [sum(foglie[:4]) / 4, sum(foglie[4:]) / 4],
           [sum(foglie[2 * i:2 * i + 2]) / 2 for i in range(4)], foglie]
    ys = [24, 82, 132, 182]
    for k in range(3):
        for i, x in enumerate(liv[k]):
            for s, lab in ((0, "sì"), (1, "no")):
                x2 = liv[k + 1][2 * i + s]
                p.append(line(x, ys[k], x2, ys[k + 1], "ramo_si" if s == 0 else "ramo_no"))
                if k < 2:
                    xm, ym = (x + x2) / 2, (ys[k] + ys[k + 1]) / 2
                    p.append(text(xm + (-9 if s == 0 else 9), ym - 3, lab, "small"))
    for k in range(4):
        p += [circle(x, ys[k], 3.5, "pt") for x in liv[k]]
    for i, x in enumerate(foglie):
        el = [c for j, c in enumerate("abc") if not (i >> (2 - j)) & 1]
        p.append(text(x, 202, "{" + ",".join(el) + "}" if el else "\u2205", "small ins"))
    return svg(360, 210, p, "Albero di tre scelte sì o no: a c'è? b c'è? c c'è? Le scelte producono otto rami, cioè gli otto sottoinsiemi di {a, b, c}, "
                            "dall'insieme intero fino all'insieme vuoto.")


def operazioni():
    p = []
    casi = [("A \u222a B", "unione", ["solo_a", "entrambi", "solo_b"]), ("A \u2229 B", "intersezione", ["entrambi"]),
            ("A \u2216 B", "differenza", ["solo_a"]), ("complementare di A", "", ["solo_b", "fuori"])]
    for i, (nome, sotto, reg) in enumerate(casi):
        x, y = 6 + (i % 2) * 180, 6 + (i // 2) * 142
        p.append(Venn(x, y, 168, 104, 40, 46).disegna(reg))
        p.append(text(x + 84, y + 122, nome + (f" ({sotto})" if sotto else "")))
    return svg(360, 284, p, "Quattro diagrammi con due cerchi A e B. In verde: l'unione, cioè tutti e due i cerchi; l'intersezione, la parte comune; "
                            "la differenza A meno B; il complementare di A, cioè tutto ciò che sta fuori da A.")


def conteggio(tot=30, a=18, b=14, ab=6):
    v = Venn(20, 26, 320, 150, 62, 74)
    fuori = tot - (a + b - ab)
    p = [v.disegna([], nomi=False), f'<path class="res" d="{v.regioni["entrambi"]}"/>',
         circle(v.ax, v.cy, v.r, "ca"), circle(v.bx, v.cy, v.r, "cb")]
    p += [text(v.ax, 18, f"caffè: {a}", "t1"), text(v.bx, 18, f"tè: {b}", "t2")]
    p += [text(v.ax - 26, v.cy + 6, a - ab, "big"), text(180, v.cy + 6, ab, "big"), text(v.bx + 26, v.cy + 6, b - ab, "big"),
          text(320, 166, fuori, "big")]
    return svg(360, 184, p, f"Diagramma con due cerchi. Solo caffè {a - ab}, entrambi {ab}, solo tè {b - ab}, fuori dai cerchi {fuori}. Totale {tot}.")


def de_morgan():
    p = [Venn(6, 6, 168, 110, 40, 46).disegna(["fuori"]), Venn(186, 6, 168, 110, 40, 46).disegna(["solo_a", "solo_b", "fuori"])]
    p += [text(90, 136, "fuori da A \u222a B"), text(90, 154, "= fuori da A e fuori da B", "small"),
          text(270, 136, "fuori da A \u2229 B"), text(270, 154, "= fuori da A o fuori da B", "small")]
    return svg(360, 162, p, "Due diagrammi. A sinistra è verde solo ciò che sta fuori da entrambi i cerchi: il complementare dell'unione. "
                            "A destra è verde tutto tranne la parte comune: il complementare dell'intersezione.")


def cartesiano(m=4, k=3):
    x0, y0, u = 70, 156, 56
    p = [line(x0 - 26, y0, x0 + m * u - 10, y0, "axis"), line(x0 - 26, y0, x0 - 26, y0 - k * 46 + 0, "axis")]
    for i in range(1, m + 1):
        x = x0 + (i - 1) * u + 8
        p.append(text(x, y0 + 18, i, "t1"))
        for j in range(1, k + 1):
            y = y0 - 24 - (j - 1) * 44
            if i == 1:
                p.append(text(x0 - 38, y + 5, j, "t2"))
            scelto = (i, j) in ((1, 3), (3, 1))
            p.append(circle(x, y, 5.5 if scelto else 4, "pt3" if scelto else "pt"))
            if scelto:
                p.append(text(x + 11, y - 7, f"({i}, {j})", "t3", "start"))
    p += [text(x0 + m * u + 6, y0 + 18, "A", "big t1", "start"), text(x0 - 38, 14, "B", "big t2")]
    return svg(330, 182, p, "Griglia di 4 per 3 punti: ogni punto è una coppia con il primo elemento in A e il secondo in B. "
                            "I punti (1, 3) e (3, 1) sono diversi.")


def negazione():
    def X(v):
        return 30 + (v + 1) * 300 / 9
    p = []
    for y, titolo, tratti, cerchi in (
            (44, "2 \u2264 x &lt; 5", [(2, 5)], [(2, True), (5, False)]),
            (116, "la negazione: x &lt; 2 oppure x \u2265 5", [(-1.4, 2), (5, 8.4)], [(2, False), (5, True)])):
        p.append(line(14, y, 346, y, "axis"))
        for v in range(-1, 9):
            p += [line(X(v), y - 4, X(v), y + 4), text(X(v), y + 20, n(v), "small")]
        cls = "band4" if y < 100 else "band3"
        p += [line(X(a), y, X(b), y, cls) for a, b in tratti]
        p += [circle(X(v), y, 5, ("pieno" if pieno else "vuoto") + ("4" if y < 100 else "3")) for v, pieno in cerchi]
        p.append(text(180, y - 20, titolo))
    return svg(360, 144, p, "Due linee dei numeri. Sopra, il tratto da 2 compreso a 5 escluso. Sotto, tutto il resto: "
                            "i numeri minori di 2 e quelli da 5 in su, con 5 compreso.")


def implicazione():
    p = [rect(6, 6, 348, 196, "f0"), circle(150, 104, 88, "f2"), circle(126, 118, 56, "f1")]
    p += [text(150, 34, "pari", "t2"), text(126, 94, "multipli di 4", "t1")]
    p += [text(106, 124, 4), text(146, 124, 8), text(126, 152, 12)]
    p += [text(204, 78, 2), text(214, 114, 6), text(202, 150, 10)]
    p += [text(268, 60, 3), text(310, 96, 5), text(272, 128, 7), text(316, 168, 9)]
    p += [text(292, 28, "né l'uno né l'altro", "small")]
    return svg(360, 208, p, "Il cerchio dei multipli di 4 sta tutto dentro il cerchio dei numeri pari. Dentro entrambi: 4, 8, 12. "
                            "Solo nei pari: 2, 6, 10. Fuori: 3, 5, 7, 9. Nessun numero è multiplo di 4 senza essere pari.")


def quantificatori():
    p, u = [punta()], 28
    griglie = [(34, {(0, 1), (1, 3), (2, 0), (3, 2)}, "ogni colonna ha un punto", "per ogni x esiste y"),
               (214, {(0, 2), (1, 2), (2, 2), (3, 2)}, "una riga è piena", "esiste y per ogni x")]
    for x0, pieni, sotto, titolo in griglie:
        p.append(text(x0 + 2 * u, 16, titolo))
        for i in range(4):
            for j in range(4):
                x, y = x0 + i * u, 30 + (3 - j) * u
                p.append(rect(x, y, u, u, "f4" if (x0 > 100 and j == 2) else "f0"))
                if (i, j) in pieni:
                    p.append(circle(x + u / 2, y + u / 2, 6, "pt3"))
        p += [f'<line class="tick" x1="{x0}" y1="156" x2="{x0 + 4 * u}" y2="156" marker-end="url(#q-p)"/>', text(x0 + 4 * u + 10, 160, "x", "v"),
              f'<line class="tick" x1="{x0 - 10}" y1="142" x2="{x0 - 10}" y2="32" marker-end="url(#q-p)"/>', text(x0 - 20, 40, "y", "v"),
              text(x0 + 2 * u, 180, sotto, "small")]
    return svg(360, 188, p, "Due griglie quattro per quattro. A sinistra ogni colonna ha un punto, in righe diverse. "
                            "A destra tutti i punti stanno sulla stessa riga, che è piena.")


def punta():
    return ('<defs><marker id="q-p" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto">'
            '<path class="grigio" d="M0 0L10 5L0 10z"/></marker></defs>')


def simmetrica():
    return svg(240, 124, [Venn(26, 8, 188, 108, 42, 48).disegna(["solo_a", "solo_b"])],
               "Due cerchi A e B. In verde le due parti che stanno in un cerchio solo; la parte comune è bianca.")


def tre_insiemi(sing=(30, 25, 20), ab=10, ac=8, bc=7, abc=3, tot=60):
    a, b, c = sing
    z = {"a": a - ab - ac + abc, "b": b - ab - bc + abc, "c": c - ac - bc + abc, "ab": ab - abc, "ac": ac - abc, "bc": bc - abc, "abc": abc}
    r, cx, cy, d = 62, 180, 116, 38
    cen = [(cx - d, cy - 22), (cx + d, cy - 22), (cx, cy + 44)]
    p = [rect(20, 26, 320, 210, "f0")]
    p += [circle(x, y, r, k) for (x, y), k in zip(cen, ("ca", "cb", "cc"))]
    p += [text(cen[0][0] - 34, 18, f"inglese: {a}", "t1"), text(cen[1][0] + 34, 18, f"francese: {b}", "t2"),
          text(cx + r + 8, cy + 84, f"tedesco: {c}", "t4", "start")]
    pos = {"a": (cx - 66, cy - 30), "b": (cx + 66, cy - 30), "c": (cx, cy + 82), "ab": (cx, cy - 44),
           "ac": (cx - 40, cy + 22), "bc": (cx + 40, cy + 22), "abc": (cx, cy + 3)}
    p += [text(x, y + 5, z[k], "big") for k, (x, y) in pos.items()]
    p.append(text(44, 222, tot - sum(z.values()), "big"))
    return svg(360, 242, p, "Tre cerchi che si intersecano. Solo inglese 15, solo francese 11, solo tedesco 8, inglese e francese 7, "
                            "inglese e tedesco 5, francese e tedesco 4, tutte e tre 3, nessuna 7.")


def partizione(k=3, righe=4):
    p, w = [], 100
    for c in range(k):
        x = 20 + c * (w + 10)
        p += [rect(x, 26, w, 32 * righe + 8, ("f1", "f2", "f4")[c], 8), text(x + w / 2, 18, f"resto {c}")]
        p += [text(x + w / 2, 52 + 32 * j, n(c + k * (j - 1)), "big") for j in range(righe)]
    p += [text(180, 26 + 32 * righe + 28, "… e così via, in su e in giù", "small")]
    return svg(360, 190, p, "Tre colonne di interi. Resto 0: meno 3, 0, 3, 6. Resto 1: meno 2, 1, 4, 7. Resto 2: meno 1, 2, 5, 8.")


def dispari(a=5, b=7):
    p, u, x0 = [], 22, 26
    def punti(x, y, m, cls, sotto=False):
        for i in range(m):
            solo = i == m - 1
            p.append(circle(x + (i // 2) * u, y + (i % 2 if not solo else (1 if sotto else 0)) * u, 6.5, "pt3" if solo else cls))
    punti(x0, 40, a, "p1")
    p += [text(x0 + u, 22, a, "t1"), text(x0 + 3.3 * u, 56, "+", "big")]
    punti(x0 + 4.4 * u, 40, b, "p2")
    p += [text(x0 + 5.9 * u, 22, b, "t2"), text(x0 + 8.6 * u, 56, "=", "big")]
    x = x0 + 9.8 * u
    for i in range(a - 1):
        p.append(circle(x + (i // 2) * u * 0.9, 40 + (i % 2) * u, 6.5, "p1"))
    xm = x + (a // 2) * u * 0.9
    p += [circle(xm, 40, 6.5, "pt3"), circle(xm, 40 + u, 6.5, "pt3")]
    for i in range(b - 1):
        p.append(circle(xm + (i // 2 + 1) * u * 0.9, 40 + (i % 2) * u, 6.5, "p2"))
    p.append(text(x + 2.25 * u, 22, a + b))
    return svg(360, 78, p, "5 e 7 disegnati come coppie di punti più un punto solo. Insieme formano 12 punti, tutti in coppia.")
