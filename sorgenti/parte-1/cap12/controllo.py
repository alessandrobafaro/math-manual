#!/usr/bin/env python3
"""Controllo dei risultati del Capitolo 12. Si ferma con un errore se qualcosa nel testo è sbagliato."""
import math

from sympy import (Rational as F, Symbol, acos, asin, atan, atan2, cos, cot, deg, expand, expand_trig, nsimplify, pi, rad, simplify, sin, solve, sqrt,
                   symbols, tan, trigsimp)

x, y, a, b, c, t, p, q, m, n = symbols("x y a b c t p q m n", real=True)
A, B, r = symbols("alpha beta r", real=True)
fatti = 0


def vero(cond, cosa):
    global fatti
    assert cond, cosa
    fatti += 1


def num(e, v, cifre=3):
    """e, arrotondato a cifre decimali, è v."""
    return abs(float(e) - v) <= 0.5 * 10**-cifre + 1e-12


def ug(u, v):
    """Uguaglianza esatta di due numeri."""
    return simplify(u - v) == 0 or abs(float((u - v).evalf(40))) < 1e-30


def ident(u, v, *lettere):
    """Identità: uguaglianza in molti punti non speciali (e per via simbolica quando ci riesce)."""
    d = u - v
    for k in range(1, 12):
        val = d.subs({s: F(37 * k * (i + 2) + 5 * i, 91) * (-1) ** (k * i) for i, s in enumerate(lettere)})
        if abs(val.evalf(30)) > 1e-20:
            return False
    return True


def zeri(f, lo=0.0, hi=2 * math.pi, passi=20011):
    """Tutti gli zeri di f in [lo, hi), anche dove f tocca lo zero senza cambiare segno."""
    lo -= 1e-2
    hi -= 1e-2
    xs = [lo + (hi - lo) * k / passi for k in range(passi + 1)]
    v = [abs(f(s)) for s in xs]
    out = []
    for k in range(1, passi):
        if v[k] <= v[k - 1] and v[k] <= v[k + 1] and v[k] < 0.05:
            s, e = xs[k - 1], xs[k + 1]
            for _ in range(200):
                u1, u2 = s + (e - s) / 3, e - (e - s) / 3
                if abs(f(u1)) < abs(f(u2)):
                    e = u2
                else:
                    s = u1
            z = (s + e) / 2
            if abs(f(z)) < 1e-7 and (not out or z - out[-1] > 1e-4):
                out.append(z)
    return out


def stesse(f, attese, cosa, **k):
    """Le soluzioni di f = 0 in un giro sono esattamente quelle attese."""
    tr = zeri(f, **k)
    att = sorted(float(e) for e in attese)
    vero(len(tr) == len(att) and all(abs(u - v) < 1e-3 for u, v in zip(tr, att)), (cosa, tr, att))


def dise(f, intervalli, cosa, lo=-math.pi, hi=math.pi):
    """f vera in [lo, hi) esattamente negli intervalli dati (aperti o chiusi: si evitano i bordi)."""
    for k in range(4001):
        s = lo + (hi - lo) * (k + 0.37) / 4002
        dentro = any(u < s < v for u, v in intervalli)
        if any(abs(s - z) < 1e-6 for i in intervalli for z in i):
            continue
        assert f(s) == dentro, (cosa, s)
    vero(True, cosa)


G = lambda g: rad(g)
S, C, T, PI = math.sin, math.cos, math.tan, math.pi

# ---------------------------------------------------------------- 1
vero(num(sin(G(35)), 0.574) and num(cos(G(35)), 0.819) and num(tan(G(35)), 0.700), "1.1 rapporti di 35°")
vero(num(4 * sin(G(35)), 2.29, 2) and num(7 * sin(G(35)), 4.02, 2) and num(10 * sin(G(35)), 5.74, 2) and num(tan(G(80)), 5.67, 2), "1.1 scala mobile")
vero(num(deg(1), 57.3, 1) and num(2 * pi, 6.28, 2), "1.2 radiante")
vero([deg(pi / 3), deg(3 * pi / 4), rad(30), rad(45), rad(60), rad(90), rad(120), rad(180), rad(270), rad(360)]
     == [60, 135, pi / 6, pi / 4, pi / 3, pi / 2, 2 * pi / 3, pi, 3 * pi / 2, 2 * pi], "1.2 conversioni")
