# Quantum article: reading edition before the video link

## Identity

- Slug: `hieu-lam-can-ban-luong-tu`.
- VI owner: `D_Data/content/posts/2026-11-28-hieu-lam-can-ban-luong-tu.md`.
- EN owner: `D_Data/content/english/hieu-lam-can-ban-luong-tu.md`.
- Media: `D_Data/media/assets/images/hieu-lam-can-ban-luong-tu/thumbnail-{vi,en}.png`.
- Intended composed route: `/writing/hieu-lam-can-ban-luong-tu/`.
- Episode script source: `D:/Work/danh-nghia-he/episodes/hieu-lam-can-ban-luong-tu/`.

## Reading behavior

Full 24-section scripts retained verbatim, including the corrected probability framing in sections 16/17/21. Added native MathML and explanatory reading notes after the relevant sections; these additions do not rewrite the source narration. Paired block order and CSS subgrid keep the two columns aligned. Mobile stacks VI then EN with language anchors.

`video_essay: true` enables the existing bilingual reading view without requiring a published YouTube identity. `youtube_url: null` displays an honest pending-video notice. No fake URL, empty embed, or VideoObject markup. Published video catalog remains unchanged until a real video exists.

## When the URL becomes available

1. Replace the **single** `youtube_url: null` field in the VI post with the canonical `https://www.youtube.com/watch?v=...` URL. The shared bilingual notice becomes the watch link; no need to edit two article bodies.
2. To list the new video in `/media/`, add a complete real entry to `D_Data/platform/media/videos.json` following its contract: valid video ID, verified URL/title, owned catalog thumbnail, article slug, unique ordering, duration if known. Do not use a provisional identity or claim a publish time that has not been checked.
3. Update the episode SEO description with the live article URL only after publication is verified. Chapters must come from the final regenerated narration timeline.
4. Validate and rebuild through the normal article runbook; publish only within the user's explicit deployment instruction.

## Changes in shared display

- `page.video_essay` is an additional trigger for the bilingual post layout and stylesheet; existing `page.video_id` behavior remains.
- The pending/watch notice is owned by the post layout, with the URL owned by VI article front matter.
- Optional `page.image` creates share-image metadata and a large Twitter summary; articles without it retain their current behavior.
- Equations use browser-native MathML, no CDN or runtime math service. Long formulas scroll within their own focusable region, never expand the viewport.

## Import and QA

`python -B -m P_Process.tools.prepare_quantum_article --episode <episode-directory>` performs the explicit first import and refuses to overwrite different authored content. For later editorial changes, edit canonical owners deliberately rather than rerunning an overwrite import.

Evidence: `O_Output/reports/quantum-article-import.json`, `article-hieu-lam-can-ban-luong-tu.json`, and `quantum-article-browser/` after the checks run. This spec does not claim deployment has occurred.

## Video linked — 2026-11-29

User supplied https://www.youtube.com/watch?v=YU3Ll9LFHmg. Verified title and channel through YouTube oEmbed. Updated the shared article watch link and added the video to the catalog with its owned thumbnail and bilingual reading link. Duration and publication timestamp remain null because they were not verified. The original channel-wide observation date remains unchanged; this individual entry was verified on 2026-11-29.
