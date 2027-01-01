"""Figure del Capitolo 7. Ogni funzione restituisce un <svg>; nel testo si richiama con <!--FIG:nome-->.

I punti sono numeri complessi (x + iy, y verso l'alto): così somme, rotazioni e intersezioni sono conti brevi.
Colori: blu f1 la figura di partenza, giallo f2 ciò che si aggiunge o l'immagine, verde f4 il risultato o il
terzo pezzo, rosso f3 un secondo tipo di angolo. Angoli uguali hanno lo stesso colore, lati uguali gli stessi trattini.
"""
from cmath import exp, phase
from math import cos, degrees, pi, radians, sqrt

from disegno import _f, line, path, punta, rect, svg, text


# ---------- punti ----------
def cis(r, g):
    return r * exp(1j * radians(g))


def medio(a, b):
    return (a + b) / 2


def inter(a, b, c, d):
    """Intersezione delle rette ab e cd."""
    u, v = b - a, d - c
    den = (u.conjugate() * v).imag
    return a + u * ((c - a).conjugate() * v).imag / den


def piede(p, a, b):
    u = b - a
    return a + u * ((p - a) * u.conjugate()).real / abs(u) ** 2


def circocentro(a, b, c):
    m, n = medio(a, b), medio(b, c)
    return inter(m, m + 1j * (b - a), n, n + 1j * (c - b))


def incentro(a, b, c):
    la, lb, lc = abs(b - c), abs(a - c), abs(a - b)
    return (la * a + lb * b + lc * c) / (la + lb + lc)


def cerchi(o1, r1, o2, r2):
    """I due punti comuni a due circonferenze: prima quello a sinistra di o1 -> o2."""
    d = abs(o2 - o1)
    x = (d * d + r1 * r1 - r2 * r2) / (2 * d)
    h, u = sqrt(r1 * r1 - x * x), (o2 - o1) / d
    return o1 + u * (x + 1j * h), o1 + u * (x - 1j * h)


def su(a, b, d):
    """Punto della semiretta ab a distanza d da a."""
    return a + (b - a) * d / abs(b - a)


def ribalta(p, a, b):
    return 2 * piede(p, a, b) - p


# ---------- foglio ----------
class Foglio:
    """Disegna in coordinate geometriche: l'origine sta nel pixel (ox, oy), un'unità vale u pixel."""

    def __init__(self, ox, oy, u):
        self.ox, self.oy, self.u, self.p = ox, oy, u, []

    def xy(self, z):
        z = complex(z)
        return self.ox + z.real * self.u, self.oy - z.imag * self.u

    def seg(self, a, b, cls="lato"):
        self.p.append(line(*self.xy(a), *self.xy(b), cls))

    def retta(self, a, b, prima=0, dopo=0, cls="lato"):
        """Segmento ab prolungato di prima e dopo (in unità)."""
        v = (b - a) / abs(b - a)
        self.seg(a - prima * v, b + dopo * v, cls)

    def pol(self, punti, cls="f1"):
        self.p.append(f'<polygon class="{cls}" points="' + " ".join(f"{_f(x)},{_f(y)}" for x, y in map(self.xy, punti)) + '"/>')

    def pt(self, *punti, cls="pt", r=3.6):
        for z in punti:
            x, y = self.xy(z)
            self.p.append(f'<circle class="{cls}" cx="{_f(x)}" cy="{_f(y)}" r="{r}"/>')

    def nome(self, z, s, g, d=12, cls=""):
        """Scritta centrata a d pixel dal punto, nella direzione di g gradi."""
        x, y = self.xy(z)
        self.p.append(text(x + d * cos(radians(g)), y - d * cos(radians(90 - g)) + 4.5, s, cls))

    def mis(self, a, b, s, d=11, cls=""):
        """Misura di un segmento, d pixel a sinistra di chi va da a verso b."""
        self.nome(medio(a, b), s, degrees(phase(b - a)) + 90, d, cls)

    def tac(self, *segmenti, n=1):
        """n trattini nel mezzo di ogni segmento: stessi trattini, stessa lunghezza."""
        for a, b in segmenti:
            x, y = self.xy(medio(a, b))
            v = (b - a) / abs(b - a)
            t, w = (v.real, -v.imag), (v.imag, v.real)
            for k in range(n):
                q = (k - (n - 1) / 2) * 4
                cx, cy = x + q * t[0], y + q * t[1]
                self.p.append(line(cx - 5 * w[0], cy - 5 * w[1], cx + 5 * w[0], cy + 5 * w[1], "segno"))

    def ang(self, a, v, b, cls="w1", r=18, s="", d=None, t="", grande=False):
        """Settore colorato dell'angolo avb; s è la scritta, a d pixel dal vertice."""
        g1, g2 = degrees(phase(complex(a - v))), degrees(phase(complex(b - v)))
        if ((g2 - g1) % 360 > 180) != grande:
            g1, g2 = g2, g1
        g2 = g1 + (g2 - g1) % 360
        x, y = self.xy(v)
        P = lambda g, q: (x + q * cos(radians(g)), y - q * cos(radians(90 - g)))
        (xa, ya), (xb, yb) = P(g1, r), P(g2, r)
        self.p.append(path(f"M{_f(x)} {_f(y)}L{_f(xa)} {_f(ya)}A{_f(r)} {_f(r)} 0 {int(g2 - g1 > 180)} 0 {_f(xb)} {_f(yb)}Z", cls))
        if s:
            x, y = P((g1 + g2) / 2, d or r + 11)
            self.p.append(text(x, y + 4.5, s, t))

    def retto(self, a, v, b, q=8):
        """Quadratino dell'angolo retto in v, tra le direzioni va e vb."""
        u, w = (a - v) / abs(a - v), (b - v) / abs(b - v)
        k = q / self.u
        P = [self.xy(z) for z in (v + k * u, v + k * (u + w), v + k * w)]
        self.p.append(path("M" + "L".join(f"{_f(x)} {_f(y)}" for x, y in P), "sottile"))

    def circ(self, o, r, cls="lato"):
        x, y = self.xy(o)
        self.p.append(f'<circle class="{cls}" cx="{_f(x)}" cy="{_f(y)}" r="{_f(r * self.u)}"/>')

    def arco(self, o, r, g1, g2, cls="arc", chiuso=False):
        a, b = self.xy(o + cis(r, g1)), self.xy(o + cis(r, g2))
        R = _f(r * self.u)
        self.p.append(path(f"M{_f(a[0])} {_f(a[1])}A{R} {R} 0 {int(g2 - g1 > 180)} 0 {_f(b[0])} {_f(b[1])}" + ("Z" if chiuso else ""), cls))

    def scritta(self, z, s, cls="", anchor="middle", dy=0):
        x, y = self.xy(z)
        self.p.append(text(x, y + 4.5 + dy, s, cls, anchor))

    def freccia(self, a, b, mid, cls="arc"):
        (x1, y1), (x2, y2) = self.xy(a), self.xy(b)
        self.p.append(f'<line class="{cls}" x1="{_f(x1)}" y1="{_f(y1)}" x2="{_f(x2)}" y2="{_f(y2)}" marker-end="url(#{mid})"/>')


def foglio_svg(w, h, label, *fogli, prima=()):
    return svg(w, h, list(prima) + [q for f in fogli for q in f.p], label)


# ---------- 1. Triangoli ----------
def mappa():
    R = {"lal": (8, 8, 100, "primo criterio"), "par": (170, 8, 122, "una sola parallela"), "are": (360, 8, 72, "aree"),
         "iso": (8, 62, 74, "isoscele"), "est": (104, 62, 104, "angolo esterno"),
         "alt": (150, 116, 104, "angoli alterni"), "lll": (8, 116, 96, "terzo criterio"),
         "som": (96, 170, 120, "angoli: somma 180°"), "pgr": (250, 170, 110, "parallelogrammi"),
         "cir": (8, 224, 126, "angoli nel cerchio"), "pit": (176, 224, 74, "Pitagora"), "art": (306, 224, 126, "area del triangolo"),
         "tal": (338, 278, 62, "Talete"), "cor": (40, 332, 116, "corde e secanti"), "sim": (318, 332, 102, "similitudine")}
    E = [("lal", "iso", 0), ("lal", "est", 0), ("iso", "lll", 0), ("est", "alt", 0), ("par", "alt", 0), ("alt", "som", 0), ("alt", "pgr", 0),
         ("som", "cir", 0), ("iso", "cir", 1), ("som", "pit", 0), ("are", "pit", 2), ("pgr", "art", 0), ("are", "art", 0), ("art", "tal", 0),
         ("tal", "sim", 0), ("sim", "cor", 3), ("cir", "cor", 0)]
    p, h = [punta("m7-1", "arrowhead1")], 27
    for a, b, tipo in E:
        (xa, ya, wa, _), (xb, yb, wb, _) = R[a], R[b]
        x1, y1, x2, y2 = xa + wa / 2, ya + h, xb + wb / 2, yb
        if tipo == 1:      # corre lungo il bordo sinistro
            p.append(path(f"M{x1 + 26} {y1}C{x1 + 64} {y1 + 30} {x1 + 64} {yb - 50} {x1 + 40} {yb - 1}", "arc1", ' marker-end="url(#m7-1)"'))
            continue
        if tipo == 2:
            x1, x2, y2 = xa + 12, xb + wb - 1, yb + 6
            p.append(path(f"M{x1} {y1}C{x1 - 10} {y1 + 90} {x1 - 60} {yb - 14} {x2} {y2}", "arc1", ' marker-end="url(#m7-1)"'))
            continue
        if tipo == 3:
            x1, y1, x2, y2 = xa, ya + h / 2, xb + wb, yb + h / 2
        if (a, b) == ("are", "art"):
            x1 = x2 = xa + 48
        p.append(line(x1, y1, x2, y2 - (0 if tipo == 3 else 1), "arc1").replace("/>", ' marker-end="url(#m7-1)"/>'))
    for k, (x, y, w, s) in R.items():
        p += [rect(x, y, w, h, "f2" if k in ("lal", "par", "are") else "f1"), text(x + w / 2, y + 18, s)]
    return svg(440, 368, p, "Schema delle dipendenze: dai tre assiomi in giallo si ricavano isoscele, angolo esterno, angoli alterni, "
                            "somma degli angoli, parallelogrammi, aree, Pitagora, Talete, similitudine, angoli nel cerchio, corde e secanti.")


