"""Figure del Capitolo 12. Ogni funzione restituisce un <svg>; nel testo si richiama con <!--FIG:nome-->.

Colori fissi: coseno e ascisse blu (curve, t1), seno e ordinate rosso (curve3, t3), tangente verde (curve4, t4),
angoli e archi giallo (arc, spicchio, band, t2).
"""
from math import acos, asin, atan, cos, pi, radians, sin, sqrt, tan

from disegno import _f, Piano, angolo_retto, arco_angolo, circle, freccia, graffa_o, line, path, poligono, punta, rect, svg, text


class Cerchio:
    """Circonferenza goniometrica: centro in pixel (cx, cy), raggio R. I punti si danno in unità, con y verso l'alto."""

    def __init__(self, cx, cy, R):
        self.cx, self.cy, self.R = cx, cy, R

    def q(self, x, y):
        return self.cx + x * self.R, self.cy - y * self.R

    def p(self, g, r=1):
        return self.q(r * cos(g), r * sin(g))

    def base(self, fuori=16, assi=True):
        a = self.R + fuori
        s = line(self.cx - a, self.cy, self.cx + a, self.cy, "tick") + line(self.cx, self.cy - a, self.cx, self.cy + a, "tick") if assi else ""
        return s + f'<circle class="outline" cx="{_f(self.cx)}" cy="{_f(self.cy)}" r="{_f(self.R)}"/>'

    def seg(self, x1, y1, x2, y2, cls="riga"):
        return line(*self.q(x1, y1), *self.q(x2, y2), cls)

    def raggio(self, g, cls="riga"):
        return line(self.cx, self.cy, *self.p(g), cls)

    def punto(self, g, cls="pt"):
        return circle(*self.p(g), 4, cls)

    def t(self, x, y, s, cls="", anchor="middle", dx=0, dy=0):
        a, b = self.q(x, y)
        return text(a + dx, b + dy, s, cls, anchor)

    def arc(self, g1, g2, r=1, cls="arc", mid=None):
        """Arco da g1 a g2 (radianti, antiorario se g2 > g1), di raggio r in unità; con freccia se c'è mid."""
        (xa, ya), (xb, yb) = self.p(g1, r), self.p(g2, r)
        return path(f"M{_f(xa)} {_f(ya)}A{_f(r * self.R)} {_f(r * self.R)} 0 {int(abs(g2 - g1) > pi)} {int(g2 < g1)} {_f(xb)} {_f(yb)}", cls,
                    f' marker-end="url(#{mid})"' if mid else "")

    def spicchio(self, g1, g2, r=0.3):
        (xa, ya), (xb, yb) = self.p(g1, r), self.p(g2, r)
        return path(f"M{_f(self.cx)} {_f(self.cy)}L{_f(xa)} {_f(ya)}A{_f(r * self.R)} {_f(r * self.R)} 0 {int(abs(g2 - g1) > pi)} {int(g2 < g1)} {_f(xb)} {_f(yb)}Z", "spicchio")


# ------------------------------------------------------------------ parte 1
def scala_mobile():
    u, x0, y0, g = 38, 24, 246, radians(35)
    P = lambda d: (x0 + d * cos(g) * u, y0 - d * sin(g) * u)
    K = Cerchio(x0, y0, 62)
    p = [K.spicchio(0, g, 1), line(x0 - 8, y0, x0 + 10 * cos(g) * u + 14, y0, "axis"), line(x0, y0, *P(10), "riga"),
         arco_angolo(x0, y0, 62, 0, 35, "arc", "35°", "t2", 44)]
    for d, s in ((4, "2,29"), (7, "4,02"), (10, "5,74")):
        x, y = P(d)
        p += [line(x, y0, x, y, "curve3"), circle(x, y, 4), text(x - 9, y - 7, f"{d} m", "", "end"), text(x + 7, (y + y0) / 2 + 5, s, "t3", "start")]
    return svg(390, 262, p, "Tre triangoli rettangoli con lo stesso angolo di 35 gradi e ipotenuse di 4, 7 e 10 metri. Altezze 2,29, 4,02 e 5,74.")


