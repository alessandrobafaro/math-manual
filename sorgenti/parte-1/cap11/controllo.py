#!/usr/bin/env python3
"""Controllo dei risultati del Capitolo 11. Si ferma con un errore se qualcosa nel testo è sbagliato."""
from sympy import (E, Interval, Rational as F, S, Union, exp, expand, isprime, log, pi, simplify, solve, solveset, sqrt, symbols)

x, t, k, y, h = symbols("x t k y h", real=True)
fatti = 0
lg = lambda b, a: log(a) / log(b)          # logaritmo in base b di a


def vero(cond, cosa):
    global fatti
    assert bool(cond), cosa
    fatti += 1


def ug(*coppie, cosa):
    for u, v in coppie:
        assert abs(complex((S(u) - S(v)).evalf(40))) < 1e-25, (cosa, u, v)
    vero(True, cosa)


def circa(*coppie, cosa):
    """Valori approssimati: la coppia (esatto, scritto come stringa) deve tornare con le cifre scritte."""
    for u, s in coppie:
        cifre = len(s.split(".")[1]) if "." in s else 0
        assert abs(float(S(u).evalf(30)) - float(s)) <= 0.5 * 10**-cifre * (1 + 1e-9), (cosa, float(S(u).evalf()), s)
    vero(True, cosa)


def tra(a, u, b, cosa):
    vero(a < S(u).evalf(30) < b, cosa)


def radici(f, valori, falsi=(), cosa=""):
    """f si annulla nei valori dati; nei falsi il polinomio risolvente si annulla ma f non esiste o non si annulla."""
    for v in valori:
        assert abs(complex(f(S(v)).evalf(30))) < 1e-20, (cosa, v)
    vero(True, cosa)


def segno(cond, dentro, fuori, cosa):
    """cond(v) vera nei punti di dentro, falsa (o non definita) in quelli di fuori."""
    def prova(v):
        r = cond(S(v))
        return r is not None and bool(r)
    assert all(prova(v) for v in dentro) and not any(prova(v) for v in fuori), cosa
    vero(True, cosa)


def L(b, a):
    """Logaritmo reale: None se l'argomento non è positivo."""
    return None if a <= 0 else lg(b, a).evalf(30)


se = lambda v, c: None if v is None else c(v)

# ---- A cosa serve, 1
circa((1000 * F(104, 100) ** 10, "1480.24"), ((F(104, 100) ** 10 - 1) * 100, "48"), cosa="0")
vero(all(sum(2**i for i in range(m)) == 2**m - 1 for m in range(1, 50)), "1.1 somma")
ug((F(1, 10**4) * 2**42 / 1000, F(4398046511104, 10**7)), cosa="1.1 foglio")
vero(439_000 < 2**42 / 1e7 < 441_000 and 219_000 < 2**41 / 1e7 < 221_000 and 2**42 / 1e7 > 384_400, "1.1 Luna")
circa((sqrt(F(104, 100)), "1.0198"), (F(102, 100) ** 2, "1.0404"), (2 ** F(141, 100), "2.657"), (2 ** F(142, 100), "2.676"), cosa="1.2")
vero(all(str((2 ** F(v, 10**4)).evalf(12)).startswith("2.665") for v in (14142, 14143)) and F(14142, 10**4) < sqrt(2) < F(14143, 10**4), "1.2 radice di 2")
for a in (F(3, 2), 2, F(104, 100)):
    assert all(a**m >= 1 + m * (a - 1) for m in range(60))
ug((F(3, 2) ** F(-7, 3), 3 ** F(-7, 3) / 2 ** F(-7, 3)), cosa="1.3")
ug((2**2, 2**2), (4**2, 2**4), cosa="1.4 incontri")
fat = lambda n, v: (1 + 1 / S(v)) ** n
circa((fat(2, 1), "4"), (fat(2, 4), "1.56"), (fat(2, 10), "1.21"), (S(20) ** 10 / 10**13, "1.02"), (S(58) ** 10 / S(10) ** 17, "4.31"), (S(59) ** 10 / S(10) ** 17, "5.11"),
      (S(2) ** 20 / 10**6, "1.05"), (S(2) ** 58 / S(10) ** 17, "2.88"), (S(2) ** 59 / S(10) ** 17, "5.76"), (S(2) ** 100 / S(10) ** 30, "1.27"), (fat(10, 20), "1.63"), cosa="1.4 tabella")
