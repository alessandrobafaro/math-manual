"""Figure del Capitolo 3. Ogni funzione restituisce un <svg>; nel testo si richiama con <!--FIG:nome-->.

Una frazione è la base di un rettangolo di cui si conoscono area (numeratore) e altezza (denominatore).
Colori fissi: pezzi con la x e prima frazione blu f1, termini noti e resto verde f4, seconda frazione giallo f2,
valori esclusi rosso (hole, t3, curve3).
"""
from disegno import Piano, freccia, graffa_o, graffa_v, line, n, punta, rect, svg, text


def fattore_comune(a=3, b=8, u=11):
    """AK/BK: due rettangoli con la stessa altezza K. Le basi sono a e b, l'altezza scende a zero."""
    p, x0, y0 = [], 24, 88
    for k, nome in ((4, "K = 4"), (1.5, "K = 1,5"), (0, "K = 0")):
        xb = x0 + a * u + 8
        if k:
            p += [rect(x0, y0 - k * u, a * u, k * u, "f1"), rect(xb, y0 - k * u, b * u, k * u, "f2")]
            s = [n(float(z * k)) for z in (a, b)]
            dy = 5 if k > 2 else 4
            p += [text(x0 + a * u / 2, y0 - k * u / 2 + dy, s[0], "t1"), text(xb + b * u / 2, y0 - k * u / 2 + dy, s[1], "t2")]
        else:
            p += [line(x0, y0, x0 + a * u, y0, "curve3"), line(xb, y0, xb + b * u, y0, "curve3"),
                  text(x0 + a * u / 2, y0 - 8, "0", "t3"), text(xb + b * u / 2, y0 - 8, "0", "t3")]
        p += [text(x0 + a * u / 2, y0 + 17, "3"), text(xb + b * u / 2, y0 + 17, "8"), text(x0 + (a + b) * u / 2 + 4, 22, nome, "t3" if not k else "")]
        x0 = xb + b * u + 17
    return svg(x0 + 2, 118, p, "Tre coppie di rettangoli con basi 3 e 8 e la stessa altezza K, uguale a 4, poi 1,5, poi 0. "
                               "Il rapporto tra le aree è sempre 3 a 8, finché K non è zero.")


def tre_righe(u=25, x=3.6):
    """3x+3 e x+3 ricomposti in un rettangolo di altezza 3: basi x+1 e x/3+1."""
    p, L = [punta("tr-1")], x * u
    for y0, tutti in ((34, True), (182, False)):
        x0, xq, xr = 16, 16 + L + 10, 262
        p.append(text(x0 + (L + 10 + u) / 2, y0 - 12, "3x + 3" if tutti else "x + 3"))
        for r in range(3):
            y = y0 + r * (u + 4)
            if tutti or r == 1:
                p += [rect(x0, y, L, u, "f1"), text(x0 + L / 2, y + 17, "x", "t1")]
            if r == 1 and not tutti:
                p += [line(x0 + L * i / 3, y - 5, x0 + L * i / 3, y + u + 5, "guide") for i in (1, 2)]
            p += [rect(xq, y, u, u, "f4"), text(xq + u / 2, y + 17, "1", "t4")]
        p.append(freccia(xq + u + 14, y0 + 1.5 * u + 4, xr - 42, y0 + 1.5 * u + 4, "tr-1"))
        base = L if tutti else L / 3
        for r in range(3):
            y = y0 + 4 + r * u
            p += [rect(xr, y, base, u, "f1"), rect(xr + base, y, u, u, "f4"), text(xr + base / 2, y + 17, "x" if tutti else "x/3", "t1"), text(xr + base + u / 2, y + 17, "1", "t4")]
        yb = y0 + 4 + 3 * u
        p += [text(xr - 13, y0 + 4 + 1.5 * u + 5, "3"), graffa_v(xr - 4, y0 + 4, yb, -4), graffa_o(xr, xr + base + u, yb + 5),
              text(xr + (base + u) / 2, yb + 27, "x + 1" if tutti else "x/3 + 1", "big")]
    return svg(394, 298, p, "Sopra: tre barre lunghe x e tre quadratini formano un rettangolo di altezza 3 e base x+1. "
                            "Sotto: una sola barra lunga x va tagliata in tre, e con i tre quadratini forma un rettangolo di altezza 3 e base x/3+1.")