vero(simplify(pi * r**2 * A / (2 * pi) - r**2 * A / 2) == 0, "1.2 settore")
vero(num(S(0.5), 0.4794, 4) and num(S(0.1), 0.09983, 5) and num(S(0.01), 0.00999983, 8) and num(sin(G(1)), 0.01745, 5) and num(sin(30), -0.988), "1.2 seni piccoli")
vero([(cos(v), sin(v)) for v in (0, pi / 2, pi, 3 * pi / 2)] == [(1, 0), (0, 1), (-1, 0), (0, -1)], "1.3 quattro punti")
vero(F(3, 5) ** 2 + F(4, 5) ** 2 == 1 and 1 - F(3, 5) ** 2 == F(16, 25), "1.4")
vero(ident(1 + tan(x) ** 2, 1 / cos(x) ** 2, x) and ident(tan(x + pi), tan(x), x), "1.5 identità")
vero(1 / (1 + F(3, 4) ** 2) == F(16, 25) and F(3, 4) * F(-4, 5) == F(-3, 5), "1.5 esempio")
vero(sin(pi / 6) == F(1, 2) == cos(pi / 3) and sin(pi / 4) == cos(pi / 4) == sqrt(2) / 2 and sin(pi / 3) == cos(pi / 6) == sqrt(3) / 2
     and tan(pi / 6) == sqrt(3) / 3 and tan(pi / 4) == 1 and tan(pi / 3) == sqrt(3), "1.6")
vero([sin(rad(g)) for g in (0, 30, 45, 60, 90)] == [sqrt(k) / 2 for k in range(5)], "1.6 radici di k mezzi")
vero(all(ident(u, v, x) for u, v in [(cos(-x), cos(x)), (sin(-x), -sin(x)), (cos(pi - x), -cos(x)), (sin(pi - x), sin(x)), (cos(pi + x), -cos(x)), (sin(pi + x), -sin(x)),
     (cos(pi / 2 - x), sin(x)), (sin(pi / 2 - x), cos(x)), (cos(pi / 2 + x), -sin(x)), (sin(pi / 2 + x), cos(x)), (tan(-x), -tan(x)), (tan(pi / 2 - x), 1 / tan(x))]), "1.7")
vero(sin(4 * pi / 3) == -sqrt(3) / 2 and cos(5 * pi / 6) == -sqrt(3) / 2 and tan(2 * pi / 3) == -sqrt(3) and cos(17 * pi / 4) == sqrt(2) / 2, "1.7 esempi")
vero(sqrt(3 + 1) == 2 and 2 * cos(5 * pi / 6) == -sqrt(3) and 2 * sin(5 * pi / 6) == 1 and atan(1 / (-sqrt(3))) == -pi / 6 and atan2(1, -sqrt(3)) == 5 * pi / 6, "1.8")

# ---------------------------------------------------------------- 2
vero(ident(sin(x + pi / 2), cos(x), x), "2.1")
vero(num(tan(G(89)), 57.3, 1) and num(tan(G(F(899, 10))), 573, 0), "2.2")
h = lambda s: 22 + 20 * sin(pi * s / 6 - pi / 2)
vero([h(v) for v in (0, 3, 6, 9, 12)] == [2, 22, 42, 22, 2] and 2 * pi / (pi / 6) == 12, "2.3 ruota")
vero(ident(2 * sin(2 * x - pi / 3), 2 * sin(2 * (x - pi / 6)), x) and 2 * pi / 2 == pi, "2.3 spostamento")
vero(ident(-sin(x), sin(x + pi), x), "2.3 segno")
vero(asin(F(1, 2)) == pi / 6 and asin(sin(5 * pi / 6)) == pi / 6, "2.4")
vero(all(num(S(math.acos(v)), math.sqrt(1 - v * v), 12) and num(C(math.asin(v)), math.sqrt(1 - v * v), 12) and num(math.asin(v) + math.acos(v), PI / 2, 12) for v in (-1, -.7, 0, .2, .9, 1)), "2.4 cos(arcsin)")
vero(all(num(C(math.atan(v)), 1 / math.sqrt(1 + v * v), 12) and num(S(math.atan(v)), v / math.sqrt(1 + v * v), 12) for v in (-5, -.7, 0, .2, 9)), "2.4 cos(arctan)")