def opposti():
    f = Foglio(150, 78, 100)
    g1, g2 = 12, 66
    f.ang(cis(1, g1), 0j, cis(1, g2), "w1", 34, "α", 48)
    f.ang(cis(1, g2), 0j, cis(1, g1 + 180), "w2", 24, "β", 38)
    f.ang(cis(1, g1 + 180), 0j, cis(1, g2 + 180), "w1", 34, "γ", 48)
    f.seg(cis(-1.35, g1), cis(1.35, g1))
    f.seg(cis(-0.8, g2), cis(0.8, g2))
    return foglio_svg(300, 156, "Due rette che si tagliano. Gli angoli opposti alfa e gamma sono uguali, beta completa ciascuno a 180 gradi.", f)


def criteri():
    A, B, C = 0j, 5 + 0j, cis(4.2, 52)
    fs = []
    for k, s in enumerate(("lato, angolo, lato", "angolo, lato, angolo", "lato, lato, lato")):
        f = Foglio(16 + 153 * k, 112, 24)
        if k == 0:
            f.ang(B, A, C, "w1", 24)
            f.seg(B, C, "lato tratt")
            f.seg(A, B, "curve"); f.seg(A, C, "curve")
        elif k == 1:
            f.ang(B, A, C, "w1", 24); f.ang(A, B, C, "w1", 24)
            f.seg(B, C, "lato tratt"); f.seg(A, C, "lato tratt")
            f.seg(A, B, "curve")
        else:
            f.arco(A, 4.2, 38, 66); f.arco(B, abs(C - B), 112, 142)
            for a, b in ((A, B), (B, C), (A, C)):
                f.seg(a, b, "curve")
        f.pt(A, B, C)
        f.scritta(2.5 - 1.3j, s, "small")
        fs.append(f)
    return foglio_svg(460, 156, "Tre modi di fissare un triangolo: due lati e l'angolo compreso, un lato e i due angoli ai suoi estremi, tre lati.", *fs)


def ala():
    A, B, C = 0j, 5 + 0j, cis(5.6, 56)
    G = su(A, C, 3.7)
    f, g = Foglio(24, 168, 30), Foglio(262, 168, 30)
    f.pol([A, B, C], "f1"); f.pol([A, B, G], "f2")
    f.ang(B, A, C, "w3", 20)
    f.ang(A, B, G, "w4", 34)
    f.seg(B, G)
    f.tac((A, B)); f.tac((A, G), n=2)
    f.pt(A, B, C, G)
    for z, s, a in ((A, "A", 210), (B, "B", -30), (C, "C", 60), (G, "G", 160)):
        f.nome(z, s, a)
    g.pol([A, B, G], "f2")
    g.ang(B, A, G, "w3", 20); g.ang(A, B, G, "w4", 34)
    g.tac((A, B)); g.tac((A, G), n=2)
    g.pt(A, B, G)
    for z, s, a in ((A, "D", 210), (B, "E", -30), (G, "F", 90)):
        g.nome(z, s, a)
    return foglio_svg(440, 194, "A sinistra il triangolo ABC con il punto G sul lato AC, a destra il triangolo DEF, congruente ad ABG.", f, g)


def non_bastano():
    f, g = Foglio(12, 138, 20), Foglio(222, 138, 23)
    C = inter(0j, cis(1, 40), 1 + 0j, 1 + cis(1, 120))
    for k, x in ((3, 0), (5, 3.8)):
        T = [x + 0j, x + k + 0j, x + k * C]
        f.pol(T, "f1" if k == 5 else "f2")
        f.ang(T[1], T[0], T[2], "w1", 15); f.ang(T[0], T[1], T[2], "w3", 13); f.ang(T[0], T[2], T[1], "w4", 11)
    A, B = 0j, cis(7, 35)
    h = B.imag
    q = sqrt(25 - h * h)
    C1, C2 = B.real - q + 0j, B.real + q + 0j
    g.pol([A, B, C2], "v1"); g.pol([A, B, C1], "v2")
    g.ang(C1, A, B, "w3", 26, "35°", 42, "small")
    g.retta(A, C2, 0, 0.9, "sottile")
    g.arco(B, 5, 270 - degrees(phase(h + 1j * q)) - 14, 270 + degrees(phase(h + 1j * q)) + 14, "arc tratt")
    g.seg(B, C1, "curve2"); g.seg(B, C2, "curve"); g.seg(A, B)
    g.pt(A, B, C1, C2)
    g.nome(A, "A", 200); g.nome(B, "B", 90); g.nome(C1, "C", 245, 15); g.nome(C2, "C", 300, 14)
    g.mis(A, B, "7", 10); g.mis(C1, B, "5", -9); g.mis(B, C2, "5", 10)
    return foglio_svg(456, 186, "A sinistra due triangoli con gli stessi angoli e grandezze diverse. A destra due triangoli diversi con AB uguale a 7, "
                                "angolo in A di 35 gradi e BC uguale a 5.", f, g)


def isoscele():
    A, B, C = 2.3 + 3.5j, 0j, 4.6 + 0j
    f, g = Foglio(26, 148, 34), Foglio(240, 148, 34)
    for F, nb, nc, cb, cc, cl in ((f, "B", "C", "w1", "w3", "f1"), (g, "C", "B", "w3", "w1", "f2")):
        F.pol([A, B, C], cl)
        F.ang(A, B, C, cb, 24); F.ang(A, C, B, cc, 24)
        F.tac((A, B), (A, C))
        F.pt(A, B, C)
        F.nome(A, "A", 90); F.nome(B, nb, 215, 14); F.nome(C, nc, -35, 14)
    f.freccia(5.2 + 1.8j, 6 + 1.8j, "iso-1")
    return foglio_svg(424, 176, "Un triangolo isoscele ABC e accanto la sua copia ribaltata, in cui B e C si sono scambiati.", f, g, prima=[punta("iso-1")])


def terzo_criterio():
    B, C, A = 0j, 6 + 0j, 2.1 + 3.1j
    D = A.conjugate()
    f = Foglio(30, 124, 34)
    f.pol([A, B, C], "f1"); f.pol([D, B, C], "f2")
    f.ang(B, A, D, "w3", 24); f.ang(B, D, A, "w3", 24)
    f.ang(C, A, D, "w4", 20); f.ang(C, D, A, "w4", 20)
    f.seg(A, D, "lato tratt")
    f.tac((A, B), (B, D)); f.tac((A, C), (C, D), n=2)
    f.pt(A, B, C, D)
    for z, s, g in ((A, "A", 100), (B, "B", 180), (C, "C", 0), (D, "D", -100)):
        f.nome(z, s, g)
    return foglio_svg(264, 248, "Due triangoli ABC e DBC incollati lungo BC, da parti opposte. Il segmento AD forma due triangoli isosceli.", f)


def quattro_segmenti():
    B, C, A = 0j, 8 + 0j, 1.5 + 4.3j
    K = C * abs(A) / (abs(A) + abs(A - C))
    H, M = piede(A, B, C), medio(B, C)
    f = Foglio(26, 200, 44)
    f.pol([A, B, C], "f0")
    f.ang(B, A, K, "w2", 30); f.ang(K, A, C, "w2", 30)
    f.seg(A, H, "curve"); f.seg(A, K, "curve2"); f.seg(A, M, "curve3")
    f.seg(M - 0.45j, M + 4.1j, "curve4")
    f.retto(A, H, B); f.retto(M + 1j, M, C)
    f.tac((B, M), (M, C))
    f.pt(A, B, C, H, K, M)
    f.nome(A, "A", 90); f.nome(B, "B", 180); f.nome(C, "C", 0)
    f.nome(H, "H", 270, 15, "t1"); f.nome(K, "K", 270, 15, "t2"); f.nome(M, "M", 225, 18, "t3")
    f.scritta(M + 3.8j + 0.16, "asse di BC", "t4", "start")
    return foglio_svg(406, 226, "Un triangolo con altezza AH, bisettrice AK e mediana AM dal vertice A, e l'asse del lato BC.", f)


def asse_bisettrice():
    f, g = Foglio(28, 142, 32), Foglio(238, 158, 32)
    A, B, M, P = 0j, 5 + 0j, 2.5 + 0j, 2.5 + 3.1j
    f.seg(M - 0.8j, M + 4j, "curve4")
    f.pol([P, M, A], "v1"); f.pol([P, M, B], "v1")
    f.retto(P, M, B); f.tac((A, M), (M, B)); f.tac((P, A), (P, B), n=2)
    f.pt(A, B, M, P)
    f.nome(A, "A", 200); f.nome(B, "B", -20); f.nome(M, "M", -45, 15); f.nome(P, "P", 20, 14)
    O, Q = 0j, cis(5.6, 26)
    a, b = cis(6.4, 0), cis(6.4, 52)
    H, K = piede(Q, O, a), piede(Q, O, b)
    g.pol([O, H, Q], "v1"); g.pol([O, K, Q], "v1")
    g.ang(a, O, Q, "w1", 28); g.ang(Q, O, b, "w1", 28)
    g.seg(O, a); g.seg(O, b)
    g.retta(O, Q, 0, 0.9, "curve4")
    g.retto(Q, H, O); g.retto(Q, K, O); g.tac((Q, H), (Q, K), n=2)
    g.pt(O, H, K, Q)
    g.nome(O, "O", 200); g.nome(H, "H", 270, 14); g.nome(K, "K", 130, 13); g.nome(Q, "P", -45, 14)
    return foglio_svg(456, 184, "A sinistra un punto P sull'asse di AB e i due triangoli rettangoli congruenti. A destra un punto P sulla bisettrice "
                                "di un angolo, con le distanze dai due lati uguali.", f, g)


def perpendicolare_unica():
    A, P, H, K = 0j, 4 + 2.7j, 4 + 0j, 6 + 0j
    Q = P.conjugate()
    f = Foglio(36, 106, 34)
    f.pol([A, P, H], "f1"); f.pol([A, Q, H], "f2")
    f.ang(P, A, H, "w3", 30); f.ang(Q, A, H, "w3", 30)
    f.seg(P, K, "lato tratt"); f.seg(K, Q, "lato tratt")
    f.seg(-0.7 + 0j, 7 + 0j)
    f.retto(P, H, K)
    f.tac((A, P), (A, Q)); f.tac((P, H), (H, Q), n=2)
    f.pt(A, P, Q, H, K)
    f.nome(A, "A", 130, 14); f.nome(P, "P", 90); f.nome(Q, "P′", 270, 13); f.nome(H, "H", -45, 15); f.nome(K, "K", 50, 14)
    return foglio_svg(290, 218, "Il punto P e il suo ribaltato P′ rispetto a una retta. PP′ taglia la retta in H ad angolo retto.", f)


