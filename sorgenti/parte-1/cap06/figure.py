"""Figure del Capitolo 6. Ogni funzione restituisce un <svg>; nel testo si richiama con <!--FIG:nome-->.

Colori fissi in tutto il capitolo: blu x² e le curve; giallo le strisce, i passi e le soluzioni;
verde dove il valore è positivo (e l'angolo aggiunto); rosso dove è negativo, ciò che manca, le soluzioni false.
"""
from math import cos, pi, sin, sqrt

from disegno import (MENO, Asse, Piano, _f, arco, circle, freccia, graffa_o, graffa_v, line, n, path, punta, rect, svg,
                     text)


def tess(x, y, w, h, cls, s="", t=""):
    return rect(x, y, w, h, cls) + (text(x + w / 2, y + h / 2 + 5, s, t) if s else "")


def tratto(ax, a, b, y=None):
    """Tratto giallo delle soluzioni sulla linea dei numeri, da a a b."""
    y = ax.y if y is None else y
    return line(ax.X(a), y, ax.X(b), y, "band")


def estremo(x, y, compreso):
    return circle(x, y, 4.5, "pieno2" if compreso else "vuoto2")


def con_segno(p, f, zeri, a=None, b=None):
    """Grafico di f, verde dove è positiva e rosso dove è negativa; zeri in ordine crescente."""
    a, b = p.x0 if a is None else a, p.x1 if b is None else b
    q, out = [a, *zeri, b], []
    for u, v in zip(q, q[1:]):
        if v > u:
            out.append(p.curva(f, u, v, "curve4" if f((u + v) / 2) > 0 else "curve3"))
    return "".join(out)


# ---------------------------------------------------------------- parte 1
def mosse():
    q, s, y0 = 76, 28, 30
    p = [punta("mo-1")]
    # 1: quadrato e rettangolo, tagliato in due
    x = 24
    p += [tess(x, y0, q, q, "f1", "x²", "t1"), tess(x + q, y0, s, q, "f2", "3x", "t2"), tess(x + q + s, y0, s, q, "f2", "3x", "t2")]
    p += [text(x + q / 2, y0 - 9, "x", "v"), text(x + q + s / 2, y0 - 9, "3"), text(x + q + 1.5 * s, y0 - 9, "3"), text(x - 11, y0 + q / 2 + 5, "x", "v")]
    p.append(text(x + q / 2 + s, y0 + q + s + 24, "area 16"))
    p.append(freccia(x + q + 2 * s + 8, y0 + q / 2, x + q + 2 * s + 32, y0 + q / 2, "mo-1"))
    # 2: una striscia sotto
    x += q + 2 * s + 54
    p += [tess(x, y0, q, q, "f1", "x²", "t1"), tess(x + q, y0, s, q, "f2", "3x", "t2"), tess(x, y0 + q, q, s, "f2", "3x", "t2"),
          tess(x + q, y0 + q, s, s, "hole", "?", "t3")]
    p += [text(x + q / 2, y0 - 9, "x", "v"), text(x + q + s / 2, y0 - 9, "3"), text(x - 11, y0 + q / 2 + 5, "x", "v"), text(x - 11, y0 + q + s / 2 + 5, "3")]
    p.append(text(x + (q + s) / 2, y0 + q + s + 24, "area 16"))
    p.append(freccia(x + q + s + 8, y0 + q / 2, x + q + s + 32, y0 + q / 2, "mo-1"))
    # 3: completo
    x += q + s + 54
    p += [tess(x, y0, q, q, "f1", "x²", "t1"), tess(x + q, y0, s, q, "f2", "3x", "t2"), tess(x, y0 + q, q, s, "f2", "3x", "t2"),
          tess(x + q, y0 + q, s, s, "f4", "9", "t4")]
    p += [text(x + q / 2, y0 - 9, "x", "v"), text(x + q + s / 2, y0 - 9, "3"), text(x - 11, y0 + q / 2 + 5, "x", "v"), text(x - 11, y0 + q + s / 2 + 5, "3")]
    p.append(text(x + (q + s) / 2, y0 + q + s + 24, "area 16 + 9 = 25"))
    return svg(x + q + s + 14, y0 + q + s + 34, p,
               "Tre disegni. Un quadrato x² con accanto due strisce 3x; lo stesso quadrato con una striscia a destra e una sotto, "
               "e un angolo vuoto; il quadrato completo di lato x+3, con l'angolo di area 9.")