vero(fat(10, 13) > 2 > fat(10, 14) and F(2) / fat(10, 20) > F(122, 100) and 58**10 > 2**58 and 59**10 < 2**59, "1.4 sorpasso")
circa((F(107, 100) ** 10, "1.967"), (F(107, 100) ** F(1025, 100), "2.001"), (200 * F(1, 2) ** F(3, 2), "70.7"), (F(100, 32), "3"), cosa="1.5")
ug((200 * F(1, 2) ** F(3, 2), 200 / (2 * sqrt(2))), (200 * F(1, 2) ** 2, 50), cosa="1.5 farmaco")

# ---- 2
cap = lambda m: (1 + F(1, m)) ** m
circa((cap(4), "2.44"), cosa="2.1")
for m, s in ((1, "2"), (2, "2.25"), (12, "2.613035"), (365, "2.714567"), (8760, "2.718126"), (525600, "2.718279")):
    v = (1 + 1 / S(m).evalf(40)) ** m
    assert str(v).startswith(s), (m, v)
tra(0.003, (1 + 1 / S(8760).evalf(40)) ** 8760 - cap(365), 0.0045, "2.1 giorno-ora")
vero(F(99, 100) ** 50 > F(1, 2) and F(99, 100) ** 100 > F(1, 4) and F(100, 99) ** 99 < F(100, 99) ** 100 < 4 and 1 / (1 + F(1, 99)) == 1 - F(1, 100), "2.1 sconti")
for m in range(1, 200):
    j = (m + 1) // 2 if m % 2 else m // 2
    assert (1 - F(1, m + 1)) ** j >= 1 - j * F(1, m + 1) >= F(1, 2) and cap(m) < 4 and cap(m) < cap(m + 1)
vero(True, "2.1 quota 4")
vero(str(E.evalf(20)).startswith("2.718281828459"), "e")
pend = lambda a, d: (a**d - 1) / d
circa(*[(pend(a, F(1, 10**i)), s) for i, riga in enumerate((("0.718", "1.052", "1.161"), ("0.696", "1.005", "1.105"), ("0.693", "1.001", "1.099")), 1)
        for a, s in zip((S(2), E, S(3)), riga)], cosa="2.2 tabella")
circa((log(2), "0.69"), (log(3), "1.10"), (log(2), "0.693"), (log(3), "1.099"), cosa="2.2 e 3.4 pendenze")
for a in (-1, 0, 1, 2):          # tangente in a: taglia l'asse x in a - 1
    assert simplify(exp(a) + exp(a) * ((a - 1) - a)) == 0
circa((1000 * (1 + F(4, 1200)) ** 12, "1040.74"), (1000 * exp(F(4, 100)), "1040.81"), (F(101, 100) ** 12, "1.1268"), cosa="2.3")
vero(all((1 + v / 7) ** 7 >= 1 + v and (v == 0 or exp(v).evalf(30) > 1 + v) for v in (F(-9, 10), F(-1, 3), S(0), F(1, 5), S(4))), "2.3 disuguaglianza")
vero(expand((1 + x / 2) ** 2 - (1 + x + x**2 / 4)) == 0, "2.3 quadrato")

# ---- 3
ug((lg(2, 32), 5), (lg(3, F(1, 9)), -2), (lg(25, 5), F(1, 2)), (lg(F(1, 2), 8), -3), (lg(2, F(1, 256)), -8), (lg(2, 1024), 10), cosa="3.1")
vero(2**9 == 512 and 2**10 == 1024, "3.1 potenze")
circa((2 ** F(996, 100), "996.0"), (2 ** F(997, 100), "1002.9"), (lg(2, 5), "2.32"), (S(2) ** 40 / 10**5 / 10**6, "11"), cosa="3.1-3.2")
ug((lg(F(1, 2), 7), -lg(2, 7)), (lg(2, 8 * 32), 8), (lg(2, F(32, 8)), 2), (lg(2, 8**4), 12), (lg(2, 16), 4), (lg(2, 8) * 2, 6), cosa="3.2-3.3")
circa((lg(10, 2), "0.3010"), (lg(10, 3), "0.4771"), (lg(10, 5), "0.6990"), (lg(10, 2), "0.301"), (lg(10, 3), "0.477"), (lg(10, 6), "0.778"),
      (lg(10, 2), "0.30103"), (100 * lg(10, 2), "30.103"), (10 ** F(103, 1000), "1.27"), cosa="3.3")
