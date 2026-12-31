"""Mattoni per disegnare le figure SVG del manuale a partire dai numeri veri.

Le classi CSS usate qui (f1, f2, axis, arc, ...) sono definite in stile/manuale.css.
"""
from fractions import Fraction

MENO = "−"


def n(v):
    """Numero scritto all'italiana: virgola decimale e segno meno tipografico."""
    if isinstance(v, Fraction):
        if v.denominator != 1:
            return f"{v.numerator}/{v.denominator}".replace("-", MENO)
        v = v.numerator
    s = f"{v:.10g}" if isinstance(v, float) else str(v)
    return s.replace("-", MENO).replace(".", ",")


def _f(x):
    return f"{float(x):.2f}".rstrip("0").rstrip(".")


def svg(w, h, parts, label):
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}">' + "".join(parts) + "</svg>"


def rect(x, y, w, h, cls="f0"):
    return f'<rect class="{cls}" x="{_f(x)}" y="{_f(y)}" width="{_f(w)}" height="{_f(h)}"/>'


def line(x1, y1, x2, y2, cls="tick"):
    return f'<line class="{cls}" x1="{_f(x1)}" y1="{_f(y1)}" x2="{_f(x2)}" y2="{_f(y2)}"/>'


def circle(cx, cy, r=4.5, cls="pt"):
    return f'<circle class="{cls}" cx="{_f(cx)}" cy="{_f(cy)}" r="{_f(r)}"/>'


def text(x, y, s, cls="", anchor="middle"):
    c = f' class="{cls}"' if cls else ""
    return f'<text{c} x="{_f(x)}" y="{_f(y)}" text-anchor="{anchor}">{s}</text>'


def path(d, cls, extra=""):
    return f'<path class="{cls}" d="{d}"{extra}/>'


def punta(mid, cls="arrowhead"):
    """Definisce la punta di freccia con identificativo mid (unico nella pagina)."""
    return (f'<defs><marker id="{mid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
            f'markerHeight="7" orient="auto-start-reverse"><path class="{cls}" d="M0 0L10 5L0 10z"/></marker></defs>')


def arco(x1, x2, y, h, mid, cls="arc"):
    """Arco con freccia da (x1, y) a (x2, y), alto h."""
    return path(f"M{_f(x1)} {_f(y)} Q{_f((x1 + x2) / 2)} {_f(y - h)} {_f(x2)} {_f(y)}", cls,
                f' marker-end="url(#{mid})"')


def freccia(x1, y1, x2, y2, mid, cls="arc"):
    return f'<line class="{cls}" x1="{_f(x1)}" y1="{_f(y1)}" x2="{_f(x2)}" y2="{_f(y2)}" marker-end="url(#{mid})"/>'


def frazione(x, y, a, b, cls=""):
    """Frazione a/b scritta in colonna, con la linea di frazione ad altezza y."""
    return text(x, y - 4, a, cls) + line(x - 8, y, x + 8, y, "fracbar") + text(x, y + 13, b, cls)


def graffa_o(x1, x2, y, d=6):
    """Parentesi orizzontale sotto o sopra un tratto (d negativo: sopra)."""
    return path(f"M{_f(x1)} {_f(y)} v{_f(d)} H{_f(x2)} v{_f(-d)}", "tick")


def graffa_v(x, y1, y2, d=6):
    return path(f"M{_f(x)} {_f(y1)} h{_f(d)} V{_f(y2)} h{_f(-d)}", "tick")


class Asse:
    """Linea dei numeri orizzontale: il valore v sta nel punto X(v)."""

    def __init__(self, vmin, vmax, x0, x1, y):
        self.vmin, self.vmax, self.x0, self.x1, self.y = Fraction(vmin), Fraction(vmax), x0, x1, y

    def X(self, v):
        return self.x0 + float((Fraction(v) - self.vmin) / (self.vmax - self.vmin)) * (self.x1 - self.x0)

    def disegna(self, passo=1, etichette=(), fuori=12, dy=20, cls="small", tacca=5, fmt=n):
        passo = Fraction(passo)
        parts = [line(self.x0 - fuori, self.y, self.x1 + fuori, self.y, "axis")]
        k = 0
        while self.vmin + k * passo <= self.vmax:
            x = self.X(self.vmin + k * passo)
            parts.append(line(x, self.y - tacca, x, self.y + tacca))
            k += 1
        for v in etichette:
            parts.append(text(self.X(v), self.y + dy, fmt(v), cls))
        return "".join(parts)