def quadretti(x=2, m=3, u=28):
    x0, y0, L = 40, 28, x + m
    p = [rect(x0, y0, x * u, x * u, "f1"), rect(x0 + x * u, y0, m * u, x * u, "f2"), rect(x0, y0 + x * u, x * u, m * u, "f2"),
         rect(x0 + x * u, y0 + x * u, m * u, m * u, "f4")]
    p.append(path("".join(f"M{x0 + i * u} {y0}v{L * u}M{x0} {y0 + i * u}h{L * u}" for i in range(1, L)), "cells"))
    p += [text(x0 + x * u / 2, y0 - 9, x), text(x0 + (x + m / 2) * u, y0 - 9, m), text(x0 - 13, y0 + x * u / 2 + 5, x), text(x0 - 13, y0 + (x + m / 2) * u + 5, m),
          graffa_v(x0 + L * u + 8, y0, y0 + L * u), text(x0 + L * u + 26, y0 + L * u / 2 + 5, L)]
    return svg(x0 + L * u + 46, y0 + L * u + 12, p, "Quadrato di 5 per 5 quadretti: 4 blu, due strisce da 6 gialle, 9 verdi nell'angolo.")


def centro_passo(b=6, c=-16):
    d = sqrt(b * b - 4 * c)
    C, s = -b / 2, d / 2
    a = Asse(-10, 4, 24, 356, 74)
    p = [punta("cp-1"), a.disegna(1, [-10, -6, -4, -2, 0, 4])]
    for v, e in ((C - s, f"{MENO} 5"), (C + s, "+ 5")):
        p += [arco(a.X(C), a.X(v), a.y - 9, 84, "cp-1"), text(a.X((C + v) / 2), a.y - 58, e, "t2")]
    p += [circle(a.X(C), a.y, 4.5, "pt"), circle(a.X(C - s), a.y, 5.5, "pt2"), circle(a.X(C + s), a.y, 5.5, "pt2")]
    p += [text(a.X(C), a.y + 21, n(int(C))), text(a.X(C), a.y + 37, "centro", "small"),
          text(a.X(C - s), a.y + 21, n(int(C - s)), "t2"), text(a.X(C + s), a.y + 21, n(int(C + s)), "t2")]
    return svg(380, 118, p, "Linea dei numeri. Dal centro meno 3 un passo di 5 a sinistra porta a meno 8, un passo di 5 a destra porta a 2.")


def tre_casi():
    p, y = [punta("tc-1")], 40
    righe = [-16, 5, 9, 10]
    ax = Asse(-9, 3, 92, 344, 0)
    p.append(line(ax.X(-3), 22, ax.X(-3), y + 3 * 46 + 12, "guide"))
    p.append(text(ax.X(-3), 14, f"centro {MENO}3", "small"))
    for k, c in enumerate(righe):
        a = Asse(-9, 3, 92, 344, y + k * 46)
        D = 36 - 4 * c
        p += [a.disegna(1, tacca=3), text(8, a.y + 4, f"c = {n(c)}", "", "start"), text(368, a.y + 4, f"Δ = {n(D)}", "", "start")]
        if D > 0:
            s = sqrt(D) / 2
            for v in (-3 - s, -3 + s):
                p += [arco(a.X(-3), a.X(v), a.y - 6, 26 if s > 3 else 20, "tc-1"), circle(a.X(v), a.y, 5, "pt2"), text(a.X(v), a.y + 18, n(int(v)), "t2")]
        elif D == 0:
            p += [circle(a.X(-3), a.y, 5, "pt2"), text(a.X(-3) + 14, a.y + 18, n(-3), "t2")]
        else:
            p.append(text(a.X(-3) + 10, a.y + 18, "nessuna soluzione", "t3", "start"))
    return svg(440, y + 3 * 46 + 30, p, "Quattro linee dei numeri con lo stesso centro meno 3. Con c meno 16 le soluzioni sono meno 8 e 2, "
                                        "con c 5 sono meno 5 e meno 1, con c 9 solo meno 3, con c 10 nessuna.")


