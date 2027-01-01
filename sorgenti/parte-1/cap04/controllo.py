#!/usr/bin/env python3
"""Controllo dei risultati del Capitolo 4. Si ferma con un errore se qualcosa nel testo è sbagliato."""
from sympy import (Eq, FiniteSet, Interval, Matrix, Rational as F, S, Union, cancel, expand, factor, oo, simplify, solve,
                   solveset, symbols, together)
from sympy.solvers.inequalities import reduce_inequalities, solve_univariate_inequality

x, y, z, a, b, c, d, k, p, q, r, t, u, v = symbols("x y z a b c d k p q r t u v", real=True)
fatti = 0


def vero(cond, cosa):
    global fatti
    assert cond, cosa
    fatti += 1


def sol(primo, secondo, attese, cosa, var=x):
    """L'insieme delle soluzioni reali (dove i due membri esistono) è proprio quello scritto."""
    e = solveset(Eq(primo, secondo), var, S.Reals)
    vero(e == (attese if not isinstance(attese, (list, tuple, set)) else FiniteSet(*attese)), (cosa, e))


def dis(rel, attese, cosa):
    e = solve_univariate_inequality(rel, x, relational=False)
    vero(e == attese, (cosa, e))


def ug(*coppie, cosa):
    for s, w in coppie:
        assert simplify(s - w) == 0, (cosa, s, w)
    vero(True, cosa)


def sis(eqs, var, attesa, cosa):
    e = solve(eqs, var, dict=True)
    vero(e == ([dict(zip(var, attesa))] if attesa else []), (cosa, e))


ap, chiuso = Interval.open, Interval

# 1 Equazioni
sol(5 * x, 2 * x + 12, [4], "1.1")
vero([2 * m + 12 - 5 * m for m in range(5)] == [12, 9, 6, 3, 0] and 5 * 4 == 2 * 4 + 12 == 20, "1.1 distanze")
sol(5 * x - 7, 2 * x + 8, [5], "1.3")
vero(25 - 7 == 18 == 10 + 8, "1.3 controllo")
sol(-3 * x, 12, [-4], "1.3 negativo")
sol(2 * (x - 3) + 5, 13, [7], "1.3 catena")
vero([7, 7 - 3, 2 * 4, 8 + 5] == [7, 4, 8, 13], "1.3 figura")
sol(3 * (x - 2) - (x - 5), 4 * x + 7, [-4], "1.3 esempio")
ug((3 * (x - 2) - (x - 5), 2 * x - 1), cosa="1.3 passaggi")
vero(3 * (-6) - (-9) == -9 == 4 * -4 + 7, "1.3 esempio, controllo")
sol(2 * (x + 3), 2 * x + 2, S.EmptySet, "1.4 impossibile")
sol(3 * (x - 1), 3 * x - 3, S.Reals, "1.4 identità")
sol(3 * x, x + 4, [2], "1.4 figura")
sol(5 * x, 0, [0], "1.4 zero")
sol((x + 1) / 2 - (x - 3) / 4, x / 3, [15], "1.5")
ug((6 * (x + 1) - 3 * (x - 3), 3 * x + 15), (12 * ((x + 1) / 2 - (x - 3) / 4), 3 * x + 15), cosa="1.5 passaggi")
vero(F(16, 2) - F(12, 4) == 5 == F(15, 3), "1.5 controllo")
sol(F(3, 10) * x - F(12, 10), F(5, 100) * x + F(8, 10), [8], "1.5 decimali")
sol(3 / (x - 2), 5 / (x + 4), [11], "1.6")
vero(F(3, 9) == F(5, 15) == F(1, 3), "1.6 controllo")
sol(x / (x - 3), 2 + 3 / (x - 3), S.EmptySet, "1.6 scartata")
sol(x, 2 * (x - 3) + 3, [3], "1.6 senza denominatori")
sol(1 / (x - 1) + 2 / (x + 1), 4 / (x**2 - 1), [F(5, 3)], "1.6 mcm")
ug(((x + 1) + 2 * (x - 1) - 4, 3 * x - 5), (cancel((2 * x - 4) / (x - 2)), 2), cosa="1.6 passaggi")
sol((x - 2) * (x + 5), 0, [2, -5], "1.7")
sol(x**3, 4 * x, [0, 2, -2], "1.7 cubo")
sol((x - 3) * (x + 2), 4 * (x - 3), [2, 3], "1.7 fattore")
ug(((x - 3) * (x + 2) - 4 * (x - 3), (x - 3) * (x - 2)), (a * c - b * c, (a - b) * c), cosa="1.7 raccolta")
vero(simplify(solve(Eq(y, F(9, 5) * x + 32), x)[0] - F(5, 9) * (y - 32)) == 0, "1.8 Fahrenheit")
ug((2 * a * b + 2 * a * c + 2 * b * c - 2 * b * c, 2 * a * (b + c)), cosa="1.8 scatola")
ug((k * (k * x - 1) - (x - 1), (k**2 - 1) * x - (k - 1)), ((k - 1) / (k**2 - 1), 1 / (k + 1)), cosa="1.8 parametro")
vero(expand((k * (k * x - 1) - x + 1).subs(k, 1)) == 0 and expand((k * (k * x - 1) - x + 1).subs(k, -1)) == 2, "1.8 casi")