def radiante():
    K, L = Cerchio(26, 176, 76), Cerchio(26, 176, 152)
    p = [K.spicchio(0, 1, 1)]
    for c in (K, L):
        p += [c.arc(-0.1, 1.28, 1, "tick"), c.arc(0, 1, 1, "band")]
    p += [line(*K.q(0, 0), *L.p(0), "riga"), line(*K.q(0, 0), *L.p(1), "riga"), circle(26, 176, 4)]
    p += [text(64, 193, "raggio r", "small"), text(104, 212, "raggio 2r", "small"), line(26, 198, 178, 198, "tick")]
    p += [text(*K.p(0.5, 1.17), "r", "t2"), text(*L.p(0.5, 1.1), "2r", "t2"), text(*K.p(0.5, 0.52), "1 rad", "t2")]
    return svg(232, 220, p, "Due circonferenze concentriche di raggio r e 2r. Lo stesso angolo di 1 radiante taglia archi lunghi r e 2r.")


def arco_piccolo():
    K, g = Cerchio(14, 132, 210), 0.5
    p = [K.arc(-0.1, 0.68, 1, "tick"), K.seg(0, 0, 1.06, 0, "axis"), K.raggio(g), K.seg(cos(g), 0, cos(g), sin(g), "curve3"), K.arc(0, g, 1, "band"), K.punto(g),
         K.t(cos(g) / 2, sin(g) / 2, "1", "", "middle", -5, -7), K.t(cos(g), sin(g) / 2, "0,479", "t3", "end", -7, 8), K.t(cos(g / 2), sin(g / 2), "0,5", "t2", "start", 8, 0)]
    return svg(266, 156, p, "Arco di circonferenza di raggio 1 lungo 0,5 e, accanto, il seno, lungo 0,479: quasi la stessa lunghezza.")


def goniometrica():
    p = [punta("go-1")]
    for cx, g in ((116, radians(40)), (380, radians(130))):
        K = Cerchio(cx, 112, 86)
        c, s = cos(g), sin(g)
        v = 1 if c > 0 else -1
        p += [K.spicchio(0, g, 0.3), K.base(), K.arc(0, g, 0.3, "arc", "go-1"), K.t(0.43 * cos(g / 2), 0.43 * sin(g / 2), "x", "t2", dy=4),
              K.seg(0, 0, c, 0, "curve"), K.seg(c, 0, c, s, "curve3"), K.raggio(g), K.punto(g), circle(*K.q(1, 0), 3),
              K.t(c / 2, 0, "cos x", "t1", dy=17), K.t(v * 0.95, s / 2, "sin x", "t3", "start" if v > 0 else "end", 9 * v, 5),
              K.t(c, s, "P", "", "start" if v > 0 else "end", 8 * v, -6), K.t(1, 0, "1", "small", "start", 5, 14)]
        if v > 0:
            p.append(K.t(c / 2, s / 2, "1", "", "middle", -7, -6))
    return svg(494, 224, p, "Due circonferenze di raggio 1. A sinistra un punto P nel primo quadrante, a destra nel secondo: le sue coordinate sono coseno e seno dell'angolo.")


def tangente():
    K, g = Cerchio(126, 140, 108), radians(40)
    c, s, t = cos(g), sin(g), tan(g)
    p = [K.spicchio(0, g, 0.25), K.base(12), K.arc(0, g, 0.25, "arc"), K.seg(1, -0.6, 1, 1.2, "tick"), K.seg(0, 0, 1, t), K.seg(0, 0, c, 0, "curve"),
         K.seg(c, 0, c, s, "curve3"), K.seg(1, 0, 1, t, "curve4"), K.punto(g), circle(*K.q(1, t), 4), circle(*K.q(1, 0), 4), circle(*K.q(c, 0), 3),
         K.t(0, 0, "O", "", "end", -6, 15), K.t(c, 0, "H", "", "middle", 0, 17), K.t(1, 0, "A", "", "start", 7, 16), K.t(c, s, "P", "", "end", -2, -13), K.t(1, t, "T", "", "start", 7, -4),
         K.t(1, t / 2, "tan x", "t4", "start", 7, 5), K.t(c, s / 2, "sin x", "t3", "end", -5, 8), K.t(0.38, 0, "cos x", "t1", dy=16), K.t(0.33 * cos(g / 2), 0.33 * sin(g / 2), "x", "t2", dy=4)]
    return svg(300, 268, p, "Circonferenza di raggio 1 con la retta tangente in A. Il raggio OP prolungato la incontra in T. AT è la tangente dell'angolo, HP il seno, OH il coseno.")


