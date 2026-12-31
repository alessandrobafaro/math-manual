#!/usr/bin/env python3
"""Controllo dei risultati numerici del Capitolo 0: teoria, esercizi, verifica finale.

Uso:  python3 sorgenti/parte-1/cap00/controllo.py
Se un risultato scritto nel capitolo è sbagliato, il programma si ferma con un errore.
"""
from fractions import Fraction as F
from math import gcd, lcm

from sympy import divisor_count, factorint, isprime

fatti = 0


def vero(cond, cosa):
    global fatti
    assert cond, cosa
    fatti += 1


def periodo(num, den):
    """Cifre decimali di num/den (con num < den): (parte non periodica, periodo)."""
    resti, cifre, r = {}, [], num
    while r and r not in resti:
        resti[r] = len(cifre)
        c, r = divmod(10 * r, den)
        cifre.append(c)
    if r == 0:
        return "".join(map(str, cifre)), ""
    i = resti[r]
    return "".join(map(str, cifre[:i])), "".join(map(str, cifre[i:]))


# ---------- Teoria ----------
vero(2 + 3 == 5 and 2 - 5 == -3 and 3 - (-2) == 5, "1.1-1.2")
vero(3 * (4 + 2) == 3 * 4 + 3 * 2 == 18 and 7 * 13 == 91, "1.3")
vero([k * -2 for k in (3, 2, 1, 0, -1, -2)] == [-6, -4, -2, 0, 2, 4] and (-3) * (-2) == 6, "1.4")
vero(2 + 3 * 4 == 14 and 8 - 3 + 2 == 7 and 12 / 2 * 3 == 18 and 2 + 3 * (7 - 5) ** 2 == 14, "1.5")
vero(factorint(60) == {2: 2, 3: 1, 5: 1} and gcd(12, 18) == 6 and lcm(12, 18) == 36 and 6 * 36 == 12 * 18 == 216, "1.6")
vero(F(12, 18) == F(2, 3) and F(1, 2) + F(1, 3) == F(5, 6) and F(2, 5) < F(1, 2), "2.2-2.3")
vero(F(5, 12) + F(7, 18) == F(29, 36) and lcm(12, 18) == 36 and F(5, 8) > F(7, 12), "2.3")
vero(F(5, 8) == F(15, 24) and F(7, 12) == F(14, 24), "2.3 confronto")
vero(F(2, 3) * F(4, 5) == F(8, 15) < F(4, 5) and F(3, 4) * F(8, 9) == F(2, 3), "2.4")
vero(2 / F(2, 3) == 3 and F(3, 4) / F(2, 3) == F(9, 8) > F(3, 4), "2.5")
vero(F(37, 100) == F(3, 10) + F(7, 100) and F(3, 10) * F(12, 100) == F(36, 1000), "3.1")
vero(F(3, 8) == F(375, 1000) and periodo(1, 7) == ("", "142857") and periodo(1, 3) == ("", "3"), "3.2")
vero(F(9, 15) == F(3, 5) == F(6, 10), "3.2 minimi termini")
vero(periodo(7, 9) == ("", "7") and F(27, 99) == F(3, 11) and periodo(3, 11) == ("", "27"), "3.3")
vero(2**3 * 2**2 == 2**5 and (2**3) ** 2 == 2**6 and (2 * 5) ** 3 == 2**3 * 5**3 and 2**5 // 2**2 == 2**3, "4.1")
vero(2**3 * 5**2 == 200 and (2 + 3) ** 2 == 25 and 2**2 + 3**2 == 13, "4.1")
vero(F(2) ** -3 == F(1, 8) == F(4, 32) and F(2, 3) ** -2 == F(9, 4), "4.2")
vero((-2) ** 4 == 16 and (-2) ** 3 == -8 and -(2**4) == -16, "4.3")
vero(F(3844, 1000) * 10**5 == 384400 and F(25, 10) * F(1, 10**4) == F(25, 100000), "4.4")
vero(F(3 * 10**4) * F(2, 10**7) == F(6, 1000), "4.4 prodotto")
vero(F(300, 2) == 150 and 150 * 5 == 750 and 2 * 12 == 24 and 24 / 3 == 8 and 24 / 4 == 6, "5")
vero(F(37, 100) * 250 == F(185, 2) and F(15, 100) * 80 == 12 and F(12, 80) == F(15, 100), "6.1")
vero(100 * F(12, 10) * F(8, 10) == 96 and F(12, 10) * F(8, 10) == F(96, 100), "6.2")
vero(68 / F(8, 10) == 85 and F(20, 100) * 85 == 17, "6.3")
vero(F(105, 100) ** 3 == F(1157625, 1000000) and F(12, 10) == F(120, 100), "6.4")

# ---------- Errori tipici ----------
vero(-(3**2) == -9 and (-3) ** 2 == 9, "errore segno")
vero(F(4 + 6, 4) == F(5, 2), "errore semplificazione")
vero(6 / F(1, 2) == 12 and 68 * F(12, 10) == F(816, 10), "errori divisione e sconto")

# ---------- Esercizi, livello 1 ----------
vero(-7 + 4 == -3 and 5 - (-3) == 8 and (-4) * (-6) == 24 and (-2) * 5 - (-3) * (-1) == -13, "es 1")
vero(3 + 2 * (8 - 5) ** 2 - 12 / 4 == 18, "es 2")
vero(factorint(84) == {2: 2, 3: 1, 7: 1} and factorint(126) == {2: 1, 3: 2, 7: 1}, "es: 84 e 126")
vero(gcd(84, 126) == 42 and lcm(84, 126) == 252 and F(84, 126) == F(2, 3), "es: riduzione")
vero(F(7, 20) == F(35, 100) and F(125, 1000) == F(1, 8) and F(45, 99) == F(5, 11) and periodo(5, 11) == ("", "45"), "es: decimali")
vero(F(3) ** 4 * F(3) ** -2 == 9 and F((2**3) ** 2, 2**5) == 2 and 5**0 + F(2) ** -2 == F(5, 4), "es 8")
vero((-2) ** 5 == -32 and F(3, 2) ** -2 == F(4, 9), "es 8")
vero(F(4 * 10**5) * F(3, 100) == 12000 and F(56, 10) * F(1, 10**4) == F(56, 100000), "es 9")
vero(F(35, 100) * 240 == 84 and F(18, 72) == F(25, 100) and 60 * F(115, 100) == 69, "es 10")

# ---------- Esercizi, livello 2 ----------
vero(-5 - (-8) == 3, "1.2 bis")
vero(F(7, 8) * F(5, 9) < F(5, 9) < F(5, 9) / F(7, 8), "es: ordine senza calcoli")
vero(19 * 21 == 399 and 6 * 98 == 588, "es: distributiva")
vero(F(7, 40) == F(175, 1000) and periodo(5, 12) == ("41", "6") and periodo(3, 14) == ("2", "142857"), "es: finiti o no")
vero(F(2) ** -1 + F(2) ** -1 == 1 and all(2**k + 2**k == 2 ** (k + 1) for k in range(10)), "es: 2^n + 2^n")
vero(F(15, 90) == F(1, 6) and periodo(1, 6) == ("1", "6"), "es: 0,1666")

# ---------- Esercizi, livello 3 ----------
vero(1 / F(125, 100) == F(8, 10), "es: ritorno dal 25%")
vero(all(F(1, k) - F(1, k + 1) == F(1, k * (k + 1)) for k in range(1, 50)), "es: somma a catena, identità")
vero(sum(F(1, k * (k + 1)) for k in range(1, 10)) == F(9, 10), "es: somma a catena")
vero([pow(7, k, 10) for k in range(1, 9)] == [7, 9, 3, 1, 7, 9, 3, 1] and 2026 % 4 == 2 and pow(7, 2026, 10) == 9, "es: ultima cifra")
vero(F(1, 10) * 2**10 == F(1024, 10), "es pieghe dieci pieghe")
vero(F(1, 10) * 2**41 < 3844 * 10**8 < F(1, 10) * 2**42, "es pieghe quarantadue pieghe")
vero(2**40 == 1099511627776 and 2**42 == 4398046511104, "es pieghe potenze")

# ---------- Verifica finale ----------
vero(factorint(90) == {2: 1, 3: 2, 5: 1} and gcd(90, 126) == 18 and lcm(90, 126) == 630, "ver 3")
vero(F(7, 12) - F(3, 8) + F(1, 6) == F(3, 8), "ver 4")
vero(F(84, 100) == F(21, 25) and F(36, 99) == F(4, 11) and periodo(4, 11) == ("", "36"), "ver 6")
vero(F(11, 25) == F(44, 100) and periodo(7, 30) == ("2", "3") and F(21, 56) == F(3, 8), "ver 7")
vero(F(3) ** 2 * F(3) ** -5 / F(3) ** -4 == 3 and (-2) ** 4 - 2**4 + F(1, 2) ** -3 == 8, "ver 8")
vero(F(6, 1000) * 5 * 10**8 / (2 * 10**2) == 15000, "ver 9")
vero(F(8 * 15, 12) == 10, "ver 10")
vero(F(13, 10) * F(7, 10) == F(91, 100) and 182 / F(91, 100) == 200, "ver 11")
vero(F(2) ** -3 == F(1, 8), "ver 12")

# ---------- Paragrafi aggiunti ----------
vero(17 - 28 + 83 - 22 == 50 and 10 - (4 - 7) == 13 and 1400 // 100 == 350 // 25 == 14 and (8 - 3) - 2 == 3 and 8 - (3 - 2) == 7, "1.8")
vero(divmod(47, 7) == (6, 5) and divmod(100, 7) == (14, 2) and divmod(-17, 5) == (-4, 3), "1.9")
vero(3478 % 4 == 2 and 4572 % 9 == 0 and 2728 == 11 * 248 and 8 - 2 + 7 - 2 == 11 and 1001 % 11 == 0, "1.10")
vero(all((sum(map(int, str(k))) - k) % 9 == 0 and (sum(int(c) * (-1) ** i for i, c in enumerate(str(k)[::-1])) - k) % 11 == 0
         and (k % 100 - k) % 4 == 0 for k in range(20000)), "1.10 criteri")
vero(isprime(97) and 221 == 13 * 17 and factorint(360) == {2: 3, 3: 2, 5: 1} and divisor_count(360) == 24, "1.11")


def resti(a, b):
    r = []
    while b:
        a, b = b, a % b
        r.append(b)
    return r


vero(resti(48, 18) == [12, 6, 0] and resti(2024, 748) == [528, 220, 88, 44, 0] and gcd(2024, 748) == 44 and lcm(12, 18) == 36, "1.12")
vero(5 * 12 == 60 and 7 * 8 == 56 and F(3, 7) > F(3, 8) and (F(1, 2) + F(2, 3)) / 2 == F(7, 12), "2.6")
vero(24 / F(3, 5) == 40 and F(3, 4) * F(2, 3) == F(1, 2) and 120 * F(2, 3) * F(3, 4) == 60, "2.7")
vero(F(5, 6) / F(3, 4) == F(10, 9) and F(2, 3) / 5 == F(2, 15) and 2 / F(3, 5) == F(10, 3)
     and (F(5, 6) ** 2 / F(5, 6) + F(1, 6)) * F(-3, 2) == F(-3, 2) and F(3, 2) - F(2, 3) == F(5, 6), "2.8")
vero(F(72, 10) / F(15, 100) == 48 and F(33, 100) * 300 == 99 and F(487, 10) * F(213, 10) == F(103731, 100), "3.4-3.5")
vero(F(416 - 41, 900) == F(5, 12) and F(2136 - 21, 990) == F(47, 22) and periodo(3, 22) == ("1", "36"), "3.6")
vero(2**7 * 5**7 == 10**7 and 15**4 // 5**4 == 81 and 4**3 * 8**2 == 2**12 and 2**30 == 8**10 < 9**10 == 3**20, "4.5")
vero(3 * 10**5 + 4 * 10**4 == 34 * 10**4 and round(1.496e8 / 3.844e5) == 389, "4.6")
vero(F(90 * 1000, 3600) == 25, "4.7")
vero(2 * 15 == 3 * 10 and F(2 + 10, 3 + 15) == F(2, 3) and [k * 1200 // 10 for k in (2, 3, 5)] == [240, 360, 600], "5.4")
vero(4 * 25000 == 10**5 and 250**2 == 62500 and F(120, 60 // 30 + 60 // 60) == 40, "5.5")
vero(F(240, 6 * 8 * 10) == F(1, 2) and 360 * 2 // (8 * 6) == 15, "5.6")
vero(F(92, 80) == F(115, 100) and round(1 - 80 / 92, 2) == 0.13, "6.5")
vero(61 / F(122, 100) == 50 and F(22, 100) * 61 == F(1342, 100) and F(3, 10) * F(4, 10) == F(12, 100) and F(20 + 60, 500) == F(16, 100), "6.6")
vero(round(1000 * 1.04**10, 2) == 1480.24 and round(1000 * 1.04**30, 2) == 3243.4 and 1000 * F(22, 10) == 2200, "6.7")
# esercizi nuovi
vero(resti(391, 299) == [92, 23, 0] and F(391, 299) == F(17, 13), "es: Euclide")
vero(F(3, 4) + F(5, 6) - F(1, 3) == F(5, 4) and F(5, 6) / F(10, 9) == F(3, 4) and F(2, 3) / F(4, 3) == F(1, 2), "es: frazioni")
vero({(12 * q + 7) % 4 for q in range(50)} == {3} and 7 % 5 == 2 and 19 % 5 == 4, "es: resto 7")
vero(gcd(72, 108) == 36 and lcm(8, 12) == 24, "es: MCD o mcm")
vero(F(1, 3) + F(1, 4) == F(7, 12) and F(1, 3) + F(1, 4) * F(2, 3) == F(1, 2), "es: due spese")
vero(F(23, 10) * F(41, 10) == F(943, 100) and F(225, 100) * F(405, 100) == F(91125, 10000) and F(235, 100) * F(415, 100) == F(97525, 10000), "es: misure")
vero(round(16 / 9, 2) == 1.78 and F(9, 6) == F(3, 2), "es: pizze")
vero(F(160, 2) == 80 and F(240, 3 + 1) == 60, "es: velocità")
vero(80 * F(5, 1000) * 1000 == 400, "es: pioggia")
vero(F(1) / F(2, 100) == 50, "es: angurie")
vero(all(k * (k + 1) * (k + 2) % 6 == 0 for k in range(-50, 50)), "es: tre consecutivi")
vero(all(F(a, b) < F(a + c, b + d) < F(c, d) for a in range(1, 9) for b in range(1, 9) for c in range(1, 9) for d in range(1, 9) if a * d < b * c), "es: in mezzo")
# verifica, esercizi cambiati
vero((-3) * (-5) - (1 - F((3 - 7) ** 2, 8)) == 16, "ver 1")
vero({((6 * q + 5) % 2, (6 * q + 5) % 3) for q in range(-50, 50)} == {(1, 2)}, "ver 2")
vero(F(3, 8) / F(-9, 10) == F(-5, 12), "ver 4 bis")
vero(108 / 3.6 == 30 and F(6, 10) * 10**4 == 6000, "ver 5")

print(f"Capitolo 0: {fatti} gruppi di risultati controllati, tutti corretti.")
