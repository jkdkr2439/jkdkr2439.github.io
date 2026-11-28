"""Explicit import of the approved quantum essay; owned data only, no deployment.

Preserves every script paragraph verbatim and adds aligned MathML reading aids.
Once authored, the canonical article is edited directly; reruns refuse overwrite.
"""
from pathlib import Path
import argparse
import hashlib
import html
import json
import re
import shutil

ROOT = Path(__file__).resolve().parents[2]
SLUG = 'hieu-lam-can-ban-luong-tu'

def t(value):
    return '<mtext>' + html.escape(str(value)) + '</mtext>'

def n(value):
    return '<mn>' + str(value) + '</mn>'

def op(value):
    return '<mo>' + html.escape(value) + '</mo>'

def row(*args):
    return '<mrow>' + ''.join(args) + '</mrow>'

def frac(a, b):
    return '<mfrac>' + a + b + '</mfrac>'

def prob(label):
    return row('<mi>P</mi>', op('('), t(label), op(')'))

def math(expr, alt):
    return '<math xmlns="http://www.w3.org/1998/Math/MathML" display="block" aria-label="' + html.escape(alt, quote=True) + '">' + expr + '</math>'

def box(code, equations, vi, en, lang):
    label = 'Công thức' if lang == 'vi' else 'Formula'
    formula = ''.join(math(expr, alt) for expr, alt in equations)
    return f'<div class="essay-equation"><span class="equation-label">{label} · {code}</span><div class="equation-scroll" tabindex="0" role="region" aria-label="{label} {code}">{formula}</div><p class="equation-note">{html.escape(vi if lang == "vi" else en)}</p></div>'

def aids(lang):
    half = frac(n(1), n(2))
    fifth = frac(n(1), n(5))
    tenth = frac(n(1), n(10))
    values = {}
    def add(section, code, eqs, vi, en):
        values[section] = box(code, eqs, vi, en, lang)
    add(2, 'F01', [(row(prob('Y = L'), op('='), prob('Y = R'), op('='), half), 'P(Y=L)=P(Y=R)=1/2')],
        'L/R là má trái/phải từ cơ thể B; xác suất ngang nhau do đồng xu công bằng.',
        "L/R are B's left/right cheeks; equal probabilities follow from the fair coin.")
    add(5, 'F02–F03', [(t('Y = f(H, M, X)'), 'Y=f(H,M,X)'), (row(prob('Y = L | H = R'), op('='), half), 'P(Y=L given H=R)=1/2')],
        'H: tay dùng; M: động tác; X: vị trí. Đẳng thức xác suất chỉ áp dụng trong luật chọn bên má trước rồi dùng tay phải thực hiện.',
        'H: hand; M: movement; X: position. The probability equality applies to the stipulated rule: select the cheek first, then implement it with the right hand.')
    sigma = '<munder><mo>∑</mo>' + t('h,m,x') + '</munder>'
    add(6, 'F04', [(row(prob('Y = y | I'), op('='), sigma, prob('Y = y | h,m,x,I'), prob('h,m,x | I')), 'P(Y=y given I) = sum over h,m,x of P(Y=y given h,m,x,I) times P(h,m,x given I)')],
        'I là thông tin hiện có. Tổng dùng các nhóm cấu hình rời rạc và giữ quan hệ phụ thuộc giữa các biến; không giả định chúng độc lập.',
        'I is available information. The sum uses discrete configuration bins and retains dependencies between variables; independence is not assumed.')
    add(7, 'F05', [(t('q_B(Y = L | I) = 0.8'), "B's illustrative belief: 0.8"), (row(prob('Y = L | I'), op('='), n('0.5')), 'Fair-coin model: 0.5')],
        '0,8 chỉ là niềm tin minh họa của B. Thông tin I ở đây chưa tiết lộ đồng xu.',
        '0.8 is an illustrative belief held by B. Information I does not reveal the coin result.')
    add(8, 'F06', [(t('V = R(p₁ − p₀) − C(E)'), 'Incremental expected value equals reward times improvement in success probability minus effort cost'), (t('p₁ = p₀ = 1/2  ⇒  V = −C(E)'), 'No improvement means negative effort cost')],
        'V là lợi ích tăng thêm của việc phân tích. Chi phí C(E) phải cùng đơn vị lợi ích với phần thưởng R, không lấy tiền trừ trực tiếp số joule.',
        'V is the incremental value of analysis. C(E) must use the same utility units as reward R, not raw joules subtracted from money.')
    add(9, 'F07–F08', [(row(prob('J = j, Y = y'), op('='), fifth, op('×'), half, op('='), tenth), 'Joint probability = 1/5 times 1/2 = 1/10'), (t('No slap / Không bị tát: 4/5'), 'No slap: 4/5')],
        'J là người được chọn. Bảng cá nhân có xác suất 4/5 không bị tát, 1/10 má trái và 1/10 má phải.',
        'J is the selected person. Personal outcomes have probabilities 4/5 for no slap, 1/10 for the left cheek, and 1/10 for the right.')
    add(10, 'F09', [(row(prob('Y = L | J = j'), op('='), frac(tenth, fifth), op('='), half), 'Conditional probability = (1/10)/(1/5) = 1/2')],
        'Biết chắc mình được chọn làm thay đổi câu hỏi và mẫu số, không thay đổi tính công bằng của đồng xu.',
        'Knowing you were selected changes the question and denominator, not the fairness of the coin.')
    signal = 'đau trái' if lang == 'vi' else 'left pain'
    add(11, 'F10', [(row(prob('Y = L | O = ' + signal), op('='), n(1)), 'P(left given perfect left-pain indication)=1')],
        'Chỉ đúng với giả định dấu hiệu nhận diện hoàn hảo trong ví dụ; đây là cập nhật thông tin cổ điển.',
        'This assumes perfect side identification in the example; it is a classical information update.')
    context = 'kết quả | cách chuẩn bị, bố trí đo' if lang == 'vi' else 'outcome | preparation, measurement'
    add(16, 'F00 · F12', [(prob(context), 'Probability of the outcome for a specified preparation and measurement arrangement'), (row(prob('y'), op('='), '<msup>' + row(op('|'), t('a₁(y) + a₂(y)'), op('|')) + n(2) + '</msup>'), 'P(y)=absolute value of a1(y)+a2(y), squared')],
        'Đầu ra vẫn là xác suất. Biên độ chứa cả quan hệ pha; ký hiệu điều kiện không khẳng định mọi phép đo không tương thích có chung một bảng giá trị ẩn.',
        'The output is still probability. Amplitudes retain relative phase; the contextual notation does not assert one hidden-value table for all incompatible measurements.')
    p1 = row(prob('D₁'), op('='), '<msup><mi>cos</mi>' + n(2) + '</msup>', op('('), frac('<mi>φ</mi>', n(2)), op(')'))
    p2 = row(prob('D₂'), op('='), '<msup><mi>sin</mi>' + n(2) + '</msup>', op('('), frac('<mi>φ</mi>', n(2)), op(')'))
    add(17, 'F13', [(p1, 'P(D1)=cos squared(phi/2)'), (p2, 'P(D2)=sin squared(phi/2)'), (t('φ = 0 → (1,0);  φ = π → (0,1)'), 'Phase zero yields (1,0); phase pi yields (0,1)')],
        'Mô hình bộ trộn lý tưởng, không phải dữ liệu đo. Đo đường đi và đo sau kết hợp thực hiện trên các lần thử riêng; hai xác suất đầu ra luôn cộng thành 1.',
        'Ideal recombiner model, not measured data. Path and recombination measurements use separate trials; the two output probabilities always sum to 1.')
    return values