def triangoli_esatti():
    p, y0, L = [], 176, 150
    a = L / sqrt(2)
    K = Cerchio(36, y0, 34)
    p += [poligono([(36, y0), (36, y0 - a), (36 + a, y0 - a)], "hole_g"), K.spicchio(0, pi / 4, 1), line(36, y0, 36 + a, y0 - a, "riga"), line(36, y0, 36 + a, y0, "curve"), line(36 + a, y0, 36 + a, y0 - a, "curve3"),
          angolo_retto(36 + a, y0, 90), arco_angolo(36, y0, 34, 0, 45, "arc", "45°", "t2", 50), text(36 + a / 2 - 8, y0 - a / 2 - 8, "1"),
          text(36 + a / 2, y0 + 19, "√2/2", "t1"), text(36 + a + 8, y0 - a / 2 + 5, "√2/2", "t3", "start")]
    x0, h = 226, L * sqrt(3) / 2
    K = Cerchio(x0, y0, 30)
    T = (x0 + L / 2, y0 - h)
    p += [poligono([(x0 + L / 2, y0), T, (x0 + L, y0)], "hole_g"), K.spicchio(0, pi / 3, 1), line(x0, y0, *T, "riga"), line(x0, y0, x0 + L / 2, y0, "curve"), line(x0 + L / 2, y0, *T, "curve3"),
          angolo_retto(x0 + L / 2, y0, 90), arco_angolo(x0, y0, 30, 0, 60, "arc", "60°", "t2", 45), arco_angolo(*T, 40, 240, 270, "arc", "30°", "t2", 54),
          text(x0 + L / 4 - 10, y0 - h / 2 - 6, "1"), text(x0 + L / 4, y0 + 19, "1/2", "t1"), text(x0 + L / 2 + 7, y0 - h / 2 + 14, "√3/2", "t3", "start")]
    return svg(400, 206, p, "Metà di un quadrato, con ipotenusa 1 e cateti radice di 2 mezzi; metà di un triangolo equilatero, con ipotenusa 1 e cateti un mezzo e radice di 3 mezzi.")


def simmetrie():
    K, g = Cerchio(190, 126, 96), radians(33)
    c, s = cos(g), sin(g)
    p = [punta("si-1"), K.spicchio(0, g, 0.32), K.base(18), K.arc(0, g, 0.32, "arc", "si-1"), K.t(0.44 * cos(g / 2), 0.44 * sin(g / 2), "x", "t2", dy=4)]
    p += [K.seg(-c, v * s, c, v * s, "guide") for v in (1, -1)]
    p += [K.seg(h * c, 0, h * c, v * s, "curve3") for h in (1, -1) for v in (1, -1)]
    p += [K.raggio(a, "riga") for a in (g, pi - g, pi + g, -g)] + [K.seg(-c, 0, c, 0, "curve")]
    for h, v, nome, co in ((1, 1, "x", "(a, b)"), (-1, 1, "π − x", "(−a, b)"), (-1, -1, "π + x", "(−a, −b)"), (1, -1, "−x", "(a, −b)")):
        an = "start" if h > 0 else "end"
        p += [circle(*K.q(h * c, v * s), 4.5), K.t(h * c, v * s, nome, "t2", an, 12 * h, -6 if v > 0 else 4), K.t(h * c, v * s, co, "", an, 12 * h, 11 if v > 0 else 21)]
    return svg(380, 252, p, "Quattro punti della circonferenza simmetrici rispetto agli assi, per gli angoli x, π−x, π+x e −x. Le coordinate cambiano solo di segno.")


