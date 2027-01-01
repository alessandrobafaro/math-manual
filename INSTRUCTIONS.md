# Mathematics Manual: instructions for writing the chapters

Translation of `CLAUDE.md` (Italian), the file that Claude Code actually reads. The Italian version is the reference. The full plan is in `INDICE.md` / `INDEX.md`: read it before writing any chapter.

## The project

A manual in Italian that takes a reader to the level of an Italian three-year degree in Mathematics (class L-35), starting from the high school program. Five parts, about 4,770 estimated hours of study.

## The reader

- An adult who finished high school. Knows elementary notions and notation (area of a rectangle, what x² means, what a fraction is). These are not to be explained again.
- Learned the rules by heart, without anyone explaining their meaning. The reader's own example: the formula `(-b ± √(b² - 4ac)) / 2a`, studied as a "little formula" and never understood. The manual must give the reason.
- Studies alone, in Italian.
- Wants to understand, not only to be able to calculate.

## Teaching approach

Two indications from the reader, both of 26 November 2026, to be held together. The quotes are translated.

1. Initial request: the manual must be "very gradual"; every concept "must not take anything for granted" and must have "explanations with graphic intuitions"; everything is to be explained "in a detailed and gradual way".
2. Feedback on the trial page: "the pace is a bit too slow: there is no need to tell me what the area of a rectangle is or what X squared means".

How Claude reconciles them (an interpretation, to be corrected if the reader says otherwise): "gradual" is about the **reasoning**, not the **vocabulary**. No logical jump in a derivation, no formula without an origin; but no definitions of elementary things, no reassurance, no repeating the same step in three ways. The tone is the one used with an intelligent adult who was never given the explanations.

Working rules:

1. **No formula without an origin.** A rule is built before it is stated. If it is a convention (order of operations) or a choice (zero exponent), say so and explain why it was chosen that way.
2. **One figure for every idea that is not obvious.** The figure shows the mechanism: areas, number line, pieces that move, cycles, staircases. It is not decoration. If it is not to scale, say so. Include it only if it gives an intuition that the text or the calculation does not already give: in Chapter 2 the reader (31 December 2026) judged "not necessary" the figures for "think of a number" (1.1) and like terms (2.2) and the phrase-formula table (1.4), and "useful for a graphic intuition" those from part 3 on, that is, products as areas, squares and cubes cut into pieces, division schemes.
3. **No jumps in derivations.** Every step of an argument is written, with its reason. Steps of pure calculation that the reader can do (adding two fractions, once explained) are not broken down.
4. **Do not explain what the reader already knows.** High school notions and notation are used without defining them. When in doubt, one line of reminder, not a paragraph.
5. **Standard path of a concept:** concrete question or problem → figure → reasoning → rule in a box → check. A second example only if it adds something (an awkward case, an exception).
6. **Honesty about gaps.** If something is used without proof, or if an argument is legitimate but the precise reason comes later, write it, with a pointer to the chapter.
7. **Constant colors and names** in the figures of the same chapter.
8. Never write "it is easily seen", "it is obvious", "as is well known".
9. **Few exercises, all different.** Indication from the reader, 31 December 2026: "I don't want the exercises to be necessarily many, I would rather the ones you include be fundamentally different from each other and check the understanding of different concepts". Every exercise checks a concept that no other exercise checks. To add one, remove another, or say which uncovered concept it covers. Exhaustiveness belongs to the theory, not to the number of exercises. This applies to the test too.
10. **Exhaustive chapters.** Request from the reader, 31 December 2026 ("make sure they are really exhaustive"): before closing a chapter, compare the list of its sections with everything the following chapters will use.

Reference models for the pace: Chapter 0, the trial page `prove/formula-secondo-grado.html`, both already revised after the reader's feedback, and Chapter 1, whose pace the reader approved.

## Status on 31 December 2026

- General index complete.
- Format chosen by the reader: HTML pages.
- **Chapter 0 ready**: theory in 6 parts, 27 exercises, test of 12.
- **Chapter 1 ready**: theory in 5 parts (the fifth is "First proofs"), 22 exercises, test of 12.
- **Chapter 2 ready** (Algebraic expressions): theory in 6 parts, 21 exercises, test of 12.
- **English version** of Chapters 0, 1 and 2 ready.
- Next, only when the reader asks: Chapter 3, Algebraic fractions. Chapter 6 must prove why a trinomial with integer coefficients factors with rational coefficients only if the two integers with sum b and product ac exist (promised in Chapter 2, section 6.5).

## How the files are organized

File and folder names of the tools and sources are in Italian.

```
INDICE.md, CLAUDE.md           index and instructions in Italian (reference)
INDEX.md, INSTRUCTIONS.md      the same in English
index.html, index-en.html      program page: progress and links to the chapters (generated)
programma.json                 parts, chapters and modules, with hours and file names; "pronto": true when a chapter is finished
comune/progressi.js            "Studied" marks, percentages, saving
comune/programma.js            progress data (generated)
stile/manuale.css              style shared by all pages
strumenti/costruisci.py        builds the pages from the sources ("tutto" rebuilds the whole manual)
strumenti/pagina_programma.py  writes the program page, the progress data and the lists in README and indexes
strumenti/disegno.py           building blocks for the SVG figures
strumenti/guarda.js            checks a page (formulas, width, figure labels) and takes pictures of it
strumenti/rimandi.py           checks that every section referred to exists
strumenti/traduci.py           prepares and applies the English translation
sorgenti/GUIDA.md              how to write a chapter: format, notation, figures, checks (in Italian)
sorgenti/PIANO.md              sections of Chapters 3-22 (in Italian)
sorgenti/parte-X/capNN/        sources of a chapter: capitolo.json, pieces of text, figure.py, controllo.py
sorgenti/en/part-X/chNN.txt    English translation of a chapter
capitoli/, chapters/           finished pages (generated, do not edit by hand)
prove/formula-secondo-grado.html   trial page, written by hand, in Italian
```

