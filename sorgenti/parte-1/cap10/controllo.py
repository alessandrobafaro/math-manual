#!/usr/bin/env python3
"""Controllo dei risultati del Capitolo 10. Si ferma con un errore se qualcosa nel testo è sbagliato."""
from math import floor, isclose, sqrt as rad

from sympy import (Interval, Rational as F, S, Symbol, Union, cancel, diff, expand, factor, oo, simplify, solve,
                   solveset, sqrt, summation, symbols)
from sympy.calculus.util import continuous_domain, function_range

x, y, a, b, h, k, n, p, q, t, j = symbols("x y a b h k n p q t j", real=True)
m = Symbol("m", integer=True, positive=True)
fatti = 0


def vero(cond, cosa):
    global fatti
    assert cond, cosa
    fatti += 1


def ug(*coppie, cosa):
    for u, v in coppie:
        assert simplify(u - v) == 0, (cosa, u, v)
    vero(True, cosa)


def dom(f):
    return continuous_domain(f, x, S.Reals)


R = S.Reals
V = x * (12 - 2 * x) ** 2
cub = x**3 - 3 * x
v = lambda f, c: f.subs(x, c)

# 1 ----------------------------------------------------------------------------------------------------
vero([v(V, c) for c in range(1, 6)] == [100, 128, 108, 64, 20] and v(V, 10) == 640, "1.1-1.2 scatola")
f = x**2 - 5 * x
ug((v(f, x + 1), x**2 - 3 * x - 4), (f + 1, x**2 - 5 * x + 1), cosa="1.1 sostituzione")
f = x**2 - 4 * x + 7
ug(((x - 2) ** 2 + 3, f), (v(f, 2 + sqrt(y - 3)), y), cosa="1.2 quadrato")
vero(function_range(f, x, R) == Interval(3, oo), "1.2 immagine")
vero(solve(9 + y**2 - 25, y) == [-4, 4], "1.3 circonferenza")
vero(dom(sqrt(x**2 - 4) / (x - 3)) == Union(Interval(-oo, -2), Interval.Ropen(2, 3), Interval.open(3, oo)), "1.4 a")
vero(dom(sqrt(3 - sqrt(x))) == Interval(0, 9), "1.4 b")
vero(dom(sqrt(x - 5) + sqrt(2 - x)) == S.EmptySet, "1.4 c")
T = lambda c: F(c, 5) if c <= 10 else 2 + F(3, 10) * (c - 10)
vero(T(10) == 2 and T(11) - T(10) == F(3, 10) and F(3, 10) * 10 == 3, "1.5 scaglioni")
vero([floor(2.7), floor(5), floor(-2.3)] == [2, 5, -3], "1.5 parte intera")