# ---------------------------------------------------------------- 3
PQ2 = (cos(A) - cos(B)) ** 2 + (sin(A) - sin(B)) ** 2
vero(trigsimp(expand(PQ2) - (2 - 2 * (cos(A) * cos(B) + sin(A) * sin(B)))) == 0, "3.1 PQ")
vero(trigsimp(expand((cos(A - B) - 1) ** 2 + sin(A - B) ** 2) - (2 - 2 * cos(A - B))) == 0, "3.1 P'A")
vero(ug(cos(G(15)), (sqrt(6) + sqrt(2)) / 4) and num(cos(G(15)), 0.966) and num(cos(G(45)) - cos(G(30)), -0.159) and num(cos(G(45)), 0.707) and num(cos(G(30)), 0.866), "3.1 cos 15°")
vero(all(ident(u, v, A, B) for u, v in [(cos(A - B), cos(A) * cos(B) + sin(A) * sin(B)), (cos(A + B), cos(A) * cos(B) - sin(A) * sin(B)), (sin(A + B), sin(A) * cos(B) + cos(A) * sin(B)),
     (sin(A - B), sin(A) * cos(B) - cos(A) * sin(B)), (tan(A + B), (tan(A) + tan(B)) / (1 - tan(A) * tan(B))), (tan(A - B), (tan(A) - tan(B)) / (1 + tan(A) * tan(B)))]), "3.2")
vero(ug(sin(G(75)), (sqrt(6) + sqrt(2)) / 4), "3.2 sin 75°")
vero(ident(r * cos(B + A), r * cos(B) * cos(A) - r * sin(B) * sin(A), A, B, r) and ident(r * sin(B + A), r * cos(B) * sin(A) + r * sin(B) * cos(A), A, B, r), "3.2 rotazione")
vero(all(ident(u, v, A) for u, v in [(sin(2 * A), 2 * sin(A) * cos(A)), (cos(2 * A), cos(A) ** 2 - sin(A) ** 2), (cos(2 * A), 1 - 2 * sin(A) ** 2), (cos(2 * A), 2 * cos(A) ** 2 - 1),
     (tan(2 * A), 2 * tan(A) / (1 - tan(A) ** 2)), (cos(3 * A), 4 * cos(A) ** 3 - 3 * cos(A)), (sin(A) ** 2, (1 - cos(2 * A)) / 2), (cos(A) ** 2, (1 + cos(2 * A)) / 2)]), "3.3")
vero(all(ident(u, v, A) for u, v in [(sin(A / 2) ** 2, (1 - cos(A)) / 2), (cos(A / 2) ** 2, (1 + cos(A)) / 2), (tan(A / 2), sin(A) / (1 + cos(A))),
     (sin(A), 2 * tan(A / 2) / (1 + tan(A / 2) ** 2)), (cos(A), (1 - tan(A / 2) ** 2) / (1 + tan(A / 2) ** 2)), (tan(A), 2 * tan(A / 2) / (1 - tan(A / 2) ** 2))]), "3.4")
