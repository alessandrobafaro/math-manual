#!/usr/bin/env python3
"""Controllo dei risultati del Capitolo 3. Si ferma con un errore se qualcosa nel testo è sbagliato."""
from sympy import S, Poly, Rational as F, cancel, diff, div, expand, factor, factor_list, gcd, lcm, limit, oo, simplify, solve, solveset, symbols, together

x, y, a, b, c, d, h, k, n, p, q, t, v, w, A, B = symbols("x y a b c d h k n p q t v w A B")
fatti = 0


def vero(cond, cosa):
    global fatti
    assert cond, cosa
    fatti += 1


def ug(*coppie, cosa):
    """Uguaglianze tra frazioni algebriche: la differenza ridotta è zero."""
    for u, z in coppie:
        assert cancel(together(u - z)) == 0, (cosa, u, z)
    vero(True, cosa)


def ce(*den):
    """Valori esclusi: le radici reali dei denominatori (e dei divisori) dati."""
    out = set()
    for e in den:
        out |= set(solveset(e, x, S.Reals))
    return out


def irr(e):
    return sum(m for _, m in factor_list(e)[1]) == 1


val = lambda e, u: F(e.subs(x, u))

# 1.1 una divisione lasciata scritta
f = (x**2 + 1) / (x - 1)
vero(div(x**2 + 1, x - 1, x) == (x + 1, 2) and div(x**2 + 5 * x + 6, x + 2, x) == (x + 3, 0), "1.1 divisioni")
vero([val(f, u) for u in (5, 3, 0, F(1, 2))] == [F(13, 2), 5, -1, F(-5, 2)] and F(26, 4) == F(13, 2), "1.1 tabella")
vero((F(1, 4) + 1, F(1, 2) - 1) == (F(5, 4), F(-1, 2)), "1.1 con x = 1/2")
# 1.2 condizioni di esistenza
vero(ce(x**2 - 5 * x + 6) == {2, 3} and ce(x**2 + 4) == set() and 1 + 5 + 6 == 12, "1.2")
ug(((a - b) * (a + b), a**2 - b**2), cosa="1.2 due lettere")
# 1.3 uguaglianza
ug(((x + 2) / (x**2 - 4), 1 / (x - 2)), cosa="1.3")
vero(val((x + 2) / (x**2 - 4), 5) == F(7, 21) == F(1, 3), "1.3 valore")
vero(solve(5 * (x + 3) - 3 * (x + 5), x) == [0] and expand(5 * (x + 3)) == 5 * x + 15 and expand(3 * (x + 5)) == 3 * x + 15, "1.3 croce")
# 2.1
vero(F(60, 84) == F(5, 7) and 60 == 2**2 * 3 * 5 and 84 == 2**2 * 3 * 7, "2.1 numeri")
g = (x**2 - 5 * x + 6) / (x**2 - 4)
ug((g, (x - 3) / (x + 2)), ((x - 2) * (x - 3), x**2 - 5 * x + 6), (12 * x**3 * y / (18 * x**2 * y**3), 2 * x / (3 * y**2)), cosa="2.1")
vero(gcd(12 * x**3 * y, 18 * x**2 * y**3) == 6 * x**2 * y and ce(x**2 - 4) == {2, -2}, "2.1 MCD, CE")
vero((6 - 2, 6 - 3, 6 + 2) == (4, 3, 8) and val(g, 6) == F(12, 32) == F(3, 8), "2.1 x = 6, figura")
# 2.2
vero(F(6 + 3, 3) == 3 and F(6 * 10, 2) == 3 * 10 and F(6 + 10, 2) == 3 + 5 and F(1 + 1, 2 + 1) == F(2, 3), "2.2 numeri")
ug(((x + 3) / 3, x / 3 + 1), ((3 * x + 3) / 3, x + 1), (((x + 1) * (x - 2) + 3) / (x + 1), x - 2 + 3 / (x + 1)), ((x**2 + x) / x, x + 1), cosa="2.2")
ug((q * (b + k), q * b + q * k), cosa="2.2 somma sopra e sotto")
# 2.3
ug(((a - b) / (b - a), -1), ((9 - x**2) / (x**2 - 5 * x + 6), -(x + 3) / (x - 2)), (-(x + 3) / (x - 2), (x + 3) / (2 - x)), (-(x + 3) / (x - 2), (-x - 3) / (x - 2)),
   ((a - b) ** 2, (b - a) ** 2), ((a - b) ** 3, -((b - a) ** 3)), cosa="2.3")