def buco():
    P = Piano(-4, 6, -1, 9, u=29, uy=22, margine=24)
    p = [P.griglia(), P.assi(tacche_x=(-3, 3), tacche_y=(3, 6), mid="bu"), P.retta(3, 0, 3, 6, "guide"), P.retta(0, 6, 3, 6, "guide"),
         P.curva(lambda x: x + 3), P.vuoto(3, 6, "var(--f3-line)"), P.scritta(3, 6, "non esiste", "t3", "start", dx=10, dy=15)]
    return svg(P.w, P.h, p, "Grafico di (x² − 9)/(x − 3): la retta y = x + 3 con un pallino vuoto nel punto (3, 6).")


def caselle(a=5, b=3, L=135):
    """1/a e 1/b nello stesso quadrato di area 1 tagliato in ab caselle."""
    p, y0, cw, rh = [], 34, L / a, L / b
    for k, x0 in enumerate((40, 252)):
        p.append(rect(x0, y0, L, L, "f0"))
        for i in range(a):
            for j in range(b):
                if (k == 0 and i == 0) or (k == 1 and j == 0):
                    p.append(rect(x0 + i * cw, y0 + j * rh, cw, rh, "f1" if k == 0 else "f2"))
        p += [line(x0 + i * cw, y0, x0 + i * cw, y0 + L, "cells") for i in range(1, a)] + [line(x0, y0 + j * rh, x0 + L, y0 + j * rh, "cells") for j in range(1, b)]
        p += [graffa_o(x0, x0 + L, y0 - 5, -5), text(x0 + L / 2, y0 - 16, "a colonne"), graffa_v(x0 - 5, y0, y0 + L, -5),
              f'<text transform="translate({x0 - 17} {y0 + L / 2}) rotate(-90)" text-anchor="middle">b righe</text>']
    p += [text(40 + L / 2, y0 + L + 22, "1/a: b caselle su ab", "t1"), text(252 + L / 2, y0 + L + 22, "1/b: a caselle su ab", "t2")]
    return svg(402, 202, p, "Due quadrati di area 1 tagliati in 5 colonne e 3 righe. Nel primo è colorata una colonna, 3 caselle; nel secondo una riga, 5 caselle.")


def parte_intera(x=4, u=27):
    """x²+1 = (x−1)(x+1) + 2 per x = 4: rettangolo di altezza x−1; il resto si spalma su tutta l'altezza."""
    h, q = x - 1, x + 1
    y0, p = 46, [punta("pi-1")]
    x0 = 34
    p += [rect(x0, y0, q * u, h * u, "f1"), text(x0 + q * u / 2, y0 + h * u / 2 + 5, "(x + 1)(x − 1)", "t1"), text(x0 + q * u / 2, y0 - 9, "x + 1")]
    xq = x0 + q * u + 10
    for j in range(2):
        p += [rect(xq, y0 + j * (u + 4), u, u, "f4"), text(xq + u / 2, y0 + j * (u + 4) + 18, "1", "t4")]
    p += [graffa_v(x0 - 4, y0, y0 + h * u, -4), f'<text transform="translate({x0 - 15} {y0 + h * u / 2}) rotate(-90)" text-anchor="middle">x − 1</text>']
    p.append(text((x0 + xq + u) / 2, y0 + h * u + 24, "x² + 1"))
    p.append(freccia(xq + u + 8, y0 + h * u / 2, xq + u + 38, y0 + h * u / 2, "pi-1"))
    x1 = xq + u + 66
    s = 2 * u / h
    p += [rect(x1, y0, q * u, h * u, "f1"), rect(x1 + q * u, y0, s, h * u, "f4"), text(x1 + q * u / 2, y0 + h * u / 2 + 5, "(x + 1)(x − 1)", "t1"),
          text(x1 + q * u + s / 2, y0 + h * u / 2 + 5, "2", "t4"), text(x1 + q * u / 2, y0 - 9, "x + 1")]
    xf = x1 + q * u + s / 2
    p += [text(xf - 1, y0 - 26, "2", "t4"), line(xf - 16, y0 - 22, xf + 14, y0 - 22, "fracbar"), text(xf - 1, y0 - 9, "x − 1", "t4")]
    p += [graffa_v(x1 - 4, y0, y0 + h * u, -4), f'<text transform="translate({x1 - 15} {y0 + h * u / 2}) rotate(-90)" text-anchor="middle">x − 1</text>']
    p += [graffa_o(x1, x1 + q * u + s, y0 + h * u + 5), text(x1 + (q * u + s) / 2, y0 + h * u + 27, "base della frazione")]
    return svg(round(x1 + q * u + s + 14), y0 + h * u + 38, p, "A sinistra x² + 1 come rettangolo di lati x + 1 e x − 1 più due quadratini. "
               "A destra i due quadratini diventano una striscia alta x − 1 e larga 2 fratto x − 1, accostata al rettangolo.")