# 2 ----------------------------------------------------------------------------------------------------
ug((x * (x + sqrt(3)) * (x - sqrt(3)), cub), cosa="2.1")
vero(solveset(cub > 0, x, R) == Union(Interval.open(-sqrt(3), 0), Interval.open(sqrt(3), oo)), "2.1 segno")
ug((v(cub, b) - v(cub, a), (b - a) * (a**2 + a * b + b**2 - 3)), cosa="2.2")
vero(solveset(diff(cub, x) > 0, x, R) == Union(Interval.open(-oo, -1), Interval.open(1, oo)), "2.2 tratti")
ug((128 - V, 4 * (x - 2) ** 2 * (8 - x)), (128 - V, -4 * (x**3 - 12 * x**2 + 36 * x - 32)), cosa="2.3 massimo")
vero(v(cub, -1) == 2 and v(cub, 1) == -2, "2.3 locali")
g = x**2 / (x**2 + 1)
ug((g, 1 - 1 / (x**2 + 1)), cosa="2.3 limitata")
vero(function_range(g, x, R) == Interval.Ropen(0, 1), "2.3 immagine di g")
ug((v((x - 2) ** 2 + 3, 2 + h), h**2 + 3), (v((x - 2) ** 2 + 3, 2 - h), h**2 + 3), (v(cub, -x), -cub), cosa="2.4")
vero(v(x**2 + x, 1) == 2 and v(x**2 + x, -1) == 0 and 100 == 7 * 14 + 2, "2.4-2.5")
vero(all(isclose((c + 1) - floor(c + 1), c - floor(c)) for c in (-1.7, -0.2, 0.4, 2.9)), "2.5 parte frazionaria")
vero(1 / F(1, 100) ** 2 == 10000 and [sqrt(c) for c in (4, 100, 10000)] == [2, 10, 100], "2.6")
conta = lambda c: len([r for r in map(complex, (cub - c).as_poly(x).nroots(n=20)) if abs(r.imag) < 1e-7])
vero([conta(c) for c in (1, -1, 3, -3)] == [3, 3, 1, 1] and factor(cub - 2) == (x - 2) * (x + 1) ** 2 and factor(cub + 2) == (x + 2) * (x - 1) ** 2, "2.7 livelli")
c3 = lambda c: c**3 - 3 * c
vero(round(c3(1.87), 3) == 0.929 and round(c3(1.88), 3) == 1.005, "2.7 stima")
ug(((x - 2) ** 2 - x, x**2 - 5 * x + 4), cosa="2.7 radice")
vero(solve(x**2 - 5 * x + 4) == [1, 4] and solveset(sqrt(x) - x + 2, x, R) == {4}, "2.7 soluzioni")
vero(all((rad(c) > c - 2) == (c < 4) for c in (0, 0.5, 1, 2, 3.9, 4, 4.1, 9)), "2.7 disequazione")

# 3 ----------------------------------------------------------------------------------------------------
palla = 20 * x - 5 * x**2
vero(solve(palla) == [0, 4] and v(palla, 2) == 20 and v(diff(palla, x), 2) == 0, "3 palla")
ug((v(palla, x - 3).subs(x, 5), 20), (v(palla, 2 * x).subs(x, 1), 20), (v(palla, x / 2).subs(x, 4), 20), cosa="3.1-3.2")
vero(all(isclose(rad(4 * c), 2 * rad(c)) for c in (0, 1, 2.5)), "3.2 radice")
f = x**2 - 4 * x
vero(solve(f) == [0, 4] and v(f, 2) == -4, "3.4")
ug((v(f, -x), x**2 + 4 * x), cosa="3.4 sinistra")
ug((v(palla, 2 * (x - 6)), v(palla, 2 * x - 12)), (2 * ((a + 6) / 2) - 6, a), (2 * (a / 2 + 3) - 6, a), (2 * (x + 3), 2 * x + 6), cosa="3.5")
vero([((0 + 6) / 2, (4 + 6) / 2), ((0 + 12) / 2, (4 + 12) / 2)] == [(3, 5), (6, 8)], "3.5 intervalli")
ug((b * (p / b + h - h), p), cosa="3.5 procedura")
f = 2 * sqrt(4 - x) - 1
vero([(4 - u, 2 * w - 1) for u, w in ((0, 0), (1, 1), (4, 2))] == [(4, -1), (3, 1), (0, 3)] and [v(f, c) for c in (4, 3, 0)] == [-1, 1, 3], "3.5 esempio")

# 4 ----------------------------------------------------------------------------------------------------
ug((x + 1 / x - 2, (x - 1) ** 2 / x), cosa="4.1")
ug((F(4, 5) * x - 10 - (F(4, 5) * (x - 10)), -2), (3 * (x**2 + 1) - 2, 3 * x**2 + 1), ((3 * x - 2) ** 2 + 1, 9 * x**2 - 12 * x + 5), cosa="4.2")
vero(dom(sqrt(4 - x**2)) == Interval(-2, 2) and 4 - F(5, 2) ** 2 == F(-9, 4), "4.3")
ug((1 / (1 / x - 1), x / (1 - x)), cosa="4.3 condizione che sparisce")
vero(3**2 == 9 and 2 * rad(10 - 1) + 3 == 9, "4.4")