# ---------------------------------------------------------------- parte 2
def prodotto_massimo(m=6.5, d=1.5, u=21):
    a, e, y0 = m * u, d * u, 30
    x1, x2 = 40, 40 + m * u + 62
    h = a - e
    p = [punta("pm-1"), rect(x1, y0, a, h, "f1"), rect(x1, y0 + h, h, e, "f2"), tess(x1 + h, y0 + h, e, e, "hole", "d²", "t3")]
    p += [text(x1 + a / 2, y0 - 9, "6,5"), text(x1 - 14, y0 + h / 2 + 5, "5"), text(x1 - 18, y0 + h + e / 2 + 5, "1,5"),
          text(x1 + h / 2, y0 + a + 18, "5"), text(x1 + h + e / 2, y0 + a + 18, "1,5")]
    p.append(freccia(x1 + a + 12, y0 + h / 2, x2 - 12, y0 + h / 2, "pm-1"))
    p += [rect(x2, y0, a, h, "f1"), rect(x2 + a, y0, e, h, "f2"), text(x2 + a / 2, y0 - 9, "6,5"), text(x2 + a + e / 2, y0 - 9, "1,5"),
          text(x2 + a + e + 12, y0 + h / 2 + 5, "5"), graffa_o(x2, x2 + a + e, y0 + h + 6), text(x2 + (a + e) / 2, y0 + h + 28, "8")]
    return svg(x2 + a + e + 26, y0 + a + 28, p, "A sinistra un quadrato di lato 6,5 diviso in un rettangolo, una striscia e un angolo di lato 1,5. "
                                               "A destra il rettangolo 8 per 5 fatto con i primi due pezzi: l'angolo resta fuori.")


# ---------------------------------------------------------------- parte 3
def parabola_base():
    p = Piano(-3.2, 3.6, 0, 10, u=36, uy=20)
    f = lambda x: x * x
    q = [punta("pb-1"), p.griglia(1, 1), p.assi(tacche_x=(-3, -2, -1, 1, 2, 3), tacche_y=(1, 4, 9), mid="pb-2"), p.curva(f)]
    for k in range(3):
        q += [p.retta(k, f(k), k + 1, f(k), "guide"), freccia(p.X(k + 1), p.Y(f(k)), p.X(k + 1), p.Y(f(k + 1)) + 4, "pb-1"),
              text(p.X(k + 1) + 7, p.Y((f(k) + f(k + 1)) / 2) + 5, f"+{2 * k + 1}", "t2", "start")]
    q += [p.punto(k, f(k), cls="pt1") for k in range(-3, 4)]
    return svg(p.w, p.h, q, "Parabola y uguale x². Nei punti 0, 1, 2, 3 le altezze sono 0, 1, 4, 9; gli aumenti sono 1, 3, 5.")


def parabola_spostata():
    p = Piano(-2.5, 4.6, -1.6, 5, u=36)
    f, g = (lambda x: x * x), (lambda x: (x - 2) ** 2 - 1)
    q = [punta("ps-1"), p.griglia(), p.assi(tacche_x=(), tacche_y=(1, 2, 3, 4), mid="ps-2"), p.curva(f, cls="curve tratt"), p.retta(2, -1.4, 2, 4.8, "guide"),
         p.curva(g), freccia(p.X(0) + 5, p.Y(0) + 3, p.X(2) - 6, p.Y(-1) - 3, "ps-1"), p.punto(0, 0), p.punto(2, -1), p.punto(1, 0, cls="pt2"), p.punto(3, 0, cls="pt2")]
    q += [text(p.X(1) + 9, p.Y(0) - 8, "1", "t2", "start"), text(p.X(3) - 9, p.Y(0) - 8, "3", "t2", "end"), text(p.X(2) + 6, p.Y(0) - 8, "2", "small", "start"),
          text(p.X(2) + 9, p.Y(-1) + 14, "vertice", "small", "start")]
    return svg(p.w, p.h, q, "La parabola y=x² tratteggiata e la parabola y=(x−2)²−1, uguale ma con il vertice nel punto di coordinate 2 e meno 1. Incontra la retta orizzontale in 1 e in 3.")


