"""Write every program in content.py out as its own runnable .py file under code/."""
import os, re, sys, textwrap

sys.path.insert(0, os.path.dirname(__file__))
from content import ASSIGNMENTS

ROOT = os.path.join(os.path.dirname(__file__), "..", "code")


def slug(text):
    text = re.sub(r"^(Program|Practical) \d+:\s*", "", text)
    return re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_")


for a in ASSIGNMENTS:
    folder = os.path.join(ROOT, f"assignment_{a['no']:02d}")
    os.makedirs(folder, exist_ok=True)
    for i, p in enumerate(a["programs"], 1):
        name = slug(p["name"])
        fname = f"{i}_{name}.py" if len(a["programs"]) > 1 else f"{name}.py"
        problem = "\n".join(textwrap.wrap(p["problem"], 76))
        header = (f'"""\nAssignment {a["no"]}: {a["title"]}\n{p["name"]}\n\n'
                  f'Problem Statement:\n{problem}\n"""\n\n')
        with open(os.path.join(folder, fname), "w") as f:
            f.write(header + p["code"] + "\n")
        print(os.path.relpath(os.path.join(folder, fname), os.path.join(ROOT, "..")))
