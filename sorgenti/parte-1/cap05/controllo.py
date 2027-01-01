#!/usr/bin/env python3
"""Controllo dei risultati del Capitolo 5. Si ferma con un errore se qualcosa nel testo è sbagliato."""
from decimal import Decimal as D, getcontext
from math import gcd, isqrt

from sympy import (Abs, Integer, Interval, Poly, Rational as F, Reals, S, Symbol, expand, factorint, minimal_polynomial, nsimplify,
                   oo, radsimp, real_root, reduce_inequalities, root, simplify, solveset, sqrt, symbols)

getcontext().prec = 40
x = symbols("x", real=True)
a, b, c, d, p = symbols("a b c d p", positive=True)
fatti = 0


def vero(cond, cosa):
    global fatti
    assert bool(cond), cosa
    fatti += 1


def ug(*coppie, cosa):
    """Ogni coppia è fatta di due espressioni uguali: prima con SymPy, poi controllate anche in cifre."""
    for u, v in coppie:
        u, v = S(u), S(v)
        assert simplify(expand(u - v)) == 0 or simplify(radsimp(u - v)) == 0, (cosa, u, v)
        if not (u.free_symbols | v.free_symbols):
            assert abs((u - v).evalf(30)) < 1e-25, (cosa, u, v)
    vero(True, cosa)


def cif(v, k):
    """Il numero arrotondato a k cifre decimali, con la virgola."""
    return str(D(str(S(v).evalf(40))).quantize(D(10) ** -k)).replace(".", ",")


def aperto(dis, u, v):
    """Le soluzioni della disequazione sono l'intervallo aperto (u, v)."""
    s = E([dis])
    return s.left_open and s.right_open and all(p == q or simplify(radsimp(p - q)) == 0 for p, q in ((s.start, S(u)), (s.end, S(v))))


def quadrato(n):
    return isqrt(n) ** 2 == n


r2, r3, r5, r6, r7, r10 = (sqrt(k) for k in (2, 3, 5, 6, 7, 10))

# 1.1
vero(F(7, 5) ** 2 == F(49, 25) and F(49, 25) == F(196, 100), "1.1")
vero(F(17, 12) ** 2 - 2 == F(1, 144) and F(99, 70) ** 2 - 2 == F(1, 4900) and 99**2 == 9801 and 17**2 == 289, "1.1 frazioni vicine")
# 1.2: nessuna frazione con denominatore fino a 3000 ha quadrato 2 (controllo, non dimostrazione)
vero(all(not quadrato(2 * k * k) for k in range(1, 3000)) and all(m % 2 == 0 for m in range(1, 500) if m * m % 2 == 0), "1.2")
# 1.3
vero((2**3 * 5) ** 2 == 2**6 * 5**2 and factorint(144) == {2: 4, 3: 2} and factorint(225) == {3: 2, 5: 2}
     and factorint(12) == {2: 2, 3: 1} and factorint(1000) == {2: 3, 5: 3}, "1.3 scomposizioni")
vero(all(quadrato(k) == all(e % 2 == 0 for e in factorint(k).values()) for k in range(2, 2000)), "1.3 esponenti pari")
vero(sqrt(F(8, 18)) == F(2, 3) and not quadrato(8) and not quadrato(18) and root(8, 3) == 2 and factorint(9) == {3: 2}, "1.3 frazioni e cubi")
# 1.4: tabella
righe = [("1", "1", "2", "4"), ("1.4", "1.96", "1.5", "2.25"), ("1.41", "1.9881", "1.42", "2.0164"),
         ("1.414", "1.999396", "1.415", "2.002225"), ("1.4142", "1.99996164", "1.4143", "2.00024449")]
for k, (u, qu, v, qv) in enumerate(righe):
    assert D(u) ** 2 == D(qu) < 2 < D(qv) == D(v) ** 2 and D(v) - D(u) == D(10) ** -k
vero(cif(r2, 4) == "1,4142", "1.4")
z = "".join("0" * k + "1" for k in range(1, 6))
vero(z.startswith("010010001000010"), "1.4 decimale costruito")
# 1.5: 2dh + h^2 < 4h
vero(all((D(v) ** 2 - D(u) ** 2) < 4 * (D(v) - D(u)) for u, _, v, _ in righe), "1.5")
# 1.6
ug((r2 + (3 - r2), 3), (r2 * r2, 2), cosa="1.6")

