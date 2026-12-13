"""Build the isolated public Products artifact from canonical owners."""

from dataclasses import dataclass
import json
from pathlib import Path
import shutil
from html import escape

from I_Input.products.load import load_products


@dataclass(frozen=True)
class ProductsBuildReport:
    ok: bool
    files: int


def build_products(root: Path, destination: Path) -> ProductsBuildReport:
    root, destination = root.resolve(), destination.resolve()
    payload = load_products(root)
    if destination.exists(): shutil.rmtree(destination)
    destination.mkdir(parents=True)
    for name in ("products.css", "show.js", "exhibit.css"):
        shutil.copy2(root / "D_Display/products" / name, destination / name)
    public = {"version": payload["version"], "products": []}
    for product in payload["products"]:
        source = root / "D_Data/products" / product["source"]
        target = destination / product["source"]
        shutil.copytree(source, target)
        entry = {key: value for key, value in product.items() if key != "source"}
        public["products"].append(entry)
    (destination / "manifest.json").write_text(json.dumps(public, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    template = (root/"D_Display/products/index.html").read_text(encoding="utf8")
    studio, library = [], []
    for p in payload["products"]:
        name, family, summary = [escape(p[x]) for x in ("name","family","summary")]
        def link(key):
            return escape(p["source"]+"/"+p[key])
        case, demo = link("case_study"), link("demo")
        if p.get("film"):
            for key in ("film","poster"):
                if not (destination/link(key)).is_file():
                    raise ValueError(f"Missing {key} for {name}")
            studio.append(f"""<article class="show"><a href="{demo}"><img loading="lazy" src="{link('poster')}" alt="Try {name}"></a>
            <div class="copy"><div class="kicker">{len(studio)+1:02} &nbsp; / &nbsp; {family} &nbsp; / &nbsp; Concept</div><h2>{name}</h2><p>{summary}</p>
            <div class="actions"><a class="button" href="{demo}">Try demo ↗</a><a href="{link('film')}">▶ Film · {escape(p['duration'])}</a></div>
            <a class="case" href="{case}">Read case study →</a></div></article>""")
        else:
            proof = "".join("<li>"+escape(t)+"</li>" for t in p["proof"])
            library.append(f"""<article class="show prototype"><a href="{case}"><img src="{escape(p['source'])}/preview.png" alt="{name} app gallery"></a>
            <div class="copy"><div class="kicker">{family} &nbsp; / &nbsp; {escape(p['status'])}</div><h2>{name}</h2><p>{summary}</p><ul>{proof}</ul>
            <div class="actions"><a class="button" href="{case}">Explore {name} →</a><a href="{demo}">Open demo ↗</a></div></div></article>""")
    result = template.replace("<!--studio-->", "".join(studio)).replace("<!--library-->", "".join(library))
    (destination/"index.html").write_text(result, encoding="utf8")
    return ProductsBuildReport(True, sum(1 for path in destination.rglob("*") if path.is_file()))