def esterno():
    B, C, A, E = 0j, 5 + 0j, 1.5 + 3.5j, 8 + 0j
    M = medio(A, C)
    D = 2 * M - B
    f = Foglio(24, 152, 40)
    f.pol([A, B, M], "f1"); f.pol([C, D, M], "f2")
    f.seg(B, E); f.seg(A, C); f.seg(C, D)
    f.ang(B, A, M, "w3", 24); f.ang(M, C, D, "w3", 24)
    f.p.append(path("M{} {}A36 36 0 0 0 {} {}".format(*(_f(v) for z in (C + 0.9, su(C, A, 0.9)) for v in f.xy(z))), "arc4"))
    f.tac((A, M), (M, C)); f.tac((B, M), (M, D), n=2)
    f.pt(A, B, C, D, M)
    for z, s, g in ((A, "A", 90), (B, "B", 215), (C, "C", 270), (D, "D", 60), (M, "M", 100)):
        f.nome(z, s, g, 13)
    f.scritta(C + 1.0 + 0.62j, "angolo esterno", "t4", "start")
    return foglio_svg(372, 178, "Un triangolo ABC con il lato BC prolungato. L'angolo in A è ricopiato in C, dentro l'angolo esterno.", f)


def lato_maggiore():
    f, g = Foglio(24, 126, 29), Foglio(262, 142, 26)
    B, C, A = 0j, 6 + 0j, 1.5 + 3.3j
    D = su(A, C, abs(A))
    f.pol([A, B, C], "f1"); f.pol([A, B, D], "f2")
    f.ang(A, B, D, "w2", 24); f.ang(A, D, B, "w2", 20); f.ang(A, C, B, "w1", 26)
    f.tac((A, B), (A, D))
    f.pt(A, B, C, D)
    f.nome(A, "A", 90); f.nome(B, "B", 215); f.nome(C, "C", -30); f.nome(D, "D", 45)
    B, C, A = 0j, 5.4 + 0j, 2.1 + 2j
    D = A + (A - B) / abs(A - B) * abs(A - C)
    g.pol([A, B, C], "f1"); g.pol([A, C, D], "f2")
    g.ang(A, D, C, "w2", 24); g.ang(A, C, D, "w2", 24)
    g.tac((A, D), (A, C))
    g.pt(A, B, C, D)
    g.nome(A, "A", 130); g.nome(B, "B", 215); g.nome(C, "C", -30); g.nome(D, "D", 60)
    return foglio_svg(430, 168, "A sinistra AC maggiore di AB, con AD uguale ad AB riportato su AC. A destra il lato BA prolungato fino a D con AD uguale ad AC.", f, g)


# ---------- 2. Parallele ----------
def trasversale():
    f = Foglio(160, 166, 40)
    g = 62
    B, A = 0j, 2.5 * (1 / cis(1, g).imag) * cis(1, g)
    for V, n in ((A, 1), (B, 5)):
        for k, (g1, g2) in enumerate(((0, g), (g, 180), (180, 180 + g), (180 + g, 360))):
            f.ang(V + cis(1, g1), V, V + cis(1, g2), "w1" if k % 2 == 0 else "w2", 22 if k % 2 == 0 else 17, str(n + k), 33 if k % 2 == 0 else 28)
        f.seg(V - 3.4, V + 4)
    f.seg(cis(-1.3, g), A + cis(1.1, g))
    f.scritta(A + 4.15, "r", "v", "start"); f.scritta(4.15, "s", "v", "start"); f.scritta(A + cis(1.1, g) + 0.2, "t", "v", "start")
    return foglio_svg(390, 222, "Due rette parallele r e s tagliate da una trasversale t. Gli angoli sono numerati da 1 a 8: i dispari sono uguali, i pari pure.", f)


def si_incontrano():
    A, B, P = 1 + 2.4j, 0j, 6.6 + 1.3j
    f = Foglio(58, 104, 34)
    f.pol([A, B, P], "f0")
    f.ang(A - (P - A), A, B, "w1", 24, "3", 34); f.ang(P, B, A, "w1", 24, "5", 34)
    f.retta(A, P, 2.2, 0.5); f.retta(B, P, 1.5, 0.5); f.retta(B, A, 0.9, 0.7)
    f.pt(A, B, P)
    f.nome(A, "A", 50, 15); f.nome(B, "B", 300, 14); f.nome(P, "P", 90)
    return foglio_svg(310, 140, "Due rette che si incontrano in P: con la trasversale formano un triangolo ABP, con l'angolo 3 esterno e il 5 interno.", f)


def somma_angoli():
    B, C, A = 0j, 7 + 0j, 2.7 + 3.3j
    f = Foglio(34, 176, 44)
    f.pol([A, B, C], "f0")
    f.seg(A - 2.9, A + 4.5, "curve4")
    f.ang(B, A, C, "w1", 26, "α", 38)
    f.ang(A, B, C, "w2", 26, "β", 38); f.ang(A - 1, A, B, "w2", 26, "β", 38)
    f.ang(A, C, B, "w3", 30, "γ", 44); f.ang(A + 1, A, C, "w3", 30, "γ", 44)
    f.pt(A, B, C)
    f.nome(A, "A", 90); f.nome(B, "B", 200); f.nome(C, "C", -20)
    return foglio_svg(372, 204, "Triangolo ABC con la parallela a BC per A. Gli angoli beta e gamma ricompaiono accanto ad alfa e formano un angolo piatto.", f)


def poligono_angoli():
    V = [0 + 1.1j, 2.2 - 0.3j, 4.6 + 0.8j, 4.1 + 3.3j, 1.1 + 3.8j]
    f, g = Foglio(18, 152, 34), Foglio(252, 152, 34)
    for k, c in ((1, "f1"), (2, "f2"), (3, "f4")):
        f.pol([V[0], V[k], V[k + 1]], c)
    f.pt(*V)
    g.pol(V, "f0")
    for k in range(5):
        a, b, c = V[k - 1], V[k], V[(k + 1) % 5]
        e = b + (b - a) / abs(b - a) * 1.15
        g.ang(e, b, c, "w2", 22)
        g.seg(b, e, "lato tratt")
    return foglio_svg(446, 190, "A sinistra un pentagono diviso in tre triangoli dalle diagonali di un vertice. A destra lo stesso pentagono con i cinque angoli esterni.", f, g)


def ipotenusa_cateto():
    A, H, B, C = 3.5j, 0j, -2.5 + 0j, 2.5 + 0j
    f = Foglio(130, 150, 36)
    f.pol([A, B, H], "f1"); f.pol([A, H, C], "f2")
    f.ang(A, B, H, "w3", 24); f.ang(A, C, H, "w3", 24)
    f.retto(A, H, B); f.retto(A, H, C)
    f.tac((A, B), (A, C))
    f.pt(A, B, C, H)
    f.nome(A, "A", 90); f.nome(B, "B", 200); f.nome(C, "C", -20); f.nome(H, "H", 270, 13)
    return foglio_svg(260, 174, "Due triangoli rettangoli accostati lungo il cateto comune AH formano un triangolo isoscele ABC.", f)


def costruzioni():
    F = [Foglio(56, 92, 28), Foglio(262, 142, 30), Foglio(36, 274, 27), Foglio(264, 300, 30)]
    a, b, c, d = F
    # asse
    A, B, r = 0j, 4 + 0j, 2.7
    P, Q = cerchi(A, r, B, r)
    g = degrees(phase(P))
    for s in (1, -1):
        a.arco(A, r, s * g - 16, s * g + 16); a.arco(B, r, 180 + s * g - 16, 180 + s * g + 16)
    a.retta(Q, P, 0.7, 0.7, "curve4"); a.seg(A, B)
    a.pt(A, B, P, Q)
    a.nome(A, "A", 180); a.nome(B, "B", 0); a.nome(P, "P", 0, 16); a.nome(Q, "Q", 0, 16)
    # bisettrice
    O, w = 0j, 54
    A, B, r = cis(2.7, 0), cis(2.7, w), 2.2
    P = cerchi(A, r, B, r)[1]
    P = max(cerchi(A, r, B, r), key=abs)
    b.seg(O, 5.2 + 0j); b.seg(O, cis(4.6, w))
    b.arco(O, 2.7, -8, w + 8)
    for z in (A, B):
        t = degrees(phase(P - z))
        b.arco(z, r, t - 14, t + 14)
    b.retta(O, P, 0, 0.9, "curve4")
    b.pt(O, A, B, P)
    b.nome(O, "O", 200); b.nome(A, "A", 270, 14); b.nome(B, "B", 140, 14); b.nome(P, "P", -40, 15)
    # perpendicolare
    P = 2.4 + 2.5j
    q = sqrt(3.1**2 - 2.5**2)
    A, B, r = 2.4 - q + 0j, 2.4 + q + 0j, 2.4
    Q = cerchi(A, r, B, r)[1]
    t = degrees(phase(A - P)) % 360
    c.arco(P, 3.1, t - 12, 540 - t + 12)
    for z in (A, B):
        t = degrees(phase(Q - z))
        c.arco(z, r, t - 14, t + 14)
    c.seg(-0.5 + 0j, 5.3 + 0j); c.retta(P, Q, 0.4, 0.5, "curve4")
    c.pt(A, B, P, Q)
    c.nome(A, "A", 130, 14); c.nome(B, "B", 50, 14); c.nome(P, "P", 0, 14); c.nome(Q, "Q", 0, 16)
    # parallela
    A, B, P = 0j, 3 + 0j, 1.1 + 2.1j
    Q = P + B
    d.arco(P, 3, -14, 14); t = degrees(phase(Q - B)); d.arco(B, abs(P), t - 18, t + 18)
    d.seg(-0.5 + 0j, 4.8 + 0j); d.seg(P, B, "lato tratt"); d.seg(A, P, "sottile"); d.seg(B, Q, "sottile")
    d.seg(P - 1.2, Q + 1.2, "curve4")
    d.pt(A, B, P, Q)
    d.nome(A, "A", 225, 14); d.nome(B, "B", 290, 14); d.nome(P, "P", 120, 14); d.nome(Q, "Q", 60, 15)
    tit = [text(112, 172, "asse di AB", "small"), text(330, 172, "bisettrice", "small"), text(102, 340, "perpendicolare da P", "small"), text(330, 340, "parallela per P", "small")]
    return foglio_svg(440, 350, "Quattro costruzioni con riga e compasso: asse di un segmento, bisettrice di un angolo, perpendicolare da un punto, parallela per un punto.",
                      *F, prima=tit)


