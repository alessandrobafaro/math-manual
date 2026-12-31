# Guida per chi scrive un capitolo

Si legge insieme a `CLAUDE.md` (lettore, approccio, regole), a `INDICE.md` e alla scheda del capitolo in `sorgenti/PIANO.md`.
Il modello da imitare è il Capitolo 2: `sorgenti/parte-1/cap02/` (testo, `figure.py`, `controllo.py`, `capitolo.json`).

## Che cosa deve venire fuori

Un capitolo che un adulto intelligente, da solo, legge dall'inizio alla fine e capisce. Conosce le notazioni delle superiori, ha imparato le regole a memoria, nessuno gli ha mai detto perché.

- **Ogni regola nasce da qualcosa**: un problema concreto, una figura, un conto con numeri. Poi il ragionamento, poi il riquadro, poi il controllo. La regola non precede mai la sua ragione.
- **Nessun salto.** Ogni passaggio ha il suo motivo scritto. Se una cosa si usa senza dimostrarla, si dice, con il capitolo dove arriva.
- **Niente nozioni elementari, niente incoraggiamenti, niente ripetizioni.** Frasi brevi, italiano semplice, tono asciutto. Un termine tecnico si definisce in grassetto alla prima occorrenza.
- **Le figure mostrano il meccanismo**, e ci sono quando danno un'intuizione che il testo o il conto non danno già. Il lettore ha giudicato inutili: i blocchetti per «pensa un numero», le tessere per i monomi simili, una tabella frase-formula. Ha giudicato utili: prodotti come aree, quadrati e cubi tagliati, schemi. In geometria e nei grafici le figure sono molte. Stessi colori per gli stessi oggetti in tutto il capitolo.
- **Teoria esaustiva, pochi esercizi.** 18-22 esercizi in tre livelli, ognuno su un'idea che nessun altro controlla; 12 nella verifica, nessuno copia di un esercizio. Niente serie di esercizi uguali con numeri diversi.
- Mai «si vede facilmente», «è ovvio», «come è noto», «banalmente», «basta osservare».
- Non copiare testi o esercizi da libri.

Lunghezza: un capitolo da 40-50 ore sta intorno ai 50-65 KB di sorgenti HTML compresi gli esercizi; uno da 20 ore intorno ai 35-40; uno da 60 ore può arrivare a 80. È un'indicazione, non un obiettivo: conta che non manchi niente di ciò che i capitoli dopo useranno.

## I file

In `sorgenti/parte-1/capNN/` (parte-2 per i Capitoli 19-22):

| File | Contenuto |
| --- | --- |
| `01-....html`, `02-....html`, ... | la pagina, a pezzi; l'ultimo prima delle soluzioni contiene errori, esercizi, scheda, verifica |
| `90-soluzioni.html` | le soluzioni della verifica |
| `figure.py` | una funzione per figura, che restituisce l'SVG |
| `controllo.py` | ricalcola TUTTI i risultati numerici e algebrici di teoria, esercizi e verifica, con SymPy; si ferma se qualcosa non torna |
| `capitolo.json` | titoli, pezzi, difficoltà |
| `stile.css` | solo se servono classi in più (facoltativo) |

Non toccare: `strumenti/`, `stile/`, `comune/`, `programma.json`, gli altri capitoli, le pagine generate. Se uno strumento ha un difetto, segnalarlo nel resoconto. Non fare commit.

`capitolo.json`: come quello del Capitolo 2. `uscita` è `capitoli/parte-1` o `capitoli/parte-2`; i nomi dei file sono quelli in `programma.json` (soluzioni: `capNN-soluzioni-verifica.html`). `titolo`: «Capitolo N Nome breve». `cerca`: due o tre frasi che descrivono la pagina. `difficolta`: ogni paragrafo sta in uno dei tre livelli (1 lettura scorrevole, 2 richiede attenzione, 3 richiede carta, penna e una seconda lettura). Da qui e dalla lunghezza si calcola quanto pesa nel progresso del lettore: serve onestà, di solito circa un quarto sono 1 e un quarto sono 3.

## Struttura della pagina

Nell'ordine, con questi `id`: intestazione, `a-cosa-serve`, `prerequisiti`, `indice`, una `<section id="...">` per ogni parte della teoria, `errori`, `esercizi`, `scheda`, `verifica`, `<footer>`. Si copia lo scheletro dal Capitolo 2, comprese le frasi fisse.

- Titoli: `<h2><span class="n">3</span>Titolo</h2>`, `<h3><span class="n">3.2</span>Titolo</h3>`. Numeri e argomenti dei paragrafi sono quelli della scheda in `PIANO.md`: gli altri capitoli li citano. I titoli si possono riscrivere meglio. Si può aggiungere un paragrafo in fondo a una parte.
- La casella «Studiato» e l'àncora di ogni paragrafo le mette il programma: non scriverle.
- Prerequisiti: cinque domande sul perché, con i paragrafi dove stanno le risposte, nell'ordine.
- Riquadri: `<div class="rule-box"><p class="tag">Regola</p>...</div>` per regole, definizioni e teoremi; `<div class="note"><p class="tag">Che cosa resta aperto</p>...</div>` per gli avvisi; `<p class="idea">` per la frase da portarsi via (poche); `<div class="scroll"><table>` per le tabelle; `<ol class="steps">` per le procedure.
- Errori tipici: 6-9, con il formato del Capitolo 2 (Sbagliato, Corretto, «Come accorgersene»).
- Esercizi: i tre titoli `<h3>Livello 1: meccanici</h3>`, `<h3>Livello 2: di ragionamento</h3>`, `<h3>Livello 3: di sfida</h3>`, sempre tutti e tre, senza numero. Numerazione `data-n` continua da 1.
- Verifica: 12 esercizi, 1 punto l'uno, soglia 10 su 12, tempo tra 75 e 100 minuti; almeno due chiedono una spiegazione. Frase finale: «Finita la verifica, correggila con le <a href="{{SOLUZIONI}}">soluzioni</a>, che stanno in una pagina separata.»
- Soluzioni della verifica: per ogni esercizio la soluzione e una riga «Da rivedere: 2.3.» con l'errore più probabile.
- Piede: `<footer>Manuale di Matematica, Capitolo N. I risultati di teoria, esercizi e verifica sono controllati da un programma.</footer>`