vero(ug(cos(pi / 8), sqrt(2 + sqrt(2)) / 2) and num(cos(pi / 8), 0.924), "3.4 cos 22,5°")
PT = lambda s: ((1 - s**2) / (1 + s**2), 2 * s / (1 + s**2))
vero(PT(F(1, 2)) == (F(3, 5), F(4, 5)) and PT(F(2, 3)) == (F(5, 13), F(12, 13)), "3.4 terne")
vero(all(ident(u, v, p, q) for u, v in [(sin(p) + sin(q), 2 * sin((p + q) / 2) * cos((p - q) / 2)), (sin(p) - sin(q), 2 * cos((p + q) / 2) * sin((p - q) / 2)),
     (cos(p) + cos(q), 2 * cos((p + q) / 2) * cos((p - q) / 2)), (cos(p) - cos(q), -2 * sin((p + q) / 2) * sin((p - q) / 2)),
     (sin(p) * cos(q), (sin(p + q) + sin(p - q)) / 2), (cos(p) * cos(q), (cos(p - q) + cos(p + q)) / 2), (sin(p) * sin(q), (cos(p - q) - cos(p + q)) / 2)]), "3.5")
vero(ident(sin(880 * pi * t) + sin(888 * pi * t), 2 * sin(884 * pi * t) * cos(4 * pi * t), t) and ident(sin(10 * x) + sin(12 * x), 2 * sin(11 * x) * cos(x), x), "3.5 battimenti")
vero(ident(3 * sin(x) + 4 * cos(x), 5 * sin(x + atan(F(4, 3))), x) and num(atan(F(4, 3)), 0.927) and ident(-sin(x) + sqrt(3) * cos(x), 2 * sin(x + 2 * pi / 3), x)
     and ident(sqrt(3) * sin(x) + cos(x), 2 * sin(x + pi / 6), x), "3.6")
vero((3 - F(1, 2)) / (1 + 3 * F(1, 2)) == 1, "3.7")
vero(ident((1 - cos(x)) / sin(x), sin(x) / (1 + cos(x)), x) and ident((1 - cos(x)) / sin(x), tan(x / 2), x), "3.8")

# ---------------------------------------------------------------- 4
stesse(lambda s: S(s) - .5, [pi / 6, 5 * pi / 6], "4.1 seno")
stesse(lambda s: C(s) + .5, [2 * pi / 3, 4 * pi / 3], "4.1 coseno")
stesse(lambda s: S(s) - C(s), [pi / 4, 5 * pi / 4], "4.1 tangente")
stesse(lambda s: S(2 * s) - math.sqrt(3) / 2, [pi / 6, pi / 3, 7 * pi / 6, 4 * pi / 3], "4.1 seno di 2x")
stesse(lambda s: C(3 * s) - C(s), [0, pi / 2, pi, 3 * pi / 2], "4.1 coseni uguali")
vero(set(solve(2 * t**2 - 5 * t + 2, t)) == {2, F(1, 2)} and expand(2 * (1 - t**2) + 5 * t - 4 + 2 * t**2 - 5 * t + 2) == 0, "4.2 sostituzione")
stesse(lambda s: 2 * C(s) ** 2 + 5 * S(s) - 4, [pi / 6, 5 * pi / 6], "4.2 a")
stesse(lambda s: S(2 * s) - S(s), [0, pi, pi / 3, 5 * pi / 3], "4.2 b")
stesse(lambda s: S(s) + S(3 * s) - S(2 * s), [0, pi / 2, pi, 3 * pi / 2, pi / 3, 5 * pi / 3], "4.2 c")
stesse(lambda s: math.sqrt(3) * S(s) + C(s) - 1, [0, 2 * pi / 3], "4.3 onda")
stesse(lambda s: S(s) - C(s) - 1, [pi / 2, pi], "4.3 soluzione persa")
stesse(lambda s: S(s) ** 2 + 2 * S(s) * C(s) - 3 * C(s) ** 2, [pi / 4, 5 * pi / 4, atan(-3) + pi, atan(-3) + 2 * pi], "4.4 a")
vero(set(solve(t**2 + 2 * t - 3, t)) == {1, -3} and num(atan(3), 1.249), "4.4 trinomio")
stesse(lambda s: S(s) ** 2 + math.sqrt(3) * S(s) * C(s) - 1, [pi / 2, 3 * pi / 2, pi / 6, 7 * pi / 6], "4.4 b")
dise(lambda s: S(s) > .5, [(PI / 6, 5 * PI / 6)], "4.5 seno")
dise(lambda s: C(s) > .5, [(-PI / 3, PI / 3)], "4.5 coseno")
dise(lambda s: T(s) <= 1, [(-PI / 2, PI / 4)], "4.5 tangente", lo=-PI / 2, hi=PI / 2)
dise(lambda s: 2 * C(s) ** 2 - C(s) - 1 < 0, [(-2 * PI / 3, 0), (0, 2 * PI / 3)], "4.5 secondo grado")
vero(expand((2 * t + 1) * (t - 1)) == 2 * t**2 - t - 1, "4.5 trinomio")
dise(lambda s: S(s) * (2 * C(s) - 1) >= 0, [(0, PI / 3), (PI, 5 * PI / 3)], "4.5 prodotto", lo=0, hi=2 * PI)
dise(lambda s: S(s) + C(s) > 1, [(0, PI / 2)], "4.5 lineare")