def scambio():
    g, p = radians(27), [punta("sc-1")]
    a, b = cos(g), sin(g)
    for cx, v, nome, co in ((112, 1, "π/2 − x", "(b, a)"), (338, -1, "π/2 + x", "(−b, a)")):
        K = Cerchio(cx, 118, 84)
        g2 = pi / 2 - v * g
        p += [K.spicchio(0, g, 0.45), K.base(), K.arc(0, g, 0.45, "arc")]
        p += [K.seg(-0.75, -0.75, 0.95, 0.95, "guide"), K.t(0.95, 0.95, "y = x", "small", "start", 3, 0)] if v > 0 else [K.arc(g + 0.34, g2 - 0.08, 1.13, "arc", "sc-1")]
        p += [K.raggio(g), K.raggio(g2), K.seg(0, 0, a, 0, "curve"), K.seg(a, 0, a, b, "curve3"), K.seg(0, 0, 0, a, "curve"), K.seg(0, a, v * b, a, "curve3"), K.punto(g), K.punto(g2)]
        p += [K.t(a, b, "(a, b)", "", "start", 9, 4), K.t(a, b, "x", "t2", "start", 9, -11)]
        p += [K.t(v * b, a, nome, "t2", "start" if v > 0 else "end", 4 * v, -22), K.t(v * b, a, co, "", "start" if v > 0 else "end", 4 * v, -8)]
    return svg(470, 220, p, "A sinistra il punto (a, b) ribaltato rispetto alla bisettrice diventa (b, a). A destra ruotato di un quarto di giro diventa (−b, a).")


def polari():
    P, g = Piano(-2.4, 2.4, -1.4, 1.7, u=62, margine=22), 5 * pi / 6
    x, y = -sqrt(3), 1
    K = Cerchio(P.X(0), P.Y(0), 62)
    p = [K.spicchio(0, g, 0.5), P.griglia(), P.assi(mid="po-a"), punta("po-1"), K.arc(0, g, 0.5, "arc", "po-1"), K.t(0.32, 0.62, "θ", "t2"),
         P.retta(0, 0, -x, -y, "guide"), P.retta(x, 0, x, y, "curve3"), P.retta(0, 0, x, 0, "curve"), P.retta(0, 0, x, y, "riga"), P.punto(x, y, "(−√3, 1)", -2, -11, "pt", "", "middle"),
         P.scritta(x / 2, y / 2, "r = 2", "", "middle", 6, -9), P.scritta(x / 2, 0, "r cos θ", "t1", dy=17), P.scritta(x, y / 2, "r sin θ", "t3", "end", -5, 5),
         circle(P.X(-x), P.Y(-y), 4, "grigio"), P.scritta(-x, -y, "(√3, −1)", "small", "middle", 0, 18)]
    return svg(P.w, P.h, p, "Il punto di coordinate meno radice di 3 e 1, a distanza 2 dall'origine e nella direzione di 5π/6. Il punto opposto è segnato in grigio.")


# ------------------------------------------------------------------ parte 2
def frpi(k, d=2):
    """Scritta per k·π/d, semplificata quanto basta alle tacche usate qui."""
    from fractions import Fraction
    q = Fraction(k, d)
    a = {1: "", -1: "−"}.get(q.numerator, str(q.numerator).replace("-", "−"))
    return "0" if q == 0 else f"{a}π" + (f"/{q.denominator}" if q.denominator > 1 else "")


def tacche(a, b, d=2, salta=(0,)):
    return [(k * pi / d, frpi(k, d)) for k in range(a, b + 1) if k not in salta]


