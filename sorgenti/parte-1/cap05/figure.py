"""Figure del Capitolo 5. Ogni funzione restituisce un <svg>; nel testo si richiama con <!--FIG:nome-->.

Colori fissi: il quadrato di area 2, il punto √2 e il primo numero (a) blu f1; termini misti, tratti ingranditi e frecce
giallo f2; secondo numero (b) verde f4; ciò che manca, resta scoperto o non si raggiunge rosso f3.
"""
from fractions import Fraction as F
from math import sqrt

from disegno import (MENO, Asse, Piano, angolo_retto, arco_angolo, circle, freccia, graffa_o, line, n, path, poligono, punta, rect, svg, text)

R2 = sqrt(2)


def esp(base, e, dy=-6):
    """base con l'esponente e in piccolo, per le scritte SVG."""
    return f'{base}<tspan dy="{dy}" font-size="10">{e}</tspan>'


def quadretti(x, y, nx, ny, u):
    d = "".join(f"M{x + k * u} {y}v{ny * u}" for k in range(1, nx)) + "".join(f"M{x} {y + k * u}h{nx * u}" for k in range(1, ny))
    return path(d, "cells")


def quadrato_due():
    u, x0, y0 = 84, 34, 30
    c, X, Y = u, x0 + 2 * u, y0 + 2 * u
    p = [rect(x0, y0, 2 * u, 2 * u, "f0"), poligono([(x0 + c, y0), (X, y0 + c), (x0 + c, Y), (x0, y0 + c)], "f1"),
         line(x0 + c, y0, x0 + c, Y, "guide"), line(x0, y0 + c, X, y0 + c, "guide")]
    for sx in (-1, 1):
        for sy in (-1, 1):
            p.append(text(x0 + c + sx * u * 0.31, y0 + c + sy * u * 0.31 + 5, "½", "t1"))
    p += [text(x0 + u / 2, y0 - 9, "1"), text(x0 + 1.5 * u, y0 - 9, "1"), text(x0 - 13, y0 + u / 2 + 5, "1"), text(x0 - 13, y0 + 1.5 * u + 5, "1"),
          text(x0 + c + u * 0.5 + 13, y0 + u * 0.5 - 6, "s", "v")]
    return svg(2 * u + 68, 2 * u + 46, p, "Un quadrato di lato 2 diviso in quattro quadrati di lato 1. Le diagonali dei quattro formano al centro "
                                         "un quadrato blu, fatto di quattro metà: area 2, lato s.")


def ingrandimenti():
    x0, x1, dy, p = 34, 366, 74, []
    livelli = [(F(1), F(2)), (F(14, 10), F(15, 10)), (F(141, 100), F(142, 100))]
    r = F(141421356, 10**8)
    for k, (a, b) in enumerate(livelli):
        y, passo = 34 + k * dy, (b - a) / 10
        s = Asse(a, b, x0, x1, y)
        p.append(s.disegna(passo))
        if k < 2:
            c, d = livelli[k + 1]
            p += [line(s.X(c), y, s.X(d), y, "band"), line(s.X(c), y + 24, x0, y + dy - 8, "guide"), line(s.X(d), y + 24, x1, y + dy - 8, "guide")]
            p += [text(s.X(c) - 4, y + 19, n(float(c)), "small"), text(s.X(d) + 4, y + 19, n(float(d)), "small")]
        p += [text(x0, y + 19, n(float(a)), "small"), text(x1, y + 19, n(float(b)), "small")]
        p += [circle(s.X(r), y, 4.5, "pt1"), text(s.X(r), y - 11, "√2", "t1")]
    return svg(400, 34 + 2 * dy + 28, p, "Tre linee dei numeri, da 1 a 2, da 1,4 a 1,5 e da 1,41 a 1,42, ognuna divisa in dieci parti. "
                                         "Il punto radice di 2 cade sempre tra due tacche.")