# ---------------------------------------------------------------- 5
gr = lambda e: float(deg(e))
vero(num(gr(atan(0.12)), 6.8, 1) and num(500 * sin(atan(0.12)), 59.6, 1) and 500 * 0.12 == 60, "5.1")
vero(ident(a * b * sin(A) / 2, a * b * sin(pi - A) / 2, a, b, A), "5.2")
vero(25 + 64 - 2 * 5 * 8 * cos(G(60)) == 49 and 25 + 64 - 2 * 5 * 8 * cos(G(120)) == 129 and num(sqrt(89), 9.43, 2) and num(sqrt(129), 11.36, 2), "5.3 tre triangoli")
vero(trigsimp(expand((a * cos(A) - b) ** 2 + (a * sin(A)) ** 2) - (a**2 + b**2 - 2 * a * b * cos(A))) == 0, "5.3")
vero(num(gr(asin(F(5, 6))), 56.4, 1) and num(180 - gr(asin(F(5, 6))), 123.6, 1) and 10 * sin(G(30)) == 5 and num(10 * cos(G(30)), 8.66, 2) and num(sqrt(11), 3.32, 2)
     and num(10 * cos(G(30)) + sqrt(11), 11.98, 2) and num(10 * cos(G(30)) - sqrt(11), 5.34, 2), "5.4")
torre = lambda u, v, d: d * sin(G(u)) * sin(G(v)) / sin(G(v - u))
vero(num(50 * sin(G(28)) / sin(G(13)), 104.3, 1) and num(torre(28, 41, 50), 68.5, 1) and num(torre(F(57, 2), 41, 50), 72.3, 1), "5.5 torre")
vero(ident(torre(10, 25, 1), 1 / (cot(G(10)) - cot(G(25))), x), "5.5 altra via")

# ---------------------------------------------------------------- errori tipici
vero(sin(pi / 2 + pi / 2) == 0 and num(sin(30), -0.988) and num(asin(F(4, 5)), 0.927) and num(1 / S(0.5), 2.086) and num(math.asin(0.5), 0.524), "errori")
vero(gr(acos(F(3**2 + 5**2 - 7**2, 30))) == 120, "errori: angolo ottuso")
stesse(lambda s: S(s) * C(s) - S(s), [0, pi], "errori: semplificare")
vero(num(5 * sin(G(120)) / 7, 0.6186, 4) and num(gr(math.asin(7 * math.sin(math.radians(38.2)) / 5)), 60, 0), "errori: angolo acuto al posto di 120")