# ---------- 3. Quadrilateri ----------
def parallelogramma():
    A, B, D = 0j, 6 + 0j, 1.8 + 3.2j
    C = B + D
    f = Foglio(26, 156, 42)
    f.pol([A, B, C], "f1"); f.pol([A, C, D], "f2")
    f.ang(B, A, C, "w3", 40); f.ang(D, C, A, "w3", 40); f.ang(D, A, C, "w4", 26); f.ang(B, C, A, "w4", 26)
    f.seg(B, D, "lato tratt"); f.seg(A, C)
    f.pt(A, B, C, D, medio(A, C))
    for z, s, g in ((A, "A", 200), (B, "B", -30), (C, "C", 20), (D, "D", 150)):
        f.nome(z, s, g)
    f.nome(medio(A, C), "M", 270, 15)
    return foglio_svg(374, 180, "Parallelogramma ABCD diviso dalla diagonale AC in due triangoli congruenti, con gli angoli alterni interni colorati.", f)


def diagonali():
    fs = []
    R = [0j, 4.4 + 0j, 4.4 + 2.9j, 2.9j]
    L = [0 + 1.7j, 2.5 + 0j, 5 + 1.7j, 2.5 + 3.4j]
    Q = [0j, 3.1 + 0j, 3.1 + 3.1j, 3.1j]
    for k, (T, ox, s) in enumerate(((R, 20, "rettangolo"), (L, 176, "rombo"), (Q, 346, "quadrato"))):
        f = Foglio(ox, 116 if k != 1 else 120, 27)
        M = medio(T[0], T[2])
        f.pol(T, "f1")
        f.seg(T[0], T[2]); f.seg(T[1], T[3])
        f.tac((T[0], M), (M, T[2])); f.tac((T[1], M), (M, T[3]), n=2 if k == 1 else 1)
        if k:
            f.retto(T[1], M, T[2])
        for z, n, g in zip(T, "ABCD", (225, -45, 45, 135) if k != 1 else (180, 270, 0, 90)):
            f.nome(z, n, g)
        f.p.append(text(f.xy(M)[0], 156, s, "small"))
        fs.append(f)
    return foglio_svg(450, 164, "Le diagonali del rettangolo sono uguali, quelle del rombo perpendicolari, quelle del quadrato uguali e perpendicolari.", *fs)


def mediana_ipotenusa():
    C, A, B = 0j, 3 + 0j, 0j
    C, A, B, D = 0j, 3.1j, 5.2 + 0j, 5.2 + 3.1j
    M = medio(A, B)
    f = Foglio(28, 138, 38)
    f.seg(A, D, "lato tratt"); f.seg(B, D, "lato tratt"); f.seg(M, D, "lato tratt")
    f.pol([A, B, C], "f1"); f.seg(C, M, "curve3")
    f.retto(A, C, B)
    f.tac((A, M), (M, B), (C, M), (M, D))
    f.pt(A, B, C, M)
    f.nome(A, "A", 135); f.nome(B, "B", -45); f.nome(C, "C", 225); f.nome(M, "M", 90)
    return foglio_svg(254, 160, "Triangolo rettangolo ABC completato a rettangolo. La mediana CM è metà della diagonale.", f)


def trapezio():
    A, B, C, D, E = 0j, 8 + 0j, 6 + 3.2j, 2 + 3.2j, 4 + 0j
    f = Foglio(28, 156, 40)
    f.pol([A, E, C, D], "f1"); f.pol([E, B, C], "f2")
    f.ang(E, A, D, "w3", 24); f.ang(B, E, C, "w3", 24); f.ang(E, B, C, "w3", 24)
    f.tac((A, D), (E, C), (B, C))
    f.pt(A, B, C, D, E)
    for z, s, g in ((A, "A", 215), (B, "B", -35), (C, "C", 60), (D, "D", 120), (E, "E", 270)):
        f.nome(z, s, g)
    return foglio_svg(376, 182, "Trapezio isoscele ABCD diviso da CE in un parallelogramma e un triangolo isoscele.", f)


def parallele_uguali():
    h = 1.75
    A, B, C = 1.6 + 2 * h * 1j, 1.15 + h * 1j, 0.7 + 0j
    a, b, c = 4 + 2 * h * 1j, 5.5 + h * 1j, 7 + 0j
    D, E = a + (B - A), b + (C - B)
    f = Foglio(24, 170, 42)
    for k in range(3):
        f.seg(h * k * 1j, 7.9 + h * k * 1j, "sottile")
    f.pol([a, D, b], "f2"); f.pol([b, E, c], "f2")
    f.retta(A, C, 0.5, 0.4, "curve"); f.retta(a, c, 0.5, 0.4, "curve4")
    f.tac((A, B), (B, C), (a, D), (b, E)); f.tac((a, b), (b, c), n=2)
    f.pt(A, B, C, a, b, c, D, E)
    for z, s, g in ((A, "A", 150), (B, "B", 150), (C, "C", 150), (a, "A′", 25), (b, "B′", 35), (c, "C′", 35), (D, "D", 225), (E, "E", 240)):
        f.nome(z, s, g, 14)
    f.nome(A + 0.5 * (A - C) / abs(A - C), "t", 20, 11, "v"); f.nome(a + 0.5 * (a - c) / abs(a - c), "u", 170, 11, "v")
    return foglio_svg(378, 204, "Tre parallele a distanza uguale tagliano la retta t in segmenti uguali e la retta u in segmenti uguali; due triangoli congruenti lo mostrano.", f)


def punti_medi():
    B, C, A = 0j, 6.6 + 0j, 2.3 + 4j
    M, N, P = medio(A, B), medio(A, C), medio(B, C)
    f = Foglio(28, 174, 36)
    f.pol([A, B, C], "f1"); f.pol([M, N, P, B], "f2")
    f.tac((A, M), (M, B)); f.tac((A, N), (N, C), n=2); f.tac((M, N), (B, P), (P, C), n=3)
    f.pt(A, B, C, M, N, P)
    for z, s, g in ((A, "A", 90), (B, "B", 200), (C, "C", -20), (M, "M", 160), (N, "N", 30), (P, "P", 270)):
        f.nome(z, s, g, 13)
    return foglio_svg(294, 200, "Triangolo con i punti medi M, N, P dei lati. MNPB è un parallelogramma.", f)


# ---------- 4. Aree ----------
def area_parallelogramma():
    f = Foglio(16, 122, 31)
    h, d = 2.7, 1.5
    A, B, D, C = 0j, 4.6 + 0j, d + h * 1j, 4.6 + d + h * 1j
    f.pol([d + 0j, B, C, D], "f1"); f.pol([A, d + 0j, D], "f2"); f.pol([B, B + d, C], "hole")
    f.seg(d + 0j, D, "lato tratt"); f.retto(D, d + 0j, B)
    f.freccia(1.05 + 0.75j, 5.2 + 0.75j, "ap-1")
    f.mis(d + 0j, D, "h", -10); f.scritta(2.3 - 0.55j, "b")
    h, w, s = 2.3, 3, 4.1
    A, B, E, F, D, C = 0j, w + 0j, h * 1j, w + h * 1j, s + h * 1j, s + w + h * 1j
    a, b = Foglio(262, 74, 23), Foglio(262, 156, 23)
    a.pol([A, B, F, E], "f4"); a.pol([B, F, C], "f2")
    b.pol([A, E, D], "f2"); b.pol([A, B, C, D], "f1")
    for g in (a, b):
        g.nome(A, "A", 225, 11); g.nome(B, "B", -45, 11); g.nome(E, "E", 135, 11); g.nome(C, "C", 45, 11)
    return foglio_svg(450, 182, "A sinistra un parallelogramma diventa un rettangolo spostando un triangolo. A destra la stessa figura ABCE divisa in rettangolo "
                                "più triangolo, oppure in triangolo più parallelogramma.", f, a, b, prima=[punta("ap-1")])


def scivola():
    f = Foglio(80, 148, 38)
    B, C, h = 0j, 4.2 + 0j, 2.9j
    f.seg(-1.6 + h, 7.2 + h, "sottile tratt"); f.seg(-1.6 + 0j, 7.2 + 0j, "sottile")
    for x, c in ((-1, "v2"), (2.7, "v1"), (6.4, "v4")):
        f.pol([B, C, x + h], c)
        f.pt(x + h)
    f.pt(B, C)
    f.nome(B, "B", 250, 14); f.nome(C, "C", 290, 14)
    return foglio_svg(376, 172, "Tre triangoli con la stessa base BC e il terzo vertice su una parallela alla base: hanno la stessa area.", f)


def area_trapezio_rombo():
    f, g = Foglio(14, 118, 29), Foglio(300, 128, 27)
    A, B, C, D = 0j, 5 + 0j, 3.9 + 2.5j, 1.1 + 2.5j
    R = lambda z: B + C - z
    f.pol([A, B, C, D], "f1"); f.pol([R(z) for z in (A, B, C, D)], "f2")
    f.seg(D, D.real + 0j, "lato tratt"); f.mis(D.real + 0j, D, "h", -10)
    f.scritta(2.7 - 0.55j, "B"); f.scritta(B + 1.4 - 0.55j, "b"); f.mis(D, C, "b"); f.mis(C, R(A), "B")
    X, Y = 5, 3.6
    L, S, T, U = 1.6j, 1.8 + 0j, X + 1.6j, 1.8 + Y * 1j
    g.pol([0j, X + 0j, X + Y * 1j, Y * 1j], "f0"); g.pol([L, S, T, U], "f1")
    g.seg(L, T, "lato tratt"); g.seg(S, U, "lato tratt"); g.retto(T, 1.8 + 1.6j, U)
    g.scritta(3.3 + 1.2j, "d₁"); g.scritta(1.35 + 2.4j, "d₂")
    return foglio_svg(446, 146, "A sinistra due trapezi uguali formano un parallelogramma di base B più b. A destra un quadrilatero con diagonali perpendicolari "
                                "occupa metà del rettangolo che lo contiene.", f, g)