def compasso():
    a = Asse(0, 2, 40, 320, 178)
    u, y = 140, 178
    p = [punta("co-1"), rect(a.X(0), y - u, u, u, "f0"), a.disegna(F(1, 10)), line(a.X(0), y, a.X(1), y - u, "curve"),
         path(f"M{a.X(1)} {y - u}A{u * R2:.2f} {u * R2:.2f} 0 0 1 {a.X(F(141421356, 10**8)):.2f} {y - 7}", "arc", ' marker-end="url(#co-1)"')]
    p += [text(a.X(0) + u / 2, y - u - 9, "1"), text(a.X(0) - 13, y - u / 2 + 5, "1"), text(a.X(0) + u / 2 - 12, y - u / 2 - 8, "√2", "t1")]
    p += [text(a.X(v), y + 20, n(v), "small") for v in (0, 1, 2)] + [circle(a.X(F(141421356, 10**8)), y, 4.5, "pt1"), text(a.X(F(141421356, 10**8)), y + 22, "√2", "t1")]
    return svg(360, 208, p, "Un quadrato di lato 1 appoggiato sulla linea dei numeri, con un vertice in 0. "
                            "La diagonale ruota intorno a 0 e arriva sulla linea nel punto radice di 2, tra 1,4 e 1,5.")


def andata_ritorno():
    y1, y2, y3 = 34, 108, 182
    a, q = Asse(-4, 4, 84, 372, y1), Asse(-16, 16, 84, 372, y2)
    c = Asse(-4, 4, 84, 372, y3)
    p = [punta("ar-1"), punta("ar-2", "arrowhead1")]
    p += [a.disegna(1), line(q.X(0), y2, q.x1 + 12, y2, "axis"), c.disegna(1)]
    p += [line(q.X(v), y2 - 5, q.X(v), y2 + 5) for v in range(0, 17, 1)]
    p += [text(66, y1 + 5, "a", "v", "end"), text(66, y2 + 5, "a²", "v", "end"), text(66, y3 + 5, "√(a²)", "v", "end")]
    p += [freccia(a.X(s * 3), y1 + 7, q.X(9) + s * 2, y2 - 8, "ar-1") for s in (-1, 1)]
    p.append(freccia(q.X(9), y2 + 7, c.X(3), y3 - 8, "ar-2", "arc1"))
    p += [circle(a.X(s * 3), y1) for s in (-1, 1)] + [circle(q.X(9), y2), circle(c.X(3), y3, 4.5, "pt1"), circle(c.X(-3), y3, 4.5, "vuoto3")]
    p += [text(a.X(-3), y1 - 12, MENO + "3"), text(a.X(3), y1 - 12, "3"), text(q.X(9) + 13, y2 - 9, "9", "", "start"), text(q.X(0), y2 + 19, "0", "small"),
          text(c.X(3), y3 + 21, "3", "t1"), text(c.X(-3), y3 + 21, "mai raggiunto", "t3"), text(a.X(0), y1 + 19, "0", "small"), text(c.X(0), y3 + 19, "0", "small")]
    return svg(396, 212, p, "Tre linee dei numeri. Dalla prima, meno 3 e 3 arrivano tutti e due al 9 della seconda. "
                            "Dal 9 la radice porta al 3 della terza; il punto meno 3 della terza non viene mai raggiunto.")


def cubi():
    y1, y2 = 34, 116
    a, q = Asse(-2, 2, 100, 340, y1), Asse(-8, 8, 60, 380, y2)
    p = [punta("cu-1"), a.disegna(1), q.disegna(1)]
    p += [text(38, y1 + 5, "a", "v", "end"), text(38, y2 + 5, "a³", "v", "end")]
    for v in (-2, -1, 0, 1, 2):
        p += [freccia(a.X(v), y1 + 7, q.X(v**3), y2 - 8, "cu-1"), circle(a.X(v), y1), circle(q.X(v**3), y2), text(a.X(v), y1 - 12, n(v)), text(q.X(v**3), y2 + 21, n(v**3))]
    return svg(404, 146, p, "Due linee dei numeri. Meno 2 va in meno 8, meno 1 in meno 1, 0 in 0, 1 in 1, 2 in 8: le frecce non si incontrano.")


