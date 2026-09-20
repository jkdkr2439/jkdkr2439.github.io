"""Render the canonical book catalog and table-of-contents pages."""

from __future__ import annotations

from html import escape
import json
from pathlib import Path


SITE_URL = "https://jkdkr2439.github.io"
AUTHOR = "Kevin T.N"


def _json_script(value: dict) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def _head(*, title: str, description: str, route: str, image: str, structured_data: dict) -> str:
    canonical = f"{SITE_URL}{route}"
    image_url = f"{SITE_URL}/canvas/{image}"
    return f"""<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'nonce-dnh-books'; style-src 'self'; img-src 'self' data:; object-src 'none'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description, quote=True)}">
<link rel="canonical" href="{escape(canonical, quote=True)}">
<meta property="og:type" content="website">
<meta property="og:title" content="{escape(title, quote=True)}">
<meta property="og:description" content="{escape(description, quote=True)}">
<meta property="og:url" content="{escape(canonical, quote=True)}">
<meta property="og:image" content="{escape(image_url, quote=True)}">
<script type="application/ld+json" nonce="dnh-books">{_json_script(structured_data)}</script>
<link rel="icon" href="/favicon.svg">
<link rel="stylesheet" href="/canvas/D_Display/platform/books/pages.css">
</head>"""


def _masthead() -> str:
    return """<header class="book-site-header">
  <a class="book-site-name" href="/">Danh Nghĩa Hệ</a>
  <nav aria-label="Điều hướng chính"><a href="/writing/">Bài viết</a><a aria-current="page" href="/books/">Sách</a></nav>
</header>"""


def _book_card(book: dict) -> str:
    return f"""<a class="book-card" href="{escape(book['detail_route'], quote=True)}">
  <img src="/canvas/{escape(book['cover'], quote=True)}" width="360" height="540" loading="lazy" decoding="async" alt="Bìa sách {escape(book['title']['vi'], quote=True)}">
  <span class="book-card-copy"><strong>{escape(book['title']['vi'])}</strong><span>{escape(book['summary']['vi'])}</span></span>
  <span class="book-card-meta"><span>{book['page_count']} trang</span><b>{escape(book['price_label']['vi'])}</b></span>
</a>"""


def _render_index(catalog: dict) -> str:
    description = "Tủ sách Kevin T.N: nhận thức luận, giải cấu trúc, tư duy hệ thống và trí năng máy."
    books = catalog["books"]
    structured = {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": "Tủ sách Kevin T.N",
        "url": f"{SITE_URL}/books/",
        "numberOfItems": len(books),
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": index,
                "url": f"{SITE_URL}{book['detail_route']}",
                "name": book["title"]["vi"],
            }
            for index, book in enumerate(books, 1)
        ],
    }
    head = _head(
        title="Tủ sách · Danh Nghĩa Hệ",
        description=description,
        route="/books/",
        image=books[0]["cover"],
        structured_data=structured,
    )
    cards = "\n".join(_book_card(book) for book in books)
    return f"""{head}
<body>
{_masthead()}
<main class="book-index">
  <header class="book-index-intro"><span>Tủ sách · Kevin T.N</span><h1>Tám cuốn, tám bản đồ để đọc thực tại.</h1><p>{escape(description)}</p></header>
  <section class="book-grid" aria-label="Danh sách sách">{cards}</section>
</main>
<footer class="book-site-footer"><span>Danh · Nghĩa · Hệ</span><a href="mailto:jkdkr2439@gmail.com">jkdkr2439@gmail.com</a></footer>
</body>
</html>
"""


def _toc(entries: list[dict]) -> str:
    rows = []
    for entry in entries:
        kind = entry.get("kind", "section")
        depth = min(max(int(entry.get("depth", 0)), 0), 3)
        page = entry.get("page")
        page_html = f'<span class="toc-page">{page}</span>' if page is not None else ""
        rows.append(
            f'<li class="toc-entry toc-{escape(kind, quote=True)}" data-depth="{depth}">'
            f'<span class="toc-title">{escape(entry["title"])}</span>{page_html}</li>'
        )
    return "\n".join(rows)


