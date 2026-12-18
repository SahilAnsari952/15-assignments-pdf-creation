# 15-assignments-pdf-creation

Fifteen Python assignments, each turned into its own PDF with the code, the real output from running it, and a step-by-step explanation.

The finished PDFs are in [`pdf/`](pdf/) (`Assignment_01.pdf` … `Assignment_15.pdf`).

The code of every program is in [`code/`](code/), one folder per assignment (`code/assignment_01/` … `code/assignment_15/`). Each file runs on its own, for example:

```bash
python3 code/assignment_08/number_guessing_game.py
```

## Rebuilding the PDFs

The assignments' code, sample inputs and explanations live in `src/content.py`.

```bash
python3 src/build.py   # runs every program with its sample input and writes html/
node src/topdf.js      # prints each html page to pdf/ (needs Playwright with Chromium)
python3 src/export_code.py  # writes each program to code/ as a .py file
```

Requirements: Python 3 with Pygments, and Node.js with Playwright.

- `src/build.py` runs each program in a separate Python process, feeding it the sample inputs, and captures the output.
- `src/style.css` is the page styling.
- `src/topdf.js` turns the HTML pages into A4 PDFs with page numbers.
