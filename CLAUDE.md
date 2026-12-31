# Manuale di Matematica: da zero alla laurea

Istruzioni di progetto per Claude Code. Il piano completo è in `INDICE.md`: leggilo prima di scrivere qualsiasi capitolo.

## Il progetto

Un manuale in italiano che porta un lettore al livello di una laurea triennale in Matematica (classe L-35), partendo dal programma delle superiori. Cinque parti, circa 4.770 ore di studio stimate.

## Il lettore

- È un adulto che ha fatto le superiori. Conosce le nozioni e le notazioni elementari (area del rettangolo, che cosa significa x², che cos'è una frazione). Non vanno rispiegate.
- Le regole le ha imparate a memoria, senza che nessuno ne spiegasse il significato. Il suo esempio: la formula `(-b ± √(b² - 4ac)) / 2a`, studiata come «formuletta» e mai capita. Il manuale deve dare il perché.
- Studia da solo, in italiano.
- Vuole capire, non solo saper calcolare.

## Approccio didattico

Due indicazioni del lettore, entrambe del 26 novembre 2026, da tenere insieme.

1. Richiesta iniziale: il manuale deve essere «molto graduale»; ogni concetto «non deve dare nulla per scontato» e deve avere «spiegazioni con intuizioni grafiche»; tutto va spiegato «in maniera dettagliata e graduale».
2. Riscontro sulla pagina di prova: «il passo è un po' troppo lento: non c'è bisogno che mi dici qual è l'area di un rettangolo o cosa significa X al quadrato».

Come Claude le concilia (interpretazione, da correggere se il lettore dice altro): «graduale» riguarda i **ragionamenti**, non il **vocabolario**. Nessun salto logico in una derivazione, nessuna formula senza origine; ma niente definizioni di cose elementari, niente rassicurazioni, niente ripetizioni dello stesso passo in tre modi. Il tono è quello che si usa con un adulto intelligente che non ha mai avuto le spiegazioni.

Regole operative:

1. **Nessuna formula senza origine.** Una regola si costruisce prima di enunciarla. Se è una convenzione (ordine delle operazioni) o una scelta (esponente zero), lo si dice e si spiega perché è stata scelta così.
2. **Una figura per ogni idea non ovvia.** La figura mostra il meccanismo: aree, linea dei numeri, pezzi che si spostano, cicli, scale. Non è decorazione. Se non è in scala, va detto. Va messa solo se dà un'intuizione che il testo o il calcolo non danno già: il lettore (31 dicembre 2026) ha giudicato «non necessarie» nel Capitolo 2 le figure del «pensa un numero» (1.1) e dei monomi simili (2.2) e la tabella frase-formula (1.4), e «utili per avere un'intuizione grafica» quelle dalla parte 3 in poi, cioè prodotti come aree, quadrati e cubi tagliati, schemi di divisione.
3. **Nessun salto nelle derivazioni.** Ogni passaggio di un ragionamento va scritto, con il suo motivo. I passaggi di puro calcolo che il lettore sa fare (sommare due frazioni, una volta spiegato) non vanno scomposti.
4. **Non spiegare ciò che il lettore sa già.** Nozioni e notazioni delle superiori si usano senza definirle. Nel dubbio, una riga di richiamo, non un paragrafo.
5. **Percorso tipo di un concetto:** domanda o problema concreto → figura → ragionamento → regola in un riquadro → controllo. Un secondo esempio solo se aggiunge qualcosa (un caso scomodo, un'eccezione).
6. **Onestà sui buchi.** Se una cosa si usa senza dimostrarla, o se un argomento è lecito ma il motivo preciso arriva più avanti, lo si scrive, con il rimando al capitolo.
7. **Colori e nomi costanti** nelle figure di uno stesso capitolo.
8. Non scrivere mai «si vede facilmente», «è ovvio», «come è noto».

9. **Pochi esercizi, tutti diversi.** Indicazione del lettore del 31 dicembre 2026: «non voglio che gli esercizi siano necessariamente tanti, voglio piuttosto che quelli che metti siano fondamentalmente differenziati tra loro e verifichino la comprensione di concetti diversi». Ogni esercizio controlla un concetto che nessun altro controlla. Per aggiungerne uno se ne toglie un altro, oppure si dice quale concetto scoperto copre. L'esaustività sta nella teoria, non nel numero di esercizi. Vale anche per la verifica.
10. **Capitoli esaustivi.** Richiesta del lettore del 31 dicembre 2026 («assicurati che siano ben esaustivi»): prima di chiudere un capitolo, confrontare l'elenco dei paragrafi con tutto ciò che i capitoli successivi useranno.

Modelli di riferimento per il passo: il Capitolo 0 (`capitoli/parte-1/cap00-aritmetica-di-base.html`) e la pagina di prova `prove/formula-secondo-grado.html`, già riviste dopo il riscontro del lettore, e il Capitolo 1 (`capitoli/parte-1/cap01-insiemi-e-logica.html`), il cui passo il lettore ha approvato («va bene»).

## Stato al 31 dicembre 2026

- Indice generale completo (`INDICE.md`).
- Formato deciso dal lettore: pagine HTML.
- **Capitolo 0 pronto**, ampliato il 31 dicembre: teoria in 6 parti, 27 esercizi, verifica da 12.
- **Capitolo 1 pronto**, ampliato lo stesso giorno: teoria in 5 parti (la quinta è «Prime dimostrazioni»), 22 esercizi, verifica da 12.
- **Capitolo 2 pronto** (Calcolo letterale): teoria in 6 parti, 21 esercizi, verifica da 12.
- **Versione inglese** dei Capitoli 0, 1 e 2 pronta (31 dicembre 2026).
- Prossimo lavoro, solo quando il lettore lo chiede: Capitolo 3, Frazioni algebriche. Il Capitolo 6 deve dimostrare perché un trinomio a coefficienti interi si scompone con coefficienti razionali solo se esistono i due numeri interi con somma b e prodotto ac (promesso nel Capitolo 2, paragrafo 6.5).

## Organizzazione dei file

```
INDICE.md                      piano generale, da aggiornare quando cambia
INDEX.md, INSTRUCTIONS.md      indice e istruzioni in inglese
stile/manuale.css              stile comune a tutte le pagine
strumenti/costruisci.py        assembla le pagine di un capitolo dai sorgenti
strumenti/traduci.py           prepara e applica la traduzione inglese
strumenti/disegno.py           mattoni per le figure SVG (linea dei numeri, barre, frecce)
sorgenti/parte-1/capNN/        sorgenti del capitolo (nel cap01 il testo sta in tre file)
    capitolo.json              titoli, file di uscita, ordine dei pezzi, collegamenti
    00-apertura.html ...       pezzi di testo, uno per sezione
    figure.py                  una funzione per figura; nel testo: <!--FIG:nome-->
    controllo.py               controllo di tutti i risultati numerici
capitoli/parte-1/              pagine pronte (non modificarle a mano: si rigenerano)
    cap00-aritmetica-di-base.html
    cap00-soluzioni-verifica.html
    cap01-insiemi-e-logica.html
    cap01-soluzioni-verifica.html
    cap02-calcolo-letterale.html
    cap02-soluzioni-verifica.html
sorgenti/en/part-1/chNN.txt    traduzione inglese di un capitolo
chapters/part-1/               pagine inglesi pronte (si rigenerano)
prove/formula-secondo-grado.html   pagina di prova, scritta a mano
```

Flusso di lavoro per un capitolo:

```
python3 sorgenti/parte-1/capNN/controllo.py        # i numeri sono giusti?
python3 strumenti/costruisci.py sorgenti/parte-1/capNN
```

I collegamenti tra le pagine sono relativi (voce `collegamenti` di `capitolo.json`). Per gli artifact servono invece indirizzi completi: si tengono in `indirizzi.json` (nome del file: indirizzo) e si costruisce con `python3 strumenti/costruisci.py CARTELLA --indirizzi indirizzi.json web`. Prima si crea la pagina delle soluzioni, poi il capitolo. `indirizzi.json` e `web/` non vanno nella repo pubblica.

`costruisci.py` spezza da solo, dopo gli «=», le formule lunghe dentro il testo, per non farle uscire dallo schermo del telefono. Quelle su riga propria vanno divise a mano con `aligned` (circa 35 caratteri per riga).

Nelle formule non mettere lettere accentate dentro `\text{...}`: MathJax può non mostrarle. I numeri dei paragrafi non si cambiano una volta usati, perché le soluzioni li citano: i paragrafi nuovi vanno in fondo alla parte.

Formato delle pagine: un file HTML unico, con lo stile dentro, formule in LaTeX rese da MathJax (`\( ... \)` in linea, `\[ ... \]` su riga propria; virgola decimale scritta `0{,}37`) e figure SVG generate da Python. Tema chiaro e scuro, leggibile su telefono. La verifica finale sta in fondo al capitolo; le sue soluzioni in una pagina separata.

## Versione inglese

Richiesta del lettore del 31 dicembre 2026: i capitoli esistono anche in inglese. L'italiano è l'originale; l'inglese si genera dai sorgenti italiani più un file di traduzione, quindi formule, numeri e figure sono gli stessi.

```
python3 strumenti/traduci.py estrai cap03                                         # testo da tradurre, un'unità per riga
python3 strumenti/traduci.py applica cap03 sorgenti/en/part-1/ch03.txt            # scrive sorgenti/en/part-1/ch03/
python3 strumenti/costruisci.py sorgenti/en/part-1/ch03                           # scrive chapters/part-1/
```

Il file `chNN.txt` ha una riga per unità: numero, tabulazione, testo inglese, con `$1$`, `$2$` al posto delle formule. Il programma si ferma se manca un'unità o una formula. I pezzi HTML in `sorgenti/en/part-1/chNN/` sono generati: si modifica solo il `.txt` (e `capitolo.json`, scritto a mano). Quando cambia un capitolo italiano la numerazione delle unità può spostarsi: rifare `estrai` e riallineare.

Scelte di traduzione: punto decimale, virgola per le migliaia, segno ÷ per la divisione, ortografia americana, T/F nelle tavole di verità. Regola di Ruffini = synthetic division; teorema di Ruffini = factor theorem; triangolo di Tartaglia = Pascal's triangle.

## Struttura obbligatoria di ogni capitolo

1. **A cosa serve** — mezza pagina: il problema che il capitolo risolve e dove verrà usato dopo.
2. **Prerequisiti** — capitoli da aver superato, con 5 domande di controllo rapido. Le domande chiedono il perché, non la regola; chi sa rispondere a tutte può andare direttamente alla verifica.
3. **Teoria** — ogni concetto segue il percorso tipo della sezione "Approccio didattico". Dalla Parte II in poi, ogni teorema ha la sua dimostrazione, preceduta dall'idea in parole e, dove possibile, in figura.
4. **Errori tipici** — l'esempio sbagliato, quello corretto, e come accorgersi dell'errore da soli.
5. **Esercizi** — tre livelli (meccanici, di ragionamento, di sfida), tutti con soluzione completa.
6. **Scheda di sintesi** — formule e risultati, ciascuno con una riga che ricorda da dove viene e il paragrafo.
7. **Verifica finale** — 10–15 esercizi, soluzioni in pagina separata con il paragrafo da rivedere per ogni esercizio. Almeno un esercizio chiede una spiegazione, non un calcolo.

Soglia per passare oltre: 80% della verifica. Dalla Parte III la verifica ha due metà (calcolo e dimostrazioni) e la soglia vale per ciascuna.

## Regole di scrittura

- Italiano semplice. Frasi brevi. Ogni termine tecnico nuovo va definito alla prima occorrenza.
- Prima l'esempio concreto, poi la regola generale.
- Non copiare testo o esercizi da libri, nemmeno da quelli con licenza aperta senza rispettarne la licenza e citarli.
- Un capitolo alla volta, nell'ordine di `INDICE.md`. Non iniziare il successivo senza che il lettore lo chieda.

## Controllo di correttezza

- Ogni risultato numerico e ogni soluzione di esercizio va verificato eseguendo il calcolo (Python, SymPy) prima di scriverlo. I controlli restano nel file `controllo.py` del capitolo.
- Le figure in scala e i grafici vanno generati dai numeri veri, non disegnati a occhio.
- Prima di pubblicare, la pagina va guardata a schermo a larghezza computer e telefono (Playwright è già installato; MathJax va servito da una copia locale perché il browser di prova non raggiunge la rete).
- Le dimostrazioni vanno rilette cercando il passaggio non giustificato.
- Dove resta un dubbio, scrivilo al lettore invece di nasconderlo.

## Fonti

Il testo si scrive dalla matematica standard, non da un libro specifico. Testi aperti utili per confronto ed esercizi in più sono elencati in `INDICE.md`, sezione "Testi aperti e gratuiti", con l'indicazione di quali licenze sono state verificate e quali no.