def pitagora():
    a, b = 3.9, 2.4
    s = a + b
    f, g = Foglio(18, 214, 30), Foglio(252, 214, 30)
    P = [0j, a + 0j, s + 0j, s + a * 1j, s + s * 1j, b + s * 1j, s * 1j, b * 1j]
    f.pol([P[1], P[3], P[5], P[7]], "f2")
    for t in ((P[0], P[1], P[7]), (P[1], P[2], P[3]), (P[3], P[4], P[5]), (P[5], P[6], P[7])):
        f.pol(t, "f1")
    f.scritta(s / 2 + s / 2 * 1j, "c²", "t2")
    f.mis(P[0], P[1], "a", -11); f.mis(P[1], P[2], "b", -11); f.mis(P[6], P[5], "b", 10); f.mis(P[5], P[4], "a", 10)
    f.nome(medio(P[1], P[7]), "c", 45, 13); f.ang(P[0], P[1], P[7], "w3", 24); f.ang(P[2], P[1], P[3], "w4", 18)
    g.pol([0j, a + 0j, a + a * 1j, a * 1j], "f2"); g.pol([a + a * 1j, s + a * 1j, s + s * 1j, a + s * 1j], "f2")
    for t in ((a + 0j, s + 0j, s + a * 1j), (a + 0j, a + a * 1j, s + a * 1j), (a * 1j, a + a * 1j, a + s * 1j), (a * 1j, s * 1j, a + s * 1j)):
        g.pol(t, "f1")
    g.scritta(a / 2 + a / 2 * 1j, "a²", "t2"); g.scritta((a + b / 2) * (1 + 1j), "b²", "t2")
    g.mis(0j, a + 0j, "a", -11); g.mis(a + 0j, s + 0j, "b", -11); g.mis(s * 1j, a + s * 1j, "a", 10); g.mis(a + s * 1j, s + s * 1j, "b", 10)
    return foglio_svg(460, 236, "Due quadrati di lato a più b con dentro gli stessi quattro triangoli rettangoli: a sinistra resta il quadrato c², a destra i quadrati a² e b².", f, g)


def angolo_apre():
    f, g = Foglio(18, 130, 29), Foglio(260, 130, 29)
    for F, w in ((f, 62), (g, 118)):
        C, B, A = 0j, 5.4 + 0j, cis(3.9, w)
        H = A.real + 0j
        F.pol([A, B, C], "f1")
        F.ang(B, C, A, "w3", 20)
        F.seg(C, H, "lato tratt" if w > 90 else "lato"); F.seg(A, H, "lato tratt"); F.retto(A, H, H + (B - H if w < 90 else -1))
        F.pt(A, B, C, H)
        F.nome(A, "A", 90); F.nome(B, "B", -20); F.nome(C, "C", 270, 14); F.nome(H, "H", 270, 14)
        F.mis(A, B, "c", 10); F.mis(C, A, "b", 10 if w < 90 else -10); F.mis(C if w < 90 else H, H if w < 90 else C, "x", -11, "t2")
        F.nome(medio(A, H), "h", 0 if w < 90 else 180, 9)
        F.scritta((3.7 if w < 90 else 2.7) - 0.5j, "a")
    return foglio_svg(450, 156, "Due triangoli con gli stessi lati a e b: a sinistra angolo in C acuto, con il piede H dentro; a destra ottuso, con H fuori.", f, g)


def triangoli_notevoli():
    f, g = Foglio(34, 146, 34), Foglio(246, 146, 34)
    s = 3.5
    A, B, C, D = 0j, s + 0j, s + s * 1j, s * 1j
    f.pol([A, C, D], "hole"); f.pol([A, B, C], "f1")
    f.ang(B, A, C, "w3", 22, "45°", 40, "small"); f.ang(A, C, B, "w3", 22, "45°", 40, "small"); f.retto(A, B, C)
    f.mis(A, B, "ℓ", -12); f.mis(B, C, "ℓ", -11); f.mis(A, C, "ℓ√2", 17)
    L = 4.4
    B, C, A = 0j, L + 0j, L / 2 + L * sqrt(3) / 2 * 1j
    M = L / 2 + 0j
    g.pol([A, M, C], "hole"); g.pol([A, B, M], "f1")
    g.ang(M, B, A, "w3", 22, "60°", 37, "small"); g.ang(B, A, M, "w4", 30, "30°", 44, "small"); g.retto(A, M, B)
    g.mis(B, A, "ℓ", 11); g.mis(B, M, "ℓ/2", -14); g.mis(A, M, "ℓ√3/2", 24)
    return foglio_svg(430, 172, "Mezzo quadrato con angoli di 45 gradi e diagonale ℓ√2; mezzo triangolo equilatero con angoli di 60 e 30 gradi.", f, g)


def euclide():
    A, B, H = 0j, 5 + 0j, 1.8 + 0j
    C = 1.8 + 2.4j
    E = A + 1j * (C - A)
    D = C + 1j * (C - A)
    Q, R = C - 1j * (C - B) * -1, B - 1j * (C - B) * -1
    Q, R = C + 1j * (C - B) * -1, B + 1j * (C - B) * -1
    G, K, L = -5j, 1.8 - 5j, 5 - 5j
    f = Foglio(88, 176, 29)
    f.pol([A, C, D, E], "f1"); f.pol([C, B, R, Q], "f2")
    f.pol([A, H, K, G], "f1"); f.pol([H, B, L, K], "f2")
    f.pol([A, B, C], "f0")
    f.seg(C, K); f.retto(A, C, B); f.retto(C, H, B)
    for t, c in (((E, B), "curve3 tratt"), ((E, A), "curve3"), ((A, B), "curve3"), ((C, G), "curve4 tratt"), ((A, G), "curve4"), ((A, C), "curve4")):
        f.seg(*t, c)
    f.pt(A, B, C, H, E, G, K)
    for z, s, g in ((A, "A", 205), (B, "B", -25), (C, "C", 90), (H, "H", 320), (E, "E", 180), (D, "D", 90), (G, "G", 200), (K, "K", 270)):
        f.nome(z, s, g, 13 if s not in "AH" else 15)
    return foglio_svg(330, 352, "Triangolo rettangolo ABC con i quadrati sui tre lati. L'altezza CH prolungata divide il quadrato sull'ipotenusa in due rettangoli, "
                                "di area uguale ai quadrati sui cateti.", f)


# ---------- 5. Similitudine ----------
def talete():
    B, C, A = 0j, 6.6 + 0j, 2.4 + 4.6j
    k = 0.56
    D, E = A + k * (B - A), A + k * (C - A)
    fs = []
    for ox, T, c in ((26, B, "f2"), (250, C, "f4")):
        f = Foglio(ox, 152, 27)
        f.pol([A, B, C], "f0"); f.pol([A, D, E], "f1"); f.pol([D, T, E], c)
        f.pt(A, B, C, D, E)
        for z, s, g in ((A, "A", 90), (B, "B", 215), (C, "C", -35), (D, "D", 165), (E, "E", 25)):
            f.nome(z, s, g)
        fs.append(f)
    return foglio_svg(452, 176, "Lo stesso triangolo ABC tagliato da DE parallela a BC: a sinistra il triangolo DBE, a destra il triangolo DCE, con la stessa area.", *fs)


def talete_fascio():
    h = (0, 2.3, 3.7)
    t = lambda y: 0.5 + 0.24 * y + y * 1j
    u = lambda y: 7.4 - 0.85 * y + y * 1j
    f = Foglio(20, 166, 40)
    for y in h:
        f.seg(y * 1j, 8 + y * 1j, "sottile")
    A, B, C = (t(y) for y in reversed(h))
    a, b, c = (u(y) for y in reversed(h))
    sp = A - a
    f.pol([A, C, c + sp], "v1")
    f.retta(A, C, 0.5, 0.35, "curve"); f.retta(a, c, 0.5, 0.35, "curve4"); f.seg(A, c + sp, "curve4 tratt")
    f.pt(A, B, C, a, b, c)
    for z, s, g in ((A, "A", 150), (B, "B", 150), (C, "C", 150), (a, "A′", 30), (b, "B′", 30), (c, "C′", 30)):
        f.nome(z, s, g, 14)
    f.nome(t(4.15), "t", 0, 12, "v"); f.nome(u(4.05), "u", 180, 12, "v")
    return foglio_svg(360, 194, "Tre parallele tagliano le rette t e u in parti proporzionali. Una copia di u parte da A.", f)


def simili():
    B, C, A = 0j, 6.4 + 0j, 2.1 + 4.3j
    k = 0.58
    D, E = A + k * (B - A), A + k * (C - A)
    f, g = Foglio(26, 158, 31), Foglio(284, 158, 31)
    f.pol([A, B, C], "f1"); f.pol([A, D, E], "f2")
    f.ang(B, A, C, "w3", 20); f.ang(A, B, C, "w4", 20); f.ang(A, D, E, "w4", 20)
    f.pt(A, B, C, D, E)
    for z, s, q in ((A, "A", 90), (B, "B", 215), (C, "C", -35), (D, "D", 165), (E, "E", 25)):
        f.nome(z, s, q)
    a, b, c = k * A, 0j, k * C
    g.pol([a, b, c], "f2")
    g.ang(b, a, c, "w3", 20); g.ang(a, b, c, "w4", 20)
    g.pt(a, b, c)
    g.nome(a, "A′", 90); g.nome(b, "B′", 215, 14); g.nome(c, "C′", -35, 14)
    return foglio_svg(426, 184, "Il triangolo ABC con la copia ADE del triangolo piccolo A′B′C′ nell'angolo in A.", f, g)


