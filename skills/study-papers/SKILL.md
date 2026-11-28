---
name: study-papers
description: Read, explain and critique research papers, build literature reviews and comparison tables, prepare seminar presentations and reviewer-style reports, and keep references real (BibTeX plus an automatic check against Crossref and arXiv). Use for "explain this paper", "summarise these papers", "help me with my literature review", "special topics reading", "prepare my paper presentation", "check my references".
---

# Study papers

## 1. Read a paper in three passes
Based on S. Keshav's "How to Read a Paper".
1. **First pass (5 to 10 min).** Title, abstract, introduction, section headings, conclusion, glance at the references. Answer the five Cs: **Category** (what kind of paper), **Context** (which work it builds on), **Correctness** (do the assumptions look valid), **Contributions** (what is new), **Clarity** (is it well written). Decide: read further or not.
2. **Second pass (about an hour).** Figures, tables, the main argument and evidence. Mark terms you do not know and references worth following.
3. **Third pass (for papers you must present, extend or critique).** Re-derive the key result or re-implement the core idea in your head or in code. List every assumption and where it could break.

When explaining a paper to the learner: start with a two-sentence "like I'm 10" version, then the problem, the idea, and the evidence. Walk through any equation line by line with a table of symbols and a tiny numeric example (verified with `study-practice/scripts/verify_numbers.py`).

## 2. Paper note (one file per paper: `papers/<bibkey>.md`)
```
# <Title> (<first author> <year>)          bibkey: <key>
One sentence: what they did and why it matters.
Problem: ...
Idea / method: ...
Evidence: key results with numbers, each with figure, table or page
Assumptions and limitations: ...
Relation to other work: builds on ..., competes with ..., is extended by ...
Like I'm 10: ...
Terms: term: meaning
My questions: ...
Critique: strengths, weaknesses, what I would test next
```

## 3. Several papers: compare, then synthesise
- **Comparison matrix:** one row per paper, columns for problem, method, data, metric, headline result, limitation. Keep it in `papers/matrix.md`.
- **Literature review:** organise by theme or by question, not paper by paper. For each theme: what is agreed, what is contested, what is missing. End with the gap the learner's work addresses.
- Record the searches you ran (database, query, date) so the review is reproducible.

## 4. Finding papers
Good sources for computer science: Google Scholar, Semantic Scholar, arXiv, DBLP, ACM Digital Library, IEEE Xplore, Papers with Code. Use a web search tool if one is available. Prefer the published version over a preprint when both exist, and note which one was read.

## 5. Seminars and special-topics courses
- **Presentation (10 to 15 min):** problem and why it matters, key idea with one picture, the evidence, limitations, two discussion questions. One idea per slide.
- **Reviewer-style report:** summary, strengths, weaknesses, questions for the authors, minor issues, recommendation with reasons.
- **Discussion prep:** three questions that test the paper's assumptions, one link to another paper in the course.

## 6. References must be real
- **Never invent a reference, a quote, a page number or a result.** If you cannot find a source for a claim, say so.
- Keep every reference in `papers/references.bib` (BibTeX). Every claim in the learner's writing points to an entry, with a page or section for quotes.
- Before anything is submitted, run:
  ```bash
  python scripts/cite_check.py papers/references.bib
  ```
  It looks up each DOI or arXiv id (or searches by title) and flags entries whose title does not match, cannot be found, or lacks basic fields. Treat every flag as "go and check by hand". `--offline` only checks the fields.
- Quotes are marked as quotes. Paraphrases are cited too.