# ---------------------------------------------------------------- esercizi
vero(8**2 + 15**2 == 17**2, "es 1")
vero(rad(75) == 5 * pi / 12 and deg(7 * pi / 6) == 210 and num(1.5 * rad(24), 0.63, 2) and rad(24) == 2 * pi / 15 and F(1, 2) * 16 * F(3, 2) == 12, "es 2")
vero([sin(7 * pi / 6), cos(-3 * pi / 4), tan(5 * pi / 3), sin(23 * pi / 6)] == [-F(1, 2), -sqrt(2) / 2, -sqrt(3), -F(1, 2)] and 23 * pi / 6 == 4 * pi - pi / 6, "es 3")
vero(1 / F(1 + 4) == F(1, 5) and ug(-2 * (-1 / sqrt(5)), 2 * sqrt(5) / 5), "es 4")
vero(sqrt(4 + 12) == 4 and 4 * cos(4 * pi / 3) == -2 and 4 * sin(4 * pi / 3) == -2 * sqrt(3) and 6 * cos(3 * pi / 4) == -3 * sqrt(2) and 6 * sin(3 * pi / 4) == 3 * sqrt(2), "es 5")
vero(acos(-sqrt(3) / 2) == 5 * pi / 6 and asin(sin(3 * pi / 4)) == pi / 4 and ug(sin(atan(2)), 2 / sqrt(5)), "es 6")
vero(ug(tan(G(15)), 2 - sqrt(3)) and ug((1 - 1 / sqrt(3)) / (1 + 1 / sqrt(3)), 2 - sqrt(3)), "es 7")
stesse(lambda s: 2 * C(s) + math.sqrt(2), [3 * pi / 4, 5 * pi / 4], "es 8a")
stesse(lambda s: S(3 * s) - C(3 * s), [pi / 12 + k * pi / 3 for k in range(6)], "es 8b")
mar = lambda s: 2.1 + 1.3 * C(PI / 6 * (s - 2))
vero(num(mar(2), 3.4, 9) and num(mar(8), 0.8, 9) and num(mar(4), 2.75, 9) and num(mar(5), 2.1, 9) and num(mar(14), 3.4, 9), "es 9 marea")
vero(num(max(2 * C(s / 1000) * S(s / 1000) for s in range(1571)), 1, 5) and 2 * cos(pi / 4) == sqrt(2) and simplify(2 * cos(pi / 4) * sin(pi / 4)) == 1, "es 10")
vero(ug(sqrt(2 + sqrt(3)) / 2, (sqrt(6) + sqrt(2)) / 4) and expand(((sqrt(6) + sqrt(2)) / 4) ** 2) == F(1, 2) + sqrt(3) / 4 and sqrt(6) * sqrt(2) == 2 * sqrt(3), "es 11")
vero(ident(tan(x) + 1 / tan(x), 2 / sin(2 * x), x), "es 12")
vero(5**2 + 12**2 == 13**2 and 5 * F(5, 13) + 12 * F(12, 13) == 13, "es 13")
stesse(lambda s: C(2 * s) + 3 * S(s) - 2, [pi / 2, pi / 6, 5 * pi / 6], "es 14")
vero(set(solve(2 * t**2 - 3 * t + 1, t)) == {1, F(1, 2)}, "es 14 trinomio")
stesse(lambda s: S(s) ** 2 - 2 * S(s) * C(s) - 3 * C(s) ** 2, [atan(3), atan(3) + pi, 3 * pi / 4, 7 * pi / 4], "es 15")
vero(set(solve(t**2 - 2 * t - 3, t)) == {3, -1}, "es 15 trinomio")
stesse(lambda s: S(s) * C(s) - C(s), [pi / 2, 3 * pi / 2], "es 16a")
stesse(lambda s: S(s) + C(s) - 1, [0, pi / 2], "es 16b")
stesse(lambda s: S(2 * s), [0, pi / 2, pi, 3 * pi / 2], "es 16b, dopo il quadrato")
vero(ident((sin(x) + cos(x)) ** 2, 1 + sin(2 * x), x), "es 16b quadrato")
dise(lambda s: T(s) >= math.sqrt(3), [(PI / 3, PI / 2)], "es 17", lo=-PI / 2, hi=PI / 2)
vero(T(2) < 0 and 2 > PI / 3, "es 17 controesempio")
vero({s for e in (1, -1) for s in solve((m - 2) - e * (1 + 2 * m), m)} == {-3, F(1, 3)}, "es 18")
vero(asin(F(10, 20)) == pi / 6, "es 19")
s18 = (sqrt(5) - 1) / 4
vero(ug(sin(G(18)), s18) and set(solve(4 * t**2 + 2 * t - 1, t)) == {s18, (-1 - sqrt(5)) / 4} and num(s18, 0.309) and num(2 * s18, 0.618), "es 20")
for k in range(1, 8):
    assert ident(sum(sin(j * x) for j in range(1, k + 1)) * 2 * sin(x / 2), cos(x / 2) - cos((k + F(1, 2)) * x), x), "es 21"
