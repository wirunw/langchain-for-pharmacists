#!/usr/bin/env python3
"""Assemble a teaching-slide web app: shell.html + epNN.html content -> ../EPNN-*.html

Usage: python3 build.py ep01 [ep02 ...]   (or: python3 build.py all)

Content file starts with one line:  <!--META {"title":"...","deck":"...","sub":"...","out":"EP01-LangChain.html"} -->
Macros usable inside content:
  {{i:name}}        inline SVG icon (see ICONS)
  {{ROADMAP:n}}     course map of EP01–EP14 with EP n highlighted
  {{SAFETY}}        4 safety cards (PDPA, no-training, ask IT, human review)
  {{CREDIT}}        author card + source credit
"""
import base64, json, pathlib, re, sys

B = pathlib.Path(__file__).resolve().parent
OUT = B.parent

def sv(p):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + p + '</svg>')

ICONS = {
 'pill': '<rect x="3" y="8" width="18" height="8" rx="4" transform="rotate(-35 12 12)"/><path d="M9.5 8.5l5 7"/>',
 'doc': '<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M8 13h8M8 17h6"/>',
 'chat': '<path d="M21 12a8 8 0 0 1-11.5 7.2L4 20l1-4.6A8 8 0 1 1 21 12z"/><path d="M8 11h8M8 14h5"/>',
 'search': '<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/>',
 'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
 'key': '<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M17 6l3 3M15 8l2 2"/>',
 'lock': '<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
 'shield': '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
 'code': '<path d="M8 6l-6 6 6 6M16 6l6 6-6 6"/>',
 'terminal': '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 9l3 3-3 3M12 15h5"/>',
 'gear': '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
 'db': '<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>',
 'book': '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V3H6.5A2.5 2.5 0 0 0 4 5.5z"/><path d="M4 19.5A2.5 2.5 0 0 0 6.5 22H20v-5"/>',
 'user': '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
 'users': '<circle cx="9" cy="8" r="3.5"/><path d="M2 20a7 7 0 0 1 14 0M16 4.5a3.5 3.5 0 0 1 0 7M18 13.5a7 7 0 0 1 4 6.5"/>',
 'check': '<path d="M4 12l5 5L20 6"/>',
 'x': '<path d="M6 6l12 12M18 6L6 18"/>',
 'warn': '<path d="M12 3l10 18H2z"/><path d="M12 10v5M12 18h.01"/>',
 'bulb': '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-4 10.5c.8.8 1 1.5 1 2.5h6c0-1 .2-1.7 1-2.5A6 6 0 0 0 12 3z"/>',
 'link': '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
 'chain': '<rect x="2" y="8" width="9" height="8" rx="4"/><rect x="13" y="8" width="9" height="8" rx="4"/><path d="M9 12h6"/>',
 'cpu': '<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 9h6v6H9zM9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
 'money': '<rect x="2" y="6" width="20" height="12" rx="2"/><circle cx="12" cy="12" r="3"/><path d="M6 12h.01M18 12h.01"/>',
 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'thermo': '<path d="M14 14.8V5a2 2 0 0 0-4 0v9.8a4 4 0 1 0 4 0z"/><path d="M12 11v6"/>',
 'layers': '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
 'scissors': '<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M20 4L8.1 15.9M14.5 14.5L20 20M8.1 8.1L12 12"/>',
 'vector': '<circle cx="5" cy="19" r="2"/><circle cx="12" cy="6" r="2"/><circle cx="19" cy="15" r="2"/><path d="M6.5 17.5L11 7.8M13.6 7.4l4.3 6.2"/>',
 'filter': '<path d="M3 4h18l-7 8v6l-4 2v-8z"/>',
 'flask': '<path d="M9 3h6M10 3v6L4 19a2 2 0 0 0 1.7 3h12.6a2 2 0 0 0 1.7-3L14 9V3"/><path d="M7 15h10"/>',
 'hospital': '<path d="M3 21h18M5 21V7l7-4 7 4v14"/><path d="M12 9v6M9 12h6"/>',
 'clipboard': '<rect x="5" y="4" width="14" height="18" rx="2"/><path d="M9 4V2h6v2M9 11h6M9 15h4"/>',
 'download': '<path d="M12 3v12M7 10l5 5 5-5M4 21h16"/>',
 'play': '<path d="M6 4l14 8-14 8z"/>',
 'folder': '<path d="M3 6a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
 'eye': '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 'robot': '<rect x="4" y="8" width="16" height="12" rx="3"/><path d="M12 8V4M9 13h.01M15 13h.01M9 17h6"/><circle cx="12" cy="3" r="1"/>',
 'target': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
 'puzzle': '<path d="M10 3h4v3a2 2 0 1 0 4 0V3h3v7h-3a2 2 0 1 0 0 4h3v7h-7v-3a2 2 0 1 0-4 0v3H3v-7h3a2 2 0 1 0 0-4H3V3z"/>',
 'refresh': '<path d="M20 11A8 8 0 0 0 6.3 5.7L4 8M4 4v4h4M4 13a8 8 0 0 0 13.7 5.3L20 16M20 20v-4h-4"/>',
 'list': '<path d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01"/>',
 'brain': '<path d="M9 3a3 3 0 0 0-3 3 3 3 0 0 0-2 5 3 3 0 0 0 2 5 3 3 0 0 0 3 3h1V3z"/><path d="M15 3a3 3 0 0 1 3 3 3 3 0 0 1 2 5 3 3 0 0 1-2 5 3 3 0 0 1-3 3h-1V3z"/>',
 'tag': '<path d="M20.6 13.4L13.4 20.6a2 2 0 0 1-2.8 0L3 13V3h10l7.6 7.6a2 2 0 0 1 0 2.8z"/><circle cx="7.5" cy="7.5" r="1.5"/>',
 'bolt': '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
 'upload': '<path d="M12 21V9M7 14l5-5 5 5M4 3h16"/>',
}