REFERENCES = [
    ('Schrödinger (1935), bản dịch Trimmer (1980), §§5–6', 'Schrödinger (1935), Trimmer translation (1980), §§5–6', 'https://personal.lse.ac.uk/robert49/teaching/partiii/pdf/SchroedingerPresentSituation1935%281980trans%29.pdf'),
    ('Feynman: hành vi lượng tử và biên độ', 'Feynman: quantum behavior and amplitudes', 'https://www.feynmanlectures.caltech.edu/III_01.html'),
    ('IBM Quantum: trạng thái cộng/trừ và phép Hadamard', 'IBM Quantum: plus/minus states and Hadamard', 'https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/single-systems/quantum-information'),
    ('Buks và cộng sự (1998): bộ dò đường đi', 'Buks et al. (1998): which-path detector', 'https://buks.net.technion.ac.il/files/2012/07/physicab.pdf'),
    ('JCGM: phép đo', 'JCGM: measurement', 'https://jcgm.bipm.org/vim/en/2.1.html'),
    ('JCGM: hiệu chuẩn', 'JCGM: calibration', 'https://jcgm.bipm.org/vim/en/2.39.html'),
    ('Lịch sử sách của Dirac', "History of Dirac's textbook", 'https://mprl-series.mpg.de/studies/2/11/index.html'),
    ('Từ nguyên superposition', 'Etymology of superposition', 'https://www.dictionnaire-academie.fr/article/A9S3439'),
    ('Max Born: giải Nobel và diễn giải thống kê', 'Max Born: Nobel Prize and statistical interpretation', 'https://www.nobelprize.org/prizes/physics/1954/born/facts/'),
]