Workflow for a chapter:

```
python3 sorgenti/parte-1/capNN/controllo.py        # are the numbers right?
python3 strumenti/rimandi.py capNN                 # do the sections referred to exist?
python3 strumenti/costruisci.py sorgenti/parte-1/capNN
node strumenti/guarda.js capitoli/parte-1/capNN-....html FOLDER/prefix
python3 strumenti/pagina_programma.py              # after setting "pronto": true in programma.json
```

Links between pages are relative: in the sources `{{CAP5}}` is the address of Chapter 5, `{{SOLUZIONI}}` that of the chapter's test solutions.

## Progress

Requested by the reader on 31 December 2026: to mark the sections studied and see where they are, in the chapter and in the program, counting not only the number of sections but also their complexity and length.

- What can be marked: every numbered section, the common mistakes, the three levels of exercises, the test. `costruisci.py` adds the box.
- The weight of a section is an estimate in minutes: words, formulas and figures, multiplied by its difficulty (1, 1.5 or 2.1 for levels 1, 2, 3, set in `capitolo.json`). Exercises count 4, 8 or 14 minutes each depending on the level, test exercises 6.
- In the program each chapter counts for its hours in `programma.json`.
- The marks are kept in the browser (`localStorage`). A code to copy takes them to another copy of the manual. The identifiers (`c05-2-1`) never change, so sections are never renumbered.

`costruisci.py` breaks long inline formulas after the "=" signs, so that they do not run off a phone screen. Displayed formulas must be split by hand with `aligned` (about 35 characters per line).

Do not put accented letters inside `\text{...}` in formulas: MathJax may not show them. Section numbers never change once used, because the solutions refer to them: new sections go at the end of a part.

Page format: a single HTML file, with the style inside, LaTeX formulas rendered by MathJax (`\( ... \)` inline, `\[ ... \]` displayed; in the Italian sources the decimal comma is written `0{,}37`) and SVG figures generated by Python. Light and dark theme, readable on a phone. The final test is at the end of the chapter; its solutions are on a separate page.

## English version

Request from the reader, 31 December 2026: the chapters exist in English too. Italian is the original; English is generated from the Italian sources plus a translation file, so formulas, numbers and figures are the same.

```
python3 strumenti/traduci.py estrai cap03                                         # text to translate, one unit per line
python3 strumenti/traduci.py applica cap03 sorgenti/en/part-1/ch03.txt            # writes sorgenti/en/part-1/ch03/
python3 strumenti/costruisci.py sorgenti/en/part-1/ch03                           # writes chapters/part-1/
```

The file `chNN.txt` has one line per unit: number, tab, English text, with `$1$`, `$2$` in place of the formulas. The program stops if a unit or a formula is missing. The HTML pieces in `sorgenti/en/part-1/chNN/` are generated: only the `.txt` is edited (and `capitolo.json`, written by hand). When an Italian chapter changes, the numbering of the units may shift: run `estrai` again and realign.

Translation choices: decimal point, comma for thousands, ÷ for division, American spelling, T/F in truth tables. Regola di Ruffini = synthetic division; teorema di Ruffini = factor theorem; triangolo di Tartaglia = Pascal's triangle.

## Required structure of every chapter

1. **What it is for**: half a page, the problem the chapter solves and where it will be used later.
2. **Prerequisites**: chapters to have passed, with 5 quick check questions. The questions ask for the reason, not the rule; whoever can answer them all can go straight to the test.
3. **Theory**: every concept follows the standard path of the section "Teaching approach". From Part II on, every theorem has its proof, preceded by the idea in words and, where possible, in a figure.
4. **Common mistakes**: the wrong example, the right one, and how to notice the mistake by yourself.
5. **Exercises**: three levels (mechanical, reasoning, challenge), all with a complete solution.
6. **Summary sheet**: formulas and results, each with a line that recalls where it comes from and the section.
7. **Final test**: 10–15 exercises, solutions on a separate page with the section to review for each exercise. At least one exercise asks for an explanation, not a calculation.

Threshold to move on: 80% of the test. From Part III on the test has two halves (calculation and proofs) and the threshold applies to each.

## Writing rules

- Plain language. Short sentences. Every new technical term is defined at its first occurrence.
- First the concrete example, then the general rule.
- Do not copy text or exercises from books, not even from openly licensed ones without respecting their license and citing them.
- One chapter at a time, in the order of the index. Do not start the next one unless the reader asks.

## Checking correctness

- Every numerical result and every exercise solution is checked by running the calculation (Python, SymPy) before writing it. The checks stay in the chapter's `controllo.py`.
- Figures to scale and graphs are generated from the real numbers, not drawn by eye.
- Before publishing, look at the page on screen at computer and phone width.
- Reread the proofs looking for the unjustified step.
- Where a doubt remains, tell the reader instead of hiding it.

## Sources

The text is written from standard mathematics, not from a specific book. Open texts useful for comparison and extra exercises are listed in the index, section "Free and open texts", which says which licenses have been checked and which have not.