vero(round(0.3010 + 0.4771, 4) == 0.7781 and abs(float(lg(10, 6)) - 0.7781) < 1e-4 and round(3 * 0.3010 + 2 * 0.4771, 4) == 1.8572 and 2**3 * 3**2 == 72 and len(str(2**100)) == 31, "3.3 cifre")
ug((lg(2, (-5) ** 2), 2 * lg(2, 5)), cosa="3.3 valore assoluto")
circa((3 / lg(10, 2), "9.966"), (lg(2, 1000), "9.966"), (lg(2, 10), "3.32"), cosa="3.4")
ug((lg(2, 7), 1 / lg(7, 2)), (lg(F(1, 3), 7), -lg(3, 7)), (lg(8, 32), F(5, 3)), (2 ** F(37, 10), exp(F(37, 10) * log(2))), cosa="3.4 casi")
circa((10 * lg(10, 2), "3"), (10 ** F(3, 2), "32"), (70 + 10 * lg(10, 2), "73"), cosa="3.5")
ug((10 ** S(3), (10 ** F(3, 2)) ** 2), (10 ** S(6), (10 ** F(3, 2)) ** 4), (1 - lg(10, 2), lg(10, 5)), cosa="3.5 due punti e quattro")

# ---- 4
radici(lambda v: S(8) ** (v - 1) - S(4) ** (v + 2), [7], cosa="4.1")
vero(8**6 == 4**9 == 262144, "4.1 controllo")
radici(lambda v: S(2) ** (v + 1) + S(2) ** v + S(2) ** (v - 1) - 28, [3], cosa="4.1 somme")
circa((log(2) / log(F(104, 100)), "17.67"), (log(5) / (log(5) - log(3)), "3.15"), (log(5) / (log(5) - log(3)), "3.1507"), (3 ** F(31507, 10000), "31.86"), (5 ** F(21507, 10000), "31.86"), cosa="4.2")
vero(8 <= 12 * 0.67 + 0.05 <= 8.2, "4.2 mesi")
radici(lambda v: 4**v - 6 * 2**v + 8, [1, 2], cosa="4.3 a")
radici(lambda v: 9**v - 8 * 3**v - 9, [2], cosa="4.3 b")
radici(lambda v: 2**v + 8 * 2 ** (-v) - 6, [1, 2], cosa="4.3 c")
radici(lambda v: 2 * S(4) ** v - 5 * S(6) ** v + 3 * S(9) ** v, [0, -1], cosa="4.3 d")
vero(set(solve(t**2 - 6 * t + 8, t)) == {2, 4} and set(solve(t**2 - 8 * t - 9, t)) == {9, -1} and set(solve(2 * t**2 - 5 * t + 3, t)) == {1, F(3, 2)}, "4.3 in t")
radici(lambda v: lg(2, v - 3) - 4, [19], cosa="4.4 a")
radici(lambda v: lg(2, v - 1) + lg(2, v + 2) - 2, [2], cosa="4.4 b")
vero(set(solve((x - 1) * (x + 2) - 4, x)) == {2, -3} and (-3 - 1) * (-3 + 2) == 4, "4.4 soluzione falsa")
radici(lambda v: lg(2, v**2) - 4, [4, -4], cosa="4.4 perdere")
radici(lambda v: lg(2, v) + lg(4, v) - 3, [4], cosa="4.4 basi")
radici(lambda v: log(v) ** 2 - log(v) - 2, [E**2, 1 / E], cosa="4.4 sostituzione")
circa((E**2, "7.39"), (1 / E, "0.37"), cosa="4.4 valori")
d = lambda v: (2 ** S(v) - S(v) - 3).evalf(30)
vero(d(2) < 0 < d(3) and d(F(244, 100)) < 0 < d(F(245, 100)) and d(F(-2865, 1000)) > 0 > d(F(-2855, 1000)) and 2**2 + 3**2 == 13, "4.5")