def disuguaglianza():
    y, X = 54, lambda v: 200 + 80 * v
    p = [line(16, y, 384, y, "axis"), line(16, y, X(-1), y, "band3"), line(X(1), y, 384, y, "band3"), line(X(-1), y, X(1), y, "band4"),
         line(X(0), y - 5, X(0), y + 5)]
    p += [f'<circle cx="{X(s)}" cy="{y}" r="4.5" style="fill:var(--bg);stroke:var(--ink);stroke-width:1.8"/>' for s in (-1, 1)]
    p += [text(X(-1), y + 23, MENO + "√a"), text(X(1), y + 23, "√a"), text(X(0), y + 23, "0"),
          text(X(0), y - 18, "x² &lt; a", "t4"), text(66, y - 18, "x² &gt; a", "t3"), text(334, y - 18, "x² &gt; a", "t3")]
    return svg(400, 90, p, "Linea dei numeri: tra meno radice di a e radice di a il quadrato è minore di a, fuori è maggiore.")


def somma_radici():
    u, x1, x2, y0 = 23, 34, 210, 32
    p = [rect(x1, y0, 5 * u, 5 * u, "f0"), quadretti(x1, y0, 5, 5, u), text(x1 + 2.5 * u, y0 - 9, "5"), text(x1 - 13, y0 + 2.5 * u + 5, "5")]
    celle = [(0, 0, 3, 3, "f1", "9", "t1"), (3, 0, 4, 3, "f2", "12", "t2"), (0, 3, 3, 4, "f2", "12", "t2"), (3, 3, 4, 4, "f4", "16", "t4")]
    for i, j, w, h, cl, s, t in celle:
        p += [rect(x2 + i * u, y0 + j * u, w * u, h * u, cl), quadretti(x2 + i * u, y0 + j * u, w, h, u),
              text(x2 + (i + w / 2) * u, y0 + (j + h / 2) * u + 5, s, t)]
    p += [text(x2 + 1.5 * u, y0 - 9, "3"), text(x2 + 5 * u, y0 - 9, "4"), text(x2 - 13, y0 + 1.5 * u + 5, "3"), text(x2 - 13, y0 + 5 * u + 5, "4")]
    p += [text(x1 + 2.5 * u, y0 + 5 * u + 20, "25 quadretti", "small"), text(x2 + 3.5 * u, y0 + 7 * u + 20, "49 quadretti", "small")]
    p.append(text(x1 + 2.5 * u, y0 + 2.5 * u + 5, "25"))
    return svg(394, y0 + 7 * u + 32, p, "A sinistra un quadrato di lato 5, area 25. A destra, nella stessa scala, un quadrato di lato 3 più 4 "
                                         "diviso in 9, 12, 12 e 16: area 49.")


def tessere():
    t, p, x, y1 = 42, [], 26, 160
    for k, sopra, sotto in ((1, "√2", "area 2"), (2, "√8 = 2√2", "area 8"), (3, "√18 = 3√2", "area 18")):
        y = y1 - k * t
        p += [rect(x + i * t, y + j * t, t, t, "f1") for i in range(k) for j in range(k)]
        p += [text(x + k * t / 2, y - 10, sopra, "t1"), text(x + k * t / 2, y1 + 20, sotto, "small")]
        x += k * t + 44
    return svg(x - 44 + 26, y1 + 30, p, "Tre quadrati fatti di tessere uguali di area 2: una tessera, quattro tessere, nove tessere. "
                                        "I lati sono radice di 2, due volte radice di 2, tre volte radice di 2.")