def srotola():
    u, y0, x0 = 44, 76, 132
    K = Cerchio(58, y0, u)
    X, Y = lambda v: x0 + v * u, lambda v: y0 - v * u
    p = [K.base(10), line(x0 - 8, y0, X(2 * pi) + 16, y0, "axis"), line(x0, Y(1.3), x0, Y(-1.3), "axis")]
    p += [line(*K.p(k * pi / 6), X(k * pi / 6), Y(sin(k * pi / 6)), "guide") for k in (1, 2, 3)]
    for k in range(13):
        a = k * pi / 6
        c, s = K.p(a)
        p += [line(c, y0, c, s, "curve3 sottile"), line(X(a), y0, X(a), Y(sin(a)), "curve3 sottile")]
    p += [path("M" + "L".join(f"{_f(X(v * pi / 90))} {_f(Y(sin(v * pi / 90)))}" for v in range(181)), "curve3")]
    p += [circle(*K.p(k * pi / 6), 3) for k in range(12)] + [circle(X(k * pi / 6), Y(sin(k * pi / 6)), 3) for k in range(13)]
    p += [K.arc(0, pi / 3, 1, "band"), line(X(0), y0, X(pi / 3), y0, "band")]
    p += [text(X(v), y0 + 18, e, "small") for v, e in ((pi / 2, "π/2"), (3 * pi / 2, "3π/2"))] + [text(X(pi) - 12, y0 + 18, "π", "small"), text(X(2 * pi) + 2, y0 + 20, "2π", "small"), text(X(pi / 3), y0 + 18, "", "small")]
    p += [text(X(0) - 7, Y(1) + 4, "1", "small", "end"), text(X(0) - 7, Y(-1) + 4, "−1", "small", "end"), text(X(2 * pi) + 20, y0 - 6, "x", "v")]
    return svg(440, 152, p, "A sinistra dodici posizioni del punto sulla circonferenza, a destra le stesse altezze riportate sopra l'arco percorso: si forma l'onda del seno.")


def seno_coseno():
    P = Piano(-pi - 0.2, 3 * pi + 0.2, -1.35, 1.45, u=34, uy=44, margine=18)
    p = [P.assi(tacche_x=tacche(-2, 6), tacche_y=(1, (-1, "−1")), mid="sc-a"), P.curva(cos, cls="curve"), P.curva(sin, cls="curve3"),
         P.scritta(1.35, 1.28, "sin x", "t3", "start", 8, 0), P.scritta(0.1, 1.28, "cos x", "t1", "start", 4, 0), punta("sc-f"), freccia(P.X(pi / 2) + 0, P.Y(-0.55), P.X(0) + 4, P.Y(-0.55), "sc-f"), P.scritta(pi / 4, -0.55, "π/2", "t2", dy=15)]
    return svg(P.w, P.h, p, "I grafici di seno e coseno tra −π e 3π. Il coseno è il seno spostato a sinistra di π mezzi.")


def grafico_tan():
    P = Piano(-pi / 2 - 0.25, 3 * pi / 2 + 0.25, -3.4, 3.4, u=50, uy=30, margine=20)
    p = [P.assi(tacche_x=[t for t in tacche(-1, 3) if abs(t[0] - pi) < .1], tacche_y=(1, (-1, "−1")), ny="", mid="ta-a")]
    for k, e in ((-1, "−π/2"), (1, "π/2"), (3, "3π/2")):
        p += [P.retta(k * pi / 2, -3.4, k * pi / 2, 3.4, "guide"), P.scritta(k * pi / 2, 0, e, "small", "start" if k < 3 else "end", 4 if k < 3 else -4, 15)]
    p += [P.curva(tan, a + 1e-3, b - 1e-3, "curve4", 500) for a, b in ((-pi / 2, pi / 2), (pi / 2, 3 * pi / 2))] + [P.scritta(0.95, 2.5, "tan x", "t4", "end", 6, 0)]
    return svg(P.w, P.h, p, "Grafico della tangente in due periodi, con asintoti verticali in −π/2, π/2 e 3π/2.")


