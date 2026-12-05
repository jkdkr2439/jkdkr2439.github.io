# Research data

Input: author-approved LaTeX releases in their available languages, original PDFs, mathematical verification records and bibliographic audit records.
Process: explicit import with Pandoc; restore LaTeX aux numbering and references; render all math locally with KaTeX; preserve source hashes and full source archive.
Output: complete HTML reading snapshots, original PDFs, source/verification download, catalog metadata.
Feedback: import fails on missing references or math rendering errors. Never rewrite the original manuscript. Companion experiments are editorial explanations, not additional proof certificates.

Working papers may declare `languages`, `default_language`, `format`, `downloads`,
`figure_links`, and an explicit `companions` list in the catalog. An English-only
source is published as English, with Vietnamese catalog metadata, not a fabricated
translation. Bibliographic corrections belong to the web edition and a separate
reference audit; original PDF/TeX bytes remain available in the source archive.
Figure assets and HTML snapshots are hashed in the import receipt. The two
vortex-orbit manuscripts are imported explicitly with
`P_Process/tools/import_vortex_papers.py`; this is not run by the release builder.

The attention/agency working paper uses plain-text authoring sources and an
explicitly requested Vietnamese translation. Import it with
`P_Process/tools/import_attention_paper.py --source <paper-directory>` after
building and reviewing both PDFs. The importer checks block alignment and
numeric citation locators; semantic translation review is a separate editorial
step. Bilingual working papers use shared section anchors and language-specific
PDF links. The supplied English PDF is preserved byte for byte.

The Bit Ledger uses the author's complete Markdown reading edition. Import it
explicitly with `P_Process/tools/import_bit_ledger.py --source <repository>
--pandoc <executable>`. Unicode equations remain in their original notation;
heading levels are adapted for the reader's contents list. The original PDF,
Markdown download, figures and all tracked repository files in the source archive
are preserved byte for byte and recorded in the import receipt. This import does
not create a Vietnamese translation or claim an independent mathematical review.

IPO System Mapping and Discovery Mechanisms use complete English Markdown sources.
Import with `P_Process/tools/import_mechanism_papers.py` from their clean public
checkouts and the reviewed ISM release ZIP. Original PDF and Markdown bytes remain
unchanged; only heading levels and Discovery's rendering directives are adapted
for the web. Discovery figures are exported from its original PDF renderer and
saved ledger. Publication receipts retain source commits and asset hashes.