Collegamenti: `{{CAP5}}` è l'indirizzo del Capitolo 5, `{{SOLUZIONI}}` quello delle soluzioni. Dentro il testo si cita così: «Capitolo 5, paragrafo 1.3». Nello stesso capitolo: «paragrafo 2.4». Mai citare un paragrafo di un altro capitolo che non sia in `PIANO.md` o, per i Capitoli 0-2, nei loro sorgenti.

## Formule

- `\( ... \)` in linea, `\[ ... \]` su riga propria, mai `$`. Virgola decimale `0{,}37`, migliaia `25\,000`. Minore: `&lt;` (o `\leq`), mai `<` nudo.
- Su telefono una riga sta in circa 35 caratteri visibili: le formule su riga propria più lunghe si spezzano con `\begin{aligned} ... \\ &= ... \end{aligned}`.
- Divisione con i due punti: `a : b`. Per le funzioni `f \colon A \to B`, mai i due punti semplici.
- Parole dentro le formule: `\text{ se }`, senza lettere accentate (MathJax non le mostra): «perché» e «è» restano fuori dalla formula.
- Niente macro nuove, niente pacchetti oltre a quelli base di MathJax 3 (tex-svg: amsmath e amssymb ci sono).

Notazioni comuni a tutto il manuale:

- \(\mathbb{N}\) contiene 0. Intervalli \([a, b)\), con la tonda per l'estremo escluso. Complementare \(\overline{A}\), differenza \(A \setminus B\), insieme vuoto \(\varnothing\).
- \(\sin, \cos, \tan, \arcsin, \arccos, \arctan\); alla prima occorrenza si avverte che molti libri italiani scrivono sen e tg. Angoli in gradi fino al Capitolo 12, paragrafo 1.2; poi radianti, salvo nei triangoli.
- \(\ln\) è il logaritmo in base \(e\); gli altri con la base scritta, \(\log_{10}\), \(\log_a\).
- Punti con la maiuscola, \(AB\) è il segmento e anche la sua lunghezza, \(\widehat{ABC}\) l'angolo, vettori \(\vec{v}\), \(\overrightarrow{AB}\).
- Derivata \(f'(x)\), con cenno a \(\frac{df}{dx}\). Coefficiente binomiale \(\binom{n}{k}\).
- Fine di una dimostrazione: nessun simbolo, una frase che chiude. Dalla Parte II il quadratino \(\square\).

## Figure

`figure.py` importa da `disegno.py` (`from disegno import ...`; vedi Capitolo 2 per l'intestazione). Ci sono: `svg, rect, line, circle, text, path, punta, arco, freccia, frazione, graffa_o, graffa_v, poligono, arco_angolo, angolo_retto`, la linea dei numeri `Asse` e il piano cartesiano `Piano` (griglia, assi, curva, parametrica, retta, poligono, area, punto, vuoto, guide, scritta). Leggere le docstring.

- Sempre in scala e calcolate dai numeri veri. Se una figura non è in scala, la didascalia lo dice.
- Colori solo tramite le classi del foglio di stile (`f0`-`f4` riempimenti, `curve`, `curve2`, `curve3`, `curve4`, `t1`-`t4` scritte colorate, `pt`, `pt1`, `pt3`, `pt4`, `guide`, `gridline`, `tratt`...), così funzionano nel tema scuro. Mai colori fissi.
- Larghezza del disegno tra 300 e 460 unità: viene mostrato largo al massimo 28rem (448 pixel); `<figure class="wide">` arriva a 36rem, `<figure class="narrow">` a 20rem. Le scritte sono di 13 pixel, `small` 11: niente scritte sovrapposte o fuori dal disegno.
- Gli `id` delle punte di freccia (`mid`) devono essere diversi in ogni figura della pagina.
- L'etichetta `aria-label` descrive la figura a chi non la vede, in una frase.
- Nelle scritte SVG niente LaTeX: esponenti con ² ³ ⁴ o `<tspan>`; il segno meno è «−».

## Controllo prima di consegnare

```
python3 sorgenti/parte-1/capNN/controllo.py
python3 strumenti/costruisci.py sorgenti/parte-1/capNN
node strumenti/guarda.js capitoli/parte-1/capNN-....html /tmp/capNN/a
```

L'ultimo comando (che vuole MathJax 3 in locale: `npm install mathjax@3` fuori dalla repo, e la variabile `MATHJAX` con il percorso di `es5/tex-svg.js`) dà un resoconto (formule in errore, elementi che sbordano, scritte che si toccano) e le immagini della pagina, da guardare una per una. Vale anche per la pagina delle soluzioni. Devono risultare: zero formule in errore, larghezza 375 sul telefono, nessuna àncora rotta, nessuna scritta fuori posto. Le formule larghe che scorrono dentro sé stesse si accorciano quando si può.

Poi una rilettura intera del testo, come se si fosse il lettore, cercando: passaggi senza motivo, parole usate prima di essere definite, regole senza origine, numeri diversi tra testo, figura e controllo, risposte alle cinque domande iniziali che non sono dove si dice.
