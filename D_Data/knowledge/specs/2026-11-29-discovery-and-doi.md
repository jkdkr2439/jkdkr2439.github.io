# Search, latest writing, and independent research releases

## Ownership and behavior

- Site discovery is a cross-site projection after platform and Writing builds. `P_Process/build/build_discovery.py` indexes only routes that actually exist in the composed artifact; authored manuscripts are unchanged.
- `/search/` searches titles, descriptions and text in Vietnamese/English, normalizes Vietnamese accents and đ, ranks title matches first, and filters articles versus papers. All terms must match. The query is literal text, never injected HTML.
- Homepage shows a search form and the latest six publications across Writing and Research. Dates are canonical publication dates, never file modification times. Chapters listed in book manifests remain searchable but do not flood the latest list. Equal dates use route order as a deterministic tie-breaker; no invented within-day chronology.
- Search and latest cards keep normal links. The search page lists all entries without JavaScript; a failed index request leaves those links available. The form uses a same-origin GET action.
- A new publication updates the index and latest list automatically on the next site build.

## PDFs and DOI

- Existing PDFs are already owned under `D_Data/research/<slug>/paper-<lang>.pdf` and published under `/papers/<slug>/`. The catalog and paper toolbar expose them.
- Information, Interaction, and Decision has VI and EN files; Not Acceleration and Institutional Viability have EN originals only. No fabricated translations.
- Original PDF bytes are preserved. The working papers' reference audit applies corrections to the web edition; a DOI release must explicitly decide whether to publish the original with audit or rebuild a corrected author release. Do not silently call these editions identical.
- DOI registration is separate from the blog deploy. No DOI has been minted by this change. Zenodo can register a DOI on publication, without journal acceptance; reserved identifiers are not published records. License, author identity, files and version must be finalized before publication.
- A DOI identifies a deposited release. It does not imply peer review or validate scientific claims. Do not invent a journal, DOI, affiliation, ORCID, or publication status.

Official references checked 2026-11-29:
- https://help.zenodo.org/docs/deposit/describe-records/reserve-doi/
- https://zenodo.org/help/versioning
- https://www.crossref.org/documentation/member-setup/

User decision: skip Zenodo/DOI for now. Publish independently with stable internal IDs `DNH-P001` to `DNH-P003`, versions and downloadable citation text. These IDs are not DOIs. No Zenodo action is authorized or required for this release.
