# -*- coding: utf-8 -*-
"""Tạo bản web từ cùng nguồn nội dung (chạy sau build.py)."""
import re, json, html, pathlib, shutil, base64, io
import build as B
ROOT = B.ROOT; OUT = ROOT/'web'; OUT.mkdir(exist_ok=True)
CACHE = 'sotay-dieuduong-v10'
VAR = {'navy2':'var(--navy2)','A':'var(--A)','B':'var(--B)','C':'var(--C)','D':'var(--D)','E':'var(--E)','F':'var(--F)'}
css = (ROOT/'web.css').read_text()
shell = (ROOT/'shell.js').read_text()
css += '''
.paper .box-s{display:inline-block;font-size:12px;font-weight:800;padding:0 6px;border-radius:4px}
.paper .warn-s{background:#fdecea;color:#b3261e;border-left:4px solid #b3261e}.paper .key-s{background:#e8eef6;color:#16324f;border-left:4px solid #16324f}
.paper table.news td,.paper table.news th{padding:6px 4px;font-size:13px;text-align:center}.paper table.news td:first-child{text-align:left}
.paper .paper table.tk td:nth-child(2){font-weight:400}
.paper .qrbox{display:grid;grid-template-columns:150px 1fr;gap:16px;align-items:center;border:1px solid #d5dbe3;border-radius:12px;padding:14px;margin:8px 0 14px}
.paper .qrbox svg{width:150px;height:150px}
@media (max-width:600px){.paper .qrbox{grid-template-columns:1fr}.paper table.news td,.paper table.news th{font-size:11.5px;padding:4px 2px}}
.paper .fb.fill a.xt{color:#fff}
'''

def strip(h): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',h))).strip()

views, idx, seq, tt = [], [], [], {}
def add_view(id, sec, title, body, pdfpage):
    name, c = B.SECS[sec]
    seq.append(id); tt[id] = title
    idx.append({'id':id,'t':title,'p':name,'x':strip(body)[:4000]})
    pg = f' <span class="pg-no">· Trang {pdfpage} bản PDF</span>' if pdfpage else ''
    views.append(f'''<article class="view doc" id="v-{id}" data-id="{id}" style="--c:{VAR[c]}" hidden>
  <p class="crumb">{html.escape(name)}{pg}</p>
  <h1 class="vt">{html.escape(title)}</h1>
  <div class="paper">{body}</div>
  <nav class="pn2" data-for="{id}"></nav>
</article>''')

for p in B.P:
    body = re.sub(r'(<table class="t[^"]*".*?</table>)', r'<div class="scroll">\1</div>', B.sub(p['html']), flags=re.S)
    add_view(p['id'], p['sec'], p['title'], body, B.pno[p['id']])
refs = '<ol class="ref">' + ''.join(B.ref_items(B.order)) + '</ol>'
add_view('tai-lieu', 'F', 'Tài liệu tham khảo', refs, B.pno['tai-lieu'])
qrimg = B.qr_svg(B.WEB_URL)
add_view('qr', 'F', 'Mã QR & bản PDF', f'''
<div class="qrbox"><div>{qrimg}</div><div><p><b>Mã QR của sổ tay này</b> (chia sẻ cho đồng nghiệp quét để mở trên điện thoại).</p>
<p><a class="btn" href="{B.PDF_NAME}" download>Tải bản PDF {B.TOTAL} trang (khổ A5)</a></p></div></div>
<div class="box note"><span class="lab">Bản mới nhất</span>Bản web và bản PDF cùng nội dung, cập nhật cùng lúc. Trang này đọc được khi mất mạng sau lần mở đầu tiên; thêm vào màn hình chính để mở như ứng dụng.</div>
<div class="box warn"><span class="lab">Lưu ý sử dụng</span>Tài liệu hỗ trợ điều dưỡng trong thực hành. Thuốc, liều, tốc độ truyền thực hiện theo y lệnh và quy trình của bệnh viện. Chỗ ghi <span class="ck">ĐỐI CHIẾU</span> cần đối chiếu phác đồ khoa.</div>
<p class="small">Biên soạn: Khoa Tim mạch Can thiệp, Bệnh viện Đa khoa Hồng Hưng, Tây Ninh.</p>''', B.pno['qr'])