def _render_detail(book: dict, detail: dict) -> str:
    title = book["title"]["vi"]
    route = book["detail_route"]
    description = book["summary"]["vi"]
    structured = {
        "@context": "https://schema.org",
        "@type": "Book",
        "name": title,
        "author": {"@type": "Person", "name": AUTHOR},
        "url": f"{SITE_URL}{route}",
        "image": f"{SITE_URL}/canvas/{book['cover']}",
        "inLanguage": "vi",
        "numberOfPages": book["page_count"],
        "description": description,
        "offers": {
            "@type": "Offer",
            "priceCurrency": "VND",
            "price": book["price"],
            "availability": "https://schema.org/InStock",
            "url": f"mailto:jkdkr2439@gmail.com?subject={title}",
        },
    }
    head = _head(
        title=f"{title} · Mục lục",
        description=f"Mục lục đầy đủ của {title}. {description}",
        route=route,
        image=book["cover"],
        structured_data=structured,
    )
    return f"""{head}
<body>
{_masthead()}
<main class="book-detail">
  <nav class="book-crumb" aria-label="Đường dẫn"><a href="/books/">Tủ sách</a><span>/</span><span>{escape(title)}</span></nav>
  <article class="book-hero">
    <img class="book-hero-cover" src="/canvas/{escape(book['cover'], quote=True)}" width="360" height="540" alt="Bìa sách {escape(title, quote=True)}">
    <div class="book-hero-copy"><span class="book-overline">Sách của Kevin T.N</span><h1>{escape(title)}</h1><p>{escape(description)}</p>
      <dl><div><dt>Độ dài</dt><dd>{book['page_count']} trang</dd></div><div><dt>Mục lục</dt><dd>{book['entry_count']} đề mục</dd></div><div><dt>Giá</dt><dd>{escape(book['price_label']['vi'])}</dd></div></dl>
      <a class="book-contact-button" href="mailto:jkdkr2439@gmail.com?subject={escape(title, quote=True)}">Liên hệ mua sách</a>
    </div>
  </article>
  <section class="book-toc" aria-labelledby="toc-heading"><header><span>Trong sách có gì?</span><h2 id="toc-heading">Mục lục</h2><p>{book['entry_count']} đề mục, giữ nguyên thứ tự của ấn bản cuối.</p></header><ol>{_toc(detail['toc'])}</ol></section>
</main>
<footer class="book-site-footer"><a href="/books/">← Trở lại tủ sách</a><a href="mailto:jkdkr2439@gmail.com">jkdkr2439@gmail.com</a></footer>
</body>
</html>
"""


def build_books(root: Path, destination: Path) -> int:
    catalog = json.loads((root / "D_Data/platform/books/catalog.json").read_text(encoding="utf-8"))
    books_root = destination / "books"
    books_root.mkdir(parents=True, exist_ok=True)
    (books_root / "index.html").write_text(_render_index(catalog), encoding="utf-8", newline="\n")

    routes = ["/books/"]
    for book in catalog["books"]:
        detail = json.loads((root / book["detail"]).read_text(encoding="utf-8"))
        if detail.get("id") != book["id"] or len(detail.get("toc", [])) != book["entry_count"]:
            raise ValueError(f"Book detail does not match catalog: {book['id']}")
        page = destination.joinpath(*Path(book["detail_route"].strip("/")).parts, "index.html")
        page.parent.mkdir(parents=True, exist_ok=True)
        page.write_text(_render_detail(book, detail), encoding="utf-8", newline="\n")
        routes.append(book["detail_route"])

    urls = "\n".join(f"  <url><loc>{SITE_URL}{escape(route)}</loc></url>" for route in routes)
    (books_root / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n',
        encoding="utf-8",
        newline="\n",
    )
    return len(routes) + 1
