# audit — first principles repository

Full review of every file and every character in this repository.
Date: 2026-12-19.

## scope and method

- All **100 markdown files** (99 `readme.md` pages + `soul.md`) were read in full.
- A script checked every file for: broken links, roman-numeral numbering gaps, missing sections, duplicate pages, orphan pages, line endings, tabs, blank-line format, non-ASCII usage, and heading style.
- Every link target was resolved on disk. Every page was compared with every other page for overlap.

## scorecard

| area | result | status |
|---|---|---|
| markdown files | 100 | ok |
| directory numbering (i–xxi) | 0 gaps, 0 duplicates | ok |
| broken internal links | 0 of 109 | ok |
| reachable pages (linked from the index tree) | 100 of 100 | ok after fixes |
| pages with all 6 template sections | 86 of 98 concept pages | partial (see below) |
| near-duplicate pages | 2 pairs | open |
| CRLF / tabs / missing final newline | 0 | ok |
| heading style | consistent after fixes | ok |

## issues found and fixed

1. **21 pages had no inbound link.** A reader could not reach them from the index tree.
   Added the missing child links:
   - `(i). philosophy/readme.md` — added conscience, consciousness, direction, identity, infinity, life (had 8 of 14).
   - `(iv). capital/(vii). knowledge/readme.md` — added information.
   - `(iv). capital/(vii). knowledge/(i). information/readme.md` — added bit, byte, word, image, program.
   - `(ii). idea/(iv). model/readme.md` — added abstract, predict.
   - `(iv). capital/(ix). tools/readme.md` — added technology, software.
   - `(iv). capital/(ix). tools/(i). technology/readme.md` — added machine, computer.
   - `(iv). capital/(ix). tools/(ii). software/readme.md` — added engineering.
   - `(iv). capital/(ix). tools/(i). technology/(ii). computer/(iv). ai/(xvi). prompt/readme.md` — added language, token.
2. **`soul.md` was not linked from the root readme.** Added a link under the reading order.
3. **Heading punctuation.** Added the period to 4 H1 titles that lacked it: purpose, structure, choice, yin yang.
4. **Whitespace format.** Removed a leading blank line in `(iv). capital/(ii). processes/readme.md` and collapsed extra blank lines in 9 files.

## issues found, not changed (need an author decision)

1. **Duplicate pages.** Two pages exist twice and differ by one link only:
   - `ai/(xiv). language` and `ai/(xvi). prompt/(i). language` — 98.9% identical.
   - `ai/(xv). token` and `ai/(xvi). prompt/(ii). token` — 98.5% identical.
   Recommendation: keep one canonical page per term. Replace the second copy with a short pointer, or delete the `prompt/` subfolder copies and link the canonical pages.
2. **Template gaps in 10 AI deep-dive pages.** These have no `a simple example` section: attention, parameter, pretraining, fine-tuning, loss function, gradient descent, temperature, alignment, rlhf, rag. (`inference` got its example on 2026-12-19.)
3. **Template gaps in 2 identity pages.** `i` and `am` have no `start with the basic truths` and no `a simple example` section.
4. **Unicode inconsistency.** The repo mixes curly `’` and straight `'`, and mixes non-breaking hyphen `‑` (U+2011, e.g. "long‑term") with normal `-`. One en dash `–` appears in a "3–4" range. Choose one style per symbol if you want a clean source.
5. **Trailing double spaces in 88 files.** These are intentional Markdown line breaks. Keep them, but do not strip them with an editor.
6. **Four "time" pages.** `(iv). capital/(xi). time` and `(v). wealth/(vii). time` (plus AI `token` at `(xv)` and `(xvi) prompt/(ii)`) are distinct in content. Consider adding a cross-link so readers know which one they need.
7. **Fragile relative link in `sub-agent`.** The word "tool" links to `../../../../readme.md` (the tools index). It resolves, but it is hard to verify by eye. Prefer a named link path.

## content review

- Every concept page gives a one-sentence definition, four basic truths, a process, a "why it matters" list, an example, and a one-line formula. This is a strong, teachable pattern.
- No factual errors were found in the definitions or examples on review.
- Minor precision note: the `infinity` example uses repeated halving to show unbounded point count. That only exhibits countably many points. The conclusion is still correct; say "infinitely many" rather than "unbounded point count" if you want strict precision.
- Cross-section links are sparse by design. Most meaning comes from structure plus repeated patterns, not from cross-references. This is an opportunity, not a defect.

## how to create value from this repository

1. **Glossary and search index.** Each page already contains a `**term** = **definition**` line. Extract all 98 lines into one alphabetical glossary. This is a ready-made reference document.
2. **Publish as a static site.** The percent-encoded relative links already work in a static Markdown renderer. A site makes the map navigable for non-technical readers.
3. **Use as an AI context corpus.** One concept per page and a uniform 6-part template make this close to an ideal retrieval (RAG) source. Chunk by page, embed headings, and answer questions from it.
4. **Learning and recall product.** The 4 basic truths per page are ready-made spaced-repetition cards. The 87+ worked examples are ready-made test questions.
5. **Merge the duplicates and fill the 12 template gaps.** This removes the two open structural issues and makes every page equally teachable.
6. **Add a top-level map file** that lists all 98 concepts with one-line definitions. This is the smallest change that makes the repo useful to a new reader in under 2 minutes.