# mục lục bên
side, cards = [], []
for s in 'MABCDEF':
    ids = [p['id'] for p in B.P if p['sec']==s] + (['tai-lieu','qr'] if s=='F' else [])
    c = VAR[B.SECS[s][1]]; letter = '' if s=='M' else s
    links = ''.join(f'<a class="it" href="#{i}">{html.escape(tt[i])}</a>' for i in ids)
    if s=='M': links = '<a class="it" href="#home">Trang chủ</a>' + links
    side.append(f'<div class="grp" style="--c:{c}"><p class="gh"><span class="sq">{letter}</span>{html.escape(B.SECS[s][0])}</p>{links}</div>')
    cards.append(f'<section class="pc" style="--c:{c}"><header><span class="sq">{letter}</span><h3>{html.escape(B.SECS[s][0])}</h3></header><ul>' + ''.join(f'<li><a href="#{i}">{html.escape(tt[i])}</a></li>' for i in ids) + '</ul></section>')

quick = [('suy-tim-cap','Phù phổi cấp','Tư thế, oxy, lợi tiểu','B'),('acs','Đau ngực, NMCT','ECG 10 phút, nitroglycerin','B'),
 ('pci-chung','Sau PCI','Lịch theo dõi, dấu báo động','C'),('pci-quay','Băng ép quay','Xả khí, tụ máu EASY','C'),
 ('dot-quy','Đột quỵ','BE-FAST, HA, nuốt','B'),('nhip-nhanh','Nhịp nhanh','Nhận diện trên monitor','B'),
 ('tuong-ky-2','Tương kỵ thuốc','Furosemide, bicarbonat, amiodarone','D'),('bom-tiem','Bơm tiêm điện','Pha thuốc, đổi ra mL/giờ','D'),
 ('kcl','Truyền KCl','Nồng độ, tốc độ an toàn','D'),('oxy','Thở oxy','Dụng cụ, L/phút, đích SpO₂','D'),
 ('bilan-dich','Dịch vào–ra','Cân nặng, lợi tiểu','E'),('ngung-tim','Ngừng tim','CPR, sốc điện, thuốc','F')]
qg = ''.join(f'<a class="q" href="#{i}" style="border-top-color:{VAR[B.SECS[s][1]]}"><b>{t}</b><span>{d}</span></a>' for i,t,d,s in quick)

home = f'''<section class="view" id="v-home" data-id="home" style="max-width:none">
<div class="hero">{B.ECG}<span class="chip"><img src="{B.LOGO}" alt="Bệnh viện Đa khoa Hồng Hưng"></span>
<p class="org">Khoa Tim mạch Can thiệp · BVĐK Hồng Hưng</p>
<h1>Sổ tay điều dưỡng tim mạch</h1>
<p class="lead">Nhận định và theo dõi, chăm sóc bệnh nặng (suy tim, nhồi máu cơ tim, đột quỵ, tăng huyết áp, phù, nhịp nhanh), sau can thiệp mạch vành, thủ thuật và truyền dịch, tương kỵ thuốc, phòng loét ép, xoay trở, vỗ rung, cấp cứu.</p>
<div class="meta"><span class="pill">AHA/ACC 2025 · ESC · AHA/ASA 2026 · INS 2024 · Bộ Y tế</span><span class="pill g">{B.VERSION}</span></div>
<div class="hs"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><input id="q2" type="search" placeholder="Tìm: sonde tiểu, KCl, băng ép, furosemide…" autocomplete="off" aria-label="Tìm trong sổ tay"><div class="res" id="r2"></div></div>
<a class="dl" href="{B.PDF_NAME}" download><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 3v12m0 0-5-5m5 5 5-5M4 21h16"/></svg>Bản PDF đầy đủ {B.TOTAL} trang</a></div>
<h2 class="hh">Tra cứu nhanh</h2><div class="qg">{qg}</div>
<h2 class="hh">Mục lục</h2><div class="pg">{''.join(cards)}</div>
<div class="hf"><div class="disc">Tài liệu hỗ trợ điều dưỡng trong thực hành. Thuốc, liều, tốc độ truyền thực hiện theo y lệnh và quy trình của bệnh viện.</div></div>
</section>'''

