"""Run every program with its sample input, then write one HTML page per assignment."""
import html, json, os, subprocess, sys
from pygments import highlight
from pygments.lexers import PythonLexer
from pygments.formatters import HtmlFormatter

sys.path.insert(0, os.path.dirname(__file__))
from content import ASSIGNMENTS

STUDENT_NAME = "Sahil Ansari"
ROLL_NO = "047"

OUT = os.path.join(os.path.dirname(__file__), "..", "html")
os.makedirs(OUT, exist_ok=True)

RUNNER = r'''
import builtins, json, sys
inputs = iter(json.loads(sys.argv[1]))
def fake_input(prompt=""):
    value = next(inputs)
    print(f"{prompt}\x01{value}\x02")   # markers so the typed value can be highlighted
    return value
builtins.input = fake_input
code = sys.stdin.read()
exec(compile(code, "<assignment>", "exec"), {"__name__": "__main__"})
'''


def run(code, inputs):
    r = subprocess.run([sys.executable, "-I", "-c", RUNNER, json.dumps(inputs)],
                       input=code, capture_output=True, text=True, timeout=30)
    if r.returncode:
        raise SystemExit(f"Program failed:\n{r.stderr}")
    return r.stdout.rstrip("\n")


def render_output(text):
    s = html.escape(text)
    return s.replace("\x01", '<span class="typed">').replace("\x02", "</span>")


FMT = HtmlFormatter(style="friendly", linenos="table", nowrap=False, cssclass="hl")
CSS = FMT.get_style_defs(".hl") + open(os.path.join(os.path.dirname(__file__), "style.css")).read()

for a in ASSIGNMENTS:
    parts = []
    for p in a["programs"]:
        out = run(p["code"], p["inputs"])
        steps = "".join(f"<li>{e}</li>" for e in p["explain"])
        inp = ""
        if p["inputs"]:
            inp = ('<p class="inputs"><b>Sample input used:</b> '
                   + ", ".join(f"<code>{html.escape(v)}</code>" for v in p["inputs"]) + "</p>")
        note = f'<div class="note"><b>Note:</b> {p["note"]}</div>' if p.get("note") else ""
        parts.append(f'''
<section class="program">
  <h2>{html.escape(p["name"])}</h2>
  <p class="problem"><b>Problem Statement:</b> {html.escape(p["problem"])}</p>
  <div class="label">Code</div>
  <div class="cell">{highlight(p["code"], PythonLexer(), FMT)}</div>
  <div class="label">Output</div>
  {inp}
  <pre class="output">{render_output(out)}</pre>
  <div class="label">Explanation</div>
  <ol class="explain">{steps}</ol>
  {note}
</section>''')

    chips = "".join(f"<span>{html.escape(c)}</span>" for c in a["concepts"])
    page = f'''<!DOCTYPE html><html><head><meta charset="utf-8">
<title>Assignment {a["no"]} - {html.escape(a["title"])}</title><style>{CSS}</style></head>
<body>
<header>
  <div class="topline"><span class="kicker">Python Programming · Assignment {a["no"]}</span>
    <span class="student"><b>Name:</b> {STUDENT_NAME} &nbsp;|&nbsp; <b>Roll No.:</b> {ROLL_NO}</span></div>
  <h1>Assignment {a["no"]}: {html.escape(a["title"])}</h1>
  <div class="concepts"><b>Concepts covered:</b> {chips}</div>
</header>
{"".join(parts)}
</body></html>'''
    with open(os.path.join(OUT, f"Assignment_{a['no']:02d}.html"), "w") as f:
        f.write(page)
    print("built", a["no"])