def ruota():
    P = Piano(0, 24, 0, 46, u=14, uy=4, margine=34)
    h = lambda t: 22 - 20 * cos(pi * t / 6)
    p = [P.retta(0, 22, 24, 22, "guide"), P.assi("t", "h", tacche_x=(6, 12, 18, 24), tacche_y=(2, 22, 42), mid="ru-a"), P.curva(h, 0, 24, "curve3"), punta("ru-1"), punta("ru-2", "arrowhead3")]
    p += [f'<line class="arc" x1="{_f(P.X(6) + 3)}" y1="{_f(P.Y(42) - 12)}" x2="{_f(P.X(18) - 3)}" y2="{_f(P.Y(42) - 12)}" marker-start="url(#ru-1)" marker-end="url(#ru-1)"/>',
          P.scritta(12, 42, "periodo 12", "t2", dy=-18), f'<line class="arc3" x1="{_f(P.X(18))}" y1="{_f(P.Y(22))}" x2="{_f(P.X(18))}" y2="{_f(P.Y(42) + 3)}" marker-start="url(#ru-2)" marker-end="url(#ru-2)"/>',
          P.scritta(18, 32, "20", "t3", "start", 6, 5), P.scritta(24, 0, "minuti", "small", "end", 12, 32), P.scritta(0, 46, "metri", "small", "start", 8, -2)]
    p += [P.punto(t, h(t), cls="pt3") for t in (0, 3, 6)]
    return svg(P.w, P.h + 4, p, "Altezza della cabina in 24 minuti: da 2 a 42 metri, media 22, periodo 12 minuti.")


def onda():
    P = Piano(-0.35, pi + 0.35, -2.3, 2.5, u=98, uy=34, margine=18)
    p = [P.assi(tacche_x=[t for t in tacche(-1, 6, 6) if round(t[0] * 6 / pi) in (1, 2, 3, 6)], tacche_y=(2, (-2, "−2")), mid="on-a"), P.curva(lambda x: 2 * sin(2 * x), cls="curve3 sottile tratt"),
         P.curva(lambda x: 2 * sin(2 * x - pi / 3), cls="curve3"), punta("on-1"), P.retta(0, 0, pi / 6, 0, "band"), P.punto(0, 0, cls="pt"), P.punto(pi / 6, 0, cls="pt")]
    p += [freccia(P.X(pi / 4) + 3, P.Y(2) - 8, P.X(5 * pi / 12) - 3, P.Y(2) - 8, "on-1"), P.scritta(pi / 3, 2, "π/6", "t2", dy=-15)]
    return svg(P.w, P.h, p, "Le onde 2 sin 2x, tratteggiata, e 2 sin(2x − π/3), spostata a destra di π/6.")


def meta():
    p = []
    for i, (cx, a, b, nome) in enumerate(((84, -pi / 2, pi / 2, "arcsin"), (240, 0, pi, "arccos"), (396, -pi / 2, pi / 2, "arctan"))):
        K = Cerchio(cx, 84, 56)
        p += [f'<g>{K.base(14)}</g>', K.arc(a, b, 1, "band")]
        if i == 0:
            g = radians(33)
            p += [K.seg(-1.2, sin(g), 1.2, sin(g), "guide"), K.raggio(g), K.seg(cos(g), 0, cos(g), sin(g), "curve3"), circle(*K.p(pi - g), 3.5, "grigio"), K.punto(g), K.t(cos(g), sin(g) / 2, "y", "t3", "end", -6, 4)]
        elif i == 1:
            g = radians(125)
            p += [K.seg(cos(g), -1.2, cos(g), 1.2, "guide"), K.raggio(g), K.seg(0, 0, cos(g), 0, "curve"), circle(*K.p(-g), 3.5, "grigio"), K.punto(g), K.t(cos(g) / 2, 0, "y", "t1", dy=16)]
        else:
            g = radians(48)
            p += [K.seg(-1.15 * cos(g), -1.15 * sin(g), 1.25 * cos(g), 1.25 * sin(g), "guide"), K.raggio(g, "curve4"), circle(*K.p(pi + g), 3.5, "grigio"), K.punto(g), K.t(1.25 * cos(g), 1.25 * sin(g), "pendenza m", "t4", "middle", 8, -5)]
        if i != 1:
            f = '<circle cx="{}" cy="{}" r="4" style="fill:var(--bg);stroke:var(--f2-line);stroke-width:1.8"/>' if i == 2 else '<circle class="pt2" cx="{}" cy="{}" r="4"/>'
            p += [f.format(*map(_f, K.p(s * pi / 2))) for s in (1, -1)] + [K.t(0, 1, "π/2", "small", "end", -7, -5), K.t(0, -1, "−π/2", "small", "end", -7, 13)]
        else:
            p += [f'<circle class="pt2" cx="{_f(K.q(s, 0)[0])}" cy="84" r="4"/>' for s in (1, -1)] + [K.t(1, 0, "0", "small", "start", 7, 14), K.t(-1, 0, "π", "small", "end", -7, 14)]
        p.append(text(cx, 178, nome, "t2"))
    return svg(480, 188, p, "Tre circonferenze. Per l'arcoseno è scelta la metà destra, per l'arcocoseno la metà alta, per l'arcotangente la metà destra senza gli estremi.")


