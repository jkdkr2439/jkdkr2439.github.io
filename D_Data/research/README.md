# Research publication / Ấn bản nghiên cứu

Public catalog: `/papers/`.
First complete monograph: `/papers/information-interaction-decision/` (VI), `en.html` (EN).

The HTML snapshots include the complete text, 23 main sections, four appendices, all proofs and 16 bibliography entries. The original PDF bytes are retained. Language editions have independent prose; they are not assumed to have identical paragraph counts.

## Ownership

- `catalog.json`: title, author, release, descriptions.
- `information-interaction-decision/`: immutable release snapshots, PDFs, zipped TeX and verification sources, import receipt with SHA-256 hashes.
- `P_Process/tools/import_research_paper.py`: explicit import using Pandoc 3.6.4, BeautifulSoup and KaTeX 0.16.22. Requires `.aux` files from the same LaTeX edition to restore numbering and links.
- `P_Process/build/build_papers.py`: static page composition, no external requests or conversion dependencies at deploy time.
- `D_Display/platform/papers/`: reader layout, locally bundled fonts, six interactive companions and their pure computation functions.
- `P_Process/validation/research.py`: import completeness and reference gate.

The original source at import was `D:/Work/Mathematical-Systems-Paper/revision-01`. The downloaded source ZIP permits independent reproduction. Do not silently refresh an edition from a changing working directory.

## Reading layout

Desktop uses the manuscript column plus a 330px companion at its exact theorem or example. At 1000px and below, companions move under their associated text. Readers can also explicitly select the below-text layout. The controls and numerical output remain inside stable figure frames. Equations scroll within their own frame when necessary.

No animation starts automatically. Controls provide play, pause, step, and reset; animation stops when the companion leaves the viewport or the tab becomes hidden. Reduced-motion users receive slower discrete steps. All controls have native keyboard support.

## Companions

1. Parity before/after a coordinate reset (`parity`).
2. One-bit decision versus exact state reconstruction (`decision`).
3. Pairwise intersections versus empty total intersection (`conflict`).
4. Required-query schedule, exact lower and achievable upper bounds (`timing`).
5. Six intervals, heterogeneous certificate specialized to `(3,1,5)` (`robust`).
6. Measurement error plus bounded age-dependent drift (`age`).

These are explanatory finite examples, not new proof certificates or empirical validation. The interval companion checks every nonempty contiguous competitor. Tests compare its result against independently enumerated perturbation-box corners. Timing tests use the exact fractions in the manuscript and do not claim an exact optimum for every finite query length.

## Update procedure

1. Obtain the new author-approved LaTeX/PDF release and compile its aux files outside canonical Data.
2. Run the explicit importer with `--source`, `--aux`, `--pandoc`, and `--katex`. Review source hashes, theorem/equation links and all rendering warnings. A changed source release must have its edition recorded.
3. Run `python -B -m P_Process.validation.run_all`, Python tests and `node --test P_Process/tests/platform/*.test.mjs`.
4. Build the composed site, then run `check_research_browser.cjs` with the local Playwright package path, preview URL, output directory and optional preview filesystem directory.
5. Inspect desktop/mobile screenshots, both languages, links, downloads, and console output before publication.