# 2 Problemi
sol(3 * x + 10, 2 * (x + 10), [10], "2.1")
sol(x + 10, 2 * (x / 3 + 10), [30], "2.1 altra incognita")
vero(3 * 10 + 10 == 40 == 2 * 20, "2.1 controllo")
sol(80 * t + 120 * (t - 1), 380, [F(5, 2)], "2.2 moto", t)
vero(80 * F(5, 2) == 200 and 120 * F(3, 2) == 180 and 200 + 180 == 380, "2.2 moto, figura")
sol(F(1, 10) * 300 + F(4, 10) * x, F(2, 10) * (300 + x), [150], "2.2 miscugli")
vero(300 * (20 - 10) == 150 * (40 - 20), "2.2 aree")
sol((x + 1) / 6 + x / 4, 1, [2], "2.2 lavoro")
vero((F(1, 6), F(1, 4)) == (F(2, 12), F(3, 12)) and 2 + 5 + 5 == 12, "2.2 dodicesimi")
sol(4 * x + 2 * (40 - x), 135, [F(55, 2)], "2.3 veicoli")
sol(44 + x, 3 * (16 + x), [-2], "2.3 età")
vero(42 == 3 * 14, "2.3 controllo")

# 3 Disequazioni
dis(5 * x > 2 * x + 12, ap(4, oo), "3.1")
dis(5 * x >= 2 * x + 12, chiuso(4, oo), "3.1 uguale")
dis(-3 * x < 12, ap(-4, oo), "3.2")
dis(x / 2 - (2 * x - 1) / 3 < 1, ap(-4, oo), "3.3")
g = lambda w: F(w) / 2 - F(2 * w - 1, 3)
vero((g(-4), g(0), g(-10)) == (1, F(1, 3), 2), "3.3 prove")
ug((3 * x - 2 * (2 * x - 1), -x + 2), cosa="3.3 passaggi")
vero(chiuso(-oo, 3).intersect(ap(-2, oo)) == Interval.Lopen(-2, 3) and solve_univariate_inequality(2 * x + 1 > -3, x, relational=False) == ap(-2, oo)
     and solve_univariate_inequality(3 * x - 2 <= x + 4, x, relational=False) == chiuso(-oo, 3), "3.4")
