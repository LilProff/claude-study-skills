#!/usr/bin/env python3
"""Check that every reference in a BibTeX file is real and correctly titled.

Usage:
  python cite_check.py references.bib [--offline] [--threshold 0.85]

For each entry:
  - LINT     missing title, author or year (always checked)
  - DOI      looked up on Crossref; the title must match
  - arXiv    (eprint field or arxiv.org URL) looked up on the arXiv API; the title must match
  - neither  searched on Crossref by title; best match reported
Results: OK, CHECK (found, but the title differs), MISSING (DOI or id not found),
UNVERIFIED (no DOI or arXiv id and no close match: books, theses, web pages land here;
check them by hand). Exit code 1 if anything is not OK.

Network access is needed except with --offline. Standard library only.
"""
import argparse
import difflib
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from xml.etree import ElementTree as ET

UA = "claude-study-skills-cite-check/0.2 (+https://github.com/LilProff/claude-study-skills)"
ATOM = "{http://www.w3.org/2005/Atom}"


# ---------- BibTeX parsing ----------
def _read_value(body, i):
    """Return (value, next_index) for a field value starting at body[i]."""
    while i < len(body) and body[i].isspace():
        i += 1
    if i >= len(body):
        return "", i
    if body[i] == "{":
        depth, j = 1, i + 1
        while j < len(body) and depth:
            if body[j] == "{":
                depth += 1
            elif body[j] == "}":
                depth -= 1
            j += 1
        return body[i + 1:j - 1], j
    if body[i] == '"':
        j = i + 1
        while j < len(body) and not (body[j] == '"' and body[j - 1] != "\\"):
            j += 1
        return body[i + 1:j], j + 1
    m = re.match(r"[^,}\s]+", body[i:])
    tok = m.group(0) if m else ""
    return tok, i + len(tok)


def parse_fields(body):
    fields, i = {}, 0
    while True:
        m = re.compile(r"\s*,?\s*([A-Za-z][\w-]*)\s*=").match(body, i)
        if not m:
            break
        val, i = _read_value(body, m.end())
        fields[m.group(1).lower()] = re.sub(r"\s+", " ", val).strip()
    return fields


def parse_bib(text):
    entries = []
    for m in re.finditer(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", text):
        etype = m.group(1).lower()
        if etype in ("comment", "string", "preamble"):
            continue
        depth, j = 1, m.end()
        while j < len(text) and depth:
            if text[j] == "{":
                depth += 1
            elif text[j] == "}":
                depth -= 1
            j += 1
        entries.append({"type": etype, "key": m.group(2), "fields": parse_fields(text[m.end():j - 1])})
    return entries


# ---------- comparison ----------
def norm(title):
    t = re.sub(r"\\[a-zA-Z]+\s*", " ", title or "")
    t = re.sub(r"[{}$]", "", t).lower()
    return re.sub(r"[^a-z0-9]+", " ", t).strip()


def similarity(a, b):
    return difflib.SequenceMatcher(None, norm(a), norm(b)).ratio()


# ---------- network ----------
def fetch(url):
    """Return response text, or None for 404. Raises on other errors."""
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise


def arxiv_id(fields):
    if fields.get("eprint"):
        return re.sub(r"^arxiv:", "", fields["eprint"], flags=re.I).strip()
    m = re.search(r"arxiv\.org/(?:abs|pdf)/([^\s/?#]+?)(?:v\d+)?(?:\.pdf)?$", fields.get("url", ""))
    return m.group(1) if m else None


def crossref_by_doi(doi, get):
    text = get("https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="/"))
    if text is None:
        return None
    titles = json.loads(text).get("message", {}).get("title") or [""]
    return titles[0]


def crossref_search(title, author, get):
    q = urllib.parse.urlencode({"query.bibliographic": (title + " " + author).strip(), "rows": 1})
    text = get("https://api.crossref.org/works?" + q)
    if not text:
        return None, None
    items = json.loads(text).get("message", {}).get("items") or []
    if not items:
        return None, None
    it = items[0]
    return (it.get("title") or [""])[0], it.get("DOI")


def arxiv_title(aid, get):
    text = get("http://export.arxiv.org/api/query?id_list=" + urllib.parse.quote(aid))
    if not text:
        return None
    root = ET.fromstring(text)
    entry = root.find(ATOM + "entry")
    if entry is None:
        return None
    t = entry.find(ATOM + "title")
    if t is None or not (t.text or "").strip() or (t.text or "").strip().lower() == "error":
        return None
    return re.sub(r"\s+", " ", t.text).strip()


def check_entry(e, get=fetch, offline=False, threshold=0.85):
    f, key = e["fields"], e["key"]
    title = f.get("title", "")
    out = []
    missing = [x for x in ("title", "author", "year") if not f.get(x)]
    if missing and not (e["type"] in ("misc", "online") and f.get("title")):
        out.append(("LINT", key, "missing " + ", ".join(missing)))
    if offline or not title:
        return out or [("OK", key, "fields present (offline)")] if offline else out
    doi = re.sub(r"^(https?://(dx\.)?doi\.org/|doi:)", "", f.get("doi", ""), flags=re.I).strip()
    aid = arxiv_id(f)
    try:
        if doi:
            found = crossref_by_doi(doi, get)
            src = "DOI " + doi
        elif aid:
            found = arxiv_title(aid, get)
            src = "arXiv " + aid
        else:
            found, fdoi = crossref_search(title, f.get("author", "").split(" and ")[0], get)
            if found and similarity(title, found) >= threshold:
                out.append(("OK", key, "matched on Crossref by title (DOI %s); add it to the entry" % fdoi))
            else:
                out.append(("UNVERIFIED", key, "no DOI or arXiv id and no close Crossref match%s; check by hand"
                            % (' (best: "%s")' % found if found else "")))
            return out
    except Exception as ex:  # network trouble: never silently pass
        out.append(("UNVERIFIED", key, "lookup failed: %s" % ex))
        return out
    if found is None:
        out.append(("MISSING", key, "%s not found" % src))
    else:
        s = similarity(title, found)
        if s >= threshold:
            out.append(("OK", key, src))
        else:
            out.append(("CHECK", key, '%s has title "%s" (similarity %.2f)' % (src, found, s)))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("bib")
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--threshold", type=float, default=0.85)
    a = ap.parse_args(argv)
    with open(a.bib, encoding="utf-8") as fh:
        entries = parse_bib(fh.read())
    if not entries:
        print("no entries found")
        return 1
    results = []
    for n, e in enumerate(entries):
        if n and not a.offline:
            time.sleep(0.3)  # be polite to the public APIs
        results += check_entry(e, offline=a.offline, threshold=a.threshold)
    for status, key, msg in results:
        print("%-10s %s: %s" % (status, key, msg))
    bad = [r for r in results if r[0] != "OK"]
    print("\n%d entries, %d need attention." % (len(entries), len({r[1] for r in bad})))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
