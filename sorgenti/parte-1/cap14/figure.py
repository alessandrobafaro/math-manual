"""Figure del Capitolo 14. Ogni funzione restituisce un <svg>; nel testo si richiama con <!--FIG:nome-->.

Colori fissi. Parte 1: primo vettore blu, secondo giallo, risultato (somma, proiezione) verde, perpendicolare rosso.
Parti 2 e 3: piani blu e gialli, normali e perpendicolari rosse, risultato (sezione, proiezione) verde.
Parte 4: solido blu, solido di confronto giallo, sezioni verdi, altezze rosse.

Lo spazio si disegna sempre con la stessa assonometria ortogonale: si guarda da davanti (l'asse x viene
verso il lettore, a sinistra), un po' dall'alto. Le parti nascoste sono calcolate, non decise a occhio:
un punto è nascosto se la semiretta che va verso l'occhio incontra una delle superfici indicate.
"""
from math import acos, atan2, cos, degrees, pi, radians, sin, sqrt

from disegno import MENO, Piano, _f, angolo_retto, arco_angolo, circle, line, path, poligono, punta, svg, text

FI, EL = radians(28), radians(21)
DES = (-sin(FI), cos(FI), 0.0)
SU = (-sin(EL) * cos(FI), -sin(EL) * sin(FI), cos(EL))
OCCHIO = (cos(EL) * cos(FI), cos(EL) * sin(FI), sin(EL))


# --- conti con i vettori ---------------------------------------------------------------------------
def dot(a, b):
    return sum(p * q for p, q in zip(a, b))


def piu(a, b, t=1.0):
    """a + t·b"""
    return tuple(p + t * q for p, q in zip(a, b))


def meno(a, b):
    return tuple(p - q for p, q in zip(a, b))


def per(t, a):
    return tuple(t * p for p in a)