def euclide_simili():
    A, B, H, C = 0j, 5 + 0j, 1.8 + 0j, 1.8 + 2.4j
    f = Foglio(22, 112, 31)
    f.pol([A, H, C], "f2"); f.pol([H, B, C], "f4")
    f.ang(H, A, C, "w3", 17); f.ang(H, C, B, "w3", 17); f.ang(H, B, C, "w1", 24); f.ang(H, C, A, "w1", 24)
    f.retto(C, H, B); f.pt(A, B, C, H)
    f.nome(A, "A", 215); f.nome(B, "B", -35); f.nome(C, "C", 90); f.nome(H, "H", 270, 13)
    fs, x = [f], 222
    for k, cl, n in ((1, "f1", "CBA"), (0.8, "f4", "HBC"), (0.6, "f2", "HCA")):
        g = Foglio(x, 112, 22)
        v, r, t = 0j, 4 * k + 0j, 3 * k * 1j
        g.pol([v, r, t], cl); g.retto(r, v, t, 6)
        g.ang(v, r, t, "w1", 20 if k > .7 else 17); g.ang(v, t, r, "w3", 14)
        g.nome(v, n[0], 250, 12); g.nome(r, n[1], 290, 12); g.nome(t, n[2], 90)
        x += 88 * k + 18
        fs.append(g)
    return foglio_svg(460, 136, "Un triangolo rettangolo diviso dall'altezza in due triangoli, e i tre triangoli disegnati nella stessa posizione: hanno gli stessi angoli.", *fs)


def aree_simili():
    f = Foglio(24, 176, 84)
    u, v = 1 + 0j, 0.35 + 0.66j
    for i in range(3):
        for j in range(3 - i):
            p = i * v + j * u
            f.pol([p, p + u, p + v], "f2" if (i, j) == (2, 0) else "f1")
            if j < 2 - i:
                f.pol([p + u, p + u + v, p + v], "f0")
    f.mis(0j, 3 + 0j, "3b", -12); f.nome(medio(2 * v, 3 * v), "a", 150); f.nome(medio(0j, 3 * v), "", 150)
    f.nome(2 * v + u / 2, "b", 270, 9)
    f.mis(0j, v, "a", 11); f.mis(v, 2 * v, "a", 11)
    return foglio_svg(300, 200, "Un triangolo con i lati tre volte più lunghi contiene nove copie del triangolo piccolo.", f)


def bisettrice_teorema():
    B, C = 0j, 10 + 0j
    A = 2.75 + sqrt(36 - 2.75**2) * 1j
    D = 4 + 0j
    P, Q = piede(D, A, B), piede(D, A, C)
    f = Foglio(28, 186, 31)
    f.pol([A, B, D], "f1"); f.pol([A, D, C], "f2")
    f.ang(B, A, D, "w3", 30); f.ang(D, A, C, "w3", 30)
    f.seg(D, P, "lato tratt"); f.seg(D, Q, "lato tratt"); f.retto(D, P, A); f.retto(D, Q, A)
    f.pt(A, B, C, D)
    for z, s, g in ((A, "A", 90), (B, "B", 200), (C, "C", -20), (D, "D", 270)):
        f.nome(z, s, g, 13)
    f.mis(B, A, "6", 10); f.mis(A, C, "9", 11); f.scritta(2 - 0.5j, "4"); f.scritta(7 - 0.5j, "6")
    return foglio_svg(372, 212, "Triangolo di lati 6, 9 e 10 con la bisettrice AD, che divide il lato di 10 in parti di 4 e 6.", f)


def baricentro():
    B, C, A = 0j, 8 + 0j, 2.5 + 5j
    M, N, L, G = medio(A, C), medio(A, B), medio(B, C), (A + B + C) / 3
    f = Foglio(28, 212, 38)
    f.pol([A, B, C], "f0"); f.pol([G, B, C], "f1"); f.pol([G, M, N], "f2")
    f.seg(B, M); f.seg(C, N); f.seg(A, L, "lato tratt")
    f.tac((A, N), (N, B)); f.tac((A, M), (M, C), n=2)
    f.pt(A, B, C, M, N, L, G)
    for z, s, g, d in ((A, "A", 90, 12), (B, "B", 200, 12), (C, "C", -20, 12), (M, "M", 35, 13), (N, "N", 150, 13), (G, "G", 262, 17)):
        f.nome(z, s, g, d)
    return foglio_svg(360, 232, "Le tre mediane di un triangolo si incontrano in G. I triangoli GBC e GMN sono simili con rapporto 2.", f)


# ---------- 6. Circonferenza ----------
def corde():
    f, g, r = Foglio(108, 106, 34), Foglio(338, 106, 34), 2.6
    a, b = cis(r, 205), cis(r, 325)
    A, B = cis(r, 212), cis(r, 328)
    M = medio(A, B)
    f.circ(0j, r); f.pol([0j, A, M], "f1"); f.seg(A, B); f.seg(0j, B, "lato tratt")
    f.retto(0j, M, B); f.tac((A, M), (M, B)); f.pt(0j, A, B, M)
    f.nome(0j, "O", 90); f.nome(A, "A", 205); f.nome(B, "B", -25); f.mis(A, 0j, "r", 10); f.nome(medio(0j, M), "d", 0, 9)
    A, B, C = cis(r, 200), cis(r, 120), cis(r, 15)
    g.circ(0j, r); g.seg(A, B, "curve"); g.seg(B, C, "curve")
    for u, v in ((A, B), (B, C)):
        m = medio(u, v)
        g.retta(m, 0j, 0.9, 1.1, "curve4 tratt"); g.retto(0j, m, v, 7)
    g.tac((A, medio(A, B)), (medio(A, B), B)); g.tac((B, medio(B, C)), (medio(B, C), C), n=2)
    g.pt(A, B, C, 0j)
    g.nome(A, "A", 200); g.nome(B, "B", 120); g.nome(C, "C", 15); g.nome(0j, "O", 0, 15)
    return foglio_svg(446, 212, "A sinistra una corda AB con la perpendicolare dal centro. A destra la circonferenza per tre punti A, B, C: il centro è l'incontro di due assi.", f, g)


def tangenti():
    r, P = 2, 5.4 + 0j
    w = degrees(phase(complex(r / 5.4, sqrt(1 - (r / 5.4) ** 2))))
    T, S = cis(r, w), cis(r, -w)
    f = Foglio(106, 110, 42)
    f.circ(0j, r)
    f.pol([0j, T, P], "v1"); f.pol([0j, S, P], "v1")
    f.ang(0j, P, T, "w3", 40); f.ang(0j, P, S, "w3", 40)
    f.retta(P, T, 0, 1.2); f.retta(P, S, 0, 1.2)
    f.retto(0j, T, P); f.retto(0j, S, P)
    f.tac((P, T), (P, S), n=2); f.tac((0j, T), (0j, S))
    f.pt(0j, T, S, P)
    f.nome(0j, "O", 180); f.nome(T, "T", 75, 13); f.nome(S, "S", -75, 13); f.nome(P, "P", 0)
    return foglio_svg(360, 220, "Le due tangenti da un punto esterno P toccano la circonferenza in T e S. I triangoli OTP e OSP sono rettangoli e congruenti.", f)


def tre_casi():
    fs = []
    for k, (v, a, b) in enumerate(((180, 62, 0), (200, 75, -28), (150, 62, 8))):
        f = Foglio(78 + 152 * k, 84, 58)
        V, A, B = cis(1, v), cis(1, a), cis(1, b)
        f.circ(0j, 1)
        f.ang(A, 0j, B, "w2", 17); f.ang(A, V, B, "w1", 25)
        if k:
            f.seg(V, -V, "lato tratt")
        f.seg(V, A, "curve"); f.seg(V, B, "curve"); f.seg(0j, A, "curve2"); f.seg(0j, B, "curve2")
        if k == 0:
            f.seg(V, 0j, "curve"); f.tac((V, 0j), (0j, A))
        f.pt(V, A, B, 0j)
        f.nome(V, "V", v); f.nome(A, "A", a); f.nome(B, "B", b); f.nome(0j, "O", 255 if k != 2 else 230, 13)
        fs.append(f)
    return foglio_svg(460, 166, "Angolo alla circonferenza in V e angolo al centro in O sullo stesso arco, in tre posizioni: O su un lato, dentro l'angolo, fuori dall'angolo.", *fs)


def conseguenze_angolo():
    f, g, h = (Foglio(78 + 152 * k, 88, 58) for k in range(3))
    for F in (f, g, h):
        F.circ(0j, 1)
    A, B = cis(1, 215), cis(1, 325)
    for v in (50, 95, 145):
        V = cis(1, v)
        f.seg(V, A, "curve"); f.seg(V, B, "curve"); f.ang(A, V, B, "w1", 17); f.pt(V)
    f.pt(A, B); f.nome(A, "A", 215); f.nome(B, "B", -35)
    A, B = -1 + 0j, 1 + 0j
    g.seg(A, B)
    for v in (62, 125):
        V = cis(1, v)
        g.seg(V, A, "curve"); g.seg(V, B, "curve"); g.retto(A, V, B); g.pt(V)
    g.pt(A, B, 0j); g.nome(A, "A", 180); g.nome(B, "B", 0); g.nome(0j, "O", 270, 13)
    A, B, V = -1j, cis(1, 15), cis(1, 145)
    h.ang(A + 1, A, B, "w1", 24); h.ang(A, V, B, "w1", 20); h.ang(0j, A, B, "w2", 22)
    h.seg(A - 1.05, A + 1.15); h.seg(A, B, "curve"); h.seg(V, A, "curve"); h.seg(V, B, "curve")
    h.seg(0j, A, "lato tratt"); h.seg(0j, B, "lato tratt"); h.pt(A, B, V, 0j)
    h.nome(A, "A", 270, 13); h.nome(B, "B", 15); h.nome(0j, "O", 120)
    h.nome(A, "ε", 73, 31)
    return foglio_svg(460, 168, "Tre figure: tre angoli alla circonferenza uguali sullo stesso arco; due angoli retti in una semicirconferenza; l'angolo tra tangente e corda "
                                "uguale a quello alla circonferenza.", f, g, h)


