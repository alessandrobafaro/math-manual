"""Figure del Capitolo 9. Ogni funzione restituisce un <svg>; nel testo si richiama con <!--FIG:nome-->.

Colori fissi: coniche blu (curve, f1), fuochi e direttrici rosso (pt3, curve3), distanze giallo (curve2),
rette secanti, tangenti e asintoti verde (curve4).
"""
from math import atan, atan2, cos, cosh, degrees, hypot, pi, radians, sin, sinh, sqrt, tan

from disegno import (MENO, Piano, _f, angolo_retto, arco_angolo, circle, freccia, graffa_o, graffa_v, line, path, punta,
                     rect, svg, text)


def cerchio_p(p, h, k, r, cls="curve"):
    return p.parametrica(lambda t: h + r * cos(t), lambda t: k + r * sin(t), 0, 2 * pi, cls)


def ell(p, h, k, a, b, cls="curve"):
    return p.parametrica(lambda t: h + a * cos(t), lambda t: k + b * sin(t), 0, 2 * pi, cls)


def ramo(p, h, k, a, b, lato, ymax, cls="curve"):
    """Ramo di (x-h)²/a² - (y-k)²/b² = 1; lato = 1 destro, -1 sinistro; per |y - k| fino a ymax."""
    from math import asinh
    T = asinh(ymax / b)
    return p.parametrica(lambda t: h + lato * a * cosh(t), lambda t: k + b * sinh(t), -T, T, cls)


def poli(punti, cls):
    return path("M" + "L".join(f"{_f(x)} {_f(y)}" for x, y in punti) + "Z", cls)


def spezzata(punti, cls):
    return path("M" + "L".join(f"{_f(x)} {_f(y)}" for x, y in punti), cls)


# ---------------------------------------------------------------- nello spazio

def vista(ox, oy, s, giro, alto):
    """Proiezione dall'alto: giro attorno alla verticale e altezza dell'occhio in gradi."""
    f, e = radians(giro), radians(alto)

    def P(x, y, z):
        a, b = x * cos(f) - y * sin(f), x * sin(f) + y * cos(f)
        return ox + s * a, oy - s * (z * cos(e) - b * sin(e))
    return P


def _contorno(P, t, H, alto, giro):
    """I due punti del bordo (a quota H, raggio t|H|) su cui passa il profilo del cono."""
    s = t * tan(radians(alto)) * (1 if H > 0 else -1)
    a = atan2(s, sqrt(1 - s * s))
    f = radians(giro)
    return [P(t * abs(H) * cos(q - f), t * abs(H) * sin(q - f), H) for q in (a, pi - a)]