def segno_sei():
    W, H, x0, y0 = 132, 92, 50, 28
    p = [text(x0 + (k + 0.5) * W, 16, t) for k, t in enumerate(("Δ &gt; 0", "Δ = 0", "Δ &lt; 0"))]
    for r, a in enumerate((1, -1)):
        yb = y0 + r * (H + 14)
        p.append(text(4, yb + H / 2 + 5, "a &gt; 0" if a > 0 else "a &lt; 0", "", "start"))
        for k, c in enumerate((-1, 0, 0.7)):
            cx = x0 + (k + 0.5) * W
            asse = yb + (62 if a > 0 else 30)
            X, Y = (lambda x, cx=cx: cx + 30 * x), (lambda y, asse=asse: asse - 24 * y)
            f = lambda x, a=a, c=c: a * (x * x + c)
            zeri = [-1, 1] if c < 0 else [0] if c == 0 else []
            p += [rect(cx - W / 2 + 4, yb, W - 8, H, "f0"), line(cx - W / 2 + 10, asse, cx + W / 2 - 10, asse, "axis")]
            m = sqrt((2.45 if a > 0 else 2.45) - c) if c < 0 else sqrt(2.45 - c)
            q = [-m, *zeri, m]
            for u, v in zip(q, q[1:]):
                pts = [u + (v - u) * i / 40 for i in range(41)]
                p.append(path("M" + "L".join(f"{_f(X(t))} {_f(Y(f(t)))}" for t in pts), "curve4" if f((u + v) / 2) > 0 else "curve3"))
            p += [circle(X(z), asse, 4, "pt2") for z in zeri]
            s = {1: ("+", "t4"), -1: (MENO, "t3")}
            for x in (-1.78, 1.78):
                p.append(text(X(x), asse + (-8 if a > 0 else 17), *s[a]))
            if c < 0:
                p.append(text(X(0), asse + (17 if a > 0 else -8), *s[-a]))
    return svg(x0 + 3 * W + 4, y0 + 2 * H + 20, p, "Sei parabole. Con a positivo e due radici il segno è più, meno, più; con una o nessuna radice è sempre più. "
                                                   "Con a negativo i segni sono opposti.")


def _banda(p, a, b):
    return p.retta(a, 0, b, 0, "band")


def disequazione():
    p = Piano(-4, 6, -10, 9, u=34, uy=12)
    f = lambda x: x * x - 2 * x - 8
    q = [p.griglia(1, 2), p.assi(mid="dq-2"), con_segno(p, f, [-2, 4]), _banda(p, -4, -2), _banda(p, 4, 6)]
    q += [estremo(p.X(-2), p.Y(0), False), estremo(p.X(4), p.Y(0), False), text(p.X(-2) - 12, p.Y(0) + 18, n(-2), "t2"), text(p.X(4) + 11, p.Y(0) + 18, "4", "t2")]
    q += [text(p.X(-3.35), p.Y(2), "+", "big"), text(p.X(5.35), p.Y(2), "+", "big"), text(p.X(1), p.Y(-4.8), MENO, "big"),
          line(p.X(1), p.Y(0) - 4, p.X(1), p.Y(0) + 4), text(p.X(1), p.Y(0) + 17, "1", "small")]
    return svg(p.w, p.h, q, "Parabola y=x²−2x−8: sopra la retta orizzontale a sinistra di meno 2 e a destra di 4, sotto in mezzo.")


def schema_segni():
    u, x0, a, b = 34, 92, -4, 6
    X = lambda v: x0 + (v - a) * u
    cambi = [-2, -1, 2, 4]
    N, D = (lambda x: x * x - 3 * x - 4), (lambda x: x * x - 4)
    righe = [("numeratore", N, (-1, 4)), ("denominatore", D, (-2, 2)), ("quoziente", lambda x: N(x) / D(x), ())]
    p, y = [text(X(v), 16, n(v)) for v in cambi], 26
    q = [a, *cambi, b]
    for nome, f, _ in righe:
        p.append(text(x0 - 8, y + 18, nome, "small", "end"))
        for s, t in zip(q, q[1:]):
            pos = f((s + t) / 2) > 0
            p.append(tess(X(s), y, X(t) - X(s), 26, "f4" if pos else "f3", "+" if pos else MENO, "t4" if pos else "t3"))
        y += 32
    p += [line(X(v), 22, X(v), y + 8, "guide") for v in cambi]
    y += 12
    p += [line(X(a), y, X(b) + 6, y, "axis"), text(x0 - 8, y + 4, "soluzioni", "small", "end")]
    for s, t in ((-2, -1), (2, 4)):
        p += [line(X(s), y, X(t), y, "band"), estremo(X(s), y, False), estremo(X(t), y, True)]
    return svg(X(b) + 14, y + 12, p, "Schema dei segni tra meno 2, meno 1, 2 e 4. Numeratore: più, più, meno, meno, più. Denominatore: più, meno, meno, più, più. "
                                     "Quoziente: più, meno, più, meno, più.")