def croce(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def mod(a):
    return sqrt(dot(a, a))


def uno(a):
    return per(1 / mod(a), a)


# --- che cosa nasconde un punto ---------------------------------------------------------------------
def dietro_poligono(p, q, eps=1e-6):
    """Vero se dal punto p, andando verso l'occhio, si attraversa il poligono convesso piano q."""
    n = croce(meno(q[1], q[0]), meno(q[2], q[0]))
    d = dot(n, OCCHIO)
    if abs(d) < 1e-9 * mod(n):
        return False
    lam = dot(n, meno(q[0], p)) / d
    if lam < eps:
        return False
    x, segno = piu(p, OCCHIO, lam), 0
    for i in range(len(q)):
        s = dot(n, croce(meno(q[(i + 1) % len(q)], q[i]), meno(x, q[i])))
        if abs(s) > 1e-9:
            if segno and s * segno < 0:
                return False
            segno = s
    return True


def dietro_sfera(c, r):
    def f(p):
        w = meno(p, c)
        b, k = dot(w, OCCHIO), dot(w, w) - r * r
        return b * b - k > 0 and -b + sqrt(b * b - k) > 1e-3
    return f


class Spazio:
    """Disegna in assonometria: u pixel per unità, origine nel punto (ox, oy) del disegno."""

    def __init__(self, u, ox, oy):
        self.u, self.ox, self.oy = u, ox, oy

    def P(self, p):
        return self.ox + self.u * dot(p, DES), self.oy - self.u * dot(p, SU)

    def d(self, punti, chiuso=False):
        return "M" + "L".join(f"{_f(x)} {_f(y)}" for x, y in map(self.P, punti)) + ("Z" if chiuso else "")

    def faccia(self, punti, cls="b1"):
        return path(self.d(punti, True), cls)

    def curva(self, f, a, b, cls="l0", davanti=(), passi=160, nascosto=" nas"):
        """Curva f(t); tratteggiata dove una superficie di «davanti» (poligoni o funzioni) la copre."""
        def coperto(t):
            p = f(t)
            return any(o(p) if callable(o) else dietro_poligono(p, o) for o in davanti)
        ts = [a + (b - a) * k / passi for k in range(passi + 1)]
        tratti, inizio = [], a
        stato = coperto((ts[0] + ts[1]) / 2)
        for k in range(1, passi):
            nuovo = coperto((ts[k] + ts[k + 1]) / 2)
            if nuovo != stato:
                lo, hi = (ts[k - 1] + ts[k]) / 2, (ts[k] + ts[k + 1]) / 2
                for _ in range(30):
                    m = (lo + hi) / 2
                    lo, hi = (m, hi) if coperto(m) == stato else (lo, m)
                tratti.append((inizio, hi, stato))
                inizio, stato = hi, nuovo
        tratti.append((inizio, b, stato))
        out = []
        for x, y, nas in tratti:
            if nas and nascosto is None:
                continue
            q = [x] + [t for t in ts if x < t < y] + [y]
            out.append(path(self.d([f(t) for t in q]), cls + (nascosto if nas else "")))
        return "".join(out)

    def tratto(self, a, b, cls="l0", davanti=(), nascosto=" nas"):
        """Segmento da a a b, tratteggiato dove è coperto."""
        def pezzo(t):
            return piu(a, meno(b, a), t)
        s = self.curva(pezzo, 0, 1, cls, davanti, 120, nascosto)
        import re
        # un segmento non ha bisogno dei punti intermedi
        return re.sub(r'd="(M[\d.\- ]+)(?:L[\d.\- ]+)*(L[\d.\- ]+)"', r'd="\1\2"', s)

    def vettore(self, a, b, mid, cls="l1", davanti=()):
        """Freccia da a a b; la parte coperta è tratteggiata."""
        (x1, y1), (x2, y2) = self.P(a), self.P(b)
        punta_ = f'<line class="{cls}" x1="{_f(x1 + 0.6 * (x2 - x1))}" y1="{_f(y1 + 0.6 * (y2 - y1))}" x2="{_f(x2)}" y2="{_f(y2)}" marker-end="url(#{mid})"/>'
        if davanti:
            return self.tratto(a, piu(a, meno(b, a), 0.62), cls, davanti) + punta_
        return f'<line class="{cls}" x1="{_f(x1)}" y1="{_f(y1)}" x2="{_f(x2)}" y2="{_f(y2)}" marker-end="url(#{mid})"/>'

    def nome(self, p, s, dx=0, dy=0, cls="", anchor="middle"):
        x, y = self.P(p)
        return text(x + dx, y + dy, s, cls, anchor)

    def punto(self, p, s="", dx=8, dy=-7, cls="", anchor="start", pt="pt", r=3.6):
        x, y = self.P(p)
        return circle(x, y, r, pt) + (text(x + dx, y + dy, s, cls, anchor) if s else "")

    def retto(self, p, a, b, d=0.3, cls="l0 fine"):
        """Quadratino di angolo retto in p, tra le direzioni a e b."""
        a, b = per(d, uno(a)), per(d, uno(b))
        return path(self.d([piu(p, a), piu(piu(p, a), b), piu(p, b)]), cls)

    def arco(self, p, a, b, r, cls="l2", nome="", k=1.35, dx=0, dy=4, ctesto=""):
        """Arco di raggio r che segna l'angolo tra le direzioni a e b."""
        a, b = uno(a), uno(b)
        w = acos(max(-1, min(1, dot(a, b))))
        g = lambda t, q=r: piu(p, piu(per(sin((1 - t) * w) / sin(w), a), per(sin(t * w) / sin(w), b)), q)
        s = self.curva(g, 0, 1, cls, (), 24)
        return s + (self.nome(g(0.5, r * k), nome, dx, dy, ctesto) if nome else "")

    def cerchio(self, c, r, cls="l0", davanti=(), a=(1, 0, 0), b=(0, 1, 0), da=0.0, fino=2 * pi, nascosto=" nas"):
        return self.curva(lambda t: piu(piu(c, a, r * cos(t)), b, r * sin(t)), da, fino, cls, davanti, 180, nascosto)

    def disco(self, c, r, cls="b1", a=(1, 0, 0), b=(0, 1, 0)):
        return self.faccia([piu(piu(c, a, r * cos(t)), b, r * sin(t)) for t in (2 * pi * k / 72 for k in range(72))], cls)

    def poliedro(self, V, F, cls="1", davanti=(), riempi=True, extra=""):
        """Poliedro convesso: facce visibili colorate, spigoli nascosti tratteggiati."""
        c = per(1 / len(V), tuple(map(sum, zip(*V))))
        vis = []
        for f in F:
            q = [V[i] for i in f]
            n = croce(meno(q[1], q[0]), meno(q[2], q[0]))
            if dot(n, meno(q[0], c)) < 0:
                n = per(-1, n)
            vis.append(dot(n, OCCHIO) > 1e-9)
        s = "".join(self.faccia([V[i] for i in f], f"b{cls}{extra}") for f, v in zip(F, vis) if v) if riempi else ""
        spigoli = {}
        for f, v in zip(F, vis):
            for i, j in zip(f, f[1:] + f[:1]):
                k = (min(i, j), max(i, j))
                spigoli[k] = spigoli.get(k, False) or v
        for visibile in (False, True):
            for (i, j), v in spigoli.items():
                if v == visibile:
                    s += self.tratto(V[i], V[j], f"l{cls}", davanti) if v else path(self.d([V[i], V[j]]), f"l{cls} nas")
        return s


def scatola(x0, y0, z0, dx, dy, dz):
    """Vertici e facce di una scatola con gli spigoli paralleli agli assi."""
    V = [(x0 + i * dx, y0 + j * dy, z0 + k * dz) for k in (0, 1) for j in (0, 1) for i in (0, 1)]
    return V, [[0, 1, 3, 2], [4, 5, 7, 6], [0, 1, 5, 4], [2, 3, 7, 6], [0, 2, 6, 4], [1, 3, 7, 5]]


def facce(V, F):
    return [[V[i] for i in f] for f in F]


def rettangolo(c, a, b, la, lb):
    """Rettangolo di centro c con i lati lungo a e b (semilati la, lb)."""
    a, b = per(la, uno(a)), per(lb, uno(b))
    return [piu(piu(c, a, i), b, j) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]


def bordo(S, q, cls, davanti=()):
    return "".join(S.tratto(q[i], q[(i + 1) % len(q)], cls, davanti) for i in range(len(q)))


def fv(x1, y1, x2, y2, mid, cls):
    """Freccia nel piano, in pixel."""
    return f'<line class="{cls}" x1="{_f(x1)}" y1="{_f(y1)}" x2="{_f(x2)}" y2="{_f(y2)}" marker-end="url(#{mid})"/>'


# === Parte 1: vettori nel piano =======================================================================
def somma():
    p = [punta("so-1", "arrowhead1"), punta("so-2", "arrowhead"), punta("so-4", "arrowhead4")]
    u, v = (112, -22), (44, -92)
    x, y = 26, 150
    B, D, C = (x + u[0], y + u[1]), (x + v[0], y + v[1]), (x + u[0] + v[0], y + u[1] + v[1])
    p += [poligono([(x, y), B, C, D], "b4"), fv(x, y, *B, "so-1", "l1"), fv(*B, *C, "so-2", "l2"),
          fv(x, y, *D, "so-2", "l2 nas"), fv(*D, *C, "so-1", "l1 nas"), fv(x, y, *C, "so-4", "l4")]
    p += [text(x + 62, y + 6, "u", "v t1"), text(B[0] + 32, B[1] - 38, "v", "v t2"), text(D[0] - 32, D[1] + 40, "v", "v t2"),
          text(D[0] + 50, D[1] - 20, "u", "v t1"), text(x + 72, y - 68, "u + v", "v t4")]
    x = 246
    B, D = (x + u[0], y + u[1]), (x + v[0], y + v[1])
    p += [fv(x, y, *B, "so-1", "l1"), fv(x, y, *D, "so-2", "l2"), fv(*B, *D, "so-4", "l4"),
          text(x + 62, y + 6, "u", "v t1"), text(x + 10, y - 50, "v", "v t2"), text(B[0] - 14, B[1] - 48, "v − u", "v t4", "start")]
    return svg(400, 172, p, "A sinistra un parallelogramma: u seguito da v e v seguito da u arrivano nello stesso punto, "
                            "la diagonale è u più v. A destra la freccia da punta a punta, dalla punta di u a quella di v: è v meno u.")


def componenti():
    P = Piano(0, 5, 0, 4, u=50)
    p = [punta("co-1", "arrowhead1"), P.griglia(), P.assi(tacche_x=(1, 3, 4), tacche_y=(1, 2, 3), mid="co-a")]
    for (a, b) in ((1, 2), (0, 0)):
        p += [P.retta(a, b, a + 3, b, "l2 nas"), P.retta(a + 3, b, a + 3, b + 1, "l2 nas"),
              fv(P.X(a), P.Y(b), P.X(a + 3), P.Y(b + 1), "co-1", "l1")]
    p += [P.punto(1, 2, "A", -8, -8, anchor="end"), P.scritta(4, 3, "B", dx=10, dy=-4), P.scritta(3, 1, "P", dx=10, dy=-4),
          P.scritta(2.5, 2, "3", "t2", dy=16), P.scritta(4, 2.5, "1", "t2", dx=10, dy=5)]
    return svg(P.w, P.h, p, "La freccia da A (1, 2) a B (4, 3) e la stessa freccia dall'origine al punto P (3, 1): 3 verso destra e 1 in su.")


def _taglia(P, a, b, c):
    """Segmento della retta ax + by = c dentro il riquadro del piano P."""
    q = []
    if abs(b) > 1e-9:
        q += [(x, (c - a * x) / b) for x in (P.x0, P.x1)]
    if abs(a) > 1e-9:
        q += [((c - b * y) / a, y) for y in (P.y0, P.y1)]
    q = [(x, y) for x, y in q if P.x0 - 1e-9 <= x <= P.x1 + 1e-9 and P.y0 - 1e-9 <= y <= P.y1 + 1e-9]
    return (min(q), max(q)) if len(q) > 1 else None


def griglia_obliqua():
    P = Piano(-2, 7, -1, 6, u=36, margine=14)
    u, v = (3, 1), (1, 2)
    p = [punta("go-1", "arrowhead1"), punta("go-2", "arrowhead"), punta("go-4", "arrowhead4")]
    p.append(P.poligono([(0, 0), u, (5, 5), (2, 4)], "b0"))
    for k in range(-4, 6):
        for d, e in ((u, v), (v, u)):
            # retta per k·e con direzione d: d_y x − d_x y = costante
            r = _taglia(P, d[1], -d[0], k * (d[1] * e[0] - d[0] * e[1]))
            if r:
                p.append(P.retta(*r[0], *r[1], "guide"))
    f = lambda a, b, m, c: fv(P.X(a[0]), P.Y(a[1]), P.X(b[0]), P.Y(b[1]), m, c)
    p += [f((0, 0), (5, 5), "go-4", "l4"), f((0, 0), u, "go-1", "l1"), f(u, (4, 3), "go-2", "l2"), f((4, 3), (5, 5), "go-2", "l2"),
          f((0, 0), v, "go-2", "l2")]
    p += [P.punto(0, 0, "O", -9, 16, anchor="end"), P.scritta(1.6, 0.53, "u", "v t1", dy=16), P.scritta(0.5, 1, "v", "v t2", dx=-10, dy=2),
          P.scritta(3.5, 2, "v", "v t2", dx=12, dy=6), P.scritta(4.5, 4, "v", "v t2", dx=12, dy=6), P.scritta(2.6, 2.6, "w", "v t4", dx=-6, dy=-8)]
    return svg(P.w, P.h, p, "Una griglia obliqua costruita su u e v. Dall'origine si arriva alla punta di w con un passo u e due passi v.")


def _uv(P, mid):
    f = lambda a, b, m, c: fv(P.X(a[0]), P.Y(a[1]), P.X(b[0]), P.Y(b[1]), m, c)
    return f, [punta(mid + "1", "arrowhead1"), punta(mid + "2", "arrowhead"), punta(mid + "4", "arrowhead4"), punta(mid + "3", "arrowhead3")]


def coseno():
    P = Piano(0, 5, 0, 4, u=50)
    f, p = _uv(P, "cs-")
    g1, g2 = degrees(atan2(2, 4)), degrees(atan2(3, 1))
    p += [P.griglia(), P.assi(tacche_x=(1, 4), tacche_y=(2, 3), mid="cs-a"), P.poligono([(0, 0), (4, 2), (1, 3)], "b4"),
          f((4, 2), (1, 3), "cs-4", "l4"), f((0, 0), (4, 2), "cs-1", "l1"), f((0, 0), (1, 3), "cs-2", "l2"),
          arco_angolo(P.X(0), P.Y(0), 30, g1, g2, "l0 fine", "θ", "", 42)]
    p += [P.scritta(2.6, 1.3, "u", "v t1", dy=18), P.scritta(0.5, 1.9, "v", "v t2", dx=2, dy=-8), P.scritta(2.6, 2.6, "v − u", "v t4", dx=8, dy=-6)]
    return svg(P.w, P.h, p, "Triangolo con due lati u = (4, 2) e v = (1, 3) che partono dall'origine; il terzo lato è v meno u, l'angolo tra u e v è theta.")


def proiezione():
    P = Piano(0, 5, 0, 4, u=50)
    f, p = _uv(P, "pr-")
    p += [P.griglia(), P.assi(tacche_x=(1, 2, 4), tacche_y=(1, 2, 3), mid="pr-a"), f((0, 0), (4, 2), "pr-1", "l1"), f((0, 0), (1, 3), "pr-2", "l2"),
          f((2, 1), (1, 3), "pr-3", "l3"), line(P.X(0), P.Y(0) + 0, P.X(2), P.Y(1), "banda4"),
          angolo_retto(P.X(2), P.Y(1), degrees(atan2(2, 4)), 10, "l0 fine"),
          f((3.1, 1.55), (4, 2), "pr-1", "l1")]
    p += [P.scritta(3.2, 1.6, "u", "v t1", dy=18), P.scritta(0.5, 1.9, "v", "v t2", dx=2, dy=-8), P.scritta(1, 0.5, "t u", "v t4", dx=8, dy=20),
          P.scritta(1.6, 2.1, "v − t u", "v t3", dx=10, dy=-4, anchor="start")]
    return svg(P.w, P.h, p, "Dalla punta di v = (1, 3) scende la perpendicolare sulla direzione di u = (4, 2): il piede è (2, 1), la proiezione è verde, il resto è rosso.")


# === Parte 2: lo spazio ==============================================================================
def posizioni():
    S = Spazio(36, 96, 150)
    V, F = scatola(0, 0, 0, 2, 6, 3)
    q = facce(V, F)
    p = ["".join(S.faccia(f, "b0") for f in (q[1], q[3], q[5])), S.poliedro(V, F, "0", riempi=False).replace('class="l0"', 'class="l0 fine"')]
    def lunga(a, b, cls, k=0.14):
        d = meno(b, a)
        return S.tratto(piu(a, d, -k), piu(b, d, k), cls + " grossa", q)
    p += [lunga((2, 0, 0), (2, 6, 0), "l1", 0.08), lunga((0, 0, 3), (0, 6, 3), "l4", 0.08), lunga((2, 6, 0), (2, 6, 3), "l2", 0.16), lunga((0, 0, 3), (2, 0, 3), "l3", 0.3)]
    p += [S.nome((2, 6.48, 0), "r", 9, 6, "v t1"), S.nome((0, 6.48, 3), "p", 10, 5, "v t4"), S.nome((2, 6, 3.48), "i", 9, 4, "v t2"), S.nome((2.6, 0, 3), "s", -9, 4, "v t3")]
    return svg(330, 232, p, "Una scatola rettangolare. La retta r è lo spigolo in basso davanti; p, in alto dietro, le è parallela; "
                            "i è lo spigolo verticale che la incontra; s, in alto a sinistra, non la incontra e non le è parallela.")


def _piano_z(S, x0, x1, y0, y1, z=0, cls="1", davanti=(), nome=""):
    q = [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]
    return q, S.faccia(q, "b" + cls), bordo(S, q, f"l{cls} fine", davanti)


def due_bastano():
    S = Spazio(42, 176, 144)
    q, riemp, b = _piano_z(S, -2.3, 2.7, -3.0, 3.1)
    A, A1, P0 = (0, 0, 2.6), (0, 0, -2.6), (0, 0, 0)
    B, C = (2.1, -1.5, 0), (0.9, 2.3, 0)
    D = piu(B, meno(C, B), 0.42)
    T1, T2 = [A, B, C], [A1, B, C]
    p = [S.tratto(A1, (0, 0, -3.05), "l3"), S.faccia(T2, "b2"), riemp, b]
    p += [S.tratto(A1, X, "l2", [q]) for X in (B, C, D)]
    p += [S.faccia(T1, "b2 lieve"), S.tratto(A1, (0, 0, 3.05), "l3", [q])]
    p += [S.tratto(per(-0.3, X), per(1.0 if X is D else 1.1, X), "l1") for X in (B, C, D)]
    p += [S.tratto(B, C, "l2")] + [S.tratto(A, X, "l2") for X in (B, C, D)]
    p += [S.retto(P0, (0, 0, 1), B, 0.28), S.retto(P0, (0, 0, 1), C, 0.28)]
    p += [S.punto(A, "A", 9, -2), S.punto(A1, "A′", 9, 10), S.punto(P0, "P", 6, -14), S.punto(B, "B", -12, -5, anchor="end"), S.punto(C, "C", 9, -6), S.punto(D, "D", -4, 17, anchor="middle"),
          S.nome((0, 0, 3.0), "r", -9, 4, "v t3"), S.nome((-2.3, 3.1, 0), "α", -24, 7, "v t1")]
    return svg(360, 288, p, "Una retta r attraversa il piano alfa in P. A e A primo sono simmetrici rispetto a P. B, C e D stanno nel piano, allineati; "
                            "i triangoli ABC e A primo BC sono uguali.")


def tre_perpendicolari():
    S = Spazio(40, 132, 140)
    q, riemp, b = _piano_z(S, -1.0, 3.4, -1.6, 5.0)
    P0, H, K, R = (0, 0, 2.6), (0, 0, 0), (2.2, 0, 0), (2.2, 3.4, 0)
    p = [riemp, b, S.faccia([P0, H, K], "b3"), S.faccia([P0, K, R], "b2")]
    p += [S.tratto((2.2, -1.6, 0), (2.2, 5.0, 0), "l1"), S.tratto(P0, H, "l3"), S.tratto(H, K, "l3"), S.tratto(P0, K, "l2"), S.tratto(H, R, "l0 nas"), S.tratto(P0, R, "l0")]
    p += [S.retto(H, (1, 0, 0), (0, 0, 1), 0.28), S.retto(K, (-1, 0, 0), (0, 1, 0), 0.3), S.retto(K, meno(P0, K), (0, 1, 0), 0.3)]
    p += [S.punto(P0, "P", 0, -10, anchor="middle"), S.punto(H, "H", 9, 3), S.punto(K, "K", -4, 17, anchor="middle"), S.punto(R, "R", 2, 17, anchor="middle"),
          S.tratto((2.2, 5.0, 0), (2.2, 5.35, 0), "l1"), S.nome((2.2, 5.35, 0), "r", 9, 7, "v t1"), S.nome((-1.0, 5.0, 0), "α", -24, 7, "v t1")]
    return svg(360, 232, p, "P sta sopra il piano alfa, H è il piede della perpendicolare. Da H la perpendicolare alla retta r la incontra in K. "
                            "R è un altro punto di r. L'angolo PKR è retto.")


def angoli_spazio():
    S = Spazio(34, 72, 104)
    q, riemp, b = _piano_z(S, -0.8, 2.2, -1.0, 3.6)
    O, P0, H = (0.6, 0, 0), (0.6, 2.9, 2.1), (0.6, 2.9, 0)
    p = [riemp, b, S.tratto(O, H, "l4"), S.tratto(P0, H, "l3"), S.tratto(O, piu(O, meno(P0, O), 1.25), "l2"),
         S.arco(O, (0, 1, 0), meno(P0, O), 1.0, "l0 fine", "θ", 1.35), S.retto(H, (0, -1, 0), (0, 0, 1), 0.26)]
    p += [S.punto(O, "O", -8, -4, anchor="end"), S.punto(P0, "P", -8, -6, anchor="end"), S.punto(H, "H", 9, 2), S.nome(piu(O, meno(P0, O), 1.25), "r", 10, 4, "v t2")]
    # diedro: due semipiani con lo spigolo comune lungo x
    T = Spazio(33, 288, 118)
    g = radians(58)
    w = (0, cos(g), sin(g))
    q1 = [(-1.5, 0, 0), (2.2, 0, 0), (2.2, 2.9, 0), (-1.5, 2.9, 0)]
    q2 = [(-1.5, 0, 0), (2.2, 0, 0), piu((2.2, 0, 0), w, 3.0), piu((-1.5, 0, 0), w, 3.0)]
    O2 = (0.6, 0, 0)
    a, c = piu(O2, (0, 1, 0), 2.3), piu(O2, w, 2.3)
    p += [T.faccia(q1, "b1"), bordo(T, q1, "l1 fine", [q2]), T.faccia(q2, "b2"), bordo(T, q2, "l2 fine", []),
          T.tratto((-1.5, 0, 0), (2.2, 0, 0), "l0"), T.tratto(O2, a, "l4", []), T.tratto(O2, c, "l4"),
          T.arco(O2, (0, 1, 0), w, 0.75, "l0 fine", "θ", 1.5), T.retto(O2, (1, 0, 0), (0, 1, 0), 0.26), T.retto(O2, (1, 0, 0), w, 0.26), T.punto(O2, "", r=3)]
    p.append(T.nome((2.2, 0, 0), "spigolo", 0, 15, "small"))
    return svg(410, 172, p, "A sinistra una retta r incontra un piano in O; P è un suo punto, H la proiezione, theta l'angolo tra r e OH. "
                            "A destra due semipiani con lo spigolo comune; l'angolo theta si misura tra due semirette perpendicolari allo spigolo.")


def _assi(S, mid, lx, ly, lz, davanti=(), da=0.0):
    p = [punta(mid, "arrowhead0")]
    for v, s, dx, dy in (((lx, 0, 0), "x", -6, 14), ((0, ly, 0), "y", 8, 13), ((0, 0, lz), "z", -11, 6)):
        p.append(S.vettore((0, 0, 0), v, mid, "l0 fine", davanti))
        p.append(S.nome(v, s, dx, dy, "v"))
    return "".join(p)


def coordinate():
    S = Spazio(42, 88, 170)
    V, F = scatola(0, 0, 0, 2, 6, 3)
    q = facce(V, F)
    P0, H = (2, 6, 3), (2, 6, 0)
    p = [_assi(S, "cd-a", 3.2, 7.2, 3.9, q), S.faccia([(0, 0, 0), H, P0], "b4"), S.poliedro(V, F, "1", extra=" lieve")]
    p += [S.tratto((0, 0, 0), H, "l2", []), S.tratto((0, 0, 0), P0, "l4"), S.tratto(H, P0, "l3"), S.retto(H, meno((0, 0, 0), H), (0, 0, 1), 0.3),
          S.retto((2, 0, 0), (-1, 0, 0), (0, 1, 0), 0.3)]
    p += [S.punto((0, 0, 0), "O", -8, -3, anchor="end"), S.punto(P0, "P", 6, 15), S.punto(H, "H", 3, 17),
          S.nome((1, 0, 0), "2", -9, 2), S.nome((2, 3, 0), "6", 0, 17), S.nome((2, 6, 1.5), "3", -9, 5, "t3"),
          S.nome(per(0.2, H), "√40", -7, 15, "t2"), S.nome(per(0.5, P0), "7", -3, -8, "t4")]
    return svg(384, 262, p, "Il punto P (2, 6, 3) come vertice di una scatola di lati 2, 6 e 3. La diagonale della base è radice di 40, quella della scatola è 7.")


def vettoriale():
    S = Spazio(44, 132, 128)
    O = (0, 0, 0)
    u, v = (3.0, 0.5, 0), (-0.2, 3.4, 0)
    k = croce(u, v)[2]
    n = (0, 0, k / 4.2)
    p = [punta("ve-1", "arrowhead1"), punta("ve-2", "arrowhead"), punta("ve-3", "arrowhead3")]
    p += [S.faccia([O, u, piu(u, v), v], "b4"), S.tratto(u, piu(u, v), "l0 nas"), S.tratto(v, piu(u, v), "l0 nas"),
          S.vettore(O, u, "ve-1", "l1"), S.vettore(O, v, "ve-2", "l2"), S.vettore(O, n, "ve-3", "l3"),
          S.retto(O, u, n, 0.28), S.retto(O, v, n, 0.28), S.arco(O, u, v, 0.7, "l0 fine", "θ", 1.5, 0, 6)]
    p += [S.nome(per(0.6, u), "u", -11, 2, "v t1"), S.nome(per(0.7, v), "v", 2, -9, "v t2"), S.nome(n, "u × v", 10, 6, "v t3", "start"),
          S.nome(piu(u, v, 0.5), "area = |u × v|", -4, 25, "t4")]
    return svg(330, 236, p, "Due vettori u e v e il parallelogramma che formano. Il vettore u per v è perpendicolare a entrambi e la sua lunghezza è l'area del parallelogramma.")


# === Parte 3: equazioni nello spazio ==================================================================
def _sghembo(a=(2.2, -0.9, -0.55), b=(0.35, 2.6, -0.2)):
    n = uno(croce(a, b))
    return a, b, n


def piano_normale():
    S = Spazio(38, 176, 116)
    a, b, n = _sghembo()
    q = [piu(piu((0, 0, 0), a, i), b, j) for i, j in ((-0.85, -1), (1, -1), (1, 1.05), (-0.85, 1.05))]
    P0, P1 = (0, 0, 0), piu(per(0.45, a), b, 0.72)
    F = piu(per(-0.25, a), b, 0.6)
    Q = piu(F, n, 2.6)
    p = [punta("pn-3", "arrowhead3"), punta("pn-1", "arrowhead1"), punta("pn-2", "arrowhead"), S.faccia(q, "b1"), bordo(S, q, "l1 fine")]
    p += [S.tratto(Q, F, "l0 nas"), S.vettore(P0, per(2.5, n), "pn-3", "l3"), S.vettore(P0, P1, "pn-1", "l1"), S.vettore(P0, Q, "pn-2", "l2"), S.retto(P0, P1, n, 0.34)]
    p += [S.punto(P0, "P₀", -7, 14, anchor="end"), S.punto(P1, "P", 8, 12), S.punto(Q, "Q", 9, -2), S.nome(per(2.5, n), "n", 11, 4, "v t3")]
    return svg(330, 206, p, "Un piano per il punto P zero con il vettore n perpendicolare. Il punto P sta nel piano e P zero P forma con n un angolo retto; il punto Q sta fuori e l'angolo non è retto.")


def piano_assi():
    S = Spazio(36, 178, 100)
    A, B, C = (6, 0, 0), (0, 4, 0), (0, 0, 2)
    T = [A, B, C]
    p = [_assi(S, "pa-a", 7.2, 5.4, 2.6, [T]), punta("pa-3", "arrowhead3"), S.faccia(T, "b1"), bordo(S, T, "l1")]
    G = (2.4, 1.6, 0.4)
    n = per(0.3, (2, 3, 6))
    p += [S.vettore(G, piu(G, n), "pa-3", "l3"), S.punto(A, "6", -10, -3, "", "end"), S.punto(B, "4", 5, -9), S.punto(C, "2", 9, -2), S.punto(G, "", r=3), S.retto(G, meno(B, G), n, 0.34),
          S.nome(piu(G, n), "n", 11, 6, "v t3")]
    return svg(380, 210, p, "Il piano 2x + 3y + 6z = 12 taglia gli assi in 6, 4 e 2. Il vettore n, di direzione (2, 3, 6), gli è perpendicolare.")


def retta_t():
    S = Spazio(38, 128, 150)
    P0, v = (3, 1, 1), (-1, 2, 1)
    q, riemp, b = _piano_z(S, 0, 4.2, 0, 6.4, cls="0")
    p = [riemp, _assi(S, "rt-a", 4.9, 7.0, 3.6), punta("rt-1", "arrowhead1")]
    for t in (0, 1, 2):
        X = piu(P0, v, t)
        p += [S.tratto(X, (X[0], X[1], 0), "l0 nas"), S.punto((X[0], X[1], 0), "", r=2)]
    p += [S.tratto(piu(P0, v, -0.45), piu(P0, v, 2.5), "l4"), S.vettore(P0, piu(P0, v), "rt-1", "l1")]
    p += [S.punto(P0, "t = 0", -4, -12, "", "end"), S.punto(piu(P0, v), "t = 1", -2, -12, "", "end"), S.punto(piu(P0, v, 2), "t = 2", -2, -12, "", "end"),
          S.nome(piu(P0, v, 0.62), "v", 9, 17, "v t1")]
    return svg(400, 250, p, "La retta che parte da (3, 1, 1) con direzione (−1, 2, 1). A ogni unità di t si avanza di un vettore v: (2, 3, 2) per t = 1, (1, 5, 3) per t = 2.")


def tre_piani():
    p = []
    def scena(cx, cy, quadri, righe, nome, u=25):
        S = Spazio(u, cx, cy)
        for (q, cls), i in zip(quadri, range(3)):
            p.append(S.faccia(q, "b" + cls))
        for i, (q, cls) in enumerate(quadri):
            altri = [r for j, (r, _) in enumerate(quadri) if j != i]
            p.append(bordo(S, q, f"l{cls} fine", altri))
        for a, b in righe:
            p.append(S.tratto(a, b, "l0", [q for q, _ in quadri]))
        p.append(text(cx, 176, nome, "small"))
        return S
    X, Y, Z, O = (1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 0, 0)
    r = 1.75
    a1 = [(rettangolo(O, X, Y, r, r), "1"), (rettangolo(O, X, Z, r, r), "2"), (rettangolo(O, Y, Z, r, r), "4")]
    S = scena(66, 88, a1, [((-r, 0, 0), (r, 0, 0)), ((0, -r, 0), (0, r, 0)), ((0, 0, -r), (0, 0, r))], "un punto")
    p.append(S.punto(O, "", pt="pt3", r=4.2))
    d = lambda g: (0, cos(radians(g)), sin(radians(g)))
    a2 = [(rettangolo(O, X, d(g), 1.7, 1.75), c) for g, c in ((12, "1"), (72, "2"), (132, "4"))]
    S = scena(200, 88, a2, [], "una retta")
    p.append(S.tratto((-1.7, 0, 0), (1.7, 0, 0), "l3 grossa"))
    c = 0.62
    a3 = [(rettangolo(piu(O, d(g), c), X, d(g + 90), 1.7, 1.9), k) for g, k in ((-90, "1"), (30, "2"), (150, "4"))]
    v = [per(2 * c, d(g)) for g in (90, 210, 330)]
    scena(334, 88, a3, [((-1.7, q[1], q[2]), (1.7, q[1], q[2])) for q in v], "nessun punto comune")
    return svg(400, 186, p, "Tre disposizioni di tre piani: come gli spigoli di una stanza, con un punto in comune; come le pagine di un libro, con una retta in comune; come le facce di un prisma, con tre rette parallele e nessun punto comune a tutti.")


def distanza_piano():
    S = Spazio(38, 176, 122)
    a, b, n = _sghembo()
    q = [piu(piu((0, 0, 0), a, i), b, j) for i, j in ((-0.85, -1), (1, -1), (1, 1.05), (-0.85, 1.05))]
    P0 = piu(per(0.1, a), b, -0.55)
    H = piu(per(0.05, a), b, 0.55)
    Q = piu(H, n, 2.1)
    p = [punta("dp-3", "arrowhead3"), punta("dp-2", "arrowhead"), S.faccia(q, "b1"), bordo(S, q, "l1 fine")]
    p += [S.tratto(P0, H, "l1 nas"), S.tratto(piu(P0, n, 2.1), Q, "l0 nas"), S.tratto(Q, H, "l4 grossa"), S.tratto(P0, piu(P0, n, 2.1), "l4 grossa"),
          S.vettore(P0, piu(P0, n, 1.2), "dp-3", "l3"), S.vettore(P0, Q, "dp-2", "l2"), S.retto(H, meno(P0, H), n, 0.26), S.retto(piu(P0, n, 2.1), meno(Q, piu(P0, n, 2.1)), per(-1, n), 0.26)]
    p += [S.punto(P0, "P₀", -6, 14, anchor="end"), S.punto(H, "H", 8, 12), S.punto(Q, "P", 9, -2), S.nome(piu(P0, n, 0.45), "n", -11, 4, "v t3"), S.nome(piu(H, n, 1.05), "h", 11, 4, "v t4"),
          S.nome(piu(P0, n, 1.75), "h", -9, 4, "v t4")]
    return svg(330, 212, p, "Un punto P sopra un piano, il suo piede H e un punto qualunque P zero del piano. La distanza h è la proiezione di P zero P sulla direzione della normale n.")


def sghembe():
    S = Spazio(36, 156, 142)
    h = 2.4
    q1 = [(-1.8, -2.4, 0), (2.4, -2.4, 0), (2.4, 3.2, 0), (-1.8, 3.2, 0)]
    q2 = [(x, y, h) for x, y, _ in q1]
    v, w = uno((0.35, 1, 0)), uno((1, -0.75, 0))
    A, B = piu((0, 0, 0), v, 1.9), piu((0, 0, h), w, 1.5)
    p = [punta("sg-1", "arrowhead1"), punta("sg-2", "arrowhead"), S.faccia(q1, "b1"), bordo(S, q1, "l1 fine", [q2]),
         S.tratto(piu((0, 0, 0), v, -2.3), piu((0, 0, 0), v, 2.9), "l1", [q2]), S.tratto(A, B, "l0 nas"), S.faccia(q2, "b2"), bordo(S, q2, "l2 fine"),
         S.tratto(piu((0, 0, h), w, -2.0), piu((0, 0, h), w, 2.5), "l2"), S.tratto((0, 0, 0), (0, 0, h), "l3 grossa", [q2]),
         S.retto((0, 0, 0), v, (0, 0, 1), 0.28), S.retto((0, 0, h), per(-1, w), (0, 0, -1), 0.28)]
    p += [S.punto(A, "A", -2, 18, anchor="middle"), S.punto(B, "B", -2, -10, anchor="middle"), S.punto((0, 0, 0), "", r=3), S.punto((0, 0, h), "", r=3),
          S.nome((0, 0, h / 2), "h", 12, 6, "v t3"), S.nome(piu((0, 0, 0), v, 2.9), "r", 9, 4, "v t1"), S.nome(piu((0, 0, h), w, -2.0), "s", 2, 17, "v t2")]
    return svg(330, 214, p, "Due rette sghembe, r in un piano e s in un piano parallelo più in alto. Il segmento perpendicolare a entrambe è la distanza h tra i due piani. A è un punto di r, B un punto di s.")


def _sfera(S, c, R, cls="1", davanti=()):
    x, y = S.P(c)
    return circle(x, y, R * S.u, "b" + cls), f'<circle class="l{cls}" cx="{_f(x)}" cy="{_f(y)}" r="{_f(R * S.u)}"/>'


def sfera_piano():
    S = Spazio(21, 184, 128)
    C, R, d = (0, 0, 0), 5, 3
    r = sqrt(R * R - d * d)
    K = (0, 0, d)
    q = [(-5.4, -6.2, d), (5.4, -6.2, d), (5.4, 6.2, d), (-5.4, 6.2, d)]
    # la parte della sfera sotto il piano è coperta dal piano; quella sopra sporge
    riemp, orlo = _sfera(S, C, R)
    Q = (0, r, d)
    p = [riemp, S.faccia(q, "b2")]
    # contorno: cerchio massimo perpendicolare alla direzione dell'occhio
    p.append(S.cerchio(C, R, "l1", [q], DES, SU))
    p.append(bordo(S, q, "l2 fine", [dietro_sfera(C, R)]))
    p += [S.disco(K, r, "b4 pieno"), S.cerchio(K, r, "l4", [lambda x: dot(meno(x, C), OCCHIO) < 0])]
    p += [S.tratto(C, K, "l3"), S.tratto(C, Q, "l1"), S.tratto(K, Q, "l4"), S.retto(K, (0, 1, 0), (0, 0, -1), 0.6)]
    p += [S.punto(C, "C", -8, 5, anchor="end"), S.punto(K, "H", -8, 0, anchor="end"), S.punto(Q, "", r=3), S.nome((0, 0, d / 2), "h", -10, 8, "v t3"), S.nome(per(0.5, Q), "R", 8, 14, "v t1"),
          S.nome((0, r / 2, d), "r", 0, -6, "v t4")]
    return svg(368, 244, p, "Una sfera di centro C e raggio R tagliata da un piano a distanza h dal centro. La sezione è un cerchio di raggio r; h, r e R sono i lati di un triangolo rettangolo.")


# === Parte 4: solidi ===================================================================================
def cavalieri():
    n, h, p = 14, 0.3, []
    g = [lambda k: 0.0, lambda k: 0.16 * k, lambda k: 0.55 * sin(k / (n - 1) * 2 * pi)]
    for ox, f in zip((42, 156, 322), g):
        S = Spazio(26, ox, 142)
        for k in range(n):
            V, F = scatola(0, f(k), k * h, 1.9, 2.4, h)
            cl = "4" if k == 8 else "1"
            for q in facce(V, [F[1], F[3], F[5]]):
                p += [path(S.d(q, True), f"b{cl} pieno"), path(S.d(q, True), f"l{cl} fine")]
    return svg(400, 178, p, "Tre pile di quattordici fogli uguali: una dritta, una inclinata, una ondulata. Il nono foglio, in verde, è alla stessa altezza in tutte e tre.")


def cubo_piramidi():
    a, p, V0 = 2.0, [], (0, 0, 2.0)
    basi = [("2", [(0, 0, 0), (a, 0, 0), (a, a, 0), (0, a, 0)]), ("1", [(a, 0, 0), (a, a, 0), (a, a, a), (a, 0, a)]), ("4", [(0, a, 0), (a, a, 0), (a, a, a), (0, a, a)])]
    S = Spazio(52, 180, 130)
    V, F = scatola(0, 0, 0, a, a, a)
    p += [S.faccia(basi[1][1], "b1 pieno"), S.faccia(basi[2][1], "b4 pieno"), S.faccia([V0, (a, 0, a), (a, a, a)], "b1 pieno"), S.faccia([V0, (0, a, a), (a, a, a)], "b4 pieno")]
    p += [S.poliedro(V, F, "0", riempi=False), S.tratto(V0, (a, a, a), "l0")]
    p += [S.tratto(V0, X, "l0 fine nas") for X in ((a, 0, 0), (0, a, 0), (a, a, 0))]
    p.append(S.punto(V0, "V", 0, -9, anchor="middle"))
    for (cls, b), ox in zip(basi, (58, 212, 324)):
        T = Spazio(52, ox, 336)
        G = [[0, 1, 2, 3], [0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4]]
        p += [T.poliedro(b + [V0], G, cls, extra=" pieno"), T.punto(V0, "V", 0, -9, anchor="middle")]
    return svg(428, 396, p, "Un cubo diviso in tre piramidi con il vertice V in comune. Le basi sono le tre facce del cubo che non contengono V: quella in basso, quella davanti e quella a destra.")


def sezioni_piramide():
    h, y, p = 3.0, 1.8, []
    k = y / h
    V1, b1 = (0, 0, h), [(0, 0, 0), (h, 0, 0), (h, h, 0), (0, h, 0)]
    b2 = [(1.75 * cos(t) - 0.2, 1.35 * sin(t) - 0.35, 0) for t in (radians(g) for g in (-100, -35, 40, 110, 190))]
    base = 176
    for V, b, cls, ox, dz in ((V1, b1, "2", 62, 0), ((0, 0, h), b2, "1", 326, 0)):
        S = Spazio(40, ox, base - 24)
        W = b + [V]
        m = len(b)
        lati = [[i, (i + 1) % m, m] for i in range(m)]
        sez = [piu(V, meno(x, V), k) for x in b]
        p += [S.poliedro(W, [list(range(m))] + lati, cls, extra=" lieve"), S.faccia(sez, "b4 pieno"), bordo(S, sez, "l4", [[W[i] for i in f] for f in lati])]
        for i in range(m):   # rialza gli spigoli visibili che passano davanti alla sezione
            p.append(S.tratto(V, sez[i], f"l{cls}", [[W[j] for j in f] for f in lati if i not in f]))
        p.append(S.nome(V, "V", 0, -7))
    S = Spazio(40, 62, base - 24)
    yv, ys, yb = (S.P((0, 0, z))[1] for z in (h, h - y, 0))
    x = 226
    p += [line(x, yv, x, yb, "l3")] + [line(x - 5, w, x + 5, w, "l3") for w in (yv, ys, yb)]
    p += [text(x + 11, (yv + ys) / 2 + 4, "y", "v t3"), text(x - 12, (yv + yb) / 2 + 4, "h", "v t3")]
    return svg(400, 216, p, "Due piramidi con la stessa altezza h, una ricavata da un cubo e una con base a cinque lati. Il piano alla distanza y dal vertice le taglia in due sezioni verdi, copie rimpicciolite delle basi.")


def _cilindro(S, c, r, h, cls="1", riempi=True, davanti=()):
    """Cilindro ad asse verticale con base in c: (riempimento, contorno)."""
    g = atan2(OCCHIO[1], OCCHIO[0])
    alto = piu(c, (0, 0, 1), h)
    lat = [piu(c, (r * cos(g + t), r * sin(g + t), 0)) for t in (-pi / 2 + pi * k / 40 for k in range(41))]
    f = S.faccia(lat + [piu(x, (0, 0, 1), h) for x in reversed(lat)], "b" + cls) + S.disco(alto, r, "b" + cls) if riempi else ""
    o = (S.cerchio(c, r, f"l{cls}", da=g - pi / 2, fino=g + pi / 2) + S.cerchio(c, r, f"l{cls} nas", da=g + pi / 2, fino=g + 3 * pi / 2)
         + S.cerchio(alto, r, f"l{cls}") + S.tratto(lat[0], piu(lat[0], (0, 0, 1), h), f"l{cls}") + S.tratto(lat[-1], piu(lat[-1], (0, 0, 1), h), f"l{cls}"))
    return f, o


def _cono(S, c, r, h, cls="1"):
    """Cono con base in c e vertice all'altezza h (h negativo: vertice in basso, base in alto visibile)."""
    g = atan2(OCCHIO[1], OCCHIO[0])
    V = piu(c, (0, 0, 1), h)
    # generatrici di contorno: la normale (h cos t, h sin t, r) è perpendicolare alla direzione dell'occhio
    a = acos(max(-1, min(1, -r * OCCHIO[2] / (h * cos(EL)))))
    C = lambda t: piu(c, (r * cos(g + t), r * sin(g + t), 0))
    if h > 0:
        giro = [C(-a + 2 * a * k / 50) for k in range(51)]
        f = S.faccia(giro + [V], "b" + cls)
        o = (S.cerchio(c, r, f"l{cls}", da=g - a, fino=g + a) + S.cerchio(c, r, f"l{cls} nas", da=g + a, fino=g + 2 * pi - a)
             + S.tratto(V, C(-a), f"l{cls}") + S.tratto(V, C(a), f"l{cls}"))
    else:
        f = S.faccia([C(a + (2 * pi - 2 * a) * k / 50) for k in range(51)] + [V], "b" + cls) + S.disco(c, r, "b" + cls)
        o = S.cerchio(c, r, f"l{cls}") + S.tratto(V, C(-a), f"l{cls}") + S.tratto(V, C(a), f"l{cls}")
    return f, o


def scodella():
    R, y = 1.0, 0.62
    x = sqrt(R * R - y * y)
    S = Spazio(84, 100, 134)
    O, Y = (0, 0, 0), (0, 0, y)
    f, o = _cilindro(S, O, R, R)
    g = atan2(OCCHIO[1], OCCHIO[0])
    cupola = [piu(per(cos(t), DES), SU, sin(t)) for t in (pi * k / 48 for k in range(49))]
    orlo = [(cos(g - pi / 2 + pi * k / 48), sin(g - pi / 2 + pi * k / 48), 0) for k in range(49)]
    p = [f, S.faccia(cupola + orlo, "vuotato"), S.disco(Y, R, "b4 pieno"), S.disco(Y, x, "vuotato"), S.cerchio(Y, R, "l4"), S.cerchio(Y, x, "l4")]
    # il contorno della semisfera è mezzo cerchio massimo perpendicolare alla direzione dell'occhio
    p += [S.cerchio(O, R, "l0", [], DES, SU, 0, pi), o]
    Q = piu(Y, DES, x)
    p += [S.tratto(O, Y, "l3"), S.tratto(Y, Q, "l0"), S.tratto(O, Q, "l1"), S.punto(O, "", r=2.6)]
    p += [S.nome((0, 0, 0.16), "y", -8, 4, "v t3"), S.nome(per(0.55, Q), "R", -7, -4, "v t1")]
    T = Spazio(84, 302, 134)
    f, o = _cilindro(T, O, R, R, "0")
    p.append(o.replace('class="l0', 'class="l0 fine'))
    f, o = _cono(T, (0, 0, R), R, -R, "2")
    p += [f, T.disco(Y, y, "b4 pieno"), o, T.cerchio(Y, y, "l4"), T.tratto(O, Y, "l3"), T.tratto(Y, piu(Y, DES, y), "l0"), T.punto(O, "", r=2.6)]
    p += [T.nome((0, 0, 0.3), "y", 8, 4, "v t3"), T.nome(piu(Y, DES, y / 2), "y", 0, -5, "v")]
    p += [text(100, 190, "cilindro meno semisfera", "small"), text(302, 190, "cono", "small")]
    return svg(402, 200, p, "A sinistra un cilindro di raggio e altezza R da cui è tolta una semisfera; all'altezza y resta un anello verde. "
                            "A destra un cono con il vertice in basso, stesso raggio e stessa altezza; all'altezza y la sezione è un cerchio di raggio y.")


def sviluppi():
    r, h, a, u = 3, 4, 5, 12
    p = [punta("sv-0", "arrowhead0")]
    S = Spazio(u, 48, 82)
    f, o = _cilindro(S, (0, 0, 0), r, h)
    p += [f, o, S.tratto((0, 0, h), piu((0, 0, h), DES, r), "l2"), S.nome(piu((0, 0, h), DES, r / 2), "r", 0, -16, "v t2")]
    L, x0 = 2 * pi * r * u, 144
    y0 = S.P((0, 0, h))[1]
    d = f"M{x0} {_f(y0)}h{_f(L)}v{_f(h * u)}h{_f(-L)}z"
    p += [fv(98, y0 + 24, 132, y0 + 24, "sv-0", "l0 fine"), path(d, "b1"), path(d, "l1"), path(f"M{x0} {_f(y0)}h{_f(L)}", "l2 grossa"), path(f"M{_f(x0 + L)} {_f(y0)}v{_f(h * u)}", "l3 grossa"),
          text(x0 + L / 2, y0 - 9, "2πr", "t2"), text(x0 + L + 9, y0 + h * u / 2 + 4, "h", "v t3", "start")]
    S = Spazio(u, 48, 214)
    O, V = (0, 0, 0), (0, 0, h)
    f, o = _cono(S, O, r, h)
    p += [f, o, S.tratto(O, piu(O, DES, r), "l2"), S.nome(piu(O, DES, r / 2), "r", -6, -5, "v t2"), S.nome(piu(V, meno(piu(O, DES, r), V), 0.5), "a", 11, 0, "v t1")]
    ra, g = a * u, 2 * pi * r / a
    cx, cy = x0 + L / 2, 188
    Q = lambda t: (cx + ra * sin(t), cy - ra * cos(t))
    q = [Q(-g / 2 + g * k / 60) for k in range(61)]
    arco_ = "M" + "L".join(f"{_f(x)} {_f(y)}" for x, y in q)
    d = arco_ + f"L{_f(cx)} {_f(cy)}Z"
    p += [fv(98, 190, 132, 190, "sv-0", "l0 fine"), path(d, "b1"), path(d, "l1"), path(arco_, "l2 grossa"), text(cx + ra + 8, cy - 22, "2πr", "t2", "start"), text((cx + q[0][0]) / 2 + 4, (cy + q[0][1]) / 2 - 8, "a", "v t1")]
    return svg(400, 238, p, "La superficie laterale di un cilindro si apre in un rettangolo di lati 2πr e h. Quella di un cono si apre in un settore circolare di raggio a e arco 2πr.")


def ventagli():
    p = []
    casi = [(3, 3), (3, 4), (3, 5), (4, 3), (5, 3)]
    centri = [(66, 64), (192, 64), (318, 64), (110, 200), (254, 200)]
    for (n, m), (cx, cy) in zip(casi, centri):
        L = {3: 46, 4: 34, 5: 31}[n]
        ang = 180 - 360 / n
        vuoto_ = 360 - m * ang
        g = 90 + vuoto_ / 2
        for _ in range(m):
            q, x, y, t = [(cx, cy)], cx, cy, g
            for i in range(n - 1):
                x, y = x + L * cos(radians(t)), y - L * sin(radians(t))
                q.append((x, y))
                t += 180 - ang
            p.append(poligono(q, "f1"))
            g += ang
        p.append(arco_angolo(cx, cy, 17, 90 - vuoto_ / 2, 90 + vuoto_ / 2, "l3", "", rt=30))
        p.append(text(cx, cy - (44 if vuoto_ < 40 else 30 if vuoto_ < 70 else 26), f"{vuoto_:g}°", "t3"))
        p.append(circle(cx, cy, 3, "pt"))
        nomi = {3: "triangoli", 4: "quadrati", 5: "pentagoni"}
        p.append(text(cx, cy + (62 if n == 3 else 62), f"{m} {nomi[n]}", "small"))
    return svg(384, 272, p, "Cinque modi di disporre facce uguali attorno a un punto lasciando uno spazio vuoto: 3, 4 o 5 triangoli, 3 quadrati, 3 pentagoni. L'angolo vuoto è di 180, 120, 60, 90 e 36 gradi.")


def _solidi():
    """Vertici dei cinque poliedri regolari, centrati nell'origine e con raggio 1; le facce si trovano dal calcolo."""
    f = (1 + sqrt(5)) / 2
    tet = [(0, 0, 1)] + [(2 * sqrt(2) / 3 * cos(radians(t)), 2 * sqrt(2) / 3 * sin(radians(t)), -1 / 3) for t in (-32, 88, 208)]
    cubo = [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
    ott = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    ico = [q for a in (-1, 1) for b in (-f, f) for q in ((0, a, b), (a, b, 0), (b, 0, a))]
    dod = [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)] + [q for a in (-1 / f, 1 / f) for b in (-f, f) for q in ((0, a, b), (a, b, 0), (b, 0, a))]
    return [(n, [uno(v) for v in V]) for n, V in (("tetraedro", tet), ("cubo", cubo), ("ottaedro", ott), ("dodecaedro", dod), ("icosaedro", ico))]


def facce_convesse(V):
    """Facce di un poliedro convesso: per ogni piano di appoggio, i vertici in ordine."""
    F, n = [], len(V)
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                m = croce(meno(V[j], V[i]), meno(V[k], V[i]))
                if mod(m) < 1e-9:
                    continue
                s = [dot(m, meno(v, V[i])) / mod(m) for v in V]
                if min(s) > -1e-7 or max(s) < 1e-7:
                    f = [t for t in range(n) if abs(s[t]) < 1e-7]
                    if not any(set(f) == set(g) for g in F):
                        c = per(1 / len(f), tuple(map(sum, zip(*[V[t] for t in f]))))
                        a = uno(meno(V[f[0]], c))
                        b = uno(croce(m, a))
                        F.append(sorted(f, key=lambda t: atan2(dot(meno(V[t], c), b), dot(meno(V[t], c), a))))
    return F


def _gira(v, g):
    c, s = cos(radians(g)), sin(radians(g))
    return (c * v[0] - s * v[1], s * v[0] + c * v[1], v[2])


def cinque():
    p = []
    centri = {"tetraedro": (64, 66, 58, 0), "cubo": (192, 62, 56, 0), "ottaedro": (320, 62, 56, 12), "dodecaedro": (118, 206, 57, 14), "icosaedro": (266, 206, 57, 20)}
    num = {"tetraedro": (4, 3), "cubo": (6, 4), "ottaedro": (8, 3), "dodecaedro": (12, 5), "icosaedro": (20, 3)}
    for nome, V in _solidi():
        cx, cy, u, g = centri[nome]
        S = Spazio(u, cx, cy)
        W = [_gira(v, g) for v in V]
        F = facce_convesse(W)
        assert len(F) == num[nome][0] and all(len(f) == num[nome][1] for f in F)
        p += [S.poliedro(W, F, "1"), text(cx, (62 if cy < 100 else 206) + 72, nome, "small")]
    return svg(384, 286, p, "I cinque poliedri regolari: tetraedro, cubo, ottaedro, dodecaedro, icosaedro.")


def tronco():
    S = Spazio(2.7, 160, 214)
    R, r, h = 15 * 1.6, 10 * 1.6, 24
    H = h * R / (R - r)
    g = atan2(OCCHIO[1], OCCHIO[0])
    O, K, V = (0, 0, 0), (0, 0, h), (0, 0, H)
    f1, o1 = _cono(S, O, R, H, "1")
    f2, o2 = _cono(S, K, r, H - h, "2")
    p = [f1, S.disco(K, r, "b4 pieno"), f2, o1, S.cerchio(K, r, "l4", [])]
    a = acos(-r * OCCHIO[2] / ((H - h) * cos(EL)))
    for t in (-a, a):
        p.append(S.tratto(V, piu(K, (r * cos(g + t), r * sin(g + t), 0)), "l2"))
    p += [S.tratto(O, V, "l3 nas"), S.tratto(O, piu(O, DES, R), "l0"), S.tratto(K, piu(K, DES, r), "l0"), S.nome(piu(O, DES, R / 2), "R", 0, -5, "v"), S.nome(piu(K, DES, r / 2), "r", 0, -5, "v"),
          S.nome((0, 0, h / 2), "h", -9, 6, "v t3"), S.nome((0, 0, (H + h) / 2), "x", -9, 8, "v t3")]
    return svg(320, 248, p, "Un cono di raggio R tagliato da un piano parallelo alla base. Togliendo il cono piccolo di raggio r e altezza x resta il tronco, di altezza h. Non è in scala.")


def misto():
    S = Spazio(40, 86, 152)
    O = (0, 0, 0)
    u, v, w = (2.2, 0.2, 0), (0.1, 3.6, 0), (-0.3, 1.1, 2.4)
    V = [piu(piu(per(i, u), v, j), w, k) for k in (0, 1) for j in (0, 1) for i in (0, 1)]
    F = scatola(0, 0, 0, 1, 1, 1)[1]
    q = facce(V, F)
    H = (w[0], w[1], 0)
    p = [punta("mi-1", "arrowhead1"), punta("mi-2", "arrowhead"), punta("mi-4", "arrowhead4"), punta("mi-3", "arrowhead3"), S.faccia(q[0], "b4"), S.poliedro(V, F, "0", extra=" lieve").replace('class="l0"', 'class="l0 fine"')]
    p += [S.vettore(O, (0, 0, 3.4), "mi-3", "l3"), S.vettore(O, u, "mi-1", "l1"), S.vettore(O, v, "mi-2", "l2"), S.vettore(O, w, "mi-4", "l4"), S.tratto(w, H, "l3 nas"), S.tratto(w, (0, 0, w[2]), "l0 nas"),
          S.retto((0, 0, w[2]), w[:2] + (0,), (0, 0, -1), 0.24)]
    p += [S.nome(per(0.5, u), "u", -9, -3, "v t1"), S.nome(per(0.72, v), "v", 0, 16, "v t2"), S.nome(per(0.42, w), "w", 13, 6, "v t4"), S.nome((0, 0, 3.4), "u × v", -8, 6, "v t3", "end"), S.nome((w[0], w[1], 1.3), "h", 10, 6, "v t3")]
    return svg(320, 224, p, "Un parallelepipedo obliquo costruito sui vettori u, v e w. L'altezza h è la proiezione di w sulla direzione di u per v.")
