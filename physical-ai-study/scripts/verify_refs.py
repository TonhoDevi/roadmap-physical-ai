"""Verify candidate references against arXiv and Crossref.

Reads scripts/candidates.csv, queries the public arXiv API (source=arxiv) or the
Crossref REST API (source=crossref) by title, picks the best title match, and
writes data/refs_auto.json. Rows with source=manual are skipped here and are
verified by hand against official pages.

A match is accepted ("verified") only when the normalized title similarity is
>= 0.90 and, when a first author is given, that surname appears among the
returned authors. Everything else is "needs-check".
"""
import csv
import difflib
import json
import re
import sys
import time
import unicodedata
import urllib.parse
import xml.etree.ElementTree as ET
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
UA = {"User-Agent": "physical-ai-study-refcheck/0.1 (personal study; low volume)"}
ATOM = "{http://www.w3.org/2005/Atom}"
ARX = "{http://arxiv.org/schemas/atom}"
STOP = {"a", "an", "the", "of", "for", "and", "in", "on", "with", "to", "from", "via", "at", "by", "is", "as"}


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    s = s.lower().replace("π", "pi")
    s = re.sub(r"[^a-z0-9 ]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def sim(a: str, b: str) -> float:
    return difflib.SequenceMatcher(None, norm(a), norm(b)).ratio()


def surname_in(surname: str, authors: list[str]) -> bool:
    if not surname:
        return True
    s = norm(surname)
    return any(s in norm(a) for a in authors)


def arxiv_query(title: str):
    words = [w for w in norm(title).split() if w not in STOP and len(w) > 1][:10]
    q = " AND ".join(f"ti:{w}" for w in words)
    url = "http://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        {"search_query": q, "max_results": 10})
    for attempt in range(4):
        r = requests.get(url, headers=UA, timeout=60)
        if r.status_code == 200 and "<entry>" in r.text:
            break
        time.sleep(5 * (attempt + 1))
    root = ET.fromstring(r.text)
    out = []
    for e in root.findall(f"{ATOM}entry"):
        aid = e.findtext(f"{ATOM}id", "").rsplit("/abs/", 1)[-1]
        out.append({
            "arxiv_id": re.sub(r"v\d+$", "", aid),
            "title": re.sub(r"\s+", " ", e.findtext(f"{ATOM}title", "")).strip(),
            "authors": [a.findtext(f"{ATOM}name", "") for a in e.findall(f"{ATOM}author")],
            "published": e.findtext(f"{ATOM}published", "")[:10],
            "journal_ref": e.findtext(f"{ARX}journal_ref", ""),
            "doi": e.findtext(f"{ARX}doi", ""),
            "abstract": re.sub(r"\s+", " ", e.findtext(f"{ATOM}summary", "")).strip(),
            "url": f"https://arxiv.org/abs/{re.sub(r'v[0-9]+$', '', aid)}",
        })
    return out


def crossref_query(title: str, author: str):
    params = {"query.bibliographic": title, "rows": 8}
    if author:
        params["query.author"] = author
    r = requests.get("https://api.crossref.org/works", params=params, headers=UA, timeout=60)
    r.raise_for_status()
    out = []
    for it in r.json()["message"]["items"]:
        t = (it.get("title") or [""])[0]
        issued = it.get("issued", {}).get("date-parts", [[None]])[0]
        out.append({
            "doi": it.get("DOI", ""),
            "title": t,
            "authors": [f"{a.get('given', '')} {a.get('family', '')}".strip() for a in it.get("author", [])],
            "year": issued[0] if issued else None,
            "venue": (it.get("container-title") or [""])[0],
            "type": it.get("type", ""),
            "volume": it.get("volume", ""),
            "issue": it.get("issue", ""),
            "page": it.get("page", ""),
            "publisher": it.get("publisher", ""),
            "url": f"https://doi.org/{it.get('DOI', '')}",
        })
    return out


def main():
    rows = list(csv.DictReader(open(ROOT / "scripts" / "candidates.csv", encoding="utf-8")))
    only = set(sys.argv[1:])
    out_path = ROOT / "data" / "refs_auto.json"
    results = json.loads(out_path.read_text(encoding="utf-8")) if out_path.exists() else {}
    for row in rows:
        if row["source"] == "manual" or (only and row["key"] not in only):
            continue
        try:
            if row["source"] == "arxiv":
                cands = arxiv_query(row["title"])
                time.sleep(3.2)
            else:
                cands = crossref_query(row["title"], row["first_author"])
                time.sleep(1.0)
        except Exception as exc:  # network or parse error: keep going, flag it
            results[row["key"]] = {"row": row, "status": "needs-check", "error": repr(exc)}
            print(f"{row['id']:>3} {row['key']:<28} ERROR {exc!r}")
            continue
        best, best_s = None, 0.0
        for c in cands:
            s = sim(row["title"], c["title"])
            if s > best_s:
                best, best_s = c, s
        ok = best is not None and best_s >= 0.90 and surname_in(row["first_author"], best["authors"])
        results[row["key"]] = {"row": row, "status": "verified" if ok else "needs-check",
                               "similarity": round(best_s, 3), "match": best}
        ident = (best or {}).get("arxiv_id") or (best or {}).get("doi", "")
        first = (best or {}).get("authors", ["?"])[:1]
        print(f"{row['id']:>3} {row['key']:<28} {results[row['key']]['status']:<11} "
              f"{best_s:.2f} {ident:<28} {first}")
        out_path.write_text(json.dumps(results, indent=1, ensure_ascii=False), encoding="utf-8")
    out_path.write_text(json.dumps(results, indent=1, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()