def sistema():
    p, x0, x1 = [], 92, 432
    righe = [("prima", [(-2, 4, 0, 0)]), ("seconda", [(None, -1, 0, 1), (1, None, 1, 0)]), ("insieme", [(-2, -1, 0, 1), (1, 4, 1, 0)])]
    A = Asse(-4, 6, x0, x1, 0)
    p += [line(A.X(v), 14, A.X(v), 112, "guide") for v in (-2, -1, 1, 4)]
    for k, (nome, tr) in enumerate(righe):
        a = Asse(-4, 6, x0, x1, 24 + 44 * k)
        p += [a.disegna(1, (-2, -1, 1, 4) if k == 2 else (), tacca=3), text(x0 - 22, a.y + 4, nome, "small" if k < 2 else "", "end")]
        for s, t, cs, ct in tr:
            p.append(line(a.X(s) if s is not None else x0 - 12, a.y, a.X(t) if t is not None else x1 + 12, a.y, "band"))
        for s, t, cs, ct in tr:
            p += [estremo(a.X(v), a.y, c) for v, c in ((s, cs), (t, ct)) if v is not None]
    return svg(454, 142, p, "Tre linee dei numeri. Prima: tra meno 2 e 4, esclusi. Seconda: fino a meno 1 e da 1 in poi, compresi. Insieme: da meno 2 escluso a meno 1, e da 1 a 4 escluso.")


# ---------------------------------------------------------------- parte 4
def molteplicita():
    p = Piano(-2.8, 3.8, -18, 13, u=52, uy=7)
    f = lambda x: (x + 2) * (x - 1) ** 2 * (x - 3)
    q = [p.assi(tacche_x=(), mid="ml-2"), con_segno(p, f, [-2, 1, 3])]
    q += [circle(p.X(v), p.Y(0), 4.5, "pt2") for v in (-2, 1, 3)]
    q += [text(p.X(-2) - 13, p.Y(0) + 18, n(-2), "t2"), text(p.X(1), p.Y(0) - 11, "1", "t2"), text(p.X(3) + 11, p.Y(0) + 18, "3", "t2")]
    q += [text(p.X(-2) + 11, p.Y(0) - 10, "cambia", "small", "start"), text(p.X(1), p.Y(0) - 27, "non cambia", "small"), text(p.X(3) - 10, p.Y(0) - 10, "cambia", "small", "end")]
    q += [text(p.X(-2.6), p.Y(4), "+", "big"), text(p.X(-1), p.Y(-7), MENO, "big"), text(p.X(2.15), p.Y(-9.5), MENO, "big"), text(p.X(3.62), p.Y(4), "+", "big")]
    return svg(p.w, p.h, q, "Grafico di un polinomio di grado 4: positivo a sinistra di meno 2, negativo tra meno 2 e 3, dove tocca lo zero in 1, positivo a destra di 3.")


# ---------------------------------------------------------------- parte 5
def _radice(mid, y0):
    p = Piano(-7, 5, y0, 5, u=31)
    f = lambda x: sqrt(x + 6)
    q = [p.griglia(), p.assi(mid=mid), p.curva(f, -6, 5, passi=600)]
    return p, q, f


def gemella():
    p, q, f = _radice("gm-2", -2)
    q += [p.retta(-2, -2, 5, 5, "segno"), p.retta(2, -2, -5, 5, "segno tratt")]
    q += [p.retta(3, 0, 3, 3, "guide"), p.retta(-2, 0, -2, 2, "guide"), p.punto(3, 3, cls="pt2"), p.punto(-2, 2, cls="pt3")]
    q += [text(p.X(3), p.Y(0) + 17, "3", "t2"), text(p.X(-2) - 3, p.Y(0) + 17, n(-2), "t3"), text(p.X(-6), p.Y(0) + 17, n(-6), "small"),
          text(p.X(4.6) + 2, p.Y(4) + 6, "y = x", "", "start"), text(p.X(-4.4), p.Y(4.4) + 4, f"y = {MENO}x", "", "start"), text(p.X(-5.6), p.Y(1.7), "y = √(x + 6)", "t1", "end") if False else text(p.X(-6.8), p.Y(2.1), "y = √(x + 6)", "t1", "start")]
    return svg(p.w + 22, p.h, q, "Curva y=√(x+6) e due rette, y=x e y=−x. La prima retta incontra la curva in 3, la seconda in meno 2.")


