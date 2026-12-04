"""Import the author's Markdown edition and byte-identical PDF into Research.

Run explicitly, before publication; never run as part of the site build.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from P_Process.validation.research import References


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', type=Path, required=True)
    parser.add_argument('--pandoc', required=True)
    args = parser.parse_args()
    source = args.source.resolve()
    target = ROOT / 'D_Data/research/the-bit-ledger'
    target.mkdir(parents=True, exist_ok=True)
    text = (source / 'paper.md').read_text(encoding='utf-8')
    lines = text.splitlines()
    assert lines[0] == '# The Bit Ledger'
    assert lines[1] == '## How much memory does a private service need?'
    assert lines[2].startswith('Kevin T. N.')
    body = '\n'.join(lines[3:])
    # Only the heading levels change. The site header supplies the first 3 lines.
    body = re.sub(r'^## (?=[1-9]\s)', '# ', body, flags=re.M)
    body = re.sub(r'^### (Abstract|References|Research record)$', r'# \1', body, flags=re.M)
    rendered = subprocess.run(
        [args.pandoc, '--from=gfm', '--to=html5', '--section-divs', '--wrap=none'],
        input=body, text=True, encoding='utf-8', capture_output=True, check=True,
    ).stdout
    for name in ('flow', 'curve'):
        needle = f'<img src="figures/{name}.svg"'
        assert rendered.count(needle) == 1
        rendered = rendered.replace(needle, f'<img id="fig-{name}" src="figures/{name}.svg"')
        rendered = re.sub(
            rf'<p>(<img id="fig-{name}"[^>]+>)</p>',
            r'<figure class="publication-figure">\1</figure>', rendered,
        )
    resources = '''<aside class="paper-release" aria-label="Repository and reproducibility">
<p><a href="https://github.com/jkdkr2439/the-bit-ledger">Public GitHub repository ↗</a> · <a href="paper.md" download>Original Markdown ↓</a> · <a href="checks.json">Recorded numerical checks</a></p>
</aside>\n'''
    (target / 'content-en.html').write_text(resources + rendered, encoding='utf-8')
    shutil.copyfile(source / 'The_Bit_Ledger.pdf', target / 'paper-en.pdf')
    shutil.copyfile(source / 'paper.md', target / 'paper.md')
    shutil.copyfile(source / 'results/checks.json', target / 'checks.json')
    (target / 'figures').mkdir(exist_ok=True)
    for name in ('flow.svg', 'curve.svg'):
        shutil.copyfile(source / 'figures' / name, target / 'figures' / name)
    names = subprocess.check_output(['git', 'ls-files', '-z'], cwd=source).decode('utf-8').split('\0')
    names = sorted(filter(None, names))
    with zipfile.ZipFile(target / 'source-and-verification.zip', 'w', compression=zipfile.ZIP_DEFLATED) as bundle:
        for name in names:
            # Fixed dates make repeat imports byte-identical.
            info = zipfile.ZipInfo(name, date_time=(2026, 12, 4, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            bundle.writestr(info, (source / name).read_bytes())
    parsed = References()
    parsed.feed(resources + rendered)
    assert parsed.sections == 12, parsed.sections
    assert len(parsed.ids) == len(set(parsed.ids))
    receipt = {
        'source_project': 'the-bit-ledger', 'edition': '2026-12-04',
        'source_commit': subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=source).decode().strip(),
        'source_sha256': digest(source / 'paper.md'),
        'original_pdf_sha256': digest(source / 'The_Bit_Ledger.pdf'),
        'files': {'paper-en.pdf': digest(target / 'paper-en.pdf')},
        'languages': {'en': {key: getattr(parsed, key) for key in ('sections', 'math', 'paragraphs')}},
        'import_scope': 'Full author Markdown text, with title/subtitle/byline supplied by the page header; heading levels adapted for navigation. Original Unicode equations, tables, figures and references retained. Repository links are an editorial resource block. Original PDF and archived tracked files unchanged.',
        'verification_scope': 'Calculator unit tests and supplied PDF verification passed locally. Numerical results are author-supplied synthetic checks, not an independent proof or priority review.',
        'archive_files': {name: digest(source / name) for name in names},
        'asset_hashes': {str(p.relative_to(target)).replace('\\', '/'): digest(p) for p in sorted(target.rglob('*')) if p.is_file() and p.name != 'import-receipt.json'},
    }
    (target / 'import-receipt.json').write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'target': str(target), 'sections': parsed.sections, 'archive_files': len(names)}))


if __name__ == '__main__':
    main()