def quadrilateri_cerchio():
    f, g = Foglio(104, 100, 80), Foglio(330, 104, 56)
    A, B, C, D = (cis(1, w) for w in (205, 300, 25, 115))
    f.arco(0j, 1, 25, 205, "curve"); f.arco(0j, 1, 205, 385, "curve2")
    f.pol([A, B, C, D], "f0"); f.ang(A, B, C, "w1", 20); f.ang(A, D, C, "w2", 20)
    f.seg(0j, A, "lato tratt"); f.seg(0j, C, "lato tratt"); f.pt(A, B, C, D, 0j)
    for z, s, w in ((A, "A", 205), (B, "B", 300), (C, "C", 25), (D, "D", 115)):
        f.nome(z, s, w)
    f.nome(0j, "O", 285, 14)
    t = [255, 352, 68, 160]
    T = [cis(1, w) for w in t]
    V = []
    for k in range(4):
        d = ((t[(k + 1) % 4] - t[k]) % 360) / 2
        V.append(cis(1 / cos(radians(d)), t[k] + d))
    g.circ(0j, 1, "sottile")
    for k, c in enumerate(("curve", "curve2", "curve4", "curve3")):
        g.seg(V[k], T[k], c); g.seg(V[k], T[(k + 1) % 4], c)
    g.pt(*T)
    for z, s in zip(V, "BCDA"):
        g.nome(z, s, degrees(phase(z)), 12)
    return foglio_svg(444, 206, "A sinistra un quadrilatero inscritto, con gli angoli opposti B e D. A destra un quadrilatero circoscritto, con i segmenti di tangente uguali dello stesso colore.", f, g)


def _secante(P, w, r):
    """Punti in cui la retta per P in direzione w gradi taglia la circonferenza di centro 0 e raggio r, il più vicino per primo."""
    M, d = piede(0j, P, P + cis(1, w)), cis(1, w)
    q = sqrt(r * r - abs(M) ** 2)
    return sorted((M + q * d, M - q * d), key=lambda z: abs(z - P))


def potenza():
    f, g, r = Foglio(92, 96, 33), Foglio(360, 96, 33), 2.3
    P = -0.55 + 0.35j
    A, B = _secante(P, 20, r)
    C, D = _secante(P, 118, r)
    f.circ(0j, r)
    f.pol([P, A, D], "v1"); f.pol([P, C, B], "v2")
    f.ang(P, D, A, "w3", 24); f.ang(P, B, C, "w3", 24)
    f.pt(P, A, B, C, D)
    for z, s in ((A, "A"), (B, "B"), (C, "C"), (D, "D")):
        f.nome(z, s, degrees(phase(z)))
    f.nome(P, "P", 330, 14)
    P = -6 + 0j
    A, B = _secante(P, 15, r)
    C, D = _secante(P, -11, r)
    g.circ(0j, r)
    g.pol([P, A, D], "v1"); g.pol([P, C, B], "v2")
    g.ang(P, D, A, "w3", 24); g.ang(P, B, C, "w3", 24)
    g.pt(P, A, B, C, D)
    g.nome(P, "P", 180)
    for z, s, w in ((A, "A", 125), (B, "B", 40), (C, "C", 235), (D, "D", -30)):
        g.nome(z, s, w, 13)
    return foglio_svg(450, 192, "Due corde per un punto P interno e due secanti per un punto P esterno, con i triangoli simili PAD e PCB.", f, g)


def punti_notevoli():
    B, C, A = 0j, 5 + 0j, 1.7 + 4j
    O, I, G = circocentro(A, B, C), incentro(A, B, C), (A + B + C) / 3
    H = A + B + C - 2 * O
    F = [Foglio(x, y, 27) for y in (152, 338) for x in (46, 262)]
    T = ((A, "A", 90), (B, "B", 215), (C, "C", -35))
    lati = ((A, B), (B, C), (C, A))
    for k, f in enumerate(F):
        f.pol([A, B, C], "f1")
        if k == 0:
            f.circ(O, abs(O - A), "sottile tratt")
            for u, v in lati:
                m = medio(u, v)
                f.retta(m, O, 0.5, 0.5, "curve2"); f.retto(O, m, v, 6)
        elif k == 1:
            f.circ(I, abs(I - piede(I, B, C)), "sottile tratt")
            for v in (A, B, C):
                u, w = [z for z in (A, B, C) if z != v]
                f.seg(v, inter(v, I, u, w), "curve2")
        elif k == 2:
            for v, (u, w) in ((A, (B, C)), (B, (C, A)), (C, (A, B))):
                f.seg(v, medio(u, w), "curve2")
        else:
            for v, (u, w) in ((A, (B, C)), (B, (C, A)), (C, (A, B))):
                f.seg(v, piede(v, u, w), "curve2"); f.retto(v, piede(v, u, w), u, 6)
        z, s = ((O, "O"), (I, "I"), (G, "G"), (H, "H"))[k]
        f.pt(z, cls="pt3", r=4.6)
        f.nome(z, s, (0, -20, 0, 10)[k], (16, 16, 15, 15)[k], "t3")
        for v, s, g in T:
            f.nome(v, s, g)
        f.p.append(text(f.xy(2.5)[0], f.oy + 30, ("assi", "bisettrici", "mediane", "altezze")[k], "small"))
    return foglio_svg(440, 376, "Lo stesso triangolo quattro volte, con i tre assi e il circocentro, le tre bisettrici e l'incentro, le tre mediane e il baricentro, le tre altezze e l'ortocentro.", *F)


def ortocentro():
    B, C, A = 0j, 5 + 0j, 1.8 + 3.4j
    a, b, c = B + C - A, A + C - B, A + B - C
    H = A + B + C - 2 * circocentro(A, B, C)
    f = Foglio(100, 112, 25)
    f.pol([a, b, c], "f2"); f.pol([A, B, C], "f1")
    for v, (u, w) in ((A, (B, C)), (B, (C, A)), (C, (A, B))):
        f.seg(v, piede(v, u, w), "curve4"); f.retto(H, v, c if v != C else a, 7)
    f.tac((c, A), (A, b)); f.tac((c, B), (B, a), n=2); f.tac((a, C), (C, b), n=3)
    f.pt(A, B, C); f.pt(H, cls="pt3", r=4.4)
    f.nome(A, "A", 90); f.nome(B, "B", 200); f.nome(C, "C", 0); f.nome(H, "H", 210, 14, "t3")
    return foglio_svg(290, 212, "Il triangolo ABC dentro il triangolo grande ottenuto con le parallele ai lati: le altezze del piccolo sono gli assi del grande.", f)


def raggio_circoscritta():
    A, B, C = (cis(1, w) for w in (108, 205, 335))
    D, H = -A, piede(A, B, C)
    f = Foglio(112, 108, 84)
    f.circ(0j, 1, "sottile")
    f.pol([A, B, H], "f1"); f.pol([A, D, C], "f2"); f.seg(B, C)
    f.ang(A, B, H, "w3", 20); f.ang(A, D, C, "w3", 20)
    f.retto(A, H, B); f.retto(A, C, D); f.pt(A, B, C, D, H, 0j)
    for z, s, w in ((A, "A", 108), (B, "B", 205), (C, "C", -25), (D, "D", 288), (H, "H", 250), (0j, "O", 20)):
        f.nome(z, s, w, 12 if s != "H" else 14)
    return foglio_svg(224, 222, "Un triangolo ABC inscritto, con l'altezza AH e il diametro AD. I triangoli ABH e ADC sono simili.", f)


def raddoppio():
    f = Foglio(36, 112, 176)
    A, B, T, M = cis(1, 30), cis(1, -30), 1 + 0j, cos(radians(30)) + 0j
    f.arco(0j, 1, -36, 36, "sottile")
    f.seg(0j, A); f.seg(0j, B); f.seg(0j, T, "lato tratt")
    f.seg(A, B, "curve"); f.pol([A, M, T], "v2"); f.seg(T, B, "curve2"); f.seg(A, T, "curve2")
    f.retto(A, M, 0j); f.pt(0j, A, B, T, M)
    f.nome(0j, "O", 180); f.mis(0j, A, "1", 10); f.nome(M / 2, "m", 270, 11); f.nome(M - 0.25j, "s", 180, 10, "t1")
    f.nome(medio(A, T), "t", 20, 11, "t2"); f.nome(medio(B, T), "t", -20, 11, "t2"); f.nome(medio(M, A), "s/2", 180, 15, "t1")
    f.p.append(text(f.xy(1)[0] + 12, 116, "1 − m", "small", "start"))
    return foglio_svg(274, 224, "Uno spicchio di circonferenza di raggio 1: il lato s del poligono di n lati e i due lati t del poligono di 2n lati.", f)


def fette():
    n, r = 16, 62
    w = 360 / n
    f = Foglio(74, 76, r)
    for k in range(n):
        a, b = f.xy(cis(1, k * w)), f.xy(cis(1, (k + 1) * w))
        f.p.append(path(f"M{_f(f.ox)} {_f(f.oy)}L{_f(a[0])} {_f(a[1])}A{r} {r} 0 0 0 {_f(b[0])} {_f(b[1])}Z", "f1" if k % 2 else "f2"))
    f.p.append(text(74, 160, "cerchio", "small"))
    q = 2 * cis(1, w / 2).imag * r   # corda di uno spicchio
    hh = r * cos(radians(w / 2))
    g, x0, y0 = Foglio(0, 0, 1), 178, 76 + r / 2
    for k in range(n):
        x = x0 + q / 2 * k
        if k % 2 == 0:       # punta in alto
            P = (x + q / 2, y0 - r), (x, y0 - r + hh), (x + q, y0 - r + hh)
            g.p.append(path(f"M{_f(P[0][0])} {_f(P[0][1])}L{_f(P[1][0])} {_f(P[1][1])}A{r} {r} 0 0 0 {_f(P[2][0])} {_f(P[2][1])}Z", "f2"))
        else:
            P = (x + q / 2, y0 - r + hh), (x, y0 - r), (x + q, y0 - r)
            g.p.append(path(f"M{_f(P[0][0])} {_f(P[0][1])}L{_f(P[1][0])} {_f(P[1][1])}A{r} {r} 0 0 1 {_f(P[2][0])} {_f(P[2][1])}Z", "f1"))
    L = q / 2 * (n + 1)
    g.p += [path(f"M{x0} {_f(y0 + 10)}v6H{_f(x0 + q / 2 * n)}v-6", "tick"), text(x0 + L / 2 - 6, y0 + 32, "πr"), text(x0 + L + 10, y0 - r / 2 + 4, "r")]
    return foglio_svg(410, 168, "Un cerchio diviso in sedici spicchi e gli stessi spicchi messi in fila, alternati: formano quasi un rettangolo di lati pi greco r e r.", f, g)