def new(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.read_text(encoding='utf-8') != content:
        raise ValueError(f'Refusing to overwrite existing authored content: {path}')
    path.write_text(content, encoding='utf-8')

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--episode', type=Path, required=True)
    args = parser.parse_args()
    episode = args.episode.resolve()
    summaries = {
        'vi': 'Hiểu lầm vật lý lượng tử qua con mèo Schrödinger, chồng chập, phép đo và giao thoa: phân biệt dữ liệu, xác suất và cách diễn giải thực tại.',
        'en': 'Quantum misconceptions through Schrödinger’s cat, superposition, measurement and interference: separating evidence, probabilities and interpretations.'}
    q = lambda value: json.dumps(value, ensure_ascii=False)
    titles = {}
    records = {}
    for lang in ('vi','en'):
        source = episode / f'essay-{lang}.md'
        raw = source.read_text(encoding='utf-8').strip()
        titles[lang], body = raw.split('\n',1)
        titles[lang] = titles[lang].lstrip('# ').strip()
        pieces = re.split(r'(?m)(?=^## \d+\. )', body.strip())
        chapters = [p.strip() for p in pieces if p.strip()]
        assert len(chapters) == 24
        cards = aids(lang)
        chunks = []
        for index, chapter in enumerate(chapters, 1):
            chunks.append(chapter)
            if index in cards:
                chunks.append(cards[index])
        intro = ('Bài đọc song ngữ từ kịch bản video. Các ví dụ tát và bộ giao thoa lý tưởng là mô hình minh họa, không phải số liệu thực nghiệm mới.' if lang == 'vi' else 'A bilingual reading edition of the video script. The slap examples and ideal interferometer are illustrative models, not new experimental datasets.')
        hero = f'![{titles[lang]}](/assets/images/{SLUG}/thumbnail-{lang}.png)'
        refs = '\n'.join(f'- [{vi if lang == "vi" else en}]({url})' for vi,en,url in REFERENCES)
        tail = '## Nguồn đọc thêm' if lang == 'vi' else '## Further reading'
        caution = ('Câu hỏi được tái dựng của Schrödinger trong mục 19 là diễn giải, không phải trích nguyên văn. Chưa xác định được người đầu tiên dùng thuật ngữ trong lượng tử hoặc người đầu tiên dịch sang tiếng Việt.' if lang == 'vi' else 'The reconstructed Schrödinger question in section 19 is a paraphrase, not a quotation. The first quantum use of the term and the first Vietnamese translator have not been established here.')
        output_body = '\n\n'.join([hero, intro, *chunks, tail, refs, caution])+'\n'
        for paragraph in body.strip().split('\n\n'):
            assert paragraph in output_body, 'Script text omitted or rewritten'
        records[lang] = {'source': str(source), 'sha256': hashlib.sha256(source.read_bytes()).hexdigest(), 'paragraphs_preserved': True, 'body': output_body}
    vi_meta = f'''---
layout: post
title: {q(titles['vi'])}
title_en: {q(titles['en'])}
date: 2026-11-28
tag: "Video và nhận thức luận"
tag_en: "Video essays"
excerpt_text: {q(summaries['vi'])}
seo_description: {q(summaries['vi'])}
credit_name: "Kevin T.N"
video_essay: true
youtube_url: null
image: "/assets/images/{SLUG}/thumbnail-vi.png"
image_alt: "Lượng tử: hiểu sai từ đâu? Sơ đồ hai đường đi và câu hỏi về xác suất."
---

'''
    en_meta = f'''---
slug_key: {SLUG}
source_note: "Author-approved English episode script, preserved in full with aligned mathematical reading aids."
translation_gate: "24 paired sections; source paragraphs retained verbatim; equations and references aligned."
---

'''
    new(ROOT / f'D_Data/content/posts/2026-11-28-{SLUG}.md',vi_meta+records['vi'].pop('body'))
    new(ROOT / f'D_Data/content/english/{SLUG}.md',en_meta+records['en'].pop('body'))
    media = ROOT / f'D_Data/media/assets/images/{SLUG}'
    media.mkdir(parents=True,exist_ok=True)
    for lang in ('vi','en'):
        dest = media / f'thumbnail-{lang}.png'
        src = episode / 'packaging' / dest.name
        if dest.exists() and dest.read_bytes() != src.read_bytes():
            raise ValueError(f'Refusing to overwrite media: {dest}')
        shutil.copyfile(src,dest)
    report = {'slug':SLUG,'sources':records,'youtube_url':None,'canonical_url':f'https://jkdkr2439.github.io/writing/{SLUG}/','publication_status':'prepared_not_deployed'}
    out=ROOT/'O_Output/reports/quantum-article-import.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('Prepared full bilingual article with aligned native MathML and pending video URL.')

if __name__ == '__main__':
    main()