vero(val((9 - x**2) / (x**2 - 5 * x + 6), 4) == F(-7, 2) and (9 - 16, 16 - 20 + 6, 4 + 3, 4 - 2) == (-7, 2, 7, 2), "2.3 controllo")
# 2.4
m = (x**2 - 9) / (x - 3)
ug((m, x + 3), (((3 + h) ** 2 - 9) / h, 6 + h), cosa="2.4")
vero([val(m, u) for u in (F(29, 10), F(299, 100), F(301, 100), F(31, 10))] == [F(59, 10), F(599, 100), F(601, 100), F(61, 10)], "2.4 tabella")
vero((4 - 10 + 6, 4 - 4) == (0, 0) and F(2 - 3, 2 + 2) == F(-1, 4) and (4 + 10 + 6, 4 - 4, -2 - 3, -2 + 2) == (20, 0, -5, 0), "2.4 due tipi")
# 3.1
ug(((x**2 - 4) / (x**2 + 3 * x) * (x**2 - 9) / (x**2 - 5 * x + 6), (x + 2) / x), (x * (x + 1) / (x + 1), x), cosa="3.1")
vero(ce(x**2 + 3 * x, x**2 - 5 * x + 6) == {0, -3, 2, 3}, "3.1 CE")
# 3.2
ug(((x**2 - 1) / x / ((x + 1) / (x - 2)), (x - 1) * (x - 2) / x), cosa="3.2")
vero(ce(x, x - 2, x + 1) == {0, 2, -1}, "3.2 CE")
vero(val((x**2 - 1) / x, 4) / val((x + 1) / (x - 2), 4) == F(3, 2) == val((x - 1) * (x - 2) / x, 4) and (F(15, 4), F(5, 2)) == (val((x**2 - 1) / x, 4), val((x + 1) / (x - 2), 4)), "3.2 controllo")
# 3.3
ug((x**2 / x**5, x**-3), ((2 * x**2 / y) ** -3, y**3 / (8 * x**6)), (x**-2 * y / k**-1, y * k / x**2), (1 / x + 1 / y, (x + y) / (x * y)), ((a**-1 + b) / c, (1 + a * b) / (a * c)), cosa="3.3")
vero(F(1, 1 + 1) == F(1, 2) and 1 + 1 == 2, "3.3 inverso di una somma")
# 3.4
vero(lcm(6 * x**2, 4 * x * y) == 12 * x**2 * y and gcd(6 * x**2, 4 * x * y) == 2 * x and expand(6 * x**2 * 4 * x * y) == 24 * x**3 * y, "3.4 mcm")
ug((5 / (6 * x**2) + 3 / (4 * x * y), (10 * y + 9 * x) / (12 * x**2 * y)), ((20 * x * y + 18 * x**2) / (24 * x**3 * y), 2 * x * (10 * y + 9 * x) / (24 * x**3 * y)),
   ((20 * x * y + 18 * x**2) / (24 * x**3 * y), (10 * y + 9 * x) / (12 * x**2 * y)), (1 / a + 1 / b, (a + b) / (a * b)), cosa="3.4")
# 3.5
r = x / (x**2 - 4) - 2 / (x**2 + 4 * x + 4)
ug((r, (x**2 + 4) / ((x + 2) ** 2 * (x - 2))), (x * (x + 2) - 2 * (x - 2), x**2 + 4), (2 / (x**2 - 1) - 1 / (x**2 - x), 1 / (x * (x + 1))), (2 * x - (x + 1), x - 1),
   (x / (x - 3) + 2 / (3 - x), (x - 2) / (x - 3)), (x - 4 / x, (x**2 - 4) / x), cosa="3.5")