EPS = [
 (1, 'รู้จัก LangChain', 'EP01-LangChain.html'),
 (2, 'สมัคร API ของ OpenAI', 'EP02-API-OpenAI.html'),
 (3, 'Chat Models', 'EP03-Chat-Models.html'),
 (4, 'Environment Variable', 'EP04-Environment-Variable.html'),
 (5, 'ค่า Temperature', 'EP05-Temperature.html'),
 (6, 'Prompt Templates & Chain', 'EP06-Prompt-Templates-Chain.html'),
 (7, 'Message Types', 'EP07-Message-Type.html'),
 (8, 'Output Parser', 'EP08-Output-Parser.html'),
 (9, 'Web Search (Built-in Tools)', 'EP09-Web-Search.html'),
 (10, 'RAG', 'EP10-RAG.html'),
 (11, 'Document Loaders', 'EP11-Document-Loaders.html'),
 (12, 'Text Splitters (Chunks)', 'EP12-Text-Splitters.html'),
 (13, 'Embeddings & Vector Stores', 'EP13-Embeddings-Vector-Stores.html'),
 (14, 'Retrievers & Chains', 'EP14-Retrievers-Chains.html'),
]
PHASES = [(1, 'ระยะที่ 1 · ตั้งเครื่องและคุยกับโมเดล'), (6, 'ระยะที่ 2 · ควบคุมคำสั่งและคำตอบ'), (10, 'ระยะที่ 3 · ให้ AI ตอบจากเอกสารของเรา (RAG)')]

def roadmap(n):
    h = ['<div class="road">']
    starts = dict(PHASES)
    for num, name, _ in EPS:
        if num in starts:
            h.append(f'<div class="ph">{starts[num]}</div>')
        c = ' class="cur" aria-current="step"' if num == n else ''
        h.append(f'<a{c}><b>EP{num:02d}</b>{name}</a>')
    h.append('</div>')
    return ''.join(h)

