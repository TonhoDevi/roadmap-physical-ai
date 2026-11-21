"""Build references.bib, reference_notes.md and verification_log.md from
data/refs_auto.json (arXiv/Crossref) and data/refs_manual.json (manual agent)."""
import csv, json, os, re, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
TODAY = datetime.date.today().isoformat()

rows = list(csv.DictReader(open(P("scripts", "candidates.csv"), encoding="utf-8")))
auto = json.load(open(P("data", "refs_auto.json"), encoding="utf-8"))
manual = {}
if os.path.exists(P("data", "refs_manual.json")):
    m = json.load(open(P("data", "refs_manual.json"), encoding="utf-8"))
    items = m if isinstance(m, list) else m.get("items", list(m.values()) if all(isinstance(v, dict) for v in m.values()) else [])
    if isinstance(m, dict) and not isinstance(m.get("items"), list) and all(isinstance(v, dict) for v in m.values()):
        manual = {k: v for k, v in m.items()}
    else:
        manual = {i.get("key"): i for i in items if isinstance(i, dict) and i.get("key")}

# Manual corrections decided during Stage 2 (see verification_log.md).
OVERRIDES = {
    "maierhein2017sds": {"note": "Cite the Nature Biomedical Engineering 1:691-696 (2017) version; arXiv 1701.06482 is the preprint.", "doi": "10.1038/s41551-017-0132-7"},
    "akidau2015dataflow": {"title": "The Dataflow Model: A Practical Approach to Balancing Correctness, Latency, and Cost in Massive-Scale, Unbounded, Out-of-Order Data Processing", "status": "verified", "note": "Crossref title truncated; DOI 10.14778/2824032.2824076 is correct (PVLDB 8(12), 2015)."},
    "wurman2008kiva": {"status": "needs-check", "note": "Crossref matched a different D'Andrea paper. Intended: Wurman, D'Andrea, Mountz, 'Coordinating Hundreds of Cooperative, Autonomous Vehicles in Warehouses', AI Magazine 29(1), 2008. DOI to confirm.", "doi": "", "title": "Coordinating Hundreds of Cooperative, Autonomous Vehicles in Warehouses", "venue": "AI Magazine", "authors": ["Peter R. Wurman", "Raffaello D'Andrea", "Mick Mountz"]},
}

def esc(s):
    return (s or "").replace("&", r"\&").replace("%", r"\%").replace("_", r"\_").replace("#", r"\#")

def first(v, *keys, default=""):
    for k in keys:
        if isinstance(v, dict) and v.get(k):
            return v[k]
    return default

def bibkind(src, venue):
    if src == "arxiv": return "article"
    v = (venue or "").lower()
    if any(w in v for w in ("conference", "proceedings", "symposium", "workshop", "cvpr", "iros", "icra")): return "inproceedings"
    if src == "manual": return "misc"
    return "article"

known = {r["key"] for r in rows}
for k, v in manual.items():
    if k not in known:
        rows.append({"key": k, "chapter": "see master_plan", "source": "manual", "first_author": "", "year": str(v.get("year", "")), "title": v.get("title", k)})

entries, notes, log_rows = [], [], []
counts = {"verified": 0, "needs-check": 0}
for r in rows:
    k = r["key"]; src = r["source"]
    a = auto.get(k, {}); mt = a.get("match") or {}; mn = manual.get(k, {})
    o = OVERRIDES.get(k, {})
    title = o.get("title") or first(mn, "title") or mt.get("title") or r["title"]
    authors = o.get("authors") or first(mn, "authors") or mt.get("authors") or [r["first_author"]]
    if isinstance(authors, str): authors = [authors]
    year = first(mn, "year") or (mt.get("published", "")[:4] if mt.get("published") else mt.get("year")) or r["year"]
    venue = o.get("venue") or first(mn, "venue", "publisher_or_venue", "publisher", "issuer") or mt.get("journal_ref") or mt.get("venue") or ""
    aid = mt.get("arxiv_id", "")
    doi = o.get("doi", None)
    if doi is None: doi = first(mn, "doi") or mt.get("doi", "")
    url = first(mn, "url", "link") or mt.get("url") or (f"https://doi.org/{doi}" if doi else "")
    st = o.get("status") or first(mn, "status") or a.get("status") or "needs-check"
    st = "verified" if str(st).startswith("verified") else "needs-check"
    counts[st] += 1
    note = o.get("note") or first(mn, "notes", "note", "discrepancy", "summary")
    kind = bibkind(src, venue)
    f = [f"  title = {{{{{esc(title)}}}}}", f"  author = {{{esc(' and '.join(authors[:12]) + (' and others' if len(authors) > 12 else ''))}}}", f"  year = {{{year}}}"]
    if aid:
        f += [f"  journal = {{arXiv preprint arXiv:{aid}}}", f"  eprint = {{{aid}}}", "  archivePrefix = {arXiv}"]
    elif venue:
        f.append(f"  {'booktitle' if kind == 'inproceedings' else ('journal' if kind == 'article' else 'howpublished')} = {{{esc(venue)}}}")
    if doi: f.append(f"  doi = {{{doi}}}")
    if url: f.append(f"  url = {{{url}}}")
    f.append(f"  note = {{status: {st}; checked {TODAY}}}")
    entries.append(f"@{kind}{{{k},\n" + ",\n".join(f) + "\n}")

    abstract = mt.get("abstract", "")
    contrib = first(mn, "key_contribution", "contribution", "key_facts") or (abstract[:600] + ("..." if len(abstract) > 600 else ""))
    if isinstance(contrib, (list, dict)): contrib = json.dumps(contrib, ensure_ascii=False)
    auth_s = ", ".join(authors[:3]) + (" et al." if len(authors) > 3 else "")
    notes.append(
        f"### [{k}] {title}\n"
        f"- **Citation:** {auth_s}, \"{title},\" {venue or ('arXiv:' + aid if aid else 's.n.')}, {year}.\n"
        f"- **Link:** {url or 'n/a'}{' | arXiv:' + aid if aid else ''}{' | DOI: ' + doi if doi else ''}\n"
        f"- **Chapter(s):** {r['chapter']}  \n- **Status:** `{st}`\n"
        f"- **Key contribution / numbers (location: {'Abstract' if contrib and not mn else 'see source'}):** {contrib or '[VERIFY] not yet summarized'}\n"
        + (f"- **Note:** {note}\n" if note else "")
    )
    if st != "verified" or note:
        log_rows.append(f"| `{k}` | {st} | {str(note or 'Not confirmed against a primary source; mark claims [VERIFY].').replace('|', '/')} |")

open(P("references.bib"), "w", encoding="utf-8").write(f"% Generated by scripts/build_refs.py on {TODAY}\n\n" + "\n\n".join(entries) + "\n")
open(P("reference_notes.md"), "w", encoding="utf-8").write(
    f"# Reference notes\n\nGenerated {TODAY} from `data/refs_auto.json` and `data/refs_manual.json`. "
    f"{len(rows)} sources: {counts['verified']} verified, {counts['needs-check']} needs-check. "
    "For arXiv items the contribution text is taken from the abstract (location: Abstract); "
    "section/page-level numbers are added when a chapter uses them.\n\n" + "\n".join(notes))
open(P("verification_log_refs.tmp"), "w", encoding="utf-8").write("\n".join(log_rows))
print(counts, "manual entries loaded:", len(manual))