vero(solve_univariate_inequality(2 * x + 3 >= -1, x, relational=False).intersect(solve_univariate_inequality(2 * x + 3 < 9, x, relational=False)) == Interval.Ropen(-2, 3), "3.4 doppia")
dis((x + 2) * (x - 1) > 0, Union(ap(-oo, -2), ap(1, oo)), "3.5 due")
dis((x + 2) * (x - 1) * (4 - x) >= 0, Union(chiuso(-oo, -2), chiuso(1, 4)), "3.5 tre")
dis((x + 1) / (x - 2) > 3, ap(2, F(7, 2)), "3.6")
dis((x + 1) / (x - 2) >= 3, Interval.Lopen(2, F(7, 2)), "3.6 con uguale")
dis(x + 1 > 3 * x - 6, ap(-oo, F(7, 2)), "3.6 strada sbagliata")
ug(((x + 1) / (x - 2) - 3, (7 - 2 * x) / (x - 2)), cosa="3.6 passaggi")
vero(F(1, -2) < 3, "3.6 controesempio")
vero(5 - 1 > 6 - 4 and round(4.9 * 1.9, 4) == 9.31 and round(5.1 * 2.1, 4) == 10.71 and 9 > 4, "3.7 numeri")
ug((a**2 + b**2 - 2 * a * b, (a - b) ** 2), (a / (a * b), 1 / b), cosa="3.7")

# 4 Sistemi
r1, r2 = Eq(2 * x + 3 * y, 12), Eq(4 * x + y, 14)
vero(all(2 * m + 3 * w == 12 for m, w in ((3, 2), (6, 0), (0, 4), (F(3, 2), 3), (F(9, 2), 1))), "4.1 coppie")
sis([r1, r2], (x, y), (3, 2), "4.1-4.3")
ug((2 * x + 3 * (14 - 4 * x) - 12, -10 * x + 30), (2 * (2 * x + 3 * y) - (4 * x + y), 5 * y), (3 * (4 * x + y) - (2 * x + 3 * y), 10 * x), ((2 * x + 3 * y) + (4 * x + y), 6 * x + 4 * y), cosa="4.2-4.3 passaggi")
vero(2 * 12 - 14 == 10 and 3 * 14 - 12 == 30 and 12 + 14 == 26 == 6 * 3 + 4 * 2, "4.3 termini noti")
vero(solve(Eq(6 * x + 4 * 6, 26), x) == [F(1, 3)] and solve(Eq(6 * x - 4, 26), x) == [5] and solve(Eq(4 * x - 1, 14), x) == [F(15, 4)], "4.3 figura")
sis([Eq(3 * x + 5 * y, 1), Eq(2 * x - 3 * y, 7)], (x, y), (2, -1), "4.4")
vero(3 * 1 + 5 * 7 == 38 == 19 * 2, "4.4 somma")
sis([r1, Eq(4 * x + 6 * y, 18)], (x, y), None, "4.5 impossibile")
vero(solve([r1, Eq(4 * x + 6 * y, 24)], (x, y)) == {x: 6 - 3 * y / 2} and expand(2 * 3 * t + 3 * (4 - 2 * t)) == 12, "4.5 indeterminato")
vero([(3 * m, 4 - 2 * m) for m in range(3)] == [(0, 4), (3, 2), (6, 0)], "4.5 parametro")
D = a * d - b * c
X, Y = (p * d - b * q) / D, (a * q - c * p) / D
ug((a * X + b * Y, p), (c * X + d * Y, q), (d * (a * x + b * y) - b * (c * x + d * y), D * x), (a * (c * x + d * y) - c * (a * x + b * y), D * y), cosa="4.6 Cramer")
ug((a * b + b * (-a), 0), (c * b + d * (-a), -D), (a * d + b * (-c), D), (c * d + d * (-c), 0), cosa="4.6 determinante zero")
ug(((a + c) * (b + d) - a * b - c * d - 2 * b * c, D), cosa="4.6 area")
vero(Matrix([[a, b], [c, d]]).det() == D and 2 * 1 - 3 * 4 == -10 and 12 - 42 == -30 and 28 - 48 == -20, "4.6 museo")
M = [Eq(x + y + z, 6), Eq(2 * x - y + z, 3), Eq(x + 2 * y - z, 2)]
sis(M, (x, y, z), (1, 2, 3), "4.7")
L = [e.lhs - e.rhs for e in M]
ug((L[1] - 2 * L[0], -3 * y - z + 9), (L[2] - L[0], y - 2 * z + 4), (L[1] - 2 * L[0] + 3 * (L[2] - L[0]), -7 * z + 21), cosa="4.7 scala")
sis([Eq(b + c, 12), Eq(b - c, 8)], (b, c), (10, 2), "4.8 barca")
vero(24 / 2 == 12 and 24 / 3 == 8, "4.8 velocità")
sis([Eq(d + u, 12), Eq(10 * u + d, 10 * d + u + 18)], (d, u), (5, 7), "4.8 cifre")
vero(75 - 57 == 18, "4.8 controllo")
sis([Eq(x + y, 450), Eq(x / 10 + 4 * y / 10, 90)], (x, y), (300, 150), "4.8 miscuglio")
vero(F(2, 10) * 450 == 90, "4.8 sale")