def vicino_lontano():
    P = Piano(-6, 8, -9, 13, u=25, uy=15, margine=24)
    f = lambda x: (x * x + 1) / (x - 1)
    p = [P.griglia(2, 4), P.assi(tacche_x=(-4, 4, 6), tacche_y=(-8, -4, 8, 12), mid="vl"),
         P.retta(-6, -5, 8, 9, "curve4 tratt"), P.retta(1, -9, 1, 13, "curve3 tratt"),
         P.curva(f, -6, 0.999, passi=700), P.curva(f, 1.001, 8, passi=700),
         P.scritta(1, 12, "x = 1", "t3", "start", dx=26, dy=0), P.scritta(7, 6.2, "y = x + 1", "t4", "middle", dx=-4, dy=8)]
    return svg(P.w, P.h, p, "Grafico di (x² + 1)/(x − 1): due rami. Vicino a x = 1 il ramo destro sale e quello sinistro scende senza fermarsi; "
                            "lontano i due rami si accostano alla retta y = x + 1.")


def media(v=30, w=60, d=60):
    """Velocità media: base = tempo, altezza = velocità, area = spazio."""
    t1, t2, m = d / v, d / w, 2 * v * w / (v + w)
    ut, uv, x0, y0 = 88, 2.3, 74, 158
    xa, xb = x0 + t1 * ut, x0 + (t1 + t2) * ut
    p = [rect(x0, y0 - v * uv, t1 * ut, v * uv, "f1"), rect(xa, y0 - w * uv, t2 * ut, w * uv, "f2"),
         line(x0 - 8, y0, xb + 14, y0, "axis"),
         line(x0, y0 - m * uv, xb + 10, y0 - m * uv, "segno tratt"),
         text((x0 + xa) / 2, y0 - v * uv / 2 + 5, "andata: 60 km", "t1"), text((xa + xb) / 2, y0 - w * uv / 2 + 24, "ritorno:", "t2"), text((xa + xb) / 2, y0 - w * uv / 2 + 40, "60 km", "t2"),
         text(x0 - 8, y0 - v * uv + 9, "30 km/h", "small", "end"), text(xb + 8, y0 - w * uv + 9, "60 km/h", "small", "start"), text(xb + 14, y0 - m * uv + 4, "media 40", "", "start"),
         text((x0 + xa) / 2, y0 + 18, "2 ore"), text((xa + xb) / 2, y0 + 18, "1 ora")]
    return svg(414, 186, p, "Due rettangoli della stessa area: base 2 ore e altezza 30, base 1 ora e altezza 60. La linea tratteggiata a 40 è l'altezza media.")
