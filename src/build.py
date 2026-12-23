# -*- coding: utf-8 -*-
"""Dựng sotay.html (A5 in) -> sotay.pdf, và web/ (index.html, sw.js, manifest, icon)."""
import re, sys, json, html, pathlib, io, base64, importlib
ROOT = pathlib.Path(__file__).parent
sys.path.insert(0, str(ROOT))
import c0
for m in ['c1','c2','c3','c4','c5','c6','c7','c8','c9','c10','c11','c12']:
    importlib.import_module(m)
# chèn trang bổ sung vào đúng phần
AFTER = {'nuoi-tm':'dich-truyen','cvc':'pvc-cham-soc','bang-dan':'cvc','cham-soc-da':'loet-ep','loet-cham-soc':'cham-soc-da','bong-nuoc':'pci-quay','dinh-duong':'phong-nga','dinh-duong-2':'dinh-duong','dd-acid-amin':'nuoi-tm','dd-lipid':'dd-acid-amin','dd-b1':'dd-lipid','chong-dong':'an-toan-thuoc','tao-nhip-tam':'nhip-nhanh-xu-tri','may-tao-nhip':'pci-than','dot-quy-cs':'dot-quy-tsh','soc-dien':'may-tao-nhip','choc-mnt':'soc-dien','truyen-mau':'tuong-ky-2','niv':'oxy','me-sang':'phong-nga','cay-mau':'truyen-mau','nkh-gio-dau':'van-mach','thong-khi-chai':'truyen-dich','van-mach-nt':'van-mach','cay-mau-he':'cay-mau','chai-hai-pha':'cay-mau-he'}
_new = [p for p in c0.P if p['id'] in AFTER]
_old = [p for p in c0.P if p['id'] not in AFTER]
for p in _new:
    i = next(k for k,q in enumerate(_old) if q['id']==AFTER[p['id']])
    _old.insert(i+1, p)
c0.P[:] = _old
from refs import REFS
P, SECS = c0.P, c0.SECS

VERSION = 'Phiên bản 11/2026'
WEB_URL = 'https://thai-binh-duong-1992.github.io/So-tay-dieu-duong/'
PDF_NAME = 'so-tay-dieu-duong-tim-mach.pdf'
TITLE = 'Sổ tay điều dưỡng tim mạch'
LOGO = (ROOT/'logo.uri').read_text().strip()
COL = {'navy2':'#16324f','A':'#b3261e','B':'#1f5fa8','C':'#6b3fa0','D':'#2e7d32','E':'#c25a00','F':'#00796b'}

# ---- tài liệu tham khảo: đánh số theo thứ tự xuất hiện
order = []
for p in P:
    for k in re.findall(r'\[\[(\w+)\]\]', p['html']):
        if k not in REFS: raise SystemExit('Thiếu tài liệu: '+k)
        if k not in order: order.append(k)
RN = {k:i+1 for i,k in enumerate(order)}

# ---- bố cục trang PDF
REFS_PER_PAGE = 16
nref_pages = (len(order)+REFS_PER_PAGE-1)//REFS_PER_PAGE
TOC_PAGES = 3
pno = {}
n = 1  # bìa
n += 1; pno['cach-dung'] = n  # trang 2 = cách dùng (đứng đầu P)
toc_start = n+1; n += TOC_PAGES
for p in P[1:]:
    n += 1; pno[p['id']] = n
pno['tai-lieu'] = n+1; n += nref_pages
pno['qr'] = n+1; n += 1
TOTAL = n

def sub(h, web=False):
    h = re.sub(r'\[\[(\w+)\]\]', lambda m: f'<a href="#ref-{RN[m.group(1)]}">{RN[m.group(1)]}</a>', h)
    def x(m):
        i = m.group(1)
        if i not in pno: raise SystemExit('Thiếu trang: '+i)
        t = next((q['title'] for q in P if q['id']==i), i)
        return f'<a class="xt" href="#{i}" title="{html.escape(t)}">trang {pno[i]}</a>'
    h = h.replace('</a></sup><sup class="rf"><a', '</a>,<a')
    return re.sub(r'\{\{([\w-]+)\}\}', x, h)

def ref_items(keys):
    out = []
    for k in keys:
        t, u = REFS[k]
        lab = u.replace('https://doi.org/', 'doi:') if 'doi.org' in u else u
        out.append(f'<li id="ref-{RN[k]}" value="{RN[k]}">{html.escape(t)} <a href="{u}">{html.escape(lab)}</a></li>')
    return out

def qr_svg(data, px=120):
    import qrcode, qrcode.image.svg
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=2, image_factory=qrcode.image.svg.SvgPathImage)
    q.add_data(data); q.make(fit=True)
    b = io.BytesIO(); q.make_image().save(b)
    s = b.getvalue().decode()
    s = s[s.find('<svg'):]
    return s

ECG = '<svg class="ecg" viewBox="0 0 148 30" preserveAspectRatio="none" aria-hidden="true"><polyline fill="none" stroke="#e5484d" stroke-width="0.9" stroke-linejoin="round" stroke-linecap="round" points="0,18 40,18 46,18 49,14 52,18 60,18 63,22 66,2 69,27 72,18 80,18 85,13 92,18 148,18"/></svg>'

# ================= BẢN IN =================
PCSS = (ROOT/'print.css').read_text()
def frame(num, sec, title, body, cls=''):
    name, c = SECS[sec]
    letter = '' if sec=='M' else sec
    return f'''<section class="page {cls}" style="--c:{COL[c]}">
<header class="ph"><span class="sq">{letter}</span><span class="sn">{name}</span></header>
<h2>{html.escape(title)}</h2>
<div class="body">{body}</div>
<footer class="pf"><span>{TITLE}</span><span class="pn">{num}</span></footer></section>'''