class Piano:
    """Piano cartesiano in scala. Il punto (x, y) sta in (X(x), Y(y)).

    p = Piano(-3, 5, -2, 6, u=30)      u: pixel per unità (uy se la scala verticale è diversa)
    svg(p.w, p.h, [p.griglia(), p.assi(), p.curva(lambda x: x*x), p.punto(1, 1, "P")], "descrizione")
    """

    def __init__(self, x0, x1, y0, y1, u=30, uy=None, margine=26):
        self.x0, self.x1, self.y0, self.y1 = x0, x1, y0, y1
        self.u, self.uy, self.m = u, uy or u, margine
        self.w, self.h = round((x1 - x0) * u + 2 * margine), round((y1 - y0) * self.uy + 2 * margine)

    def X(self, x):
        return self.m + (float(x) - self.x0) * self.u

    def Y(self, y):
        return self.m + (self.y1 - float(y)) * self.uy

    def griglia(self, passo=1, passo_y=None):
        import math
        py, s = passo_y or passo, []
        for a, b, p, v in ((self.x0, self.x1, passo, 1), (self.y0, self.y1, py, 0)):
            for k in range(math.ceil(a / p), math.floor(b / p) + 1):
                s.append(line(self.X(k * p), self.Y(self.y0), self.X(k * p), self.Y(self.y1), "gridline") if v
                         else line(self.X(self.x0), self.Y(k * p), self.X(self.x1), self.Y(k * p), "gridline"))
        return "".join(s)

    def assi(self, nx="x", ny="y", tacche_x=(), tacche_y=(), fmt=n, mid="fa"):
        """Assi con la freccia; tacche_x e tacche_y sono i valori da scrivere (coppie (valore, scritta) per scritte speciali)."""
        ox, oy = self.X(max(self.x0, min(0, self.x1))), self.Y(max(self.y0, min(0, self.y1)))
        s = [f'<defs><marker id="{mid}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
             '<path style="fill:var(--ink)" d="M0 0L10 5L0 10z"/></marker></defs>',
             f'<line class="axis" x1="{_f(self.X(self.x0) - 8)}" y1="{_f(oy)}" x2="{_f(self.X(self.x1) + 14)}" y2="{_f(oy)}" marker-end="url(#{mid})"/>',
             f'<line class="axis" x1="{_f(ox)}" y1="{_f(self.Y(self.y0) + 8)}" x2="{_f(ox)}" y2="{_f(self.Y(self.y1) - 14)}" marker-end="url(#{mid})"/>',
             text(self.X(self.x1) + 12, oy + 17, nx, "v"), text(ox - 12, self.Y(self.y1) - 8, ny, "v")]
        for v in tacche_x:
            v, e = v if isinstance(v, tuple) else (v, fmt(v))
            s += [line(self.X(v), oy - 4, self.X(v), oy + 4), text(self.X(v), oy + 17, e, "small")]
        for v in tacche_y:
            v, e = v if isinstance(v, tuple) else (v, fmt(v))
            s += [line(ox - 4, self.Y(v), ox + 4, self.Y(v)), text(ox - 8, self.Y(v) + 4, e, "small", "end")]
        return "".join(s)

    def curva(self, f, a=None, b=None, cls="curve", passi=240, extra=""):
        """Grafico di f tra a e b, disegnato solo dove sta nel riquadro. f può sollevare un errore dove non esiste."""
        a, b = self.x0 if a is None else a, self.x1 if b is None else b
        d, su = [], False
        for k in range(passi + 1):
            x = a + (b - a) * k / passi
            try:
                y = float(f(x))
                dentro = self.y0 - 1e-9 <= y <= self.y1 + 1e-9
            except (ValueError, ZeroDivisionError, OverflowError, TypeError):
                dentro = False
            if dentro:
                d.append(f"{'L' if su else 'M'}{_f(self.X(x))} {_f(self.Y(y))}")
            su = dentro
        return path("".join(d), cls, extra)

    def parametrica(self, fx, fy, a, b, cls="curve", passi=240):
        """Curva di punti (fx(t), fy(t)), per t da a a b."""
        q = [(fx(a + (b - a) * k / passi), fy(a + (b - a) * k / passi)) for k in range(passi + 1)]
        return path("M" + "L".join(f"{_f(self.X(x))} {_f(self.Y(y))}" for x, y in q), cls)

    def retta(self, x1, y1, x2, y2, cls="curve"):
        """Segmento tra due punti dati in coordinate del piano."""
        return line(self.X(x1), self.Y(y1), self.X(x2), self.Y(y2), cls)

    def poligono(self, punti, cls="f1"):
        return f'<polygon class="{cls}" points="' + " ".join(f"{_f(self.X(x))},{_f(self.Y(y))}" for x, y in punti) + '"/>'

    def area(self, f, a, b, base=0, cls="f1", passi=80):
        """Regione tra il grafico di f e la quota base (numero o funzione), per x da a a b."""
        g = base if callable(base) else (lambda x: base)
        xs = [a + (b - a) * k / passi for k in range(passi + 1)]
        return self.poligono([(x, f(x)) for x in xs] + [(x, g(x)) for x in reversed(xs)], cls)

    def punto(self, x, y, nome="", dx=8, dy=-8, cls="pt", ctesto="", anchor="start"):
        return circle(self.X(x), self.Y(y), 4, cls) + (text(self.X(x) + dx, self.Y(y) + dy, nome, ctesto, anchor) if nome else "")

    def vuoto(self, x, y, colore="var(--f1-line)"):
        """Pallino vuoto: il punto non appartiene al grafico."""
        return f'<circle cx="{_f(self.X(x))}" cy="{_f(self.Y(y))}" r="4" style="fill:var(--bg);stroke:{colore};stroke-width:1.8"/>'

    def guide(self, x, y):
        """Tratteggi dal punto (x, y) ai due assi."""
        ox, oy = max(self.x0, min(0, self.x1)), max(self.y0, min(0, self.y1))
        return self.retta(x, oy, x, y, "guide") + self.retta(ox, y, x, y, "guide")

    def scritta(self, x, y, s, cls="", anchor="middle", dx=0, dy=0):
        return text(self.X(x) + dx, self.Y(y) + dy, s, cls, anchor)


