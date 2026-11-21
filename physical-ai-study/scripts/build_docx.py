"""Build physical_ai_v0.1.docx from chapters/*.md (Pandoc + pandoc-crossref + citeproc, IEEE CSL, A4)."""
import glob
import os
import subprocess
import sys

from docx import Document
from docx.shared import Cm

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOCAL = os.environ["LOCALAPPDATA"]
PANDOC = os.path.join(LOCAL, "Pandoc", "pandoc.exe")
CROSSREF = os.path.join(LOCAL, "Programs", "pandoc-crossref", "pandoc-crossref.exe")
REF_DOCX = os.path.join(ROOT, "scripts", "reference.docx")
OUT = os.path.join(ROOT, sys.argv[1] if len(sys.argv) > 1 else "physical_ai_v0.1.docx")


def make_reference_docx():
    subprocess.run([PANDOC, "-o", REF_DOCX, "--print-default-data-file", "reference.docx"], check=True)
    doc = Document(REF_DOCX)
    for s in doc.sections:  # A4 portrait, 2.5 cm margins
        s.page_width, s.page_height = Cm(21.0), Cm(29.7)
        s.left_margin = s.right_margin = Cm(2.5)
        s.top_margin = s.bottom_margin = Cm(2.5)
    doc.save(REF_DOCX)


def build():
    chapters = sorted(glob.glob(os.path.join(ROOT, "chapters", "*.md")))
    cmd = [PANDOC, *chapters,
           "--from", "markdown+tex_math_dollars+fenced_divs",
           "--filter", CROSSREF, "--citeproc",
           "--bibliography", os.path.join(ROOT, "references.bib"),
           "--csl", os.path.join(ROOT, "scripts", "ieee.csl"),
           "--resource-path", os.pathsep.join([os.path.join(ROOT, "chapters"), ROOT]),
           "--reference-doc", REF_DOCX, "--toc", "--toc-depth=3",
           "-o", OUT]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(r.stderr.strip() or "no warnings")
    r.check_returncode()
    print("written", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    make_reference_docx()
    build()