# 2.1
vero({s * 3 + t * 4 for s in (1, -1) for t in (1, -1)} == {7, 1, -1, -7} and sqrt((-3) ** 2) == 3 and sqrt(Integer(1 - 3) ** 2) == 2, "2.1")
vero(simplify(sqrt(x**2) - Abs(x)) == 0, "2.1 valore assoluto")
# 2.2
vero(2**3 == 8 and (-2) ** 3 == -8 and (-2) ** 4 == 2**4 == 16 and root(81, 4) == 3 and (-2) ** 5 == -32 and root(F(27, 8), 3) == F(3, 2), "2.2")
# 2.3
E = lambda dis: reduce_inequalities(dis, x).as_set()
vero(E([2 * x - 6 >= 0]) == Interval(3, oo) and E([5 - x >= 0]) == Interval(-oo, 5) and E([-x >= 0]) == Interval(-oo, 0)
     and E([x - 1 >= 0, 4 - x >= 0]) == Interval(1, 4) and E([x - 2 > 0]) == Interval.open(2, oo), "2.3")
vero(E([(x + 2) / (x - 1) >= 0]) == Interval(-oo, -2).union(Interval.open(1, oo)), "2.3 fratta")
# 2.4
sol = lambda e: solveset(e, x, Reals)
vero(sol(x**2 - 2) == {r2, -r2} and sol(x**2 - 12) == {2 * r3, -2 * r3} and sol(x**4 - 81) == {3, -3} and sol(x**4 + 16) == S.EmptySet
     and sol(x**2) == {0} and sol((x - 1) ** 2 - 5) == {1 + r5, 1 - r5}, "2.4")
vero(expand(x**3 + 27 - (x + 3) * (x**2 - 3 * x + 9)) == 0 and sol(x**3 + 27) == {-3}, "2.4 cubo")
ug(((x + r2) * (x - r2), x**2 - 2), ((x + sqrt(a)) * (x - sqrt(a)), x**2 - a), cosa="2.4 scomposizione")
# 2.5
vero(D("2.6") ** 2 == D("6.76") < 7 and sol(x**2 < 5) == Interval.open(-r5, r5) and sol(x**2 > 5) == Interval.open(-oo, -r5).union(Interval.open(r5, oo)), "2.5")

# 3.1
ug((r2 * r3, r6), (r2 * sqrt(8), 4), (sqrt(50) / r2, 5), (root(4, 3) * root(2, 3), 2), (sqrt(F(9, 16)), F(3, 4)), (sqrt(a) * sqrt(b), sqrt(a * b)), cosa="3.1")
vero(sqrt(Integer(-4) * -9) == 6 and real_root(-8, 3) * real_root(27, 3) == real_root(-216, 3) == -6, "3.1 negativi")
# 3.2
ug((sqrt(9 + 16), 5), (sqrt(9) + sqrt(16), 7), ((sqrt(a) + sqrt(b)) ** 2, a + b + 2 * sqrt(a * b)), (sqrt(25 - 9), 4), (sqrt(25) - sqrt(9), 2), cosa="3.2")
# 3.3
vero(1440 == 2**5 * 3**2 * 5 and 5 == 2 * 2 + 1 and factorint(54) == {2: 1, 3: 3}, "3.3 scomposizioni")
ug((sqrt(12), 2 * r3), (sqrt(8), 2 * r2), (sqrt(18), 3 * r2), (sqrt(1440), 12 * r10), (root(54, 3), 3 * root(2, 3)), (-2 * r3, -sqrt(12)), cosa="3.3")
ug((-2 * root(3, 3), -root(24, 3)), (root(a**5 * b, 5), a * root(b, 5)), cosa="3.3 radici cubiche")
# 3.4
ug((r2**6, 8), (root(3, 3) ** 6, 9), (r2, root(8, 6)), (root(3, 3), root(9, 6)), (r2 * root(3, 3), root(72, 6)), (root(9, 4), r3), cosa="3.4")
vero(r2 < root(3, 3) and root(Integer(-8) ** 2, 6) == 2 and real_root(-8, 3) == -2, "3.4 confronto")
ug(((r2 + r5) ** 2, 7 + 2 * r10), ((r3 + 2) ** 2, 7 + 4 * r3), (4 * r3, 2 * sqrt(12)), cosa="3.4 somme")
vero(r2 + r5 < r3 + 2, "3.4 somme, confronto")
# 3.5
ug((3 * r2 + 5 * r2, 8 * r2), (sqrt(8) + sqrt(18), 5 * r2), ((r3 + 1) ** 2, 4 + 2 * r3), ((r5 + r2) * (r5 - r2), 3), ((2 * r3 - r2) ** 2, 14 - 4 * r6),
   ((1 + r2) ** 3, 7 + 5 * r2), ((a + b * r2) * (c + d * r2), a * c + 2 * b * d + (a * d + b * c) * r2), cosa="3.5")