def regolari():
    fs = []
    for k, n in enumerate((3, 4, 6)):
        f = Foglio(78 + 150 * k, 76, 62)
        V = [cis(1, 270 - 180 / n + 360 / n * j) for j in range(n)]
        M = medio(V[0], V[1])
        f.circ(0j, 1, "sottile"); f.pol(V, "f1")
        if n == 6:
            for z in V:
                f.seg(0j, z, "sottile")
        f.pol([0j, M, V[1]], "f2"); f.retto(0j, M, V[1], 7)
        f.pt(0j); f.mis(0j, V[1], "r", 9 if n != 3 else 8)
        f.p.append(text(f.ox, 156, ("triangolo", "quadrato", "esagono")[k], "small"))
        fs.append(f)
    return foglio_svg(456, 164, "Triangolo equilatero, quadrato ed esagono regolare inscritti in circonferenze uguali, con raggio e apotema.", *fs)


def pentagono():
    f = Foglio(112, 104, 88)
    A, B, C, D, E = (cis(1, w) for w in (162, 90, 18, -54, -126))
    P = inter(A, C, B, E)
    f.circ(0j, 1, "sottile tratt"); f.pol([A, B, C, D, E], "f0")
    f.pol([A, B, P], "f2"); f.pol([B, C, P], "f1")
    f.seg(A, C); f.seg(B, E)
    for a, v, b in ((B, A, P), (B, C, P), (A, B, P)):
        f.ang(a, v, b, "w3", 24)
    f.ang(C, B, P, "w4", 20); f.ang(B, P, C, "w4", 16)
    f.pt(A, B, C, D, E, P)
    for z, s, w in ((A, "A", 162), (B, "B", 90), (C, "C", 18), (D, "D", -54), (E, "E", -126), (P, "P", 232)):
        f.nome(z, s, w, 13)
    return foglio_svg(224, 200, "Pentagono regolare ABCDE con le diagonali AC e BE che si tagliano in P.", f)


# ---------- 7. Movimenti ----------
def movimenti():
    T = [0j, 1.6 + 0.2j, 0.5 + 1.1j]
    f, g, h = Foglio(22, 110, 30), Foglio(196, 112, 30), Foglio(356, 112, 30)
    v = 2 + 1.5j
    f.pol(T, "f1"); f.pol([z + v for z in T], "f2")
    for z in T:
        f.freccia(z, z + 0.97 * v, "mv-1", "arc")
    S = [z + 1.1 + 0.1j for z in T]
    R = [z * cis(1, 80) for z in S]
    g.pol(S, "f1"); g.pol(R, "f2")
    for z in S:
        g.arco(0j, abs(z), degrees(phase(z)), degrees(phase(z)) + 80, "sottile tratt")
    g.pt(0j, cls="pt3"); g.nome(0j, "O", 225)
    S = [z + 1.55 + 0.9j for z in T]
    a, b = 1.4 - 0.4j, 1.4 + 0j
    a, b = 1.25 - 0.3j, 2.0 + 3j
    S = [-0.3 + 1j, 0.9 + 0.5j, 0.5 + 2j]
    h.seg(a, b, "curve3")
    for z in S:
        h.seg(z, ribalta(z, a, b), "sottile tratt")
    h.pol(S, "f1"); h.pol([ribalta(z, a, b) for z in S], "f2")
    tit = [text(70, 144, "traslazione", "small"), text(212, 144, "rotazione", "small"), text(400, 144, "simmetria", "small")]
    return foglio_svg(460, 152, "Un triangolo e la sua immagine per traslazione, per rotazione di 80 gradi attorno a un punto, e per simmetria rispetto a una retta.",
                      f, g, h, prima=[punta("mv-1")] + tit)


def due_simmetrie():
    f, g = Foglio(14, 116, 28), Foglio(296, 122, 32)
    S = [0j, 1.5 + 0.4j, 0.5 + 1.6j]
    for x in (2, 4.6):
        f.seg(x - 0.5j, x + 2.6j, "curve3")
    R1 = [ribalta(z, 2 + 0j, 2 + 1j) for z in S]
    R2 = [ribalta(z, 4.6 + 0j, 4.6 + 1j) for z in R1]
    for U, c in ((S, "f1"), (R1, "f2"), (R2, "f4")):
        f.pol(U, c)
    f.freccia(-0.0 + 2.2j, 5.2 + 2.2j, "ds-1", "arc4") if False else None
    f.p.append(path("M{} {}h{}".format(*(_f(v) for v in f.xy(2 - 0.85j)), _f(2.6 * 28)), "tick"))
    f.scritta(3.3 - 1.2j, "m")
    w = 38
    S = [z + 1.5 - 0.95j for z in (0j, 1.5 + 0.1j, 0.9 + 0.75j)]
    R1 = [ribalta(z, 0j, 1 + 0j) for z in S]
    R2 = [ribalta(z, 0j, cis(1, w)) for z in R1]
    g.seg(-0.5 + 0j, 4 + 0j, "curve3"); g.seg(cis(-0.5, w), cis(4, w), "curve3")
    g.ang(1 + 0j, 0j, cis(1, w), "w3", 24, "α", 36)
    for U, c in ((S, "f1"), (R1, "f2"), (R2, "f4")):
        g.pol(U, c)
    g.pt(0j)
    return foglio_svg(450, 162, "Un triangolo ribaltato due volte: con assi paralleli a distanza m il risultato è una traslazione, con assi che formano un angolo alfa è una rotazione.", f, g)


def cammino():
    A, B = 0.6 + 2.2j, 7.2 + 3.1j
    b = B.conjugate()
    P = inter(A, b, 0j, 1 + 0j)
    Q = 5.1 + 0j
    f = Foglio(20, 148, 42)
    x, y = f.xy(0j)
    f.p.append(f'<rect class="acqua" x="{x}" y="{y}" width="{8 * 42}" height="26"/>')
    f.seg(0j, 8 + 0j, "curve")
    f.ang(0j, P, A, "w3", 26); f.ang(8 + 0j, P, B, "w3", 26); f.ang(8 + 0j, P, b, "w3", 26)
    f.seg(A, Q, "sottile tratt"); f.seg(Q, B, "sottile tratt"); f.seg(Q, b, "sottile tratt")
    f.seg(A, P, "curve4"); f.seg(P, B, "curve4"); f.seg(P, b, "curve2 tratt"); f.seg(B, b, "sottile")
    f.retto(B, B.real + 0j, 0j); f.tac((B, B.real + 0j), (B.real + 0j, b), n=2)
    f.pt(A, B, b, P, Q)
    f.nome(A, "A", 90); f.nome(B, "B", 90); f.nome(b, "B′", 270, 13); f.nome(P, "P", 250, 15); f.nome(8 + 0j, "r", 60, 13, "v")
    return foglio_svg(376, 306, "Due punti A e B dalla stessa parte di una retta. Il segmento da A al simmetrico B′ taglia la retta nel punto P del cammino più breve.", f)


def omotetia():
    S = [2 + 0.5j, 3.5 + 0.9j, 2.3 + 1.8j]
    f = Foglio(96, 176, 42)
    for z in S:
        f.seg(-0.5 * z, 2 * z, "sottile tratt")
    f.pol([2 * z for z in S], "f2"); f.pol(S, "f1"); f.pol([-0.5 * z for z in S], "f4")
    f.pt(0j, cls="pt3"); f.nome(0j, "O", 125, 13)
    f.pt(*S); f.pt(*[2 * z for z in S])
    f.nome(S[0], "P", -50, 13); f.nome(S[1], "Q", -30, 13); f.nome(2 * S[0], "P′", -50, 14); f.nome(2 * S[1], "Q′", -30, 14)
    return foglio_svg(420, 226, "Un triangolo blu, la sua immagine doppia in giallo e quella dimezzata e capovolta in verde, rispetto al centro O.", f)


def eulero():
    B, C, A = 0j, 8 + 0j, 2.1 + 5.9j
    O, G = circocentro(A, B, C), (A + B + C) / 3
    H = A + B + C - 2 * O
    L, M, N = medio(B, C), medio(A, C), medio(A, B)
    f = Foglio(28, 256, 39)
    f.pol([A, B, C], "f1"); f.pol([L, M, N], "f2")
    f.seg(A, piede(A, B, C), "sottile tratt"); f.seg(L, O, "sottile tratt")
    f.retto(A, piede(A, B, C), B); f.retto(O, L, C)
    f.retta(H, O, 1.1, 1.1, "curve3")
    f.pt(A, B, C, L, M, N); f.pt(H, G, O, cls="pt3", r=4.4)
    for z, s, g in ((A, "A", 90), (B, "B", 200), (C, "C", -20), (L, "L", 270)):
        f.nome(z, s, g)
    f.nome(H, "H", 75, 14, "t3"); f.nome(G, "G", 75, 14, "t3"); f.nome(O, "O", 75, 14, "t3")
    return foglio_svg(366, 282, "Ortocentro H, baricentro G e circocentro O di un triangolo stanno su una retta. In giallo il triangolo dei punti medi.", f)


# ---------- Esercizi ----------
def es_errore():
    B, C, A, D = 0j, 6 + 0j, 3 + 3.4j, 4.2 + 0j
    f = Foglio(28, 138, 34)
    f.pol([A, B, D], "f1"); f.pol([A, D, C], "f2")
    f.ang(A, B, D, "w3", 22); f.ang(A, C, D, "w3", 22); f.tac((A, B), (A, C))
    f.pt(A, B, C, D)
    for z, s, g in ((A, "A", 90), (B, "B", 200), (C, "C", -20), (D, "D", 270)):
        f.nome(z, s, g, 13)
    return foglio_svg(260, 164, "Triangolo isoscele ABC con un punto D sulla base, diverso dal punto medio.", f)


def es_lune():
    A, B, C = 0j, 5 + 0j, 1.8 + 2.4j
    f = Foglio(56, 142, 36)
    for a, b in ((C, A), (B, C)):
        g = degrees(phase(a - b))
        f.arco(medio(a, b), abs(a - b) / 2, g, g + 180, "f2", chiuso=True)
    f.arco(medio(A, B), 2.5, 0, 180, "vela", chiuso=True)
    f.arco(medio(A, B), 2.5, 0, 180, "lato")
    f.pol([A, B, C], "f1"); f.retto(A, C, B)
    f.mis(B, C, "a", 10); f.mis(C, A, "b", 10); f.mis(A, B, "c", -12)
    return foglio_svg(290, 166, "Triangolo rettangolo con tre semicirconferenze sui lati. Tra le due piccole e quella grande restano due lune gialle.", f)