def radice_sopra():
    p, q, f = _radice("rs-2", -3)
    q += [p.retta(-3, -3, 5, 5, "segno"), p.retta(3, 0, 3, 3, "guide"), _banda(p, -6, 3), estremo(p.X(-6), p.Y(0), True), estremo(p.X(3), p.Y(0), False), p.punto(3, 3)]
    q += [text(p.X(3), p.Y(0) + 19, "3", "t2"), text(p.X(-6), p.Y(0) + 19, n(-6), "t2"), text(p.X(4.6) + 2, p.Y(4) + 6, "y = x", "", "start"),
          text(p.X(-6.8), p.Y(2.1), "y = √(x + 6)", "t1", "start")]
    return svg(p.w + 22, p.h, q, "La curva y=√(x+6) sta sopra la retta y=x per x da meno 6 a 3.")


# ---------------------------------------------------------------- parte 6
def distanza():
    p, x0, x1 = [punta("ds-1")], 104, 420
    for k, (e, tr) in enumerate((("= 3", None), ("&lt; 3", [(2, 8)]), ("&gt; 3", [(None, 2), (8, None)]))):
        a = Asse(0, 10, x0, x1, 40 + 50 * k)
        p += [a.disegna(1, tacca=3), text(6, a.y + 5, f"|x {MENO} 5| {e}", "", "start")]
        if tr is None:
            p += [freccia(a.X(5), a.y - 12, a.X(v) + (6 if v < 5 else -6), a.y - 12, "ds-1") for v in (2, 8)]
            p += [text(a.X(v), a.y - 18, "3", "t2") for v in (3.5, 6.5)]
            p += [estremo(a.X(v), a.y, True) for v in (2, 8)]
        else:
            p += [line(x0 - 12 if s is None else a.X(s), a.y, x1 + 12 if t is None else a.X(t), a.y, "band") for s, t in tr]
            p += [estremo(a.X(v), a.y, False) for v in (2, 8)]
        p += [circle(a.X(5), a.y, 4, "pt"), text(a.X(5), a.y + 19, "5")] + [text(a.X(v), a.y + 19, v, "t2") for v in (2, 8)]
    return svg(440, 170, p, "Tre linee dei numeri con centro 5: i due punti 2 e 8, il tratto tra 2 e 8, i due tratti esterni.")


def ribaltata():
    p = Piano(-4.2, 4.9, -5, 14, u=36, uy=14)
    f, g = (lambda x: abs(x * x - 4)), (lambda x: x * x - 4)
    q = [p.griglia(1, 2), p.assi(mid="rb-2"), p.curva(g, -2, 2, "curve tratt"), p.curva(f, passi=400), p.retta(-1.6, -4.8, 4.6, 13.8, "segno")]
    q += [p.retta(1, 0, 1, 3, "guide"), p.retta(4, 0, 4, 12, "guide"), p.punto(1, 3, cls="pt2"), p.punto(4, 12, cls="pt2"), p.punto(-1, -3, cls="pt3")]
    q += [text(p.X(1), p.Y(0) + 17, "1", "t2"), text(p.X(4), p.Y(0) + 17, "4", "t2"), text(p.X(-1) - 3, p.Y(0) - 7, n(-1), "t3"), p.retta(-1, 0, -1, -3, "guide"),
          text(p.X(-2), p.Y(0) + 17, n(-2), "small"), text(p.X(2) + 4, p.Y(0) + 17, "2", "small"), text(p.X(2.45), p.Y(9), "y = 3x", "", "end"),
          text(p.X(-3.05), p.Y(10), "y = |x² − 4|", "t1", "start")]
    return svg(p.w, p.h, q, "Grafico di y uguale valore assoluto di x²−4, con la gobba tra meno 2 e 2 rivolta in alto, e la retta y=3x che lo incontra in 1 e in 4.")