js = '{const IDX=' + json.dumps(idx, ensure_ascii=False) + ';' + shell
js = re.sub(r'const SEQ=\[.*?\];', 'const SEQ='+json.dumps(seq, ensure_ascii=False)+';', js, count=1, flags=re.S)
js = re.sub(r'const TT=\{.*?\};', 'const TT='+json.dumps(tt, ensure_ascii=False)+';', js, count=1, flags=re.S)
js = js.replace('Sổ tay suy tim', B.TITLE)
assert 'SEQ=["cach-dung", "diem-moi"' not in js

page = f'''<!DOCTYPE html>
<html lang="vi"><head>
<meta charset="utf-8"><meta name="color-scheme" content="light dark">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{B.TITLE}</title>
<link rel="manifest" href="manifest.webmanifest"><meta name="theme-color" content="#16324f"><link rel="apple-touch-icon" href="icon-192.png"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Sổ tay ĐD tim mạch">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>{css}</style></head><body>
<header class="top" id="top">
<button class="tb only-m" id="menu" aria-label="Mở mục lục"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 6h16M4 12h16M4 18h16"/></svg>Mục lục</button>
<a class="brand" href="#home"><span class="chip"><img src="{B.LOGO}" alt="BVĐK Hồng Hưng"></span><span class="bt">Sổ tay điều dưỡng tim mạch<small>Khoa Tim mạch Can thiệp</small></span></a>
<span class="grow"></span>
<div class="sbox"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><input id="q1" type="search" placeholder="Tìm: KCl, sonde, băng ép…" autocomplete="off" aria-label="Tìm trong sổ tay"><div class="res" id="r1"></div></div>
<button class="tb only-m" id="sbtn" aria-label="Tìm kiếm"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg></button>
</header>
<div class="scrim" id="scrim"></div>
<div class="wrap"><aside class="side" id="side" aria-label="Mục lục"><input class="flt" id="flt" type="search" placeholder="Lọc mục lục…" aria-label="Lọc mục lục">{''.join(side)}</aside>
<main id="main">{home}{''.join(views)}</main></div>
<script>{js}</script></body></html>'''
(OUT/'index.html').write_text(page)

sw = (ROOT/'assets/sw.js').read_text().replace("sotay-suytim-v2", CACHE).replace('Sổ tay suy tim', B.TITLE)
sw = sw.replace("const CORE = ['./', './index.html', './manifest.webmanifest', './icon-192.png', './icon-512.png'];",
                f"const CORE = ['./', './index.html', './manifest.webmanifest', './icon-192.png', './icon-512.png', './{B.PDF_NAME}'];")
(OUT/'sw.js').write_text(sw)
man = json.loads((ROOT/'assets/manifest.webmanifest').read_text())
man['name'] = 'Sổ tay điều dưỡng tim mạch – BVĐK Hồng Hưng'; man['short_name'] = 'Sổ tay ĐD tim mạch'
(OUT/'manifest.webmanifest').write_text(json.dumps(man, ensure_ascii=False, indent=2))
for f in ['icon-192.png','icon-512.png']: shutil.copy(ROOT/'assets'/f, OUT/f)
shutil.copy(ROOT/B.PDF_NAME, OUT/B.PDF_NAME)
(OUT/'.nojekyll').write_text('')
print('web ok', len(page)//1024, 'KB; cache', CACHE)
