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
    p += [text(X(v), y0 + 18, e, "small") for v, e in ((pi / 2, "π/2"),)] + [text(X(3 * pi / 2), y0 - 7, "3π/2", "small"), text(X(pi) - 12, y0 + 18, "π", "small"), text(X(2 * pi) + 2, y0 + 20, "2π", "small")]
    p += [text(X(0) - 7, Y(1) - 4, "1", "small", "end"), text(X(0) - 7, Y(-1) + 4, "−1", "small", "end"), text(X(2 * pi) + 20, y0 - 6, "x", "v")]
    return svg(440, 152, p, "A sinistra dodici posizioni del punto sulla circonferenza, a destra le stesse altezze riportate sopra l'arco percorso: si forma l'onda del seno.")


def seno_coseno():
    P = Piano(-pi - 0.2, 3 * pi + 0.2, -1.35, 1.45, u=34, uy=44, margine=22)
    p = [P.curva(cos, cls="curve"), P.curva(sin, cls="curve3"), P.assi(tacche_x=tacche(-2, 6), tacche_y=(1, (-1, "−1")), mid="sc-a"),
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
    p = [P.retta(0, 22, 24, 22, "guide"), P.assi("", "h", tacche_x=(6, 12, 18, 24), tacche_y=(2, 22, 42), mid="ru-a"), P.curva(h, 0, 24, "curve3"), punta("ru-1"), punta("ru-2", "arrowhead3")]
    p += [f'<line class="arc" x1="{_f(P.X(6) + 3)}" y1="{_f(P.Y(42) - 12)}" x2="{_f(P.X(18) - 3)}" y2="{_f(P.Y(42) - 12)}" marker-start="url(#ru-1)" marker-end="url(#ru-1)"/>',
          P.scritta(12, 42, "periodo 12", "t2", dy=-18), f'<line class="arc3" x1="{_f(P.X(18))}" y1="{_f(P.Y(22))}" x2="{_f(P.X(18))}" y2="{_f(P.Y(42) + 3)}" marker-start="url(#ru-2)" marker-end="url(#ru-2)"/>',
          P.scritta(18, 32, "20", "t3", "start", 6, 5), P.scritta(24, 0, "t, minuti", "small", "end", 12, 32), P.scritta(0, 46, "metri", "small", "start", 8, -2)]
    p += [P.punto(t, h(t), cls="pt3") for t in (0, 3, 6)]
    return svg(P.w, P.h + 4, p, "Altezza della cabina in 24 minuti: da 2 a 42 metri, media 22, periodo 12 minuti.")


def onda():
    P = Piano(-0.35, pi + 0.35, -2.3, 2.5, u=98, uy=34, margine=22)
    p = [P.curva(lambda x: 2 * sin(2 * x), cls="curve3 sottile tratt"), P.curva(lambda x: 2 * sin(2 * x - pi / 3), cls="curve3"),
         P.assi(tacche_x=[t for t in tacche(-1, 6, 6) if round(t[0] * 6 / pi) in (1, 2, 3, 6)], tacche_y=(2, (-2, "−2")), mid="on-a"), punta("on-1"), P.retta(0, 0, pi / 6, 0, "band"), P.punto(0, 0, cls="pt"), P.punto(pi / 6, 0, cls="pt")]
    p += [freccia(P.X(pi / 4) + 3, P.Y(2) - 8, P.X(5 * pi / 12) - 3, P.Y(2) - 8, "on-1"), P.scritta(pi / 3, 2, "π/6", "t2", dy=-15)]
    return svg(P.w, P.h, p, "Le onde 2 sin 2x, tratteggiata, e 2 sin(2x − π/3), spostata a destra di π/6.")


def meta():
    p = []
    for i, (cx, a, b, nome) in enumerate(((88, -pi / 2, pi / 2, "arcsin"), (252, 0, pi, "arccos"), (416, -pi / 2, pi / 2, "arctan"))):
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
    return svg(510, 188, p, "Tre circonferenze. Per l'arcoseno è scelta la metà destra, per l'arcocoseno la metà alta, per l'arcotangente la metà destra senza gli estremi.")


def inverse():
    p, x = [], 0
    for i, (x0, x1, y0, y1, f, cls, t, nome) in enumerate(((-1.25, 1.25, -pi / 2, pi / 2, asin, "curve3", "t3", "arcsin"), (-1.25, 1.25, 0, pi, acos, "curve", "t1", "arccos"), (-3.3, 3.3, -pi / 2, pi / 2, atan, "curve4", "t4", "arctan"))):
        P = Piano(x0, x1, -1.75 if i != 1 else -0.25, 1.9 if i != 1 else 3.4, u=36 if i < 2 else 26, uy=36, margine=20)
        a, b = (x0, x1) if i == 2 else (-1, 1)
        g = [P.curva(f, a, b, cls), P.assi("", "", tacche_x=(1, (-1, "−1")), tacche_y=((y1, "π/2"),) if i == 0 else ((pi, "π"), (pi / 2, "π/2")) if i == 1 else (), mid=f"in-{i}")]
        if i == 0:
            g += [P.retta(-0.1, y0, 0.1, y0, "tick"), P.scritta(0, y0, "−π/2", "small", "start", 8, 4)]
        if i == 2:
            g += [P.retta(x0, v, x1, v, "guide") for v in (y0, y1)] + [P.scritta(0, y1, "π/2", "small", "end", -6, -5), P.scritta(0, y0, "−π/2", "small", "end", -6, 13)]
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


# ------------------------------------------------------------------ parte 3
def corda():
    al, be, p = radians(112), radians(38), [punta("co-1")]
    for cx, g1, g2, n1, n2 in ((116, be, al, "Q", "P"), (366, 0, al - be, "A", "P′")):
        K = Cerchio(cx, 112, 84)
        p += [K.spicchio(g1, g2, 0.3), K.base(14), K.raggio(g1), K.raggio(g2), K.seg(cos(g1), sin(g1), cos(g2), sin(g2), "band"), K.punto(g1), K.punto(g2)]
        if g1:
            p += [K.arc(0, g1, 0.42, "arc", "co-1"), K.arc(0, g2, 0.7, "arc", "co-1"), K.t(0.56 * cos(0.3), 0.56 * sin(0.3), "β", "t2", dy=5), K.t(0.52 * cos(1.25), 0.52 * sin(1.25), "α", "t2", dy=5),
                  K.t(cos(g1), sin(g1), n1, "", "start", 8, -3), K.t(cos(g2), sin(g2), n2, "", "end", -6, -7)]
        else:
            p += [K.arc(0, g2, 0.3, "arc"), K.t(0.4 * cos(0.6), 0.4 * sin(0.6), "α − β", "t2", "start", -2, -1), K.t(1, 0, n1, "", "start", 7, -6), K.t(cos(g2), sin(g2), n2, "", "start", 6, -7)]
    return svg(480, 224, p, "A sinistra la corda PQ tra gli angoli α e β. A destra la stessa corda ruotata, tra il punto A dell'angolo 0 e il punto P′ dell'angolo α−β.")


def somma_angoli():
    L, x0, y0, al, be = 246, 24, 258, radians(34), radians(29)
    X, Y = lambda v: x0 + v * L, lambda v: y0 - v * L
    Q = (cos(be) * cos(al), cos(be) * sin(al))
    P = (Q[0] - sin(be) * sin(al), Q[1] + sin(be) * cos(al))
    s = lambda a, b, cls: line(X(a[0]), Y(a[1]), X(b[0]), Y(b[1]), cls)
    K, M = Cerchio(x0, y0, 1), Cerchio(X(Q[0]), Y(Q[1]), 1)
    p = [K.spicchio(0, al, 46), K.spicchio(al, al + be, 62), M.spicchio(pi / 2, pi / 2 + al, 40), K.arc(0, al, 46), K.arc(al, al + be, 62), M.arc(pi / 2, pi / 2 + al, 40)]
    p += [s((0, 0), (Q[0], 0), "curve"), s((P[0], P[1]), (Q[0], P[1]), "curve"), s((Q[0], 0), Q, "curve3"), s(Q, (Q[0], P[1]), "curve3"), s((0, 0), Q, "riga"), s(Q, P, "riga"), s((0, 0), P, "riga"), s((P[0], 0), P, "guide")]
    p += [angolo_retto(X(Q[0]), Y(Q[1]), 90 + 34, 10), angolo_retto(X(Q[0]), y0, 90, 8)]
    p += [circle(X(a), Y(b), 4) for a, b in ((0, 0), Q, P)]
    p += [text(x0 - 4, y0 + 18, "O"), text(X(P[0]) - 8, Y(P[1]) - 6, "P", "", "end"), text(X(Q[0]) + 9, Y(Q[1]) + 5, "Q", "", "start"), text(X(P[0] / 2) - 8, Y(P[1] / 2) - 8, "1"),
          text(X(Q[0] * 0.76) + 8, Y(Q[1] * 0.76) + 20, "cos β", "small"), text(X((P[0] + Q[0]) / 2) - 6, Y((P[1] + Q[1]) / 2) + 18, "sin β", "small", "end"),
          text(*K.p(al / 2, 33), "α", "t2"), text(*K.p(al + be / 2, 50), "β", "t2"), text(*M.p(pi / 2 + al / 2, 28), "α", "t2"),
          text(X(Q[0] / 2), y0 + 19, "cos α cos β", "t1"), text(X((P[0] + Q[0]) / 2), Y(P[1]) - 9, "sin α sin β", "t1", "start"), text(X(Q[0]) + 9, Y(Q[1] / 2) + 5, "sin α cos β", "t3", "start"),
          text(X(Q[0]) + 9, Y((Q[1] + P[1]) / 2) + 5, "cos α sin β", "t3", "start")]
    return svg(306, 284, p, "Il segmento OP, lungo 1 e inclinato di α+β. L'altezza di P è sin α cos β più cos α sin β; l'ascissa è cos α cos β meno sin α sin β.")


def doppio():
    L, g, y0 = 160, radians(56), 168
    x0, K = 26, Cerchio(26, 168, 34)
    T = (x0 + L * cos(g), y0 - L * sin(g))
    p = [poligono([(x0, y0), (x0 + L, y0), T], "neutro"), K.spicchio(0, g, 1), K.arc(0, g, 1), line(x0, y0, *T, "riga"), line(x0, y0, x0 + L, y0, "riga"), line(x0 + L, y0, *T, "riga"), line(T[0], T[1], T[0], y0, "curve3"),
         angolo_retto(T[0], y0, 0), text(x0 + L / 2 + 6, y0 + 18, "1"), text((x0 + T[0]) / 2 - 7, (y0 + T[1]) / 2 - 4, "1", "", "end"), text(*K.p(g / 2, 1.5), "2α", "t2"), text(T[0] + 5, y0 - 22, "sin 2α", "t3", "start")]
    a = g / 2
    cx, h, b = 312, L * cos(a), L * sin(a)
    K = Cerchio(cx, y0 - h, 54)
    p += [poligono([(cx - b, y0), (cx + b, y0), (cx, y0 - h)], "neutro"), K.spicchio(-pi / 2 - a, -pi / 2 + a, 1), K.arc(-pi / 2 - a, -pi / 2 + a, 1), line(cx, y0 - h, cx - b, y0, "riga"), line(cx, y0 - h, cx + b, y0, "riga"),
          line(cx - b, y0, cx + b, y0, "curve3"), line(cx, y0, cx, y0 - h, "curve"), angolo_retto(cx, y0, 0), text(cx - b / 2 - 9, y0 - h / 2, "1", "", "end"), text(cx + b / 2 + 9, y0 - h / 2, "1", "", "start"),
          text(cx - b / 2, y0 + 18, "sin α", "t3"), text(cx + b / 2, y0 + 18, "sin α", "t3"), text(cx + 6, y0 - 32, "cos α", "t1", "start"), text(*K.p(-pi / 2 - a / 2, 0.76), "α", "t2"), text(*K.p(-pi / 2 + a / 2, 0.76), "α", "t2")]
    return svg(408, 196, p, "Lo stesso triangolo isoscele con due lati lunghi 1 e angolo 2α: appoggiato su un lato ha altezza sin 2α; appoggiato sulla base ha base 2 sin α e altezza cos α.")


def seno_quadro():
    P = Piano(-0.2, 2 * pi + 0.2, -1.15, 1.35, u=56, uy=50, margine=22)
    p = [P.retta(0, 0.5, 2 * pi, 0.5, "guide"), P.curva(sin, cls="curve3 sottile"), P.curva(lambda x: sin(x) ** 2, cls="curve3"), P.assi(tacche_x=tacche(1, 4), tacche_y=(1, (0.5, "1/2"), (-1, "−1")), mid="sq-a"),
         P.scritta(3 * pi / 2, 1, "sin² x", "t3", dy=-9), P.scritta(3.75, -0.86, "sin x", "t3", "end")]
    return svg(P.w, P.h, p, "Il seno, sottile, e il suo quadrato, spesso: il quadrato oscilla tra 0 e 1 intorno a un mezzo, con periodo π.")


def meta_angolo():
    K, g = Cerchio(150, 128, 104), radians(54)
    c, s = cos(g), sin(g)
    B = Cerchio(*K.q(-1, 0), 104)
    p = [K.spicchio(0, g, 0.27), B.spicchio(0, g / 2, 0.42), K.base(12), K.arc(0, g, 0.27), B.arc(0, g / 2, 0.42), K.raggio(g), K.seg(-1, 0, c, s), K.seg(-1, 0, 0, 0, "riga"), K.seg(0, 0, c, 0, "curve"), K.seg(c, 0, c, s, "curve3"),
         angolo_retto(*K.q(c, 0), 90), K.punto(g), circle(*K.q(-1, 0), 4), circle(*K.q(0, 0), 3.5), circle(*K.q(c, 0), 3)]
    p += [K.t(-1, 0, "B", "", "end", -7, -6), K.t(c, s, "P", "", "start", 6, -7), K.t(c, 0, "H", "", "start", 5, 15), K.t(0, 0, "O", "", "end", -5, 16), K.t(-0.5, 0, "1", "", dy=16), K.t(c / 2, 0, "cos α", "t1", dy=17), K.t(0.93, s / 2, "sin α", "t3", "start", 7, 5),
          K.t(0.36 * cos(g / 2), 0.36 * sin(g / 2), "α", "t2", dx=2, dy=3), K.t(-1 + 0.53 * cos(g / 4), 0.53 * sin(g / 4), "α/2", "t2", dx=2, dy=4)]
    return svg(312, 250, p, "Circonferenza di raggio 1. L'angolo al centro α e l'angolo in B, metà di α, vedono lo stesso arco. Il triangolo BHP ha cateti 1 più cos α e sin α.")


def punto_medio():
    K, a, b = Cerchio(66, 196, 166), radians(82), radians(18)
    m, d = (a + b) / 2, (a - b) / 2
    M = (cos(d) * cos(m), cos(d) * sin(m))
    p = [K.spicchio(b, m, 0.28), K.arc(-0.07, pi / 2, 1, "riga"), line(*K.q(0, 0), *K.q(1.12, 0), "tick"), line(*K.q(0, 0), *K.q(0, 1.12), "tick"), K.arc(b, m, 0.28)]
    p += [K.seg(0, y, x, y, "guide") for x, y in ((cos(a), sin(a)), M, (cos(b), sin(b)))]
    p += [K.raggio(a), K.raggio(b), K.seg(cos(a), sin(a), cos(b), sin(b)), K.seg(0, 0, *M, "curvan"), K.seg(0, sin(b), 0, sin(a), "curve3"), angolo_retto(*K.q(*M), 180 + 50, 9)]
    p += [K.punto(a), K.punto(b), circle(*K.q(*M), 4.5), circle(*K.q(0, 0), 4)] + [circle(*K.q(0, y), 3, "pt3") for y in (sin(a), M[1], sin(b))]
    p += [K.t(cos(a), sin(a), "P", "", "start", 3, -8), K.t(cos(b), sin(b), "Q", "", "start", 8, 2), K.t(*M, "M", "", "start", 8, -4), K.t(0, 0, "O", "", "end", -5, 15), K.t(0, sin(a), "sin p", "t3", "end", -8, 4), K.t(0, sin(b), "sin q", "t3", "end", -8, 4),
          K.t(0, M[1], "media", "small", "end", -8, 4), K.t(0.28, 0.215, "(p − q)/2", "t2", "start"), K.t(cos(b) / 1.6, sin(b) / 1.6, "1", "", "middle", 4, 16)]
    return svg(282, 218, p, "Due punti P e Q della circonferenza, il punto medio M della corda e la bisettrice OM. L'ordinata di M è la media delle ordinate di P e Q.")


def battimenti():
    P = Piano(0, 2 * pi, -2.2, 2.3, u=66, uy=26, margine=26)
    p = [P.curva(lambda x: sin(10 * x) + sin(12 * x), cls="curve3 sottile", passi=1100)] + [P.curva(lambda x, v=v: 2 * v * cos(x), cls="riga tratt") for v in (1, -1)]
    p += [P.assi(ny="", tacche_x=tacche(1, 4), tacche_y=(2, (-2, "−2")), mid="ba-a")]
    return svg(P.w + 6, P.h, p, "La somma di due onde veloci quasi uguali: un'onda veloce la cui ampiezza cresce e cala lentamente, seguendo 2 cos x.")


def onda_somma():
    P = Piano(-0.25, 2 * pi + 0.25, -5.3, 5.7, u=64, uy=17, margine=22)
    f, mx = atan(4 / 3), pi / 2 - atan(4 / 3)
    p = [P.retta(0, 5, mx, 5, "guide"), P.retta(mx, 0, mx, 5, "guide"), P.curva(lambda x: 3 * sin(x), cls="curve3"), P.curva(lambda x: 4 * cos(x), cls="curve"), P.curva(lambda x: 5 * sin(x + f), cls="curvan"),
         P.assi(tacche_x=tacche(1, 4), tacche_y=(5, 3, (-5, "−5")), mid="os-a"), P.punto(mx, 5), P.scritta(2.05, 2.9, "3 sin x", "t3", "start", 6, 0), P.scritta(5.55, 3.1, "4 cos x", "t1", "end", -4, -5), P.scritta(1.35, 4.5, "somma", "", "start", 4, 0)]
    return svg(P.w, P.h, p, "Le onde 3 sin x, 4 cos x e la loro somma, un'onda di ampiezza 5.")


def due_rette():
    P, c = Piano(-1, 3.6, -1.2, 3.4, u=58, margine=22), (0.8, 1.4)
    K = Cerchio(P.X(c[0]), P.Y(c[1]), 58)
    a, b = atan(3), atan(0.5)
    p = [K.spicchio(b, a, 0.95), P.griglia(), P.assi(mid="dr-a"), P.retta(c[0], c[1], 3.5, c[1], "guide"), P.retta(-0.06, -1.18, 1.44, 3.32, "curvan"), P.retta(-0.95, 0.525, 3.5, 2.75, "curvan"),
         K.arc(0, b, 1.5), K.arc(0, a, 0.5), K.arc(b, a, 0.95), K.t(1.68 * cos(b / 2), 1.68 * sin(b / 2), "β", "t2", dy=4), K.t(0.63 * cos(0.22), 0.63 * sin(0.22), "α", "t2", dx=3, dy=3),
         K.t(1.12 * cos((a + b) / 2), 1.12 * sin((a + b) / 2), "θ", "t2", dy=3), P.punto(*c), P.scritta(0.3, -0.75, "pendenza 3", "", "start"), P.scritta(3.5, 2.75, "pendenza 1/2", "", "end", 8, -14)]
    return svg(P.w, P.h, p, "Le rette di pendenza 3 e un mezzo, e l'orizzontale per il loro punto comune. L'angolo θ tra le rette è la differenza degli angoli α e β.")


def mappa():
    p, W = [punta("ma-1")], 118
    X = (66, 196, 326, 456)

    def casella(x, y, t, par, w=W, cls="f0"):
        return rect(x - w / 2, y, w, 40, cls) + text(x, y + 17, t) + text(x, y + 32, par, "tiny")
    p += [casella(261, 8, "cos(α − β)", "3.1, la corda ruotata", 150, "f2"), casella(261, 96, "cos(α ± β)  e  sin(α ± β)", "3.2", 220),
          freccia(261, 48, 261, 94, "ma-1"), text(271, 68, "−β al posto di β,", "small", "start"), text(271, 82, "e il complementare", "small", "start")]
    for x, t, par, e, x1 in ((X[0], "duplicazione", "3.3", "β = α", 168), (X[1], "somma e prodotto", "3.5", "somma, sottrai", 222), (X[2], "a sin x + b cos x", "3.6", "al contrario", 300), (X[3], "tan(α ± β)", "3.2", "dividi", 354)):
        p += [casella(x, 196, t, par), freccia(x1, 136, x, 194, "ma-1"), text(x1 + (x - x1) * 0.72 + (-8 if x < 261 else 8), 178, e, "small", "end" if x < 261 else "start")]
    for x, y, t, par, e in ((X[0], 284, "bisezione", "3.4", "α/2 al posto di α"), (X[0], 372, "parametriche", "3.4", "dividi per cos²"), (X[3], 284, "angolo tra rette", "3.7", "tan è pendenza")):
        p += [casella(x, y, t, par), freccia(x, y - 48, x, y - 2, "ma-1"), text(x + (8 if x < 261 else -8), y - 21, e, "small", "start" if x < 261 else "end")]
    return svg(522, 420, p, "Schema: da cos(α−β) le formule di addizione; da queste duplicazione, somma e prodotto, una sola onda, tangente; dalla duplicazione bisezione e parametriche; dalla tangente l'angolo tra rette.")


# ------------------------------------------------------------------ parte 4
def pallino(x, y, pieno=True):
    return f'<circle class="pt2" cx="{_f(x)}" cy="{_f(y)}" r="4.5"/>' if pieno else f'<circle cx="{_f(x)}" cy="{_f(y)}" r="4.5" style="fill:var(--bg);stroke:var(--f2-line);stroke-width:1.8"/>'


def elementari():
    p, R = [], 58
    K = Cerchio(92, 88, R)
    p += [K.base(14), K.seg(-1.3, 0.5, 1.3, 0.5, "curve3"), K.raggio(pi / 6, "tick"), K.raggio(5 * pi / 6, "tick"), K.punto(pi / 6), K.punto(5 * pi / 6), K.t(cos(pi / 6), 0.5, "π/6", "t2", "start", 9, -7), K.t(-cos(pi / 6), 0.5, "5π/6", "t2", "end", -9, -7), text(92, 184, "sin x = 1/2", "t3")]
    K = Cerchio(262, 88, R)
    g = 2 * pi / 3
    p += [K.base(14), K.seg(-0.5, -1.3, -0.5, 1.3, "curve"), K.raggio(g, "tick"), K.raggio(-g, "tick"), K.punto(g), K.punto(-g), K.t(-0.5, sin(g), "2π/3", "t2", "end", -8, -5), K.t(-0.5, -sin(g), "−2π/3", "t2", "end", -8, 14), text(262, 184, "cos x = −1/2", "t1")]
    K = Cerchio(422, 88, R)
    g = pi / 4
    p += [K.base(14), K.seg(-0.95, -0.95, 0.95, 0.95, "curve4"), K.punto(g), K.punto(pi + g), K.t(cos(g), sin(g), "π/4", "t2", "start", 10, 5), K.t(-cos(g), -sin(g), "5π/4", "t2", "end", -10, 4), text(422, 184, "tan x = 1", "t4")]
    return svg(506, 194, p, "Tre circonferenze: la retta orizzontale ad altezza un mezzo, la retta verticale di ascissa meno un mezzo, la retta per l'origine di pendenza 1. Ognuna taglia la circonferenza in due punti.")


def retta_circonferenza():
    K = Cerchio(142, 132, 88)
    p = [K.base(22), K.seg(-1.45, -0.45, 0.4, 1.4, "curvan"), K.punto(pi / 2), K.punto(pi), K.t(0, 1, "π/2", "t2", "start", 22, -6), K.t(-1, 0, "π", "t2", "end", -9, -7), K.t(1, 0, "X", "v", "start", 26, 5), K.t(0, 1, "Y", "v", "end", -6, -18),
         K.t(0.4, 1.4, "Y = X + 1", "", "start", 7, 8), K.t(0, 1, "(0, 1)", "small", "start", 7, 20), K.t(-1, 0, "(−1, 0)", "small", "start", 7, 15)]
    return svg(286, 250, p, "La retta Y = X + 1 taglia la circonferenza di raggio 1 nei punti degli angoli π/2 e π.")


def disequazioni():
    p, R = [], 58
    K = Cerchio(92, 88, R)
    p += [K.base(14), K.seg(-1.3, 0.5, 1.3, 0.5, "curve3"), K.arc(pi / 6, 5 * pi / 6, 1, "band")] + [pallino(*K.p(g), False) for g in (pi / 6, 5 * pi / 6)]
    p += [K.t(cos(pi / 6), 0.5, "π/6", "t2", "start", 9, -7), K.t(-cos(pi / 6), 0.5, "5π/6", "t2", "end", -9, -7), text(92, 184, "sin x &gt; 1/2", "t3")]
    K = Cerchio(262, 88, R)
    p += [K.base(14), K.seg(0.5, -1.3, 0.5, 1.3, "curve"), K.arc(-pi / 3, pi / 3, 1, "band")] + [pallino(*K.p(g), False) for g in (pi / 3, -pi / 3)]
    p += [K.t(0.5, sin(pi / 3), "π/3", "t2", "start", 8, -6), K.t(0.5, -sin(pi / 3), "−π/3", "t2", "start", 8, 15), K.t(1, 0, "0", "small", "start", 7, 14), text(262, 184, "cos x &gt; 1/2", "t1")]
    K = Cerchio(422, 88, R)
    p += [K.base(14), K.seg(-0.95, -0.95, 0.95, 0.95, "curve4"), K.arc(-pi / 2, pi / 4, 1, "band"), K.arc(pi / 2, 5 * pi / 4, 1, "band")]
    p += [pallino(*K.p(g), g in (pi / 4, 5 * pi / 4)) for g in (-pi / 2, pi / 2, pi / 4, 5 * pi / 4)]
    p += [K.t(cos(pi / 4), sin(pi / 4), "π/4", "t2", "start", 10, 6), K.t(0, -1, "−π/2", "t2", "start", 7, 16), K.t(0, 1, "π/2", "small", "end", -7, -6), K.t(-cos(pi / 4), -sin(pi / 4), "5π/4", "small", "end", -9, 6), text(422, 184, "tan x ≤ 1", "t4")]
    return svg(506, 194, p, "Gli archi delle soluzioni di sin x maggiore di un mezzo, cos x maggiore di un mezzo, tan x minore o uguale a 1.")


# ------------------------------------------------------------------ parte 5
def area_lati():
    p = []
    for x0, a, b, g, n in ((26, 130, 168, 52, "γ"), (318, 118, 140, 124, "γ")):
        y0, r = 138, radians(g)
        C, A, B = (x0, y0), (x0 + b, y0), (x0 + a * cos(r), y0 - a * sin(r))
        K = Cerchio(x0, y0, 28)
        p += [poligono([C, A, B], "neutro"), K.spicchio(0, r, 1), K.arc(0, r, 1)]
        if g > 90:
            p += [line(B[0] - 6, y0, x0, y0, "guide"), K.arc(r, pi, 0.8, "tick"), text(x0 - 10, y0 + 32, "180° − γ", "small", "end"), line(x0 - 30, y0 + 21, x0 - 22, y0 - 6, "tick")]
        p += [line(*C, *A, "riga"), line(*A, *B, "riga"), line(*C, *B, "riga"), line(B[0], B[1], B[0], y0, "curve3"), angolo_retto(B[0], y0, 0)]
        p += [text(*K.p(r / 2, 1.45), n, "t2"), text(x0 + b / 2 + 12, y0 + 18, "b"), text((C[0] + B[0]) / 2 + (-8 if g < 90 else 12), (y0 + B[1]) / 2 - 4, "a", "", "end" if g < 90 else "start"), text(x0 - 4, y0 + 17, "C"), text(A[0] + 4, y0 + 17, "A"), text(B[0], B[1] - 9, "B"),
              text(B[0] + (7 if g < 90 else -7), (y0 + B[1]) / 2 + (18 if g < 90 else -12), "a sin γ", "t3", "start" if g < 90 else "end")]
    return svg(482, 176, p, "Due triangoli con i lati a e b e l'angolo γ, acuto a sinistra e ottuso a destra. L'altezza sul lato b è a sin γ in entrambi.")


def corda_seno():
    K = Cerchio(132, 128, 100)
    b, c, q, pp = radians(205), radians(305), radians(125), radians(62)
    B, C, P1, P = [(cos(g), sin(g)) for g in (b, c, q, pp)]
    sg = lambda u, v, cls: K.seg(*u, *v, cls)
    p = []
    for V in (P, P1):
        d1, d2 = (atan2s(B[1] - V[1], B[0] - V[0]), atan2s(C[1] - V[1], C[0] - V[0]))
        L = Cerchio(*K.q(*V), 30)
        p += [L.spicchio(d1, d2, 1), L.arc(d1, d2, 1), text(*(lambda z: (z[0], z[1] + 4))(L.p((d1 + d2) / 2, 1.42)), "α", "t2")]
    p += [K.base(assi=False), sg(P, B, "tick"), sg(P, C, "tick"), sg(P1, B, "riga"), sg(P1, C, "riga"), sg(B, C, "curve3"), angolo_retto(*K.q(*B), 205 - 180 + 90 - 50 - 90 + 0, 10) if 0 else ""]
    import math
    p.append(angolo_retto(*K.q(*B), math.degrees(atan2s(C[1] - B[1], C[0] - B[0])), 10))
    p += [circle(*K.q(*V), 4) for V in (B, C, P, P1)] + [circle(K.cx, K.cy, 3)]
    p += [K.t(*B, "B", "", "end", -8, 6), K.t(*C, "C", "", "start", 7, 12), K.t(*P, "P", "", "start", 7, -5), K.t(*P1, "P′", "", "end", -6, -6), K.t(0, 0, "2R", "", "start", 10, 4), K.t((B[0] + C[0]) / 2, (B[1] + C[1]) / 2, "2R sin α", "t3", "middle", 14, -9)]
    return svg(264, 248, p, "Una corda BC vista da due punti P e P′ della circonferenza sotto lo stesso angolo α. P′C è un diametro e il triangolo P′BC è rettangolo in B.")


def atan2s(y, x):
    """Angolo in [0, 2π), così i due lati di un angolo che guarda in basso sono in ordine."""
    from math import atan2
    return atan2(y, x) % (2 * pi)


def tre_triangoli():
    u, y0, p = 15.5, 104, []
    for x0, g, c in ((22, 60, "7"), (184, 90, "√89 ≈ 9,43"), (372, 120, "√129 ≈ 11,36")):
        r = radians(g)
        B = (x0 + 5 * u * cos(r), y0 - 5 * u * sin(r))
        K = Cerchio(x0, y0, 20)
        p += [poligono([(x0, y0), (x0 + 8 * u, y0), B], "neutro"), K.spicchio(0, r, 1), K.arc(0, r, 1) if g != 90 else angolo_retto(x0, y0, 0, 12), line(x0, y0, x0 + 8 * u, y0, "riga"), line(x0, y0, *B, "riga"), line(*B, x0 + 8 * u, y0, "curvan")]
        p += [text(x0 + 4 * u, y0 + 17, "8"), text((x0 + B[0]) / 2 - 7, (y0 + B[1]) / 2 + (-2 if g < 100 else 8), "5", "", "end"), text(*K.p(r / 2 - (0.1 if g < 100 else 0.62), 1.85), f"{g}°", "t2"), text((B[0] + x0 + 8 * u) / 2 + 5, (B[1] + y0) / 2 - 6, c, "", "start" if g < 100 else "middle", ) if g < 100 else text((B[0] + x0 + 8 * u) / 2 + 24, (B[1] + y0) / 2 - 14, c)]
    return svg(510, 126, p, "Tre triangoli con due lati lunghi 5 e 8 e l'angolo compreso di 60, 90 e 120 gradi. Il terzo lato misura 7, 9,43 e 11,36.")


def ambiguo():
    u, x0, y0 = 26, 22, 158
    al = radians(30)
    C = (x0 + 10 * cos(al) * u, y0 - 5 * u)
    K = Cerchio(*C, 6 * u)
    q = sqrt(11)
    b1, b2 = C[0] - q * u, C[0] + q * u
    V = Cerchio(x0, y0, 44)
    a1, a2 = pi + asin(5 / 6), 2 * pi - asin(5 / 6)
    p = [V.spicchio(0, al, 1), V.arc(0, al, 1), K.arc(a1 - 0.2, a2 + 0.2, 1, "arc"), line(x0, y0, b2 + 24, y0, "axis"), line(C[0], C[1], C[0], y0, "guide"), angolo_retto(C[0], y0, 0), line(x0, y0, *C, "riga"), line(*C, b1, y0, "curvan"), line(*C, b2, y0, "curvan")]
    p += [circle(*z, 4) for z in ((x0, y0), C, (b1, y0), (b2, y0))]
    p += [text(x0 - 6, y0 + 17, "A"), text(C[0], C[1] - 9, "C"), text(b1 - 8, y0 + 18, "B₂", "", "end"), text(b2 + 8, y0 + 18, "B₁", "", "start"), text(*V.p(al / 2, 1.36), "30°", "t2"), text((x0 + C[0]) / 2 - 8, (y0 + C[1]) / 2 - 7, "10"),
          text((C[0] + b1) / 2 - 9, (C[1] + y0) / 2, "6", "", "end"), text((C[0] + b2) / 2 + 9, (C[1] + y0) / 2, "6", "", "start"), text(C[0] + 6, (C[1] + y0) / 2 + 20, "5", "", "start")]
    return svg(376, 200, p, "Angolo di 30 gradi in A, lato AC lungo 10. La circonferenza di centro C e raggio 6 taglia l'altro lato in B1 e B2. La distanza di C dal lato è 5.")


def torre():
    u, x0, y0 = 2.25, 26, 186
    h = 50 * sin(radians(28)) * sin(radians(41)) / sin(radians(13))
    xb, xh = x0 + 50 * u, x0 + (50 + h / tan(radians(41))) * u
    T = (xh, y0 - h * u)
    A, B, V = Cerchio(x0, y0, 46), Cerchio(xb, y0, 30), Cerchio(*T, 62)
    p = [poligono([(x0, y0), (xb, y0), T], "spicchio"), rect(xh, T[1], 16, h * u, "f0"), line(x0 - 10, y0, xh + 30, y0, "axis"), line(x0, y0, *T, "riga"), line(xb, y0, *T, "riga"), line(xh, y0, *T, "curve3"), angolo_retto(xh, y0, 90)]
    p += [A.arc(0, radians(28), 1), B.arc(0, radians(41), 1), V.arc(pi + radians(28), pi + radians(41), 1), text(*A.p(radians(13), 1.35), "28°", "t2"), text(*B.p(radians(17), 1.6), "41°", "t2"), text(*V.p(pi + radians(36), 1.9), "13°", "t2")]
    p += [circle(x0, y0, 4), circle(xb, y0, 4), circle(*T, 4), text(x0, y0 + 19, "A"), text(xb, y0 + 19, "B"), text(xh + 2, y0 + 19, "H"), text(T[0] - 2, T[1] - 9, "T"), text((x0 + xb) / 2, y0 + 19, "50 m"), text(xh + 22, (y0 + T[1]) / 2, "h", "t3", "start")]
    return svg(366, 214, p, "Dai punti A e B, distanti 50 metri e allineati con la base della torre, si vede la cima T sotto angoli di 28 e 41 gradi.")


# ------------------------------------------------------------------ esercizi
def rettangolo():
    K, g = Cerchio(166, 148, 128), radians(38)
    c, s = cos(g), sin(g)
    p = [rect(*K.q(-c, s), 2 * c * 128, s * 128, "f1"), K.spicchio(0, g, 0.24), K.arc(0, g, 0.24), K.arc(0, pi, 1, "riga"), K.seg(-1.08, 0, 1.08, 0, "axis"), K.raggio(g), K.punto(g), circle(*K.q(0, 0), 3.5), K.t(0.34 * cos(g / 2), 0.34 * sin(g / 2), "x", "t2", dy=4), K.t(c / 2, s / 2, "1", "", "middle", -6, -8), K.t(0, 0, "O", "", dy=18)]
    return svg(332, 174, p, "Semicirconferenza di raggio 1 con un rettangolo inscritto. Il raggio che va al vertice in alto a destra forma un angolo x con il diametro.")


def fiume():
    u, x0, y0 = 2.5, 40, 224
    G = radians
    ac, ad = 100 * sin(G(45)) / sin(G(60)), 100 * sin(G(80)) / sin(G(60))
    P = lambda d, g: (x0 + d * cos(G(g)) * u, y0 - d * sin(G(g)) * u)
    A, B, C, D = (x0, y0), (x0 + 100 * u, y0), P(ac, 75), P(ad, 40)
    K, L = Cerchio(*A, 30), Cerchio(*B, 30)
    p = [rect(10, y0 - 158, 310, 142, "acqua"), K.arc(0, G(75), 1), K.arc(0, G(40), 1.6), L.arc(G(135), pi, 1.6), L.arc(G(100), pi, 1), line(*A, *B, "riga"), line(*A, *C, "riga"), line(*B, *C, "tick"), line(*A, *D, "riga"), line(*B, *D, "tick"), line(*C, *D, "curve3")]
    p += [circle(*z, 4.5) for z in (A, B, C, D)] + [text(A[0] - 2, y0 + 20, "A"), text(B[0] + 2, y0 + 20, "B"), text(C[0], C[1] - 10, "C"), text(D[0] + 2, D[1] - 10, "D"), text((A[0] + B[0]) / 2, y0 + 20, "100 m"), text((C[0] + D[0]) / 2, (C[1] + D[1]) / 2 - 9, "?", "t3")]
    p += [text(*K.p(G(54), 1.5), "75°", "t2"), text(*K.p(G(15), 2.15), "40°", "t2"), text(*L.p(G(165), 2.2), "45°", "t2"), text(*L.p(G(118), 1.45), "80°", "t2")]
    return svg(330, 252, p, "La base AB di 100 metri su una riva e due alberi C e D sull'altra. Gli angoli misurati in A sono 75 e 40 gradi, in B 45 e 80 gradi.")
