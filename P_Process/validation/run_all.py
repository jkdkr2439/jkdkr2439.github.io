"""Single fail-closed source gate for humans, agents, and CI."""

from __future__ import annotations

import json
from pathlib import Path

from P_Process.validation.canvas import validate_canvas
from P_Process.validation.books import validate_books
from P_Process.validation.companion import validate_companion
from P_Process.validation.article_media import validate_article_media
from P_Process.validation.editorial_markup import validate_editorial_markup
from P_Process.validation.platform import validate_platform_registry
from P_Process.validation.products import validate_products
from P_Process.validation.seo import validate_seo
from P_Process.validation.site import validate_site
from P_Process.validation.video_catalog import validate_video_catalog
from P_Process.validation.source import validate_sources
from P_Process.validation.research import validate_research
from P_Process.validation.topology import validate_root


ROOT = Path(__file__).resolve().parents[2]


def collect_failures(root: Path = ROOT) -> list[str]:
    baseline = json.loads(
        (root / "O_Output/fixtures/baseline.json").read_text(encoding="utf-8")
    )
    gates = (
        ("topology", validate_root(root)),
        ("platform", validate_platform_registry(root)),
        ("research", validate_research(root)),
        ("video-catalog", validate_video_catalog(root)),
        ("products", validate_products(root)),
        ("source", validate_sources(root, baseline)),
        ("article-media", validate_article_media(root)),
        ("editorial-markup", validate_editorial_markup(root)),
        ("seo", validate_seo(root)),
        ("canvas", validate_canvas()),
        ("books", validate_books(root)),
        ("companion", validate_companion(root)),
        ("site", validate_site()),
    )
    return [f"{gate}: {failure}" for gate, failures in gates for failure in failures]


def main() -> None:
    failures = collect_failures()
    if failures:
        print("SOURCE GATES: FAIL")
        for failure in failures:
            print(f"- {failure}")
        raise SystemExit(1)
    print("SOURCE GATES: PASS")


if __name__ == "__main__":
    main()