# ---- 5
segno(lambda v: F(1, 2) ** v < F(1, 8), (F(301, 100), 5), (3, 2), "5.1 a")
segno(lambda v: 2**v < 4, (F(19, 10), -5), (2, 3), "5.1 fig a")
segno(lambda v: F(1, 2) ** v < 4, (F(-19, 10), 5), (-2, -3), "5.1 fig b")
circa((log(F(1, 2)) / log(F(96, 100)), "16.98"), (log(F(96, 100)), "-0.041"), cosa="5.1 b")
segno(lambda v: 4**v - 6 * 2**v + 8 < 0, (F(11, 10), F(19, 10)), (1, 2, 0, 3), "5.1 c")
segno(lambda v: 9**v - 8 * 3**v - 9 > 0, (F(21, 10), 4), (2, 0, -5), "5.1 d")
segno(lambda v: se(L(2, v), lambda u: u < 1), (F(1, 10), F(19, 10)), (-1, 0, 2, 3), "5.2 fig a")
segno(lambda v: se(L(F(1, 2), v), lambda u: u < 1), (F(51, 100), 9), (0, F(49, 100), F(1, 2)), "5.2 fig b")
segno(lambda v: se(L(2, v - 1), lambda u: u < 3), (F(11, 10), 8), (1, 0, 9, 10), "5.2 a")
segno(lambda v: se(L(2, v - 1), lambda u: u > 3), (10,), (9, 0), "5.2 b")
segno(lambda v: None if L(F(1, 2), v + 2) is None or L(F(1, 2), 3 * v - 4) is None else L(F(1, 2), v + 2) >= L(F(1, 2), 3 * v - 4), (3, 4, 50), (F(3, 2), F(29, 10), 1, -1), "5.2 c")
segno(lambda v: se(L(E, v), lambda u: u * u - u - 2 <= 0), (F(37, 100), 1, F(738, 100)), (F(36, 100), F(74, 10), -1), "5.2 d")
ug((lg(2, 8), 3), (lg(F(1, 2), 2), -1), cosa="5.2 numeri")
segno(lambda v: se(L(2, v - 1), lambda u: 2 - u >= 0), (F(11, 10), 5), (1, F(51, 10)), "5.3 a")
vero(solveset((x - 2) / (x - 5) > 0, x, S.Reals) == Union(Interval.open(-S.Infinity, 2), Interval.open(5, S.Infinity)), "5.3 c")

# ---- 6
circa((lg(2, 1 / F(3, 10)), "1.737"), (log(2) / 5730, "0.000121"), ((1 - exp(-log(2) / 5730)) * 100, "0.0121"), cosa="6.1")
anni = lambda q: 5730 * lg(2, 1 / S(q))
vero(round(float(anni(F(3, 10))), -1) == 9950 and round(float(anni(F(31, 100))), -1) == 9680 and round(float(anni(F(29, 100))), -1) == 10230 and 2**10 > 1000 and 57300 == 10 * 5730, "6.1 date")
tc = 5 * log(F(2, 7)) / log(F(5, 7))
circa((tc, "18.6"), cosa="6.2")
ug((20 + 70 * F(5, 7) ** (tc / 5), 40), (20 + 70 * F(5, 7), 70), cosa="6.2 caffè")
vero(13 < tc.evalf() - 5 < 14 and F(50, 20) * 5 == F(25, 2), "6.2 tempi")
circa((2 ** F(1, 10), "1.0718"), (log(2) / log(F(102, 100)), "35.0"), (log(2) / log(F(104, 100)), "17.7"), (log(2) / log(F(120, 100)), "3.8"), cosa="6.2 regola del 70")
dati = [(0, "5.0", "1.609"), (1, "6.4", "1.856"), (3, "11.1", "2.407"), (4, "14.2", "2.653"), (6, "24.2", "3.186")]
circa(*[(log(F(v)), s) for _, v, s in dati], ((F("3.186") - F("1.609")) / 6, "0.263"), (exp(F(263, 1000)), "1.30"), cosa="6.3")
vero(all(abs(5 * 1.3**u - float(v)) < 0.15 for u, v, _ in dati), "6.3 legge")
pian = [("0.387", "0.241"), ("0.723", "0.615"), ("1", "1"), ("1.524", "1.881"), ("5.203", "11.86"), ("9.537", "29.45")]
vero(all(abs(float(F(a)) ** 1.5 / float(F(T)) - 1) < 0.002 for a, T in pian), "6.3 Keplero")
circa((log(F("29.45") / F("0.241")) / log(F("9.537") / F("0.387")), "1.50"), cosa="6.3 pendenza")