def mezzi_passi():
    h, y0, X, w = 34, 176, lambda k: 52 + 74 * k, 30
    val = ["1", "√2", "2", "2√2", "4"]
    ee = ["0", "½", "1", "1 ½", "2"]
    p = [punta("mp-1"), punta("mp-2", "arrowhead1"), line(20, y0, 380, y0, "axis")]
    for k in range(5):
        a = h * 2 ** (k / 2)
        p += [rect(X(k) - w / 2, y0 - a, w, a, "f1" if k % 2 == 0 else "f2"), text(X(k), y0 - a - 7, val[k], "t1" if k % 2 == 0 else "t2"), text(X(k), y0 + 18, ee[k])]
    for k in range(4):
        p += [path(f"M{X(k) + 6} {y0 + 26}Q{(X(k) + X(k + 1)) / 2} {y0 + 44} {X(k + 1) - 6} {y0 + 26}", "arc", ' marker-end="url(#mp-1)"'),
              text((X(k) + X(k + 1)) / 2, y0 + 50, "· √2", "t2")]
    for k in (0, 2):
        p += [path(f"M{X(k)} {y0 + 30}Q{X(k + 1)} {y0 + 110} {X(k + 2)} {y0 + 30}", "arc1", ' marker-end="url(#mp-2)"'), text(X(k + 1), y0 + 88, "· 2", "t1")]
    p.append(text(368, y0 - 8, "ore", "small"))
    return svg(396, y0 + 96, p, "Cinque colonne di altezza 1, radice di 2, 2, due radice di 2, 4, sopra gli esponenti 0, un mezzo, 1, uno e mezzo, 2. "
                                "Ogni mezzo passo moltiplica per radice di 2, ogni passo intero per 2.")


def potenze_due():
    g = Piano(-1, 2.1, 0, 4, u=104, uy=52, margine=30)
    f = lambda x: 2**x
    p = [g.griglia(), g.assi(tacche_x=(-1, 1, 2), tacche_y=(1, 2, 4), mid="pd-a")]
    p += [circle(g.X(k / 8), g.Y(f(k / 8)), 3, "pt") for k in range(-8, 17)]
    p += [g.retta(R2, 0, R2, f(R2), "guide"), g.retta(0, f(R2), R2, f(R2), "guide"), g.vuoto(R2, f(R2))]
    p += [text(g.X(R2), g.Y(0) + 17, "√2", "t1"), text(g.X(0) - 8, g.Y(f(R2)) + 6, esp("2", "√2", -5), "t1", "end")]
    return svg(g.w, g.h, p, "Nel piano, i punti con ascissa multipla di un ottavo e altezza pari alla potenza di 2 corrispondente salgono lungo una curva. "
                            "Sopra radice di 2 c'è un punto vuoto, ad altezza 2,67 circa.")


def due_quadrati():
    m, x0, y0 = 170, 40, 26
    q = m / R2
    d = m - q
    p = [rect(x0, y0, m, m, "f3"), rect(x0, y0 + d, q, q, "f1"), rect(x0 + d, y0, q, q, "f1"), rect(x0 + d, y0 + d, q - d, q - d, "f2"),
         rect(x0, y0, m, m, "outline")]
    p += [text(x0 + d + q / 2, y0 - 9, "n", "v"), text(x0 - 13, y0 + d + q / 2 + 5, "n", "v"), graffa_o(x0, x0 + m, y0 + m + 6), text(x0 + m / 2, y0 + m + 28, "m", "v")]
    return svg(250, y0 + m + 38, p, "Un quadrato di lato m con dentro due quadrati di lato n, in basso a sinistra e in alto a destra. "
                                    "Si sovrappongono in un quadrato centrale e lasciano scoperti due quadrati negli altri angoli.")


def rettangoli():
    u, x, yb, p = 72, 34, 118, []
    y = lambda v: (v + F(2) / v) / 2
    x1 = F(1)
    for k in range(3):
        b, a = (F(2) / x1, x1) if k == 0 else (x1, F(2) / x1)
        w, h = float(b) * u, float(a) * u
        p += [rect(x, yb - h, w, h, "f1"), text(x + w / 2, yb + 19, n(b)), text(x - 7, yb - h / 2 + 5, n(a), "", "end")]
        x += w + 52
        x1 = y(x1)
    return svg(round(x - 52 + 14), 146, p, "Tre rettangoli di area 2: lati 2 e 1; lati 3/2 e 4/3; lati 17/12 e 24/17, quasi un quadrato.")
