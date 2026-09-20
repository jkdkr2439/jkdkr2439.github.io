"""Read-only gate for the Site Canvas book rail."""

from __future__ import annotations

import json
from pathlib import Path
import re


EXPECTED_PRICES = {
    "tam-dinh": 200000,
    "truoc-khi-phan-bien": 350000,
    "doc-he": 350000,
    "ban-do-da-he": 350000,
    "ai-coder": 500000,
    "tam-dinh-luan": 1000000,
    "nhan-thuc-luan-can-ban-cho-loai-nguoi-cac-nguoi": 350000,
    "ban-do-tranh-gianh-dinh-nghia-thuc-tai": 350000,
}


def validate_books(root: Path) -> list[str]:
    failures: list[str] = []
    catalog_path = root / "D_Data/platform/books/catalog.json"
    try:
        catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return ["book catalog is unavailable or invalid"]
    books = catalog.get("books")
    if catalog.get("version") != 2 or not isinstance(books, list) or len(books) != 8:
        return ["book catalog must contain exactly eight v2 entries"]
    ids = [book.get("id") for book in books if isinstance(book, dict)]
    if len(ids) != 8 or len(ids) != len(set(ids)) or any(not value for value in ids):
        failures.append("book ids must be non-empty and unique")
    if set(ids) != set(EXPECTED_PRICES):
        failures.append("book ids do not match the approved eight-book catalog")
    routes: set[str] = set()
    for book in books:
        book_id = book.get("id", "unknown")
        if book.get("price") != EXPECTED_PRICES.get(book_id):
            failures.append(f"{book_id}: price does not match the approved price")
        for field in ("title", "summary", "price_label"):
            value = book.get(field) or {}
            if not value.get("vi") or not value.get("en"):
                failures.append(f"{book_id}: {field} must be bilingual")
        cover = book.get("cover", "")
        if not cover.startswith("D_Data/media/assets/images/books/") or ".." in cover:
            failures.append(f"{book_id}: invalid cover path")
        elif not (root / cover).is_file():
            failures.append(f"{book_id}: cover is missing")

        route = book.get("detail_route", "")
        if route != f"/books/{book_id}/" or route in routes:
            failures.append(f"{book_id}: detail route is invalid or duplicated")
        routes.add(route)

        detail_path = book.get("detail", "")
        expected_detail = f"D_Data/platform/books/details/{book_id}.json"
        if detail_path != expected_detail:
            failures.append(f"{book_id}: detail path is invalid")
            continue
        try:
            detail = json.loads((root / detail_path).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            failures.append(f"{book_id}: detail is missing or invalid")
            continue
        toc = detail.get("toc")
        if detail.get("id") != book_id or detail.get("page_count") != book.get("page_count"):
            failures.append(f"{book_id}: detail identity or page count does not match catalog")
        if not isinstance(toc, list) or len(toc) != book.get("entry_count"):
            failures.append(f"{book_id}: table of contents count does not match catalog")
            continue
        if not re.fullmatch(r"[0-9a-f]{64}", detail.get("source_pdf_sha256", "")):
            failures.append(f"{book_id}: source hash is invalid")
        if detail.get("numbering_audit", {}).get("status") not in {"pass", "pass_structural"}:
            failures.append(f"{book_id}: chapter numbering has not passed audit")
        previous_depth = 0
        for position, entry in enumerate(toc, 1):
            if entry.get("index") != position or not entry.get("title"):
                failures.append(f"{book_id}: invalid toc entry {position}")
                break
            depth = entry.get("depth")
            if not isinstance(depth, int) or depth < 0 or depth > previous_depth + 1:
                failures.append(f"{book_id}: invalid toc depth at entry {position}")
                break
            page = entry.get("page")
            if page is not None and (not isinstance(page, int) or not 1 <= page <= book["page_count"]):
                failures.append(f"{book_id}: invalid toc page at entry {position}")
                break
            previous_depth = depth

        if book_id == "ban-do-da-he":
            titles = [entry.get("title", "") for entry in toc]
            if not any("PHẦN X - CHƯƠNG 86" in title for title in titles):
                failures.append("ban-do-da-he: chapter 86 is missing")
            if any(re.search(r"PHẦN IX\s*-\s*Chương 7[3-7]\b", title, re.IGNORECASE) for title in titles):
                failures.append("ban-do-da-he: obsolete duplicated chapter labels reappeared")
    return failures