# ---- errori tipici
ug((lg(2, 32) / lg(2, 8), F(5, 3)), (lg(8, 32), F(5, 3)), (lg(2, F(32, 8)), 2), (lg(2, -1 + 5), 2), cosa="errori a")
circa((lg(2, 24), "4.58"), (log(F(1, 10)) / log(F(8, 10)), "10.3"), (log(2) / log(F(11, 10)), "7.3"), (F(11, 10) ** 10, "2.59"), cosa="errori b")
vero(2 * 3**2 == 18 and 6**2 == 36 and 2**2 + 2**3 == 12 and 32 - 8 == 24, "errori c")

# ---- esercizi
ug((lg(5, 125), 3), (lg(3, F(1, 81)), -4), (lg(16, 8), F(3, 4)), (lg(F(1, 3), 9), -2), (log(1 / sqrt(E)), F(-1, 2)), (lg(2, lg(3, 81)), 2), cosa="es 1")
circa((240 * F(85, 100) ** 3, "147.4"), (F(85, 100) ** 3, "0.614125"), (240 * sqrt(F(85, 100)), "221.3"), (sqrt(F(85, 100)), "0.922"), ((1 - sqrt(F(85, 100))) * 100, "7.8"), (F(925, 1000) ** 2, "0.856"), cosa="es 2")
ug((lg(2, 8 * S(5) ** 3 / sqrt(7)), 3 + 3 * lg(2, 5) - lg(2, 7) / 2), (2 * log(3) + log(5) - log(15), log(3)), (F(3, 20), F(15, 100)), cosa="es 3")
circa((lg(10, F(15, 100)), "-0.8239"), cosa="es 3c")
radici(lambda v: 9 ** (v + 1) - 27 ** (v - 1), [5], cosa="es 4a")
radici(lambda v: S(5) ** (v**2 - v) - 25, [2, -1], cosa="es 4b")
radici(lambda v: 3 ** (v + 2) - 3**v - 72, [2], cosa="es 4c")
s5 = log(2) / (log(3) - log(2))
circa((s5, "1.71"), cosa="es 5")
ug((2 ** (s5 + 1), 3**s5), (F(3, 2) ** s5, 2), cosa="es 5b")
radici(lambda v: lg(5, 2 * v + 1) - 2, [12], cosa="es 6a")
radici(lambda v: lg(2, v + 6) - 2 * lg(2, v), [3], cosa="es 6b")
vero(set(solve(x**2 - x - 6, x)) == {3, -2}, "es 6b in x")
radici(lambda v: lg(10, v) ** 2 - lg(10, v**3) - 4, [10000, F(1, 10)], cosa="es 6c")
segno(lambda v: F(2, 3) ** v > F(4, 9), (F(19, 10), -3), (2, 3), "es 7a")
segno(lambda v: se(L(2, v + 1), lambda u: u <= 3), (F(-9, 10), 7), (-1, -2, 8), "es 7b")
segno(lambda v: F(1, 2) ** (v**2) >= F(1, 16), (-2, 0, 2), (F(-21, 10), F(21, 10)), "es 7c")
ug((F(1, 2) ** 3, F(1, 8)), (F(1, 2) ** 10, F(1, 1024)), (2 ** S(2), 4), cosa="es 8")
ug((2 ** F(53, 10), 8 * 2 ** F(23, 10)), (lg(2, 8 * 5), 3 + lg(2, 5)), cosa="es 9")
circa((lg(3, 48), "3.52"), cosa="es 10")
ug((lg(2, 48) - lg(2, 3), 4), (-lg(2, F(1, 4)), 2), cosa="es 10b")
vero(2**19 == 524288 and 2**20 == 1048576 and len(bin(10**6)) - 2 == 20 and bin(9) == "0b1001", "es 11")
circa((6 * lg(2, 10), "19.93"), (10 * lg(10, F(1, 4)), "-6"), cosa="es 11-12")
ug((10 * lg(10, 10), 10), (10 * lg(10, 1000), 30), cosa="es 12")
for kk, quante in ((10, 0), (9, 1), (5, 2), (F(1, 100), 2), (0, 1), (-7, 1)):
    assert len({r for r in solve(t**2 - 6 * t + kk, t) if r.is_real and r > 0}) == quante, kk
