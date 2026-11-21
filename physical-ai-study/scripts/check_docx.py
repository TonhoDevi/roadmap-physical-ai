"""QA checks on the built docx: unresolved citations/cross-references, figures, size, [VERIFY] markers."""
import re
import sys
import zipfile

import docx

path = sys.argv[1] if len(sys.argv) > 1 else "physical_ai_v0.1.docx"
d = docx.Document(path)
txt = "\n".join(p.text for p in d.paragraphs)
for t in d.tables:
    for row in t.rows:
        for c in row.cells:
            txt += "\n" + c.text
print("paragraphs", len(d.paragraphs), "tables", len(d.tables), "words", len(txt.split()))
z = zipfile.ZipFile(path)
print("images", len([n for n in z.namelist() if n.startswith("word/media/")]))
checks = {
    "unresolved crossref (??)": r"\?\?",
    "unresolved crossref (\u00bf)": "\u00bf[^?]*\\?",
    "raw citation [@": r"\[@",
    "raw @key": r"(?<![\w.])@[a-z]+\d{4}\w*",
    "raw label prefix": r"\b(sec|fig|tbl|eq|lst):[a-z]",
    "VERIFY markers": r"\[VERIFY[^\]]*\]",
}
for name, pat in checks.items():
    m = re.findall(pat, txt)
    print(f"{name}: {len(m)}", sorted(set(m))[:12])
print("H1:", [p.text for p in d.paragraphs if p.style.name == "Heading 1"])
body = d.element.body.xml
print("TOC field:", "TOC \\o" in body or "w:sdt" in body)
