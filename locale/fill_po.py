"""Copy translations from locale/translations.py into the French and Spanish .po files.

Usage, from the project root:
    python manage.py makemessages -l fr -l es --no-location --ignore=.venv --ignore=staticfiles
    python locale/fill_po.py
    python manage.py compilemessages --ignore=.venv
"""

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from translations import T  # noqa: E402

COLUMN = {"fr": 0, "es": 1}


def unquote(lines):
    return "".join(re.findall(r'^"(.*)"$', line)[0] for line in lines).encode().decode("unicode_escape").encode("latin-1").decode("utf-8")


def quote(text):
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"'


def fill(lang):
    path = HERE / lang / "LC_MESSAGES" / "django.po"
    blocks = path.read_text(encoding="utf-8").split("\n\n")
    missing = []
    out = []
    for block in blocks:
        lines = block.split("\n")
        if "msgid" not in block:
            out.append(block)
            continue
        i = next(n for n, line in enumerate(lines) if line.startswith("msgid "))
        j = next(n for n, line in enumerate(lines) if line.startswith("msgstr "))
        msgid_lines = [lines[i][len("msgid "):]] + lines[i + 1:j]
        msgid = unquote(msgid_lines)
        if not msgid:  # header: keep it, drop the fuzzy flag so it is compiled
            out.append("\n".join(line for line in lines if line != "#, fuzzy"))
            continue
        if msgid not in T:
            missing.append(msgid)
            out.append(block)
            continue
        head = [line for line in lines[:i] if line != "#, fuzzy"]
        out.append("\n".join(head + lines[i:j] + ["msgstr " + quote(T[msgid][COLUMN[lang]])]))
    path.write_text("\n\n".join(out), encoding="utf-8")
    return missing


if __name__ == "__main__":
    for lang in COLUMN:
        missing = fill(lang)
        print(f"{lang}: {len(missing)} missing")
        for m in missing:
            print("   ", m)