vero(ident(2 * sin(m * x) * sin(x / 2), cos((m - F(1, 2)) * x) - cos((m + F(1, 2)) * x), x, m), "es 21 passo")
AC, AD = 100 * sin(G(45)) / sin(G(60)), 100 * sin(G(80)) / sin(G(60))
CD = sqrt(AC**2 + AD**2 - 2 * AC * AD * cos(G(35)))
vero(num(AC, 81.6, 1) and num(AD, 113.7, 1) and num(CD, 66.2, 1) and num(100 * sin(G(35)) / sin(G(60)) - CD, 0, 9), "es 22")

# ---------------------------------------------------------------- verifica
vero(6 * sin(G(60)) == 3 * sqrt(3) and 6 * cos(G(60)) == 3 and 6 * sin(G(45)) == 3 * sqrt(2) and num(3 * sqrt(3) - 3 * sqrt(2), 0.95, 2), "v 1")
vero(deg(7 * pi / 12) == 105, "v 2")
vero([sin(5 * pi / 4), cos(11 * pi / 6), tan(-2 * pi / 3)] == [-sqrt(2) / 2, sqrt(3) / 2, sqrt(3)], "v 3")
vero(1 - F(4, 9) == F(5, 9) and ug(F(2, 3) / (-sqrt(5) / 3), -2 * sqrt(5) / 5) and ug(2 * F(2, 3) * (-sqrt(5) / 3), -4 * sqrt(5) / 9), "v 4")
f6 = lambda s: 4 * sin(pi * s / 3 + pi / 6) - 1
vero(f6(1) == 3 and 2 * pi / (pi / 3) == 6 and all(float(f6(F(k, 10))) < 3 for k in range(10)) and f6(4) == -5, "v 6")
vero(asin(sin(2 * pi / 3)) == pi / 3 and ug(sin(acos(F(1, 3))), 2 * sqrt(2) / 3), "v 7")
vero((1 - F(7, 25)) / 2 == F(9, 25) and (1 + F(7, 25)) / 2 == F(16, 25), "v 8")
stesse(lambda s: S(2 * s) - math.sqrt(3) * C(s), [pi / 2, 3 * pi / 2, pi / 3, 2 * pi / 3], "v 9")
stesse(lambda s: S(s) + math.sqrt(3) * C(s) - math.sqrt(2), [5 * pi / 12, 23 * pi / 12], "v 10")
vero(ident(sin(x) + sqrt(3) * cos(x), 2 * sin(x + pi / 3), x) and pi / 4 - pi / 3 == -pi / 12 and 3 * pi / 4 - pi / 3 == 5 * pi / 12, "v 10 onda")
dise(lambda s: 2 * C(s) ** 2 + C(s) - 1 <= 0, [(PI / 3, 5 * PI / 3)], "v 11", lo=0, hi=2 * PI)
vero(expand((2 * t - 1) * (t + 1)) == 2 * t**2 + t - 1, "v 11 trinomio")
vero(F(9 + 25 - 49, 30) == -F(1, 2) and ug(F(1, 2) * 3 * 5 * sin(2 * pi / 3), 15 * sqrt(3) / 4), "v 12a")
vero(8 * sin(G(30)) / 5 == F(4, 5) and set(solve(t**2 - 16 * cos(G(30)) * t + 64 - 25, t)) == {4 * sqrt(3) + 3, 4 * sqrt(3) - 3}, "v 12b")
print(f"Capitolo 12: {fatti} gruppi di risultati controllati, tutti corretti.")