# 5 Errori tipici
sol(x / 2 + 3, x / 3, [-18], "err 2")
sol(x - (x - 3) / 2, 4, [5], "err 3")
sol(x * (x - 3), 4 * x, [0, 7], "err 4")
sol((x**2 - 4) / (x - 2), 4, S.EmptySet, "err 5")
dis(-2 * x > 6, ap(-oo, -3), "err 6")
dis((x - 1) * (x - 4) > 0, Union(ap(-oo, 1), ap(4, oo)), "err 7")
dis(1 / x < 1, Union(ap(-oo, 0), ap(1, oo)), "err 8")
ug((3 - 2 * t + 2 * t, 3), (2 * (3 - 2 * t) + 4 * t, 6), cosa="err 9")

# 6 Esercizi
sol(4 - 3 * (x - 2), 2 * x - 5, [3], "es 1")
sol((x - 1) / 3 - (x + 2) / 6, 1, [10], "es 2")
sol(5 * x - 1, 5 * (x - 1), S.EmptySet, "es 3a")
sol(5 * x, 2 * x, [0], "es 3b")
sol(4 * (x + 3) - x, 3 * (x + 4), S.Reals, "es 3c")
sol(2 / (x - 1) + 1 / (x + 1), 4 / (x**2 - 1), S.EmptySet, "es 4a")
sol(x / (x + 2), (x - 1) / (x - 2), [F(2, 3)], "es 4b")
vero(F(2, 3) / F(8, 3) == F(1, 4) == F(-1, 3) / F(-4, 3), "es 4b controllo")
ug(((x + 1) / (x - 2), solve(Eq(x, (2 * y + 1) / (y - 1)), y)[0]), cosa="es 5b")
B, h, A = symbols("B h A", positive=True)
ug((((B + (2 * A / h - B)) * h) / 2, A), cosa="es 5a")
dis((5 - 3 * x) / 2 <= 7 + x, chiuso(-F(9, 5), oo), "es 6")
vero((5 + F(27, 5)) / 2 == F(26, 5) == 7 - F(9, 5), "es 6 confine")
vero(solve_univariate_inequality(2 * (x - 1) < 3 * x + 1, x, relational=False).intersect(solve_univariate_inequality((x + 1) / 2 <= 3, x, relational=False)) == Interval.Lopen(-3, 5)
     and len([m for m in range(-20, 20) if -3 < m <= 5]) == 8, "es 7")