pages = []
pages.append(f'''<section class="page cover" style="--c:#16324f">
<div class="band">{ECG}<span class="chip"><img src="{LOGO}" alt="BVĐK Hồng Hưng"></span>
<p class="org">Khoa Tim mạch Can thiệp · Bệnh viện Đa khoa Hồng Hưng</p>
<h1>Sổ tay<br>điều dưỡng<br>tim mạch</h1>
<p class="lead">Chăm sóc hằng ngày và bệnh nặng: suy tim, nhồi máu cơ tim, đột quỵ, tăng huyết áp, phù, nhịp nhanh · sau can thiệp mạch vành · thủ thuật, truyền dịch, tương kỵ thuốc · phòng biến chứng · cấp cứu</p></div>
<div class="cv2"><div class="tags">{''.join(f'<span style="--c:{COL[SECS[s][1]]}"><b>{s}</b>{SECS[s][0]}</span>' for s in 'ABCDEF')}</div>
<p class="meta">Theo AHA/ACC, ESC, AHA/ASA, INS 2024, CDC, NPIAP/EPUAP, BTS và hướng dẫn Bộ Y tế<br><b>{VERSION}</b></p></div></section>''')
first = P[0]
pages.append(frame(2, first['sec'], first['title'], sub(first['html'])))
# mục lục
toc_groups = []
for s in 'MABCDEF':
    items = [p for p in P if p['sec']==s]
    if s=='F': items = items + [dict(id='tai-lieu', title='Tài liệu tham khảo'), dict(id='qr', title='Mã QR: bản web & bản PDF')]
    rows = ''.join(f'<li><a href="#{p["id"]}"><span>{html.escape(p["title"])}</span><i></i><b>{pno[p["id"]]}</b></a></li>' for p in items)
    toc_groups.append(f'<div class="tg" style="--c:{COL[SECS[s][1]]}"><p class="tgh"><span class="sq">{"" if s=="M" else s}</span>{SECS[s][0]}</p><ul>{rows}</ul></div>')
splits = [(0,3),(3,5),(5,7)]  # M,A,B | C,D | E,F
for j,(a,b) in enumerate(splits):
    pages.append(frame(toc_start+j, 'M', 'Mục lục' + (' (tiếp)' if j else ''), ''.join(toc_groups[a:b]), 'toc'))
for p in P[1:]:
    pages.append(frame(pno[p['id']], p['sec'], p['title'], sub(p['html'])).replace('<section class="page', f'<section id="{p["id"]}" class="page', 1))
for i in range(nref_pages):
    keys = order[i*REFS_PER_PAGE:(i+1)*REFS_PER_PAGE]
    body = '<ol class="ref">' + ''.join(ref_items(keys)) + '</ol>'
    t = 'Tài liệu tham khảo' + (' (tiếp)' if i else '')
    pg = frame(pno['tai-lieu']+i, 'F', t, body)
    if i==0: pg = pg.replace('<section class="page', '<section id="tai-lieu" class="page', 1)
    pages.append(pg)
qr = qr_svg(WEB_URL)
pages.append(frame(pno['qr'], 'F', 'Mã QR: bản web & bản PDF', f'''
<div class="qrbox"><div class="qrimg">{qr}</div><div><p class="qrt"><a class="qrl" href="{WEB_URL}">Bản web</a></p>
<p class="small">Quét mã để mở sổ tay trên điện thoại: tra cứu theo mục, tìm kiếm không dấu, đọc được khi mất mạng sau lần mở đầu. Bản PDF mới nhất tải ở trang chủ bản web.</p></div></div>
<div class="box note"><span class="lab">Bản mới nhất</span>Sổ tay được cập nhật khi có hướng dẫn mới. Bản web và bản PDF luôn cùng nội dung; khi in, kiểm tra phiên bản ở bìa so với bản web.</div>
<div class="box warn"><span class="lab">Lưu ý sử dụng</span>Tài liệu hỗ trợ điều dưỡng trong thực hành. Thuốc, liều, tốc độ truyền thực hiện theo y lệnh và quy trình của bệnh viện. Những chỗ ghi <span class="ck">ĐỐI CHIẾU</span> cần đối chiếu phác đồ khoa trước khi áp dụng.</div>
<p class="small">Biên soạn: Khoa Tim mạch Can thiệp, Bệnh viện Đa khoa Hồng Hưng, Tây Ninh. Góp ý nội dung: gửi trưởng khoa hoặc điều dưỡng trưởng khoa.</p>
'''))
src = f'<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><title>{TITLE}</title><style>{PCSS}</style></head><body>{"".join(pages)}</body></html>'
(ROOT/'sotay.html').write_text(src)
print('Trang PDF dự kiến:', TOTAL, '| tài liệu:', len(order))

def build_pdf():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page()
        pg.goto((ROOT/'sotay.html').resolve().as_uri()); pg.wait_for_load_state('networkidle')
        over = pg.evaluate("""[...document.querySelectorAll('section.page')].map((s,i)=>{const b=s.querySelector('.body');if(!b)return null;const r=b.getBoundingClientRect(),f=s.querySelector('.pf').getBoundingClientRect();
          let maxb=0;b.querySelectorAll('*').forEach(e=>{const q=e.getBoundingClientRect();if(q.height>0)maxb=Math.max(maxb,q.bottom)});return [i+1,Math.round(maxb-f.top)]}).filter(x=>x&&x[1]>-2)""")
        if over: print('TRÀN TRANG (trang, px):', over)
        pg.pdf(path=str(ROOT/PDF_NAME), prefer_css_page_size=True, print_background=True)
        b.close()
        return over
if False:
    o = build_pdf()
    if o and 'force' not in sys.argv: sys.exit(1)