def inverse():
    p, x = [], 0
    for i, (x0, x1, y0, y1, f, cls, t, nome) in enumerate(((-1.25, 1.25, -pi / 2, pi / 2, asin, "curve3", "t3", "arcsin"), (-1.25, 1.25, 0, pi, acos, "curve", "t1", "arccos"), (-3.3, 3.3, -pi / 2, pi / 2, atan, "curve4", "t4", "arctan"))):
        P = Piano(x0, x1, -1.75 if i != 1 else -0.25, 1.9 if i != 1 else 3.4, u=36 if i < 2 else 26, uy=36, margine=20)
        a, b = (x0, x1) if i == 2 else (-1, 1)
        g = [P.assi("", "", tacche_x=(1, (-1, "−1")), tacche_y=[(y1, "π/2" if i != 1 else "π")] + ([(y0, "−π/2")] if i != 1 else [(pi / 2, "π/2")]), mid=f"in-{i}"), P.curva(f, a, b, cls)]
        if i == 2:
            g += [P.retta(x0, v, x1, v, "guide") for v in (y0, y1)]
        else:
            g += [P.punto(v, f(v), cls={0: "pt3", 1: "pt1"}[i]) for v in (-1, 1)]
        g.append(text(P.w / 2, P.h + 6, nome, t))
        p.append(f'<g transform="translate({_f(x)} 0)">{"".join(g)}</g>')
        x += P.w + 6
    return svg(round(x), P.h + 12, p, "I grafici di arcoseno, arcocoseno e arcotangente. L'arcotangente resta tra −π/2 e π/2.")


def triangolini():
    p = []
    for x0, w, h, ip, ad, op, nome, c in ((24, 140, 82, "1", "√(1 − y²)", "y", "arcsin y", "curve3"), (250, 110, 104, "√(1 + m²)", "1", "m", "arctan m", "curve4")):
        y0, g = 126, atan(h / w)
        K = Cerchio(x0, y0, 40)
        p += [K.spicchio(0, g, 1), K.arc(0, g, 1, "arc"), line(x0, y0, x0 + w, y0 - h, "riga"), line(x0, y0, x0 + w, y0, "curve" if c == "curve3" else "riga"), line(x0 + w, y0, x0 + w, y0 - h, c), angolo_retto(x0 + w, y0, 90),
              text(x0 + w / 2 - 6, y0 - h / 2 - 8, ip, "", "end" if len(ip) > 2 else "middle"), text(x0 + w / 2, y0 + 18, ad, "t1" if c == "curve3" else ""), text(x0 + w + 8, y0 - h / 2 + 5, op, "t3" if c == "curve3" else "t4", "start"),
              text(x0 + 4, y0 + 36, nome, "t2", "start")]
    return svg(390, 168, p, "Triangolo con ipotenusa 1 e cateto opposto y, angolo arcoseno di y; triangolo con cateti 1 e m, angolo arcotangente di m.")