sis([Eq(3 * x - 2 * y, 16), Eq(2 * x + 5 * y, -2)], (x, y), (4, -2), "es 8")
vero((3 * 5 + 4, 16 * 5 - 4, 3 * -2 - 2 * 16) == (19, 76, -38), "es 8 Cramer")
sol(x**2, 6 * x, [0, 6], "es 9b")
sol(x / (x - 1), 1 / (x - 1), S.EmptySet, "es 9c")
sol(x**3 + 2 * x**2, 9 * x + 18, [-2, -3, 3], "es 10")
ug((a * x + 2 - 2 * x - a, (a - 2) * (x - 1)), cosa="es 11")
sol(5 * x + 3, 7 * x - 1, [2], "es 12")
vero(5 * 2 + 3 == 13 == 7 * 2 - 1, "es 12 soldi")
sol(18 * t, 54 * (t - 1), [F(3, 2)], "es 13", t)
vero(18 * F(3, 2) == 27 and F(18, 54 - 18) == F(1, 2), "es 13 distacco")
sol(F(8, 100) * (500 + x), 60, [250], "es 14")
vero(24 + 26 + 27 == 77 and 4 * 26 - 77 == 27 and 4 * 27 - 77 == 31, "es 15")
dis(x**2 < 4 * x, ap(0, 4), "es 16")
dis(x / (x + 3) <= 2, Union(chiuso(-oo, -6), ap(-3, oo)), "es 17")
ug((4 * x + a * y - 2 * (2 * x - 3 * y), (a + 6) * y), cosa="es 18")
vero(expand(2 * a + 12 - Matrix([[2, -3], [4, a]]).det()) == 0, "es 18 determinante")
sis([Eq(a + b + c, 2), Eq(4 * a + 2 * b + c, 3), Eq(a - b + c, 6)], (a, b, c), (1, -2, 3), "es 19")
sis([Eq(6 * u + 6 * v, 1), Eq(4 * u + 9 * v, 1)], (u, v), (F(1, 10), F(1, 15)), "es 20")
sis([Eq(x - y, p), Eq(x + y, q)], (x, y), ((p + q) / 2, (q - p) / 2), "es 21")
vero(Matrix([[1, -1], [1, 1]]).det() == 2 and ((1 + 3) / 2, (3 - 1) / 2) == (2, 1) and (F(3, 2), F(1, 2)) == (F(1 + 2, 2), F(2 - 1, 2)), "es 21 esempi")
ug(((a + c) / (b + c) - a / b, c * (b - a) / (b * (b + c))), cosa="es 22")

# 8 Verifica
sol((2 * x + 1) / 3 - (x - 1) / 2, 2, [7], "v 1")
sol(4 * x + 2 - 3 * x - 3, 12, [13], "v 1 errore")
sol(4 * x + 2 - 3 * x + 3, 2, [-3], "v 1 errore 2")
sol(4 * x + 9, 1, [-2], "v 2")
sol((x + 1) / (x - 2), 2 + 3 / (x - 2), S.EmptySet, "v 3")
sol(x + 1, 2 * (x - 2) + 3, [2], "v 3 senza denominatori")
sol(x * (x - 4), 3 * (x - 4), [3, 4], "v 4")
sol(F(1, 10) * x + F(3, 10) * 6, F(15, 100) * (x + 6), [18], "v 6")
vero(F(36, 10) / 24 == F(15, 100), "v 6 controllo")
vero(solve_univariate_inequality((x - 4) / 3 >= 2 * x - 3, x, relational=False).intersect(solve_univariate_inequality(2 * x + 5 > -1, x, relational=False)) == Interval.Lopen(-3, 1), "v 7")
dis((x + 5) / (x - 1) <= 4, Union(ap(-oo, 1), chiuso(3, oo)), "v 9")
sis([Eq(3 * a + 4 * r, 51), Eq(5 * a + 2 * r, 57)], (a, r), (9, 6), "v 10")
V = [Eq(x + y + z, 4), Eq(2 * x + y - z, 0), Eq(x - 2 * y + 3 * z, 13)]
sis(V, (x, y, z), (2, -1, 3), "v 11")
L = [e.lhs - e.rhs for e in V]
ug((L[1] - 2 * L[0], -y - 3 * z + 8), (L[2] - L[0], -3 * y + 2 * z - 9), (L[2] - L[0] - 3 * (L[1] - 2 * L[0]), 11 * z - 33), cosa="v 11 scala")
sis([Eq(x + k * y, 2), Eq(3 * x - 6 * y, 6)], (x, y), (2, 0), "v 12")
ug((3 * (x + k * y) - (3 * x - 6 * y), (3 * k + 6) * y), (2 + 2 * t - 2 * t, 2), (3 * (2 + 2 * t) - 6 * t, 6), cosa="v 12 casi")
print(f"Capitolo 4: {fatti} gruppi di risultati controllati, tutti corretti.")