SAFETY = ('<div class="g4">'
 '<div class="card big"><div class="ic r">{{i:lock}}</div><h4>ไม่ใส่ข้อมูลระบุตัวผู้ป่วย</h4><p>ชื่อ HN เลขบัตร เบอร์โทร ต้องตัดออกหรือแทนด้วยรหัสก่อนส่งให้โมเดลเสมอ (PDPA)</p></div>'
 '<div class="card big"><div class="ic">{{i:shield}}</div><h4>ปิดการนำข้อมูลไปฝึกโมเดล</h4><p>ตรวจนโยบายข้อมูลของบัญชี API และตั้งค่าให้ข้อมูลไม่ถูกนำไปใช้ฝึกโมเดล</p></div>'
 '<div class="card big"><div class="ic g">{{i:hospital}}</div><h4>ถาม IT ก่อนเชื่อมระบบ</h4><p>การต่อกับ HIS หรือฐานข้อมูลโรงพยาบาลต้องผ่านฝ่าย IT และนโยบายความปลอดภัยของหน่วยงาน</p></div>'
 '<div class="card big"><div class="ic y">{{i:eye}}</div><h4>ผลทางคลินิกต้องมีคนตรวจ</h4><p>คำตอบเรื่องยา ขนาดยา หรืออันตรกิริยา ต้องให้เภสัชกรตรวจทานก่อนใช้จริงทุกครั้ง</p></div>'
 '</div>')

CREDIT = ('<div class="credit"><img class="m" alt="อ.หมี"><div>'
 '<h4>ผู้จัดทำ: ดร.ภก.วิรุณ เวชศิริ</h4>'
 '<p>คณะเภสัชศาสตร์ มหาวิทยาลัยธรรมศาสตร์ · เอกสารประกอบการอบรม · ห้ามนำไปเผยแพร่โดยไม่ได้รับอนุญาต</p>'
 '<p class="src">แนวคิดหลักสูตร LangChain เบื้องต้นด้วย Python ดัดแปลงจาก KongRuksiam Official (2025)</p>'
 '</div></div>')

def expand(t):
    t = t.replace('{{SAFETY}}', SAFETY).replace('{{CREDIT}}', CREDIT)
    t = re.sub(r'\{\{ROADMAP:(\d+)\}\}', lambda m: roadmap(int(m.group(1))), t)
    def icon(m):
        k = m.group(1)
        if k not in ICONS:
            raise SystemExit(f'unknown icon: {k}')
        return sv(ICONS[k])
    return re.sub(r'\{\{i:([a-z]+)\}\}', icon, t)

def build(name):
    src = (B / f'{name}.html').read_text(encoding='utf-8')
    m = re.match(r'\s*<!--META (\{.*?\}) -->', src, re.S)
    if not m:
        raise SystemExit(f'{name}: missing META line')
    meta = json.loads(m.group(1))
    body = expand(src[m.end():])
    mascot = 'data:image/webp;base64,' + base64.b64encode((B / 'mascot.webp').read_bytes()).decode()
    shell = (B / 'shell.html').read_text(encoding='utf-8')
    out = (shell.replace('{{TITLE}}', meta['title']).replace('{{DECK}}', meta['deck'])
           .replace('{{DECKSUB}}', meta.get('sub', 'อ.หมี · ดร.ภก.วิรุณ เวชศิริ'))
           .replace('{{KEY}}', 'tu-lc-' + name).replace('{{SLIDES}}', body).replace('{{MASCOT}}', mascot))
    leftover = re.findall(r'\{\{[^}]*\}\}', out)
    if leftover:
        raise SystemExit(f'{name}: unexpanded {leftover[:5]}')
    p = OUT / meta['out']
    p.write_text(out, encoding='utf-8')
    n = out.count('class="slide')
    print(f'{name}: {n} slides -> {p.name} ({len(out)//1024} KB)')

if __name__ == '__main__':
    names = sys.argv[1:]
    if names == ['all']:
        names = sorted(p.stem for p in B.glob('ep[0-9][0-9].html'))
    for nm in names:
        build(nm)