# 3.6
ug((sqrt(root(64, 3)), 2), (root(64, 6), 2), (sqrt(root(a, 3)), root(a, 6)), (r3**5, 9 * r3), (root(8, 3) ** 4, 16), (root(8**4, 3), 16), (sqrt(2 * r3), root(12, 4)), cosa="3.6")
vero(8**4 == 4096, "3.6 numeri")
# 3.7
vero(simplify(sqrt(x**2 - 6 * x + 9).subs(x, 1) - 2) == 0 and expand((x - 3) ** 2 - (x**2 - 6 * x + 9)) == 0 and expand(4 * x**2 * (x - 1) - (4 * x**3 - 4 * x**2)) == 0, "3.7")
dom = solveset(4 * x**3 - 4 * x**2 >= 0, x, Reals)
vero(0 in dom and 1 in dom and 5 in dom and F(1, 2) not in dom and -1 not in dom, "3.7 dominio")
vero(all(sqrt(4 * v**3 - 4 * v**2) == 2 * v * sqrt(v - 1) for v in map(Integer, (1, 2, 5, 10))), "3.7 esempio")
vero(-2 * r3 == -sqrt(3 * Integer(-2) ** 2), "3.7 portare dentro")

# 4.1
ug((1 / r2, r2 / 2), (1 / r2 + r2, 3 * r2 / 2), (3 / r2, 3 * r2 / 2), (6 / r3, 2 * r3), (sqrt(F(2, 3)), r6 / 3), (5 / sqrt(12), 5 * r3 / 6), (1 / root(2, 3), root(4, 3) / 2), cosa="4.1")
# 4.2
ug((r5 * (r5 - r2), 5 - r10), ((r5 - r2) ** 2, 7 - 2 * r10), (1 / (r5 - r2), (r5 + r2) / 3), (4 / (3 - r5), 3 + r5), (1 / (r5 - 2), r5 + 2),
   (sqrt(101) - 10, 1 / (sqrt(101) + 10)), (1 / (root(2, 3) - 1), root(4, 3) + root(2, 3) + 1), cosa="4.2")
vero(round(float(sqrt(101)), 2) == 10.05 and round(1 / 20.05, 4) == 0.0499 and abs(float(sqrt(101) - 10) - 0.0499) < 0.00005, "4.2 cifre")
# 4.3
ug(((r5 + r2) ** 2, 7 + 2 * r10), ((r5 - r2) ** 2, 7 - 2 * r10), ((sqrt(F(5, 2)) + sqrt(F(3, 2))) ** 2, 4 + sqrt(15)), (sqrt(F(5, 2)) + sqrt(F(3, 2)), (r10 + r6) / 2),
   (((r6 + r2) / 2) ** 2, 2 + r3), ((a - b) ** 2, (a + b) ** 2 - 4 * a * b), cosa="4.3")
A, B = symbols("A B", positive=True)
C = sqrt(A**2 - B)
ug((((A + C) / 2) + ((A - C) / 2), A), (4 * ((A + C) / 2) * ((A - C) / 2), B), cosa="4.3 formula")
vero(16 - 15 == 1 and 9 - 2 == 7 and 1 - 2 < 0 and 4 - 3 == 1, "4.3 casi")
# 4.4
ug((2 / (r3 - 1), r3 + 1), (2 / (r2 - 2), -2 - r2), cosa="4.4")
vero(simplify((r3 + 1) * r3 - (r3 + 1 + 2)) == 0 and aperto((r2 - 2) * x < 2, -2 - r2, oo), "4.4 soluzioni")

# 5.1
vero(D("1.5") ** 2 == D("2.25") and round(2 ** (1 / 12), 4) == 1.0595, "5.1")
ug((S(2) ** F(3, 2), 2 * r2), (S(2) ** F(1, 3), root(2, 3)), cosa="5.1 radici")
# 5.2
ug((S(8) ** F(2, 3), 4), (S(16) ** F(-3, 4), F(1, 8)), (a ** F(1, 2) * a ** F(1, 3), a ** F(5, 6)), (sqrt(a) * root(a, 3) / root(a, 6), a ** F(2, 3)), (S(2) ** F(5, 2), 4 * r2),
   (root(a**2, 4), sqrt(a)), ((a ** F(1, 3)) ** F(1, 2), a ** F(1, 6)), cosa="5.2")