def arco_angolo(cx, cy, r, g1, g2, cls="arc", nome="", ctesto="small", rt=None):
    """Arco che segna un angolo di vertice (cx, cy), da g1 a g2 gradi in senso antiorario (pixel, y verso il basso)."""
    import math
    P = lambda g, q: (cx + q * math.cos(math.radians(g)), cy - q * math.sin(math.radians(g)))
    (xa, ya), (xb, yb) = P(g1, r), P(g2, r)
    s = path(f"M{_f(xa)} {_f(ya)}A{_f(r)} {_f(r)} 0 {int(abs(g2 - g1) > 180)} 0 {_f(xb)} {_f(yb)}", cls)
    if nome:
        x, y = P((g1 + g2) / 2, rt or r + 13)
        s += text(x, y + 4, nome, ctesto)
    return s


def angolo_retto(x, y, g, d=9, cls="tick"):
    """Quadratino di angolo retto nel vertice (x, y); g è la direzione, in gradi, del primo lato (il secondo è a g + 90)."""
    import math
    c, s = math.cos(math.radians(g)), math.sin(math.radians(g))
    a, b, e = (x + d * c, y - d * s), (x + d * (c - s), y - d * (s + c)), (x - d * s, y - d * c)
    return path(f"M{_f(a[0])} {_f(a[1])}L{_f(b[0])} {_f(b[1])}L{_f(e[0])} {_f(e[1])}", cls)


def poligono(punti, cls="f1"):
    """Poligono con i vertici in pixel."""
    return f'<polygon class="{cls}" points="' + " ".join(f"{_f(x)},{_f(y)}" for x, y in punti) + '"/>'