vero(val(r, 3) == F(3, 5) - F(2, 25) == F(13, 25) and irr(x**2 + 4) and ce(x**2 - 1, x**2 - x) == {0, 1, -1}, "3.5 controllo")
# 3.6
ug(((1 / (x + h) - 1 / x) / h, -1 / (x * (x + h))), (1 / (x + h) - 1 / x, -h / (x * (x + h))), ((1 / x + 1 / y) / (1 / x - 1 / y), (y + x) / (y - x)), (1 / (1 + 1 / x), x / (x + 1)), cosa="3.6")
# 3.7
e = (x / (x - 2) - 4 / (x**2 - 2 * x)) / ((x + 2) / x**2)
ug((e, x), (x / (x - 2) - 4 / (x**2 - 2 * x), (x + 2) / x), cosa="3.7")
vero(ce(x - 2, x**2 - 2 * x, x**2, x + 2) == {0, 2, -2} and val(e, 3) == 3 and (3 - F(4, 3), F(5, 9), F(5, 3) / F(5, 9)) == (F(5, 3), F(5, 9), 3), "3.7 controllo")
# 4.1
ug((f, x + 1 + 2 / (x - 1)), ((2 * x + 7) / (x + 3), 2 + 1 / (x + 3)), ((a * x + b) / (c * x + d), a / c + (b - a * d / c) / (c * x + d)), cosa="4.1")
vero(F(17, 5) == 3 + F(2, 5) and val(f, 1001) == 1002 + F(2, 1000) and val(f, 4) == F(17, 3) == 5 + F(2, 3) and 5 * 3 + 2 == 17, "4.1 numeri")
# 4.2
ug((3 / (x - 2) + 2 / (x + 1), (5 * x - 1) / ((x - 2) * (x + 1))), (3 * (x + 1) + 2 * (x - 2), 5 * x - 1),
   (6 / (x * (x + 1) * (x - 2)), -3 / x + 2 / (x + 1) + 1 / (x - 2)), (x / (x - 1) ** 2, 1 / (x - 1) + 1 / (x - 1) ** 2), (1 / (x * (x + 1)), 1 / x - 1 / (x + 1)), cosa="4.2")
vero((5 * 2 - 1, 2 + 1, -5 - 1, -1 - 2) == (9, 3, -6, -3) and (F(6, 1 * -2), F(6, -1 * -3), F(6, 2 * 3)) == (-3, 2, 1), "4.2 sostituzioni")
N = p * x + q
AA, BB = N.subs(x, a) / (a - b), N.subs(x, b) / (b - a)
ug((AA * (x - b) + BB * (x - a), N), cosa="4.2 caso generale")
# 4.3
D = lambda s: F(s)
vero([val(f, D(u)) for u in ("0.9", "0.99", "1.01", "1.1")] == [D("-18.1"), D("-198.01"), D("202.01"), D("22.1")], "4.3 vicino a 1")
vero([val(f, u) for u in (11, 101, 1001, -99)] == [D("12.2"), D("102.02"), D("1002.002"), D("-98.02")], "4.3 lontano")
ug(((3 * x + 1) / (x**2 + 1), (3 / x + 1 / x**2) / (1 + 1 / x**2)), cosa="4.3 dividere per x²")
vero(limit((3 * x + 1) / (x**2 + 1), x, oo) == 0 and limit((2 * x + 7) / (x + 3), x, oo) == 2 and limit(f - (x + 1), x, oo) == 0, "4.3 lontano, limiti")
vero(val((2 * x + 7) / (x + 3), 97) == D("2.01"), "4.3 valore")
# 4.4
ug((2 * d / (d / v + d / w), 2 * v * w / (v + w)), (60 * v / (v + 30), 60 - 1800 / (v + 30)), (1 / (1 / a + 1 / b), a * b / (a + b)), cosa="4.4")
med = lambda r1, r2: F(2 * r1 * r2, r1 + r2)
vero([med(30, u) for u in (30, 60, 270, 870)] == [30, 40, 54, 58] and F(6 * 3, 6 + 3) == 2 and 10 * 2 == 20 * 1 and 60 * 30 == 1800, "4.4 numeri")
# errori tipici
vero(F(2 + 6, 2 + 2) == 2 and val(((x + 1) * (x - 2) + 3) / (x + 1), 2) == 1 and (2 - 2 + 3) == 3, "errori 1-2")
ug(((x**2 + 2 * x) / (x**2 - 4), x / (x - 2)), ((x - 5) / ((x - 5) * (x + 1)), 1 / (x + 1)), (5 / x - (x - 3) / x, (8 - x) / x), (1 / x + 1 / (x + 1), (2 * x + 1) / (x * (x + 1))),
   ((x + 1) / x / ((x - 4) / x), (x + 1) / (x - 4)), cosa="errori")