# 5 ----------------------------------------------------------------------------------------------------
ug((V - 100, 4 * (x**3 - 12 * x**2 + 36 * x - 25)), ((x - 1) * (x**2 - 11 * x + 25), x**3 - 12 * x**2 + 36 * x - 25), cosa="5.1 scatola")
r1, r2 = (11 - sqrt(21)) / 2, (11 + sqrt(21)) / 2
vero(set(solve(x**2 - 11 * x + 25)) == {r1, r2} and round(float(r1), 2) == 3.21 and round(float(r2), 2) == 7.79, "5.1 radici")
ug(((2 * a + 1) * (b - 1) - (2 * b + 1) * (a - 1), 3 * (a - b) * -1), ((2 * a + 1) * (b - 1), 2 * a * b - 2 * a + b - 1), cosa="5.1 iniettiva")
f, fi = (2 * x + 1) / (x - 1), (x + 1) / (x - 2)
ug((v(f, fi), x), (v(fi, f), x), cosa="5.2 inversa")
vero(v(f, 4) == 3 and v(fi, 3) == 4 and 2**3 + 2 == 10 and solve(f - 2) == [], "5.2 valori")
ug((v(2 * x + 6, x / 2 - 3), x), cosa="5.2 lineare")
ug((v(x**2 / 2 + 1, 2), 3), ((a - b) / (b - a), -1), cosa="5.3")
ug((v(x**2 - 4 * x + 7, 2 + sqrt(x - 3)), x), (v(x**2 - 4 * x + 7, 2 - sqrt(x - 3)), x), cosa="5.4")
vero(solveset(x**3 + x - 10, x, R) == {2}, "5.5")

# 6 ----------------------------------------------------------------------------------------------------
s = [1]
for _ in range(9):
    s.append(2 * s[-1] + 1)