vero(True, "es 13")
segno(lambda v: None if v <= 0 else log(v).evalf() > 0, (F(11, 10), 3), (1, F(1, 2), -1), "es 14a")
segno(lambda v: None if v <= 1 else log(log(v)).evalf() > 0, (F(272, 100), 9), (F(271, 100), 2), "es 14b")
segno(lambda v: v != 0 and 9 - 3**v >= 0, (2, 1, -3), (0, F(21, 10)), "es 14c")
segno(lambda v: se(L(2, v), lambda u: u * u - u - 6 >= 0), (F(1, 100), F(1, 4), 8, 20), (-1, 0, F(26, 100), 1, F(79, 10)), "es 15")
vero([3 * 2**i for i in (1, 2, 3, 4)] == [6, 12, 24, 48] and [5 * i + 1 for i in (1, 2, 3, 4)] == [6, 11, 16, 21] and [5 * i**2 for i in (1, 2, 4, 8)] == [5, 20, 80, 320], "es 16")
circa((F(102, 100) ** 12, "1.268"), (12 * log(F(102, 100)), "0.238"), (log(2) / log(F(102, 100)), "35.0"), cosa="es 17")
p = S(1)
for b in range(2, 8):
    p *= lg(b, b + 1)
ug((p, 3), cosa="es 18")
vero(all(10**m % 5 == 0 for m in range(1, 9)) and all(2**m % 5 for m in range(1, 60)) and 4**3 == 8**2 == 64, "es 19")
ug((lg(4, 8), F(3, 2)), cosa="es 19b")
inv = lambda v: log(v + sqrt(v**2 + 1))
ug(*[((exp(inv(v)) - exp(-inv(v))) / 2, v) for v in (F(-5, 2), S(0), F(3, 4), S(6))], (inv(F(3, 4)), log(2)), cosa="es 20")
dose = lambda m: sum(100 * F(1, 2) ** i for i in range(m))
vero(dose(4) == F(375, 2) and all(dose(m) == 200 * (1 - F(1, 2) ** m) for m in range(1, 20)) and dose(7) < 199 < dose(8), "es 21")
circa((lg(2, 200), "7.6"), cosa="es 21b")
vero((E**pi).evalf(30) > (pi**E).evalf(30) and all((E**S(a)).evalf(30) > (S(a) ** E).evalf(30) for a in (F(1, 10), 1, 2, 3, 9)) and exp(pi / E - 1).evalf() > (pi / E).evalf(), "es 22")

# ---- verifica
ug((lg(4, F(1, 2)), F(-1, 2)), (lg(sqrt(3), 9), 4), (lg(F(1, 10), 1000), -3), (3 ** (2 * lg(3, 5)), 25), cosa="v 1")
circa((800 * F(3, 2) ** F(5, 2), "2205"), (F(3, 2) ** F(1, 6), "1.070"), (F(50, 6), "8.3"), cosa="v 2")
ug((lg(2, 64), 6), (4 * 16, 64), cosa="v 3")
radici(lambda v: S(4) ** (v + 1) - S(8) ** (v - 2), [8], cosa="v 5a")
radici(lambda v: 3 * 2**v - 2 * 3**v, [1], cosa="v 5b")
circa((log(20) / log(7), "1.54"), cosa="v 5c")
radici(lambda v: 9**v - 4 * 3**v + 3, [0, 1], cosa="v 6")
ug((10 * sqrt(sqrt(100)) ** 2, 100), (10 * sqrt(10) ** 4, 1000), cosa="v 7")
circa((sqrt(10), "3.16"), (F(1010, 2), "505"), cosa="v 7b")
radici(lambda v: lg(2, v + 3) + lg(2, v - 4) - 3, [5], cosa="v 8")
vero(set(solve(x**2 - x - 20, x)) == {5, -4} and (-4 + 3) * (-4 - 4) == 8, "v 8 falsa")
segno(lambda v: F(1, 3) ** (2 * v) <= F(1, 81), (2, 3), (F(19, 10), 0), "v 9a")
segno(lambda v: se(L(F(1, 3), v - 2), lambda u: u >= S(-1) - F(1, 10**20)), (F(21, 10), 5), (2, 1, F(51, 10)), "v 9b")
segno(lambda v: v > 0 and 5 - v > 0 and (lg(2, v) - 1).evalf(30) > F(1, 10**20), (F(21, 10), F(49, 10)), (2, 5, 1, -1), "v 10")
circa((F(1, 2) ** F(5, 2) * 100, "17.7"), (F(1, 2) ** F(5, 2), "0.177"), (8 * lg(2, 100), "53.2"), cosa="v 11")
vero(2**6 < 100 < 2**7, "v 11 controllo")
print(f"Capitolo 11: {fatti} gruppi di risultati controllati, tutti corretti.")
