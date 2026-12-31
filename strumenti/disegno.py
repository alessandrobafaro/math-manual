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