vero(s[:5] == [1, 3, 7, 15, 31] and all(c == 2 ** (i + 1) - 1 for i, c in enumerate(s)), "6.1 ricorsiva")
ug((2 * (2 ** (n + 1) - 1) + 1, 2 ** (n + 2) - 1), ((n + 1) / (n + 2) - n / (n + 1), 1 / ((n + 1) * (n + 2))), cosa="6.1")
vero([c**2 - c + 2 for c in (1, 2, 3, 4)] == [2, 4, 8, 14], "6.1 due regole")
vero(sum(range(1, 7)) == 21 and sum(range(1, 101)) == 5050, "6.2 Gauss")
vero(sum(range(5, 63, 3)) == 670 == 20 * 67 // 2 and len(range(5, 63, 3)) == 20 and 57 // 3 == 19, "6.2 esempio")
vero(all(sum(range(1, 2 * c, 2)) == c * c for c in range(1, 30)), "6.2 dispari")
vero((1 + 16, 2 + 8, 4 + 4) == (17, 10, 8) and sum(2**i for i in range(5)) == 31, "6.3")
ug(*[((q ** (c + 1) - 1) / (q - 1), sum(q**i for i in range(c + 1))) for c in range(1, 7)], cosa="6.3 formula")
vero(round(104 * (1.04**10 - 1) / 0.04, 2) == 1248.64 == round(sum(100 * 1.04**i for i in range(1, 11)), 2), "6.3 versamenti")
vero(all(sum(F(1, 2**i) for i in range(1, c + 1)) == 1 - F(1, 2**c) for c in range(1, 12)), "6.3 quadrato")
vero(sum(3 * c - 1 for c in range(1, 21)) == 610 and sum(range(1, 21)) == 210, "6.4")
vero(all(sum(F(1, c * (c + 1)) for c in range(1, e + 1)) == 1 - F(1, e + 1) for e in range(1, 20)), "6.4 telescopica")

# errori -----------------------------------------------------------------------------------------------
vero((3**2, 1 + 4, 8**3, 2**3) == (9, 5, 512, 8) and sum(2**i for i in range(11)) == 2**11 - 1 == 2047, "errori")
vero(solveset(1 / x < 1, x, R) == Union(Interval.open(-oo, 0), Interval.open(1, oo)), "errori reciproco")

# esercizi ---------------------------------------------------------------------------------------------
f = x**2 - 3 * x
ug((v(f, -2), 10), (v(f, 2 * a), 4 * a**2 - 6 * a), (v(f, x + 1), x**2 - x - 2), (v(f, x + 1) - f, 2 * x - 2), cosa="es 1")
vero(solveset((x - 1) / (x - 4) >= 0, x, R) == Union(Interval(-oo, 1), Interval.open(4, oo)) and dom(sqrt(x + 5) / (x**2 - 9)) == Interval(-5, oo) - {3, -3}
     and dom(sqrt(x - 1) / sqrt(x - 4)) == Interval.open(4, oo), "es 2")
L = lambda c: c + 2 if c <= 1 else 4 - c if c <= 5 else c - 6
vero([L(c) for c in (-4, -2, 1, 4, 5, 6, 7)] == [-2, 0, 3, 0, -1, 0, 1] and [L(-1), L(3)] == [1, 1], "es 3")
ug((v(x**4 - 3 * x**2 + 1, -x), x**4 - 3 * x**2 + 1), (v(x**3 / (x**2 + 1), -x), -(x**3) / (x**2 + 1)), cosa="es 4")
f = 3 - sqrt(x + 2)
vero([v(f, c) for c in (-2, -1, 2, 7)] == [3, 2, 1, 0], "es 5")
vero(dom(sqrt(x**2 - 9)) == Union(Interval(-oo, -3), Interval(3, oo)), "es 6")
f, fi = (3 * x - 2) / (x + 1), (x + 2) / (3 - x)
ug((v(f, fi), x), cosa="es 7")
vero(v(f, 4) == 2 and v(fi, 2) == 4 and solve(f - 3) == [], "es 7 valori")
vero(sum(range(7, 701, 7)) == 35350 and sum(3 * 2**i for i in range(10)) == 3069 and 3 * 2**9 == 1536 and sum(4 * c + 3 for c in range(1, 11)) == 250, "es 8")
c_ = lambda t: -2 * floor(-t)
vero([c_(u) for u in (0.5, 1, 2.1, 3)] == [2, 2, 6, 6] and 2 * floor(1) + 2 == 4, "es 9")
vero(function_range(2 * x / (x**2 + 1), x, R) == Interval(-1, 1), "es 10")
sol = lambda c: len({r for w in (c, -c) for r in solve(x**2 - 4 - w)}) if c >= 0 else 0
vero([sol(c) for c in (-1, 0, 2, 4, 5)] == [0, 2, 4, 3, 2], "es 11")
vero(3 * -1 + 6 == 3 and F(3 - 6, 3) == -1 and F(3, 3) - 6 == -5 and 3 * -5 + 18 == 3, "es 12")
ug(((b + 4 / b) - (a + 4 / a), (b - a) * (a * b - 4) / (a * b)), cosa="es 13")
P3 = lambda c: (c % 3) ** 2
vero(P3(10) == 1 and P3(-1) == 4 and P3(3) == 0, "es 14")
f = x**2 + 6 * x + 5
ug(((x + 3) ** 2 - 4, f), (v(f, -3 - sqrt(x + 4)), x), cosa="es 15")
vero(v(f, -5) == 0 and v(-3 - sqrt(x + 4), 0) == -5, "es 15 valori")
vero(sqrt(4) + sqrt(9) == 5 and (2 * 2 - 1) ** 3 == 27, "es 16-17")
tr = [F(1000)]
for _ in range(11):
    tr.append(F(6, 10) * tr[-1] + 1000)
vero(tr[:4] == [1000, 1600, 1960, 2176] and all(c == 2500 * (1 - F(6, 10) ** (i + 1)) for i, c in enumerate(tr)) and F(4, 10) * 2500 == 1000, "es 18")
f = 1 / (1 + x)
ug(((f + v(f, -x)) / 2, 1 / (1 - x**2)), ((f - v(f, -x)) / 2, -x / (1 - x**2)), cosa="es 19")
ug(((k + 1) ** 3 - k**3, 3 * k**2 + 3 * k + 1), ((n + 1) ** 3 - 1, 3 * n * (n + 1) * (2 * n + 1) / 6 + 3 * n * (n + 1) / 2 + n),
   ((n + 1) ** 3 - (n + 1) - 3 * n * (n + 1) / 2, n * (n + 1) * (2 * n + 1) / 2), ((n + 1) * (n**2 + 2 * n - 3 * n / 2), n * (n + 1) * (2 * n + 1) / 2), cosa="es 21")
vero(all(sum(i * i for i in range(1, c + 1)) == c * (c + 1) * (2 * c + 1) // 6 for c in range(1, 30)), "es 21 somma")

# verifica ---------------------------------------------------------------------------------------------
vero(dom(sqrt(6 - x) / (x**2 - 2 * x)) == Interval(-oo, 6) - {0, 2}, "v 1")
f = x**2 + 2 * x
ug((v(f, 3 + h), h**2 + 8 * h + 15), ((v(f, 3 + h) - v(f, 3)) / h, h + 8), cosa="v 3")
f = x**2 - 6 * x + 11
ug(((x - 3) ** 2 + 2, f), cosa="v 4")
vero(function_range(f, x, R) == Interval(2, oo) and function_range(f, x, Interval(4, 6)) == Interval(3, 11), "v 4 immagini")
# v 5: un esempio concreto, 3·sen(πx/2), ha le proprietà richieste
from sympy import pi, sin
f = 3 * sin(pi * x / 2)
vero([v(f, c) for c in (1, -1, 5, 7, 2)] == [3, -3, 3, -3, 0], "v 5")
# v 6: il punto (p, q) = (2, 5) e gli estremi 0 e 6, con la procedura del 3.5
tra = lambda A, B, H, K: (sorted((F(0) / B + H, F(6) / B + H)), (F(2) / B + H, A * 5 + K))
vero([tra(1, 1, -3, 0), tra(1, 2, 0, -1), tra(1, -1, 0, 0), tra(3, F(1, 2), 0, 0)] ==
     [([-3, 3], (-1, 5)), ([0, 3], (1, 4)), ([-6, 0], (-2, 5)), ([0, 12], (4, 15))], "v 6")
ug((1 / (1 / (x + 1)), x + 1), (1 / (1 / x + 1), x / (x + 1)), cosa="v 8")
ug((v((x - 1) ** 2 + 2, 1 + sqrt(x - 2)), x), cosa="v 9")
vero((4 - 1) ** 2 + 2 == 11 and 1 + sqrt(11 - 2) == 4, "v 9 valori")
vero(1 < 4 and 1 > -2 and not 1 / -1 > 1 / 1, "v 10")
vero(18 + 19 * 2 == 56 and sum(18 + 2 * i for i in range(20)) == 740 and sum(5 * 2**i for i in range(8)) == 1275, "v 11")
ug(((3 - x) ** 2 - (x + 3), x**2 - 7 * x + 6), cosa="v 12")
vero(solve(x**2 - 7 * x + 6) == [1, 6] and sqrt(4) == 3 - 1 and -sqrt(9) == 3 - 6 and round(rad(3), 1) == 1.7 and round(rad(6), 1) == 2.4, "v 12 soluzioni")
print(f"Capitolo 10: {fatti} gruppi di risultati controllati, tutti corretti.")
