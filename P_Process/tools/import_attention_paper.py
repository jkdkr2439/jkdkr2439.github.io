"""Import the complete English manuscript and its aligned Vietnamese translation.

Run explicitly with --source pointing to the author's paper directory.
No network access or changes to the supplied English PDF/manuscript.
The release builder consumes the resulting checked-in snapshots.
"""
import argparse
import hashlib
from html import escape
import json
from pathlib import Path
import re
import shutil
import zipfile

ROOT = Path(__file__).resolve().parents[2]
SLUG = 'attention-agency-free-will'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def markup(value):
    return ''.join(
        '<a href="'+escape(part, quote=True)+'">'+escape(part)+'</a>'
        if part.startswith(('https://', 'http://')) else escape(part)
        for part in re.split(r'(https?://[^\s]+)', value)
    ).replace('\n', '<br>')


def convert(text, lang):
    blocks = text.strip().split('\n\n')
    special = {
        'Abstract': 'abstract', 'Tóm tắt': 'abstract',
        'Note on the cited version': 'cited-version',
        'Ghi chú về phiên bản được trích dẫn': 'cited-version',
        'References': 'references', 'Tài liệu tham khảo': 'references',
    }
    out = []; sections = 0; paragraphs = 0; active = False
    for block in blocks[2:]:
        match = re.match(r'^(\d+)\. ', block)
        anchor = f'section-{match[1]}' if match else special.get(block)
        if anchor:
            if active:
                out.append('</section>')
            out.append(f'<section class="level1" id="{anchor}"><h1>{escape(block)}</h1>')
            active = True; sections += 1
        else:
            assert active, 'Text outside a manuscript section'
            out.append('<p>'+markup(block)+'</p>')
            paragraphs += 1
    out.append('</section>')
    return '\n'.join(out)+'\n', {'sections': sections, 'paragraphs': paragraphs, 'math': 0}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', type=Path, required=True)
    args = parser.parse_args()
    source = args.source
    texts = {
        'en': (source/'manuscript.txt').read_text(encoding='utf-8'),
        'vi': (source/'manuscript-vi.txt').read_text(encoding='utf-8'),
    }
    aligned = {lang: text.strip().split('\n\n') for lang, text in texts.items()}
    assert len(aligned['en']) == len(aligned['vi']), 'Paragraph alignment changed'
    for index, (en, vi) in enumerate(zip(aligned['en'], aligned['vi'])):
        if index > 5:
            assert re.findall(r'\d+', en.replace('October', '10')) == re.findall(r'\d+', vi), f'Numeric locator mismatch at block {index}'
    dest = ROOT/'D_Data/research'/SLUG
    dest.mkdir(parents=True, exist_ok=True)
    receipt = {
        'source_project': 'Attention-Free-Will-Audit-20261129',
        'edition': '1.0', 'imported_on': '2026-11-30',
        'source_sha256': digest(source/'manuscript.txt'),
        'original_pdf_sha256': digest(source/'output/pdf/Kevin_TN_Attention_Agency_and_Free_Will.pdf'),
        'aligned_blocks': len(aligned['en']),
        'languages': {}, 'files': {},
        'translation': 'Complete Vietnamese translation; one-to-one source block alignment; citations and locators retained. English PDF unchanged.',
    }
    pdfs = {
        'en': 'Kevin_TN_Attention_Agency_and_Free_Will.pdf',
        'vi': 'Kevin_TN_Chu_Y_Nang_Luc_Chu_The_va_Tu_Do_Y_Chi.pdf',
    }
    for lang in ['vi', 'en']:
        html, counts = convert(texts[lang], lang)
        (dest/f'content-{lang}.html').write_text(html, encoding='utf-8')
        (dest/f'manuscript-{lang}.txt').write_text(texts[lang], encoding='utf-8')
        receipt['languages'][lang] = counts
        shutil.copy2(source/'output/pdf'/pdfs[lang], dest/f'paper-{lang}.pdf')
        receipt['files'][f'paper-{lang}.pdf'] = digest(dest/f'paper-{lang}.pdf')
    notes = (
        'Vietnamese translation prepared 30 November 2026 from the complete author manuscript.\n'
        'agency: năng lực chủ thể; agent: chủ thể hành động; subject: chủ thể; '
        'sourcehood: tư cách nguồn khởi phát; contextual emergence: sự nổi sinh theo bối cảnh; '
        'ownership: tính thuộc về chủ thể; reasons-responsiveness: khả năng đáp ứng các lý do.\n'
        'The original English manuscript and PDF remain unchanged. Reference titles remain in their original language. '
        'Page and footnote citations to Jennings refer to her author manuscript, as specified in the article endnote.\n'
        'This archive contains authoring sources and publication checks, not an independent peer-review certificate.\n'
    )
    (dest/'translation-notes.txt').write_text(notes, encoding='utf-8')
    with zipfile.ZipFile(dest/'source-and-verification.zip', 'w', zipfile.ZIP_DEFLATED) as z:
        for filename in ['manuscript.txt', 'manuscript-vi.txt', 'references.bib', 'build_pdf.py', 'build_pdf_vi.py']:
            z.write(source/filename, filename)
        for lang in ['en', 'vi']:
            z.write(dest/f'paper-{lang}.pdf', f'paper-{lang}.pdf')
        z.write(dest/'translation-notes.txt', 'README.txt')
        z.write(Path(__file__), 'import_attention_paper.py')
    receipt['asset_hashes'] = {
        p.name: digest(p) for p in sorted(dest.iterdir())
        if p.is_file() and p.name != 'import-receipt.json'
    }
    (dest/'import-receipt.json').write_text(json.dumps(receipt, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(receipt['languages']))


if __name__ == '__main__':
    main()