def due_distanze():
    p = []
    for k, x in enumerate((3, 5)):
        a = Asse(0, 6, 40, 400, 58 + 84 * k)
        p += [a.disegna(1, (0, 1, 2, 3, 4, 5, 6))]
        for j, (c, cls) in enumerate(((1, "arc1"), (4, "arc3"))):
            y = a.y - 16 - 16 * j
            s, t = sorted((a.X(c), a.X(x)))
            tc = "t1" if j == 0 else "t3"
            p += [line(s, y, t, y, cls), line(s, y - 4, s, y + 4, cls), line(t, y - 4, t, y + 4, cls), text((s + t) / 2, y - 4, abs(x - c), tc)]
        p += [circle(a.X(1), a.y, 4.5, "pt1"), circle(a.X(4), a.y, 4.5, "pt3"), circle(a.X(x), a.y, 5.5, "pt2")]
        p.append(text(430, a.y - 18, f"{abs(x - 1)} + {abs(x - 4)} = {abs(x - 1) + abs(x - 4)}", "", "start"))
    return svg(500, 170, p, "Due linee dei numeri con i punti 1 e 4. Da 3 le distanze sono 2 e 1, somma 3. Da 5 sono 4 e 1, somma 5.")


def passi():
    p = [punta("pa-1", "arrowhead1"), punta("pa-2")]
    for k, (b, e) in enumerate(((3, "|5 + 3| = 8"), (-3, f"|5 {MENO} 3| = 2"))):
        a = Asse(0, 8, 24, 300, 66 + 76 * k)
        p.append(a.disegna(1, (0, 2, 5, 8) if k else (0, 5, 8)))
        p += [arco(a.X(0), a.X(5), a.y - 7, 52, "pa-1", "arc1"), arco(a.X(5), a.X(5 + b), a.y - (7 if k == 0 else 7), 40 if k == 0 else 26, "pa-2")]
        p += [text(a.X(2.5) if k == 0 else a.X(1.6), a.y - 38, "5", "t1"), text(a.X(5 + b / 2), a.y - (32 if k == 0 else 7) + (0 if k == 0 else -18 + 14), "3" if k == 0 else f"{MENO}3", "t2")]
        p += [circle(a.X(0), a.y), circle(a.X(5 + b), a.y, 5, "pt2"), text(336, a.y - 6, e, "", "start"), text(336, a.y + 12, "|5| + |3| = 8" if k == 0 else f"|5| + |{MENO}3| = 8", "small", "start")]
    return svg(440, 172, p, "Due linee dei numeri. Da 0 un passo di 5 e poi uno di 3 nello stesso verso arrivano a 8; un passo di 5 e poi uno di 3 all'indietro arrivano a 2.")


# ---------------------------------------------------------------- parte 7
def retta_circonferenza():
    p = Piano(-6, 6, -6, 6, u=22)
    q = [p.griglia(), p.assi(tacche_x=(5,), mid="rc-2"), p.parametrica(lambda t: 5 * cos(t), lambda t: 5 * sin(t), 0, 2 * pi), p.retta(-6, -5, 5, 6, "segno")]
    q += [p.punto(3, 4, "(3, 4)", 8, 4, "pt2", "t2"), p.punto(-4, -3, f"({MENO}4, {MENO}3)", 10, 6, "pt2", "t2")]
    return svg(p.w, p.h, q, "Circonferenza di centro l'origine e raggio 5, e la retta y=x+1: si incontrano nei punti (3, 4) e (−4, −3).")


def aurea(u=172):
    f, x0, y0 = (1 + sqrt(5)) / 2, 34, 30
    p = [rect(x0, y0, u, u, "f1"), rect(x0 + u, y0, (f - 1) * u, u, "f2")]
    # quadrati successivi: in alto a destra, poi in basso
    a = f - 1
    x, y, w, h = x0 + u, y0, a * u, u
    p.append(line(x, y + w, x + w, y + w, "segno"))
    y, h = y + w, h - w
    p.append(line(x + w - h, y, x + w - h, y + h, "segno"))
    w2 = w - h
    p.append(line(x, y + h - w2, x + w2, y + h - w2, "segno"))
    p += [text(x0 + u / 2, y0 - 9, "1"), text(x0 + u + a * u / 2, y0 - 9, f"x {MENO} 1", "t2"), text(x0 - 14, y0 + u / 2 + 5, "1"), text(x0 + u / 2, y0 + u / 2 + 5, "quadrato", "t1"),
          graffa_o(x0, x0 + f * u, y0 + u + 6), text(x0 + f * u / 2, y0 + u + 28, "x", "v")]
    return svg(x0 + f * u + 12, y0 + u + 36, p, "Rettangolo aureo diviso in un quadrato e in un rettangolo più piccolo della stessa forma, a sua volta diviso nello stesso modo.")