vero(root(Integer(-8) ** 2, 6) == 2, "5.2 base negativa")
# 5.3
val = {"1.4": "2,6390", "1.5": "2,8284", "1.41": "2,6574", "1.42": "2,6759", "1.414": "2,6647", "1.415": "2,6666", "1.4142": "2,6651", "1.4143": "2,6653"}
vero(all(cif(S(2) ** F(e), 4) == v for e, v in val.items()) and cif(S(2) ** r2, 6) == "2,665144", "5.3")
vero(S(2) ** F(3, 2) < 3 and all(S(2) ** F(1, N) - 1 <= F(1, N) for N in (10, 100, 1000)), "5.3 ampiezza")

# errori
ug((sqrt(10) / 2, sqrt(F(5, 2))), (r2 * root(3, 3), root(72, 6)), (1 / (r5 - 2), r5 + 2), ((r5 - 2) ** 2, 9 - 4 * r5), (S(16) ** F(1, 2), 4), cosa="errori")
vero(sqrt(Integer(-4) ** 2) == 4 and -2 * r3 < 0 < sqrt(12) and sqrt(16 + 9) == 5 != 4 + 3, "errori, segni")
vero(round(float(r10) / 2, 2) == 1.58 and round(float(r5), 2) == 2.24, "errori, cifre")

# esercizi
vero(factorint(50) == {2: 1, 5: 2} and sqrt(F(16, 100)) == F(2, 5) and F(27, 48) == F(9, 16) and sqrt(F(27, 48)) == F(3, 4) and root(64, 3) == 4 and F(12, 99) == F(4, 33), "es 1")
vero(D("2.64") ** 2 == D("6.9696") < 7 < D("7.0225") == D("2.65") ** 2, "es 2")
vero(sqrt(Integer(-5) ** 2) == 5 and real_root(-125, 3) == -5 and root(16, 4) == 2 and sqrt(F(49, 4)) == F(7, 2), "es 3")
vero(E([12 - 3 * x >= 0]) == Interval(-oo, 4) and E([x + 1 >= 0, 5 - x > 0]) == Interval.Ropen(-1, 5) and E([x * (x - 3) >= 0]) == Interval(-oo, 0).union(Interval(3, oo)), "es 4")
vero(sol(x**2 - 45) == {3 * r5, -3 * r5} and real_root(-64, 3) == -4 and sol(x**4 + 1) == S.EmptySet and sol((x - 2) ** 2 - 3) == {2 + r3, 2 - r3}
     and sol(x**2 > 10) == Interval.open(-oo, -r10).union(Interval.open(r10, oo)), "es 5")
ug((sqrt(12) - sqrt(27) + sqrt(75), 4 * r3), (root(16, 3) + root(54, 3), 5 * root(2, 3)), ((r6 - r2) ** 2, 8 - 4 * r3), ((3 + 2 * r2) * (3 - 2 * r2), 1), (sqrt(6) * sqrt(15), 3 * r10), cosa="es 6")
ug((r2 * root(2, 3), root(32, 6)), (sqrt(root(16, 3)), root(4, 3)), (root(25, 4), r5), (r5**3, 5 * r5), cosa="es 7")
ug((15 / r5, 3 * r5), (1 / root(9, 3), root(3, 3) / 3), (2 / (r7 - r5), r7 + r5), (r3 / (2 + r3), 2 * r3 - 3), cosa="es 8")
ug((S(25) ** F(3, 2), 125), (S(8) ** F(-2, 3), F(1, 4)), (F(1, 9) ** F(-1, 2), 3), (sqrt(a) * root(a**2, 3), a ** F(7, 6)), (S(3) ** F(7, 2), 27 * r3), cosa="es 9")
vero(sol(x**2 + 16 - (x + 4) ** 2) == {0}, "es 10")
sesta = {"2√3": 12**3, "7/2": F(49, 4) ** 3, "∛45": 45**2, "√13": 13**3}
vero(list(sesta.values()) == sorted(sesta.values()) and 12**3 == 1728 and 45**2 == 2025 and 13**3 == 2197 and round(float(F(49, 4) ** 3)) == 1838, "es 11")
vero(all(sqrt((v - 5) ** 2) + sqrt(v**2) == 5 for v in (0, 1, F(7, 2), 5)) and all(sqrt((v - 5) ** 2) + sqrt(v**2) == 2 * v - 5 for v in map(Integer, (5, 6, 9))), "es 12")
vero(sqrt(Integer(-5) ** 2) == 5, "es 13")
ug((r5 * (r5 + 1), r5 + 5), (4 / (r5 - 1), r5 + 1), (2 / (r5 - 3), -(r5 + 3) / 2), cosa="es 14")
vero(simplify((r5 + 1) * r5 - (r5 + 1) - 4) == 0 and aperto((r5 - 3) * x > 2, -oo, -(r5 + 3) / 2), "es 14 soluzioni")
ug(((r5 - r3) ** 2, 8 - 2 * sqrt(15)), ((r5 + 1) ** 2, 6 + sqrt(20)), (sqrt(20), 2 * r5), cosa="es 15")
diff = lambda n: sqrt(n + 1) - sqrt(n)
ug((diff(a), 1 / (sqrt(a + 1) + sqrt(a))), cosa="es 16")
vero(diff(2500) < F(1, 100) < diff(2499) and sqrt(2500) == 50, "es 16 soglia")
vero(simplify(r2 + (1 - r2)) == 1 and simplify(((a + b) + (a - b)) / 2 - a) == 0, "es 17")
vero(abs(21 * 1.414 - 29.694) < 1e-9 and simplify(S(2) ** F(-1, 4) * S(2) ** F(1, 4)) == 1 and simplify(S(2) ** F(-1, 4) * r2 - S(2) ** F(1, 4)) == 0
     and round(2**-0.25, 3) == 0.841 and round(2**0.25, 3) == 1.189, "es 18")