def cono():
    t, H, giro, alto, S = 0.6, 1.2, -48, 20, 72
    W, K = 215, 238
    pezzi = []
    nomi = [("circonferenza", "piano perpendicolare all'asse"), ("ellisse", "meno ripido delle generatrici"),
            ("parabola", "ripido quanto le generatrici"), ("iperbole", "più ripido delle generatrici")]
    for i, (nome, sotto) in enumerate(nomi):
        ox, oy = W * (i % 2) + W / 2, K * (i // 2) + 102
        P = vista(ox, oy, S, giro, alto)
        bordo = lambda z: [P(t * abs(z) * cos(2 * pi * k / 90), t * abs(z) * sin(2 * pi * k / 90), z) for k in range(91)]
        V = P(0, 0, 0)
        for h in (-H, H):
            pezzi.append(poli(bordo(h), "f0 vela"))
            a, b = _contorno(P, t, h, alto, giro)
            pezzi.append(spezzata([a, V, b], "f0 vela"))
        if nome == "circonferenza":
            pezzi.append(poli(bordo(-0.8), "f1 vela") + poli(bordo(-0.8), "curve"))
        elif nome in ("ellisse", "parabola"):
            m, z0 = (0.6, -0.72) if nome == "ellisse" else (1 / t, -0.62)
            q = []
            for k in range(-180, 181):
                c = 1 + m * t * cos(radians(k))
                if c > 1e-9 and z0 / c >= -H - 1e-9:
                    z = z0 / c
                    q.append(P(-t * z * cos(radians(k)), -t * z * sin(radians(k)), z))
            pezzi.append(poli(q, "f1 vela") + (poli if nome == "ellisse" else spezzata)(q, "curve"))
        else:
            x0 = -0.26
            T = sqrt((t * H) ** 2 - x0**2)
            for s in (-1, 1):
                q = [P(x0, T * k / 60, s * hypot(x0, T * k / 60) / t) for k in range(-60, 61)]
                pezzi.append(poli(q, "f1 vela") + spezzata(q, "curve"))
        pezzi += [text(ox, oy + 114, nome, "t1"), text(ox, oy + 129, sotto, "small")]
    return svg(2 * W, 2 * K + 4, pezzi, "Un doppio cono tagliato da quattro piani sempre più ripidi: circonferenza, ellisse, parabola, iperbole in due pezzi.")


def dandelin():
    t, m, giro, alto = 0.6, 0.6, -30, 17
    th = atan(t)
    D, H, S = 1.0, 2.62, 94
    r = D * sin(th)
    z0 = -D - r * sqrt(1 + m * m)
    zc, rc = -D * cos(th) ** 2, D * cos(th) * sin(th)
    F = (r * m / sqrt(1 + m * m), 0, -D - r / sqrt(1 + m * m))
    assert abs(F[2] - (z0 + m * F[0])) < 1e-9
    xd = (zc - z0) / m
    P = vista(202, 20, S, giro, alto)
    a = radians(78)
    zp = z0 / (1 + m * t * cos(a))
    Pp = (-t * zp * cos(a), -t * zp * sin(a), zp)
    A = (rc * cos(a), rc * sin(a), zc)
    Hp = (xd, Pp[1], zc)
    d = lambda u, v: sqrt(sum((i - j) ** 2 for i, j in zip(u, v)))
    assert abs(d(Pp, F) - d(Pp, A)) < 1e-9 and abs(d(Pp, F) / d(Pp, Hp) - sqrt(1 + t * t) * m / sqrt(1 + m * m)) < 1e-9
    p, y1 = [], 1.2
    x1 = -1.5
    p.append(poli([P(x1, -y1, z0 + m * x1), P(xd, -y1, zc), P(xd, y1, zc), P(x1, y1, z0 + m * x1)], "f0 vela"))
    p.append(spezzata([P(xd, -y1, zc), P(-0.75, -y1, zc), P(-0.75, y1, zc), P(xd, y1, zc)], "guide"))
    giro_c = lambda R, z: [P(R * cos(2 * pi * k / 90), R * sin(2 * pi * k / 90), z) for k in range(91)]
    c1, c2 = _contorno(P, t, -H, alto, giro)
    V = P(0, 0, 0)
    p.append(spezzata([c1, V, c2], "f0 vela") + poli(giro_c(t * H, -H), "f0 vela"))
    C = P(0, 0, -D)
    p.append(f'<circle class="f4 vela" cx="{_f(C[0])}" cy="{_f(C[1])}" r="{_f(r * S)}"/>')
    p.append(spezzata(giro_c(rc, zc), "curve4 sottile tratt"))
    sez = []
    for k in range(0, 361, 3):
        c = 1 + m * t * cos(radians(k))
        z = z0 / c
        sez.append(P(-t * z * cos(radians(k)), -t * z * sin(radians(k)), z))
    p.append(poli(sez, "f1 vela") + poli(sez, "curve"))
    p.append(spezzata([P(xd, -y1, zc), P(xd, y1, zc)], "curve3"))
    p.append(spezzata([V, P(-t * -2.6 * cos(a), -t * -2.6 * sin(a), -2.6)], "tick"))
    for q in (F, A, Hp):
        p.append(spezzata([P(*Pp), P(*q)], "curve2"))
    for q, nome, dx, dy, cls, ct, an in ((Pp, "P", -9, 14, "pt1", "", "end"), (F, "F", -9, 2, "pt3", "t3", "end"), (A, "A", -8, -3, "pt2", "", "end"), (Hp, "H", 9, 5, "pt2", "", "start")):
        X, Y = P(*q)
        p.append(circle(X, Y, 4, cls) + text(X + dx, Y + dy, nome, ct, an))
    X, Y = P(xd, -y1, zc)
    p.append(text(X + 8, Y + 2, "d", "t3", "start"))
    X, Y = P(x1, -y1, z0 + m * x1)
    p.append(text(X + 2, Y + 66, "piano di taglio", "small", "start"))
    return svg(412, 318, p, "Un cono con il vertice in alto, una sfera che lo tocca lungo un parallelo e tocca il piano di taglio nel punto F. "
                            "Dal punto P della sezione partono PF, PA lungo la generatrice e PH fino alla retta d.")


# ---------------------------------------------------------------- luoghi e circonferenza

def doppia_distanza():
    p = Piano(-1, 7, -3, 3, u=42)
    x, y = 5, sqrt(3)
    s = [p.griglia(), p.assi(tacche_x=((2, ""), (6, "")), mid="c9a"), p.scritta(2, 0, "2", "small", dx=-8, dy=17), p.scritta(6, 0, "6", "small", dx=8, dy=17), cerchio_p(p, 4, 0, 2), p.retta(0, 0, x, y, "curve2"), p.retta(3, 0, x, y, "curve2"),
         p.punto(x, y, "P", 7, -7, "pt1"), p.punto(0, 0, "O", -8, 18, "pt3", "t3", "end"), p.punto(3, 0, "A", -2, 18, "pt3", "t3", "middle"),
         p.punto(4, 0, "centro", 2, 18, "pt", "small", "middle"), p.scritta(1.3, 0.45, "5,3", "t2", dx=-4, dy=-9), p.scritta(4, 0.87, "2,65", "t2", "start", dx=6, dy=8)]
    return svg(p.w, p.h, s, "Circonferenza di centro (4, 0) e raggio 2. Un suo punto P dista circa 5,3 da O e 2,65 da A(3, 0).")


def _tacche(p, sx, dx, y=17):
    """Due valori sull'asse x, scritti fuori dalla curva che passa lì."""
    return p.scritta(sx, 0, f"{MENO if sx < 0 else ''}{abs(sx)}", "small", dx=-10, dy=y) + p.scritta(dx, 0, str(dx), "small", dx=10, dy=y)


def _base(u=26, mid="c9b"):
    p = Piano(-4, 8, -5, 7, u=u)
    return p, [p.griglia(), p.assi(mid=mid), _tacche(p, -3, 7), cerchio_p(p, 2, 1, 5)]


def cerchio():
    p, s = _base(mid="c9b")
    s += [p.poligono([(2, 1), (6, 1), (6, 4)], "f2 vela"), p.retta(2, 1, 6, 1, "curve2"), p.retta(6, 1, 6, 4, "curve2"), p.retta(2, 1, 6, 4, "curve2"),
          p.punto(2, 1, "C(2, 1)", -8, 16, "pt", "", "end"), p.punto(6, 4, "P(x, y)", 7, -7, "pt1"),
          p.scritta(4, 1, "|x − 2|", "t2", dy=17), p.scritta(6, 1.7, "|y − 1|", "t2", "end", dx=-5, dy=0), p.scritta(4, 2.5, "5", "t2", "end", dx=-5, dy=-4)]
    return svg(p.w, p.h, s, "Circonferenza di centro (2, 1) e raggio 5, con il triangolo rettangolo di cateti |x − 2| e |y − 1| e ipotenusa 5.")


def secante():
    p, s = _base(mid="c9c")
    g = degrees(atan2(-2, 1))
    s += [p.retta(-4, .5, 8, 6.5, "curve4"), p.retta(2, 1, 1, 3, "curve2"), p.retta(2, 1, 5, 5, "curve2"), angolo_retto(p.X(1), p.Y(3), g),
          p.punto(2, 1, "C", 8, 12), p.punto(1, 3, "H", -3, -10, "pt", "", "end"), p.punto(-3, 1, "A", -6, -9, "pt1", "", "end"), p.punto(5, 5, "B", 1, -11, "pt1"),
          p.scritta(1.5, 2, "d", "t2", "end", dx=-7, dy=6), p.scritta(3.5, 3, "r = 5", "t2", "start", dx=7, dy=8)]
    return svg(p.w, p.h, s, "La retta x − 2y + 5 = 0 taglia la circonferenza in A(−3, 1) e B(5, 5). H è il punto medio della corda, CH la distanza d dal centro.")


def tangenti():
    p = Piano(-4, 11, -5, 7, u=25)
    s = [p.griglia(), p.assi(mid="c9d"), _tacche(p, -3, 7), cerchio_p(p, 2, 1, 5), p.retta(2, 1, 9, 2, "guide"),
         p.retta(7 / 3, 7, 11, .5, "curve4"), p.retta(3.75, -5, 11, 14 / 3, "curve4"), p.retta(2, 1, 5, 5, "curve2"), p.retta(2, 1, 6, -2, "curve2"),
         angolo_retto(p.X(5), p.Y(5), degrees(atan2(-4, -3))), angolo_retto(p.X(6), p.Y(-2), degrees(atan2(4, 3)) - 0),
         p.punto(2, 1, "C", -8, 5, "pt", "", "end"), p.punto(5, 5, "T", 4, -9, "pt1"), p.punto(6, -2, "S", 8, 12, "pt1"), p.punto(9, 2, "E(9, 2)", 15, 5)]
    return svg(p.w, p.h, s, "Dal punto E(9, 2) le due tangenti toccano la circonferenza in T(5, 5) e S(6, −2), perpendicolari ai raggi.")


def due_cerchi():
    p = Piano(-6, 10, -6, 7, u=23)
    s = [p.griglia(), p.assi(mid="c9e"), p.scritta(-5, 0, "−5", "small", dx=-10, dy=17), cerchio_p(p, 0, 0, 5), cerchio_p(p, 6, 3, sqrt(10)), p.retta(0, 0, 6, 3, "guide"),
         p.retta(1.5, 7, 8, -6, "curve4"), angolo_retto(p.X(4), p.Y(2), degrees(atan2(1, 2))), p.punto(0, 0), p.punto(6, 3), p.punto(3, 4, "(3, 4)", 10, -8, "pt1"),
         p.punto(5, 0, "(5, 0)", 15, 20, "pt1"), p.scritta(7.3, -4.6, "2x + y = 10", "t4", "start", dx=6)]
    return svg(p.w, p.h, s, "Due circonferenze che si tagliano in (3, 4) e (5, 0), con la retta 2x + y = 10 per i due punti, perpendicolare alla retta dei centri.")


# ---------------------------------------------------------------- parabola

def parabola_def():
    p = Piano(-5, 5, -2, 6, u=36)
    f = lambda x: x * x / 4
    s = [p.assi(tacche_x=(), mid="c9f"), p.retta(-5, -1, 5, -1, "curve3 tratt"), p.curva(f)]
    for x in (-3, 2, 4):
        s += [p.retta(x, f(x), 0, 1, "curve2"), p.retta(x, f(x), x, -1, "curve2"), angolo_retto(p.X(x), p.Y(-1), 90 if x < 0 else 0), p.punto(x, f(x), cls="pt1")]
    s += [p.punto(0, 1, "F", 8, 18, "pt3", "t3"), p.scritta(4, 4, "P", "", "start", dx=9, dy=5), p.scritta(4, -1, "H", dy=18), p.scritta(-4.6, -1, "d", "t3", dy=18),
          p.scritta(2, 2.5, "5", "t2", dx=-4, dy=-8), p.scritta(4, 1.5, "5", "t2", "start", dx=7)]
    return svg(p.w, p.h, s, "Parabola con fuoco F(0, 1) e direttrice y = −1. Da tre punti della curva, due tratti uguali: uno al fuoco, uno alla direttrice.")


def parabola_gen():
    p = Piano(-1, 9.5, -4, 4, u=36)
    f = lambda x: x * x / 4 - 2 * x + 2
    s = [p.griglia(), p.assi(tacche_x=(8,), tacche_y=(2,), mid="c9g"), p.scritta(4, 0, "4", "small", dx=9, dy=15), p.retta(-1, -3, 9.5, -3, "curve3 tratt"), p.retta(4, -4, 4, 4, "guide"), p.curva(f),
         p.retta(0, 2, 8, 2, "curve2 sottile"), p.retta(8, 0, 8, 2, "guide"), p.punto(0, 2, cls="pt1"), p.punto(8, 2, cls="pt1"), p.punto(4, -2, "V", 8, 14, "pt1"), p.punto(4, -1, "F", 8, -3, "pt3", "t3"),
         p.scritta(8.9, -3, "d", "t3", dy=17), p.scritta(4, 3.6, "asse", "small", "start", dx=6), p.scritta(2, 2, "4", "t2", dy=-7), p.scritta(6, 2, "4", "t2", dy=-7)]
    return svg(p.w, p.h, s, "Parabola con vertice (4, −2), fuoco (4, −1), direttrice y = −3. I punti (0, 2) e (8, 2) sono a distanza 4 dall'asse x = 4.")


def parabola_oriz():
    p = Piano(-3, 5, -3, 5, u=38)
    s = [p.griglia(), p.assi(tacche_x=(2, 4), tacche_y=(2, 4), mid="c9h"), p.retta(-3, -3, 5, 5, "guide"), p.retta(2, 4, 4, 2, "guide"),
         p.curva(lambda x: x * x, cls="curve tratt"), p.parametrica(lambda t: t * t, lambda t: t, -sqrt(5), 0, "curve"), p.parametrica(lambda t: t * t, lambda t: t, 0, sqrt(5), "curve"),
         p.punto(2, 4, "(2, 4)", 8, -4, "pt1"), p.punto(4, 2, "(4, 2)", 2, 18, "pt1"), p.scritta(-1.8, 2.6, "y = x²", "t1", "end", dx=-8), p.scritta(2.6, -2.5, "x = y²", "t1"),
         p.scritta(-2.1, -2.1, "y = x", "small", "start", dx=10, dy=6), p.scritta(1.2, 1.1, "y = √x", "t1", "start", dx=14, dy=14)]
    return svg(p.w, p.h, s, "La parabola y = x², tratteggiata, e la sua riflessa x = y² rispetto alla retta y = x. Il punto (2, 4) va in (4, 2).")


def rette_parabola():
    p = Piano(-1, 11, -4, 5, u=32)
    f = lambda x: x * x / 4 - 2 * x + 2
    s = [p.griglia(), p.assi(tacche_x=(4, (6, ""), 8), mid="c9i"), p.scritta(6, 0, "6", "small", dx=-7, dy=-7), p.curva(f)]
    for q, a, cls in ((-6, 2, "curve4"), (-7, 3, "curve4"), (-9, 5, "curve4 tratt")):
        s += [p.retta(a, a + q, 9.6, 9.6 + q, cls), p.scritta(9.6, 9.6 + q, f"q = {MENO}{-q}", "t4", "start", dx=5, dy=3)]
    s += [p.punto(4, -2, cls="pt1"), p.punto(8, 2, cls="pt1"), p.punto(6, -1, cls="pt1")]
    return svg(p.w, p.h, s, "La parabola y = x²/4 − 2x + 2 e tre rette di pendenza 1: y = x − 6 la taglia in due punti, y = x − 7 la tocca per x = 6, y = x − 9 non la incontra.")


def antenna():
    p = Piano(-4.6, 4.6, -0.6, 7, u=38, margine=14)
    f = lambda x: x * x / 4
    s = [punta("c9j", "arrowhead"), p.retta(0, -0.6, 0, 7, "guide"), p.curva(f, -4.4, 4.4, "curve")]
    for x in (-3.8, -2.6, -1.3, 1.3, 2.6, 3.8):
        s += [line(p.X(x), p.Y(7), p.X(x), p.Y(f(x)), "arc"), freccia(p.X(x), p.Y(6.9), p.X(x), p.Y(5.4), "c9j"),
              line(p.X(x), p.Y(f(x)), p.X(0), p.Y(1), "arc"), freccia(p.X(x), p.Y(f(x)), p.X(x * .45), p.Y(f(x) + (1 - f(x)) * .55), "c9j")]
    s += [p.punto(0, 1, "F", 10, 20, "pt3", "t3")]
    return svg(p.w, p.h, s, "Sei raggi verticali colpiscono una parabola e rimbalzano tutti nel fuoco F.")


def riflessione():
    p = Piano(-2.2, 7, -2.6, 6.6, u=40, margine=14)
    f = lambda x: x * x / 4
    X, Y = p.X, p.Y
    s = [punta("c9k", "arrowhead"), p.retta(-2.2, -1, 7, -1, "curve3 tratt"), p.poligono([(0, 1), (4, 4), (4, -1)], "f2 vela"), p.curva(f, -2.2, 5.1),
         p.retta(0.85, -2.3, 5.3, 6.6, "curve4"), p.retta(4, 4, 0, 1, "curve2"), p.retta(4, 4, 4, -1, "curve2"), p.retta(0, 1, 4, -1, "guide"),
         freccia(X(4), Y(6.6), X(4), Y(5.5), "c9k"), line(X(4), Y(6.6), X(4), Y(4), "arc"),
         p.retta(1, -2, 0, 1, "guide"), p.retta(1, -2, 4, -1, "guide"), p.retta(1, -2, 1, -1, "guide")]
    g = degrees(atan(2))
    s += [arco_angolo(X(4), Y(4), 34, 180 + degrees(atan2(3, 4)), 180 + g, "arc3"), arco_angolo(X(4), Y(4), 38, 180 + g, 270, "arc3"), arco_angolo(X(4), Y(4), 36, g, 90, "arc3")]
    s += [p.punto(4, 4, "P", 9, 8, "pt1"), p.punto(0, 1, "F", -9, 2, "pt3", "t3", "end"), p.punto(4, -1, "H", 4, 18, "pt"), p.punto(1, -2, "Q", 8, 13, "pt4", "t4"), p.punto(1, -1, "K", 5, -7),
          p.scritta(6.7, -1, "d", "t3", dy=-7), p.scritta(5.0, 5.4, "tangente", "t4", "start", dx=14, dy=2), p.scritta(4, 6.2, "raggio", "t2", "end", dx=-8)]
    return svg(p.w, p.h, s, "Parabola con P, il fuoco F e il piede H sulla direttrice. La tangente in P è perpendicolare a FH nel suo punto medio e divide a metà l'angolo in P.")


# ---------------------------------------------------------------- ellisse

def filo():
    p = Piano(-5.6, 5.6, -4.4, 4.8, u=34, margine=14)
    s = [ell(p, 0, 0, 5, 4), p.retta(-3, 0, 0, 4, "curve2 tratt sottile"), p.retta(3, 0, 0, 4, "curve2 tratt sottile"), p.retta(-3, 0, 3, 3.2, "curve2"), p.retta(3, 0, 3, 3.2, "curve2"),
         p.punto(-3, 0, "F₁", 0, 20, "pt3", "t3", "middle"), p.punto(3, 0, "F₂", 0, 20, "pt3", "t3", "middle"), p.punto(3, 3.2, "P", 6, -8, "pt1"), p.punto(0, 4, "Q", 0, -10, "pt1", "", "middle"),
         p.scritta(1.0, 2.1, "6,8", "t2", dx=0, dy=18), p.scritta(3, 1.5, "3,2", "t2", "start", dx=7), p.scritta(-1.5, 2, "5", "t2", "end", dx=-7, dy=-2), p.scritta(1.5, 2, "5", "t2", "start", dx=-2, dy=-20)]
    return svg(p.w, p.h, s, "Ellisse con fuochi a distanza 6. Il filo F1 P F2 è lungo 6,8 più 3,2; il filo F1 Q F2 è lungo 5 più 5.")


def semiassi():
    p = Piano(-6, 6, -5, 5, u=31)
    s = [p.assi(mid="c9l"), p.poligono([(0, 0), (0, 4), (3, 0)], "f2 vela"), ell(p, 0, 0, 5, 4), p.retta(0, 4, 3, 0, "curve2"), p.retta(0, 0, 0, 4, "curve2"), p.retta(0, 0, 3, 0, "curve2"),
         angolo_retto(p.X(0), p.Y(0), 0), p.punto(-3, 0, "F₁", 0, 19, "pt3", "t3", "middle"), p.punto(3, 0, "F₂", 0, 19, "pt3", "t3", "middle"), p.punto(0, 4, "B", -8, -7, "pt1", "", "end"),
         p.punto(5, 0, "A", 7, -7, "pt1"), p.punto(-5, 0, cls="pt1"), p.punto(0, -4, cls="pt1"), p.scritta(0, 0, "O", "", "end", dx=-7, dy=17), p.scritta(1.5, 2, "a", "t2", "start", dx=7, dy=-3),
         p.scritta(0, 2, "b", "t2", "end", dx=-7, dy=4), p.scritta(1.5, 0, "c", "t2", dy=17)]
    return svg(p.w, p.h, s, "Ellisse con i vertici A e B. Nel triangolo rettangolo O, B, F2 i cateti sono b e c e l'ipotenusa è a.")


def eccentricita():
    p = Piano(-5.3, 5.3, -5.3, 5.3, u=32, margine=12)
    b = 5 * sqrt(1 - .81)
    s = [p.retta(-5.3, 0, 5.3, 0, "guide"), ell(p, 0, 0, 5, 5), ell(p, 0, 0, 5, 4, "curve2"), ell(p, 0, 0, 5, b, "curve4"), p.punto(0, 0, cls="pt1")]
    s += [p.punto(x, 0, cls=c) for x, c in ((-3, "pt2"), (3, "pt2"), (-4.5, "pt4"), (4.5, "pt4"))]
    s += [p.scritta(0, 5, "e = 0", "t1", dy=18), p.scritta(0, 4, "e = 0,6", "t2", dy=18), p.scritta(0, b, "e = 0,9", "t4", dy=18)]
    return svg(p.w, p.h, s, "Tre ellissi con lo stesso semiasse orizzontale 5 ed eccentricità 0, 0,6 e 0,9. Le altezze sono 5, 4 e circa 2,2; i fuochi stanno nel centro, a 3 e a 4,5.")


def schiaccia():
    p = Piano(-5.6, 5.6, -5.4, 5.4, u=31, margine=14)
    a, b = 5, 3
    s = [punta("c9m", "arrowhead"), p.retta(-5.6, 0, 5.6, 0, "tick")]
    for x in (-4, -3, -2, -1, 0, 1, 2, 3, 4):
        h = sqrt(a * a - x * x)
        if x != 3:
            s.append(p.retta(x, -h, x, h, "gridline"))
    h = 4
    s += [p.poligono([(2.5, -h), (3.5, -h), (3.5, h), (2.5, h)], "f2 vela"), p.poligono([(2.5, -h * b / a), (3.5, -h * b / a), (3.5, h * b / a), (2.5, h * b / a)], "f1")]
    s += [cerchio_p(p, 0, 0, a, "curve tratt"), ell(p, 0, 0, a, b), p.scritta(-3.9, 3.9, "raggio a", "small", "end", dx=-2), p.scritta(0, 3, "b", "t1", dx=-8, dy=-6), p.punto(0, 3, cls="pt1"), p.punto(5, 0, cls="pt1"),
          p.scritta(5, 0, "a", "t1", "start", dx=7, dy=-4), freccia(p.X(1.4), p.Y(4.55), p.X(1.4), p.Y(3.05), "c9m"), freccia(p.X(-2), p.Y(4.45), p.X(-2), p.Y(2.9), "c9m"),
          freccia(p.X(1.4), p.Y(-4.55), p.X(1.4), p.Y(-3.05), "c9m"), freccia(p.X(-2), p.Y(-4.45), p.X(-2), p.Y(-2.9), "c9m")]
    return svg(p.w, p.h, s, "Una circonferenza tratteggiata di raggio 5 schiacciata in verticale fino all'ellisse di semiassi 5 e 3. Una striscia verticale alta 8 diventa alta 4,8.")


def ellisse_specchio():
    p = Piano(-5.6, 7, -4.3, 6, u=31, margine=14)
    a, b, c = 5, 4, 3
    x0, y0 = a * cos(radians(50)), b * sin(radians(50))
    d1, d2 = hypot(x0 + c, y0), hypot(x0 - c, y0)
    assert abs(d1 + d2 - 2 * a) < 1e-9
    G = (x0 + (x0 + c) / d1 * d2, y0 + y0 / d1 * d2)
    m = -b * b * x0 / (a * a * y0)
    L = lambda x: y0 + m * (x - x0)
    assert abs((G[1]) * m + (G[0] - c)) < 1e-9 or abs(hypot(G[0] - x0, G[1] - y0) - d2) < 1e-9
    qx = -0.2
    Q = (qx, L(qx))
    g = degrees(atan(m))
    f1 = degrees(atan2(y0, x0 + c))
    s = [ell(p, 0, 0, a, b), p.retta(-1, L(-1), 7, L(7), "curve4"), p.retta(c, 0, *G, "guide"), p.retta(x0, y0, *G, "guide"), p.retta(*Q, -c, 0, "guide"), p.retta(*Q, c, 0, "guide"), p.retta(*Q, *G, "guide"),
         p.retta(-c, 0, x0, y0, "curve2"), p.retta(c, 0, x0, y0, "curve2")]
    X, Y = p.X(x0), p.Y(y0)
    f2 = degrees(atan2(-y0, c - x0))
    s += [arco_angolo(X, Y, 24, 180 + g, 180 + f1, "arc3"), arco_angolo(X, Y, 24, f2, g, "arc3"), arco_angolo(X, Y, 28, g, f1, "arc3")]
    s += [p.punto(-c, 0, "F₁", 0, 20, "pt3", "t3", "middle"), p.punto(c, 0, "F₂", 0, 20, "pt3", "t3", "middle"), p.punto(x0, y0, "P", 2, -11, "pt1"), p.punto(*G, "G", 8, 2), p.punto(*Q, "Q", 4, -9, "pt4", "t4")]
    return svg(p.w, p.h, s, "Ellisse con i fuochi F1 e F2, un punto P e la tangente in P. G è simmetrico di F2 rispetto alla tangente e sta sul prolungamento di F1 P.")


# ---------------------------------------------------------------- iperbole

def iperbole_def():
    p = Piano(-8.6, 8.6, -7, 7, u=22)
    y = 16 / 3
    s = [p.assi(tacche_x=((-3, ""), (3, "")), mid="c9n"), ramo(p, 0, 0, 3, 4, 1, 7), ramo(p, 0, 0, 3, 4, -1, 7), p.retta(5, y, -5, 0, "curve2"), p.retta(5, y, 5, 0, "curve2"),
         p.punto(-5, 0, "F₁", 0, 20, "pt3", "t3", "middle"), p.punto(5, 0, "F₂", 0, 20, "pt3", "t3", "middle"), p.punto(5, y, "P", 9, 8, "pt1"), p.scritta(3, 0, "3", "small", "end", dx=-4, dy=16), p.scritta(-3, 0, "−3", "small", "start", dx=4, dy=16),
         p.scritta(5, 2.4, "16/3", "t2", "start", dx=6), p.scritta(-1.2, 2.3, "34/3", "t2", "end", dx=-4, dy=-6)]
    return svg(p.w, p.h, s, "Iperbole con fuochi (−5, 0) e (5, 0) e vertici in −3 e 3. Il punto P dista 34/3 da F1 e 16/3 da F2.")


def asintoti():
    p = Piano(-8.5, 8.5, -8, 8, u=22)
    s = [p.assi(mid="c9o"), p.poligono([(-3, -4), (3, -4), (3, 4), (-3, 4)], "f2 vela"), p.retta(-6, -8, 6, 8, "curve4 tratt"), p.retta(-6, 8, 6, -8, "curve4 tratt"), ramo(p, 0, 0, 3, 4, 1, 8), ramo(p, 0, 0, 3, 4, -1, 8),
         p.parametrica(lambda t: 5 * cos(t), lambda t: 5 * sin(t), 0, atan2(4, 3), "arc"), p.retta(0, 0, 3, 4, "curve2"),
         p.punto(-5, 0, "F₁", 2, 20, "pt3", "t3", "middle"), p.punto(5, 0, "F₂", -2, 20, "pt3", "t3", "middle"), p.punto(3, 0, cls="pt1"), p.punto(-3, 0, cls="pt1"),
         p.scritta(1.5, 2, "c", "t2", "end", dx=-5, dy=-2), p.scritta(1.5, 0, "a", "t2", dy=17), p.scritta(3, 2, "b", "t2", "end", dx=-5, dy=14), p.scritta(5.6, 7.3, "y = ⁴⁄₃x", "t4", "end", dx=-14, dy=0)]
    return svg(p.w, p.h, s, "Iperbole x²/9 − y²/16 = 1 con il rettangolo di lati 6 e 8, le sue diagonali come asintoti, e il cerchio di raggio 5 che porta il vertice del rettangolo sul fuoco.")


def equilatera():
    e = 4.3
    p = Piano(-e, e, -e, e, u=20, margine=24)
    a = 2
    x, y = a * cosh(.75), a * sinh(.75)
    r = sqrt(2)
    s1 = [p.assi(mid="c9p"), p.poligono([(0, 0), ((x + y) / 2, (x + y) / 2), (x, y), ((x - y) / 2, -(x - y) / 2)], "f2 vela"), p.retta(-e, -e, e, e, "curve4 tratt"), p.retta(-e, e, e, -e, "curve4 tratt"),
          ramo(p, 0, 0, a, a, 1, 3.8), ramo(p, 0, 0, a, a, -1, 3.8), p.punto(x, y, "P", 8, 9, "pt1"), p.scritta(0, -e, "x² − y² = a²", "t1", dy=28)]
    u, v = (x - y) / r, (x + y) / r
    k = a * a / 2
    assert abs(u * v - k) < 1e-9
    s2 = [p.assi(mid="c9q"), p.poligono([(0, 0), (u, 0), (u, v), (0, v)], "f2 vela"), p.retta(-e, 0, e, 0, "curve4 tratt"), p.retta(0, -e, 0, e, "curve4 tratt"),
          p.curva(lambda t: k / t, k / e, e), p.curva(lambda t: k / t, -e, -k / e), p.retta(-3.4, -3.4, 3.4, 3.4, "guide"), p.punto(u, v, "P", 8, -2, "pt1"), p.scritta(0, -e, "xy = k", "t1", dy=28)]
    W = p.w
    return svg(2 * p.w, p.h + 14, s1 + [f'<g transform="translate({W} 0)">'] + s2 + ["</g>"],
               "A sinistra l'iperbole x² − y² = a² con gli asintoti inclinati di 45°; a destra la stessa curva girata, con gli asintoti sugli assi. Il rettangolo con vertice opposto in P ha la stessa area nei due disegni.")


def omografica():
    p = Piano(-6, 8, -5, 9, u=25)
    f = lambda x: (2 * x + 1) / (x - 1)
    s = [p.griglia(), p.assi(tacche_x=((1, ""),), tacche_y=((2, ""),), mid="c9r"), p.retta(1, -5, 1, 9, "curve4 tratt"), p.retta(-6, 2, 8, 2, "curve4 tratt"), p.curva(f, -6, 0.999, passi=900), p.curva(f, 1.001, 8, passi=900),
         p.retta(0, -1, 2, 5, "guide"), p.punto(2, 5, "(2, 5)", 8, -3, "pt1"), p.punto(0, -1, "(0, −1)", -9, 14, "pt1", "", "end"), p.punto(1, 2, cls="pt4"), p.scritta(1, 8.4, "x = 1", "t4", "start", dx=28), p.scritta(6.6, 2, "y = 2", "t4", dy=17)]
    return svg(p.w, p.h, s, "Iperbole y = (2x + 1)/(x − 1) con asintoti x = 1 e y = 2. I punti (2, 5) e (0, −1) sono simmetrici rispetto al centro (1, 2).")


# ---------------------------------------------------------------- insieme

def una_famiglia():
    p = Piano(-11, 6, -6.6, 6.6, u=23, margine=14)
    s = [p.retta(-11, 0, 6, 0, "guide"), p.retta(-3, -6.6, -3, 6.6, "curve3 tratt"), ell(p, 1, 0, 2, sqrt(3)),
         p.parametrica(lambda t: (t * t - 9) / 6, lambda t: t, -6.6, 6.6, "curve2"), ramo(p, -4, 0, 2, sqrt(12), 1, 6.6, "curve4"), ramo(p, -4, 0, 2, sqrt(12), -1, 6.6, "curve4"),
         p.punto(0, 0, "F", 7, 16, "pt3", "t3"), p.scritta(-3, 6, "d", "t3", "end", dx=-7), p.scritta(1.45, 0, "e = ½", "t1", dy=-9), p.scritta(4.4, 4.4, "e = 1", "t2"), p.scritta(-9.3, 3.2, "e = 2", "t4"), p.scritta(-0.9, 5.9, "e = 2", "t4", "end", dx=8, dy=0)]
    return svg(p.w, p.h, s, "Con lo stesso fuoco e la stessa direttrice: un'ellisse con eccentricità un mezzo, una parabola, un'iperbole in due rami con eccentricità 2.")


def gallerie():
    p = Piano(-5.4, 5.4, -0.9, 4.3, u=39, margine=12)
    E, Q = (lambda x: 4 * sqrt(max(0, 1 - x * x / 25))), (lambda x: 4 - 4 * x * x / 25)
    s = [p.retta(-5.4, 0, 5.4, 0, "axis"), p.poligono([(-3, 0), (3, 0), (3, 3), (-3, 3)], "f2 vela"), p.parametrica(lambda t: 5 * cos(t), lambda t: 4 * sin(t), 0, pi), p.curva(Q, -5, 5, "curve4"),
         p.punto(3, 3.2, cls="pt1"), p.punto(3, 2.56, cls="pt4"), graffa_o(p.X(-3), p.X(3), p.Y(0) + 5), p.scritta(0, 0, "6 m", "", dy=26), p.scritta(0, 1.4, "camion, alto 3 m", "t2"),
         p.scritta(4.1, 2.6, "3,2 m", "t1", "start", dx=2, dy=-14), p.scritta(3, 2.56, "2,56 m", "t4", "end", dx=-8, dy=12)]
    return svg(p.w, p.h, s, "Un rettangolo largo 6 e alto 3 sta sotto la semiellisse, ma i suoi spigoli escono dalla parabola con la stessa base e la stessa altezza.")