vero(ce(x**2 - 4) == {2, -2} and (F(5, 2) - F(-1, 2), F(5 - 2 - 3, 2), F(8 - 2, 2)) == (3, 0, 3) and (F(1, 1) + F(1, 2), 2 * 1 + 1) == (F(3, 2), 3), "errori valori")
vero((F(1, 2 + 2), F(1, 2) + F(1, 2)) == (F(1, 4), 1) and F(1, 1 * 7) == F(1, 7) and F(6 - 5, (6 - 5) * 7) == F(1, 7), "errori inversi")
# esercizi, livello 1
vero(ce(x**2 - 7 * x + 12) == {3, 4} and ce(x**2 + 9) == set() and ce(x**3 - 4 * x) == {0, 2, -2}, "es 1")
ug((15 * a**3 * b / (20 * a * b**4), 3 * a**2 / (4 * b**3)), ((x**2 + 6 * x + 9) / (x**2 - 9), (x + 3) / (x - 3)), ((4 - x**2) / (x**2 - 2 * x), -(x + 2) / x), ((x**3 - 8) / (x**2 - 4), (x**2 + 2 * x + 4) / (x + 2)), cosa="es 2")
vero(ce(x**2 - 9) == {3, -3} and ce(x**2 - 2 * x) == {0, 2}, "es 2 CE")
ug(((x**2 - x - 6) / (x**2 - 4 * x) / ((x + 2) / (x - 4)), (x - 3) / x), ((x - 3) * (x + 2), x**2 - x - 6), cosa="es 3")
vero(ce(x**2 - 4 * x, x - 4, x + 2) == {0, 4, -2}, "es 3 CE")
ug((x / (x**2 - 9) - 1 / (2 * x - 6), 1 / (2 * (x + 3))), cosa="es 4")
vero(F(5, 16) - F(1, 4) == F(1, 16), "es 4 controllo")
ug(((3 * x**-2 / y) ** -2, x**4 * y**2 / 9), (a**-2 * b**3 / (a * b**-1), b**4 / a**3), (1 / x - 1 / x**2, (x - 1) / x**2), cosa="es 5")
ug(((2 * x**2 - 5 * x + 4) / (x - 2), 2 * x - 1 + 2 / (x - 2)), cosa="es 6")
vero(val((2 * x**2 - 5 * x + 4) / (x - 2), 102) == D("203.02"), "es 6 a mente")
ug(((7 * x + 1) / (x**2 + x - 6), 3 / (x - 2) + 4 / (x + 3)), cosa="es 7")
vero((7 * 2 + 1, 2 + 3, 7 * -3 + 1, -3 - 2) == (15, 5, -20, -5), "es 7 sostituzioni")
# livello 2
ug(((3 * x + y) / 3, x + y / 3), ((x**2 + 2 * x) / x, x + 2), (((x + 2) + y * (x + 2)) / (x + 2), 1 + y), ((x * (x - 1) + 1) / (x - 1), x + 1 / (x - 1)), cosa="es 8")
vero(solve(2 * (x + 2) - (x + 4), x) == [0], "es 8d")
ug(((x**2 - 4 * x) / (x - 4), x), cosa="es 9")
ug(((1 - 4 / x**2) / (1 + 2 / x), (x - 2) / x), cosa="es 10")
vero(solve(1 + 2 / x, x) == [-2], "es 10 CE")
e11 = ((x + 1) / (x - 1) - (x - 1) / (x + 1)) / (x / (x**2 - 1))
ug((e11, 4), ((x + 1) ** 2 - (x - 1) ** 2, 4 * x), cosa="es 11")
vero(val(e11, 2) == 4 and 3 - F(1, 3) == F(8, 3) and F(8, 3) / F(2, 3) == 4 and ce(x - 1, x + 1, x) == {0, 1, -1}, "es 11 valori")
vero([m_ for m_ in range(-500, 500) if m_ != -2 and (m_ + 9) % (m_ + 2) == 0] == [-9, -3, -1, 5] and [F(m_ + 9, m_ + 2) for m_ in (-9, -3, -1, 5)] == [0, -6, 8, 2], "es 12")
ug(((n + 9) / (n + 2), 1 + 7 / (n + 2)), ((a + k) / (b + k) - a / b, k * (b - a) / (b * (b + k))), ((x + 3) / (2 * x + 6), F(1, 2)), cosa="es 12-14")
vero(F(1, 4) - F(1, 6) == F(1, 12), "es 15")
ug((1 / (1 / t - 1 / a), a * t / (a - t)), ((x - 2) / ((x - 2) * (x + 5)), 1 / (x + 5)), cosa="es 15-16")
vero(F(6 * 4, 6 - 4) == 12 and F(1, 2 + 5) == F(1, 7), "es 15-16 valori")
# livello 3
ug(((a + b) ** 2 - a * b, a**2 + a * b + b**2), ((a + b / 2) ** 2 + 3 * b**2 / 4, a**2 + a * b + b**2), (1 / ((2 * k - 1) * (2 * k + 1)), (1 / (2 * k - 1) - 1 / (2 * k + 1)) / 2), cosa="es 17-18")
vero(sum(F(1, i * (i + 2)) for i in range(1, 100, 2)) == F(50, 101) and F(1, 2) * (1 - F(1, 101)) == F(50, 101) and len(range(1, 100, 2)) == 50, "es 18 somma")
ug(((1 / (x + h) ** 2 - 1 / x**2) / h, -(2 * x + h) / (x**2 * (x + h) ** 2)), (x**2 - (x + h) ** 2, -h * (2 * x + h)), cosa="es 19")
vero(simplify(diff(1 / x**2, x) + 2 / x**3) == 0, "es 19 limite")
ug((a / ((a - b) * (a - c)) + b / ((b - a) * (b - c)) + c / ((c - a) * (c - b)), 0), (a * (b - c) - b * (a - c) + c * (a - b), 0), cosa="es 20")
# verifica
vero(ce(x**2 - 25) == {5, -5} and ce(x**2 + 1) == set() and ce(x**3 + 2 * x**2 - 15 * x) == {0, 3, -5}, "v 1")
ug(((2 * x**2 - 8) / (x**2 + 4 * x + 4), 2 * (x - 2) / (x + 2)), ((x**2 - 5 * x) / (25 - x**2), -x / (x + 5)), cosa="v 2")
vero(F(8, 4) == 2 and F(4 + 8, 4 + 4) == F(3, 2) and solve(x + 8 - 2 * (x + 4), x) == [0], "v 3")
ug(((x**2 + x - 6) / (x - 2), x + 3), ((x + 3) / x / ((x**2 - 9) / x**2), x / (x - 3)), (4 / (x**2 - 4) + 1 / (x + 2), 1 / (x - 2)), ((x**-1 * y**2 / 2) ** -3, 8 * x**3 / y**6),
   ((x / 3 - 3 / x) / (1 + 3 / x), (x - 3) / 3), ((1 - 1 / x) / (x - 1 / x), 1 / (x + 1)), ((3 * x - 5) / (x - 2), 3 + 1 / (x - 2)), ((4 * x - 2) / (x**2 - 1), 1 / (x - 1) + 3 / (x + 1)),
   (d / (d / (2 * v) + d / (6 * v)), 3 * v / 2), (d / (2 * v) + d / (6 * v), 2 * d / (3 * v)), cosa="v 4-12")
vero(ce(x, x**2 - 9) == {0, 3, -3} and set(solve(x - 1 / x, x)) == {1, -1} and solve(1 + 3 / x, x) == [-3] and F(1, 2) / F(3, 2) == F(1, 3), "v CE e controlli")
vero((4 * 1 - 2, 1 + 1, 4 * -1 - 2, -1 - 1) == (2, 2, -6, -2) and val((3 * x - 5) / (x - 2), 102) == D("3.01"), "v 10-11")
print(f"Capitolo 3: {fatti} gruppi di risultati controllati, tutti corretti.")