ug(((r2 + r3) ** 2, 5 + 2 * r6), ((2 * r6) ** 2, 24), cosa="es 19")
vero(minimal_polynomial(r2 + r3, x) == x**4 - 10 * x**2 + 1, "es 19 equazione")
m, n = symbols("m n", positive=True)
ug((expand((2 * n - m) ** 2 - 2 * (m - n) ** 2), 2 * n**2 - m**2), cosa="es 20")
passi, v = [], F(1)
for _ in range(3):
    v = (v + 2 / v) / 2
    passi.append(v)
vero(passi == [F(3, 2), F(17, 12), F(577, 408)] and [q**2 - 2 for q in passi] == [F(1, 4), F(1, 144), F(1, 166464)], "es 21")
y = (a + 2 / a) / 2
ug((y**2 - 2, ((a - 2 / a) / 2) ** 2), (y**2 - 2, (a**2 - 2) ** 2 / (4 * a**2)), cosa="es 21 errore")
vero(cif(F(577, 408), 7) == "1,4142157" and cif(r2, 7) == "1,4142136", "es 21 cifre")
ug((r2 * r2, 2), (S(2) ** 1, r2**2), cosa="es 22")

# verifica
vero(sqrt(Integer(-7) ** 2) == 7 and real_root(-64, 3) == -4 and sqrt(F(4, 25)) == F(2, 5), "v 1")
vero(F(18, 50) == F(9, 25) and sqrt(F(18, 50)) == F(3, 5) and r2 * sqrt(8) == 4, "v 2")
vero(all(not quadrato(5 * k * k) for k in range(1, 2000)) and all(m % 5 == 0 for m in range(1, 500) if m * m % 5 == 0)
     and [k * k % 5 for k in range(1, 5)] == [1, 4, 4, 1], "v 3")
vero(E([2 * x - 7 >= 0, 6 - x > 0]) == Interval.Ropen(F(7, 2), 6), "v 4")
vero(sol(x**2 - 20) == {2 * r5, -2 * r5} and real_root(-125, 3) == -5 and sol((x + 1) ** 2 - 6) == {-1 + r6, -1 - r6} and sol(x**2 < 8) == Interval.open(-2 * r2, 2 * r2), "v 6")
ug((sqrt(48) - sqrt(75) + 2 * sqrt(27), 5 * r3), (sqrt(18) * r10, 6 * r5), ((r10 - 2) ** 2, 14 - 4 * r10), cosa="v 7")
vero(5**3 == 125 > 121 == 11**2 and r5 > root(11, 3), "v 8")
ug((10 / sqrt(8), 5 * r2 / 2), (9 / (4 - r7), 4 + r7), cosa="v 9")
vero(all(sqrt(v**2 + 2 * v + 1) == -v - 1 for v in map(Integer, (-2, -3, -10))), "v 10")
ug((S(27) ** F(2, 3), 9), (S(4) ** F(-3, 2), F(1, 8)), (sqrt(a) * root(a, 4), a ** F(3, 4)), (root(27**2, 6), 3), cosa="v 11")
ug(((r5 - 2) ** 2, 9 - 4 * r5), (4 * r5, 2 * sqrt(20)), cosa="v 12")
vero(5 + 4 == 9 and 5 * 4 == 20 and r5 > 2, "v 12 numeri")
print(f"Capitolo 5: {fatti} gruppi di risultati controllati, tutti corretti.")
