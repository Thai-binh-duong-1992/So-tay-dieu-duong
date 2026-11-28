# -*- coding: utf-8 -*-
# Nội dung sổ tay điều dưỡng tim mạch. Mỗi trang: (phần, id, tiêu đề, html)
# [[KEY]] = tài liệu tham khảo; {{id}} = "trang N" có link.
SECS = {
 'M': ('Mở đầu', 'navy2'),
 'A': ('Nhận định & theo dõi hằng ngày', 'A'),
 'B': ('Chăm sóc bệnh nặng tim mạch', 'B'),
 'C': ('Sau can thiệp mạch vành', 'C'),
 'D': ('Thủ thuật & truyền dịch', 'D'),
 'E': ('Chăm sóc cơ bản & phòng biến chứng', 'E'),
 'F': ('Cấp cứu, xuất viện & phụ lục', 'F'),
}
P = []
def page(sec, id, title, html):
    P.append(dict(sec=sec, id=id, title=title, html=html))

page('M', 'cach-dung', 'Cách dùng sổ tay & ký hiệu', '''
<div class="box key"><span class="lab">Tra theo tình huống</span>
<div class="num"><span class="n">1</span><div><b>Đầu ca, nhận bệnh, đo sinh hiệu, NEWS2, monitor</b>: phần A ({{tiep-nhan}}–{{an-toan-thuoc}}).</div></div>
<div class="num"><span class="n">2</span><div><b>Bệnh nặng</b>: suy tim, nhồi máu cơ tim, đột quỵ, tăng huyết áp, phù, nhịp nhanh: phần B ({{suy-tim-cap}}–{{van-mach}}).</div></div>
<div class="num"><span class="n">3</span><div><b>Sau PCI</b>: đường quay, đường đùi, sheath, băng ép, thận, triệu chứng: phần C ({{pci-chung}}–{{pci-than}}).</div></div>
<div class="num"><span class="n">4</span><div><b>Thủ thuật</b>: đặt và thay kim luồn, truyền dịch, bơm tiêm điện, <b>tương kỵ dịch/thuốc</b>, sonde tiểu, sonde dạ dày, oxy: phần D ({{pvc-dat}}–{{oxy}}).</div></div>
<div class="num"><span class="n">5</span><div><b>Chăm sóc cơ bản</b>: xoay trở, loét ép, vỗ rung, phòng ngã, dịch vào–ra, điện giải: phần E ({{xoay-tro}}–{{dien-giai}}).</div></div>
<div class="num"><span class="n">6</span><div><b>Ngừng tuần hoàn, phản vệ, xuất viện, bảng tra</b>: phần F ({{ngung-tim}}–{{bang-tra}}).</div></div></div>
<h3>Ký hiệu</h3>
<table class="t plain">
<tr><td style="width:30%"><span class="box-s warn-s">ĐỎ</span></td><td>Hộp nền đỏ: điều nguy hiểm, phải báo bác sĩ ngay hoặc không được làm</td></tr>
<tr><td><span class="box-s key-s">MÀU</span></td><td>Hộp màu theo phần: việc cần làm, quy trình chuẩn</td></tr>
<tr><td><span class="cls g">AHA 1</span> <span class="cls g">ESC I</span></td><td>Mức khuyến cáo mạnh của hội tim mạch Mỹ (AHA/ACC) hoặc châu Âu (ESC)</td></tr>
<tr><td><span class="ck">ĐỐI CHIẾU</span></td><td>Con số lấy theo bản hướng dẫn trước hoặc thực hành phổ biến; đối chiếu phác đồ của khoa trước khi áp dụng</td></tr>
<tr><td><span class="vn">VN</span></td><td>Quy định hoặc lưu ý riêng tại Việt Nam</td></tr>
<tr><td><sup class="rf"><a>12</a></sup></td><td>Số tài liệu tham khảo, có DOI ở cuối sổ</td></tr></table>
<h3>Chữ viết tắt</h3>
<p class="small"><b>BN</b> người bệnh · <b>BS</b> bác sĩ · <b>ĐD</b> điều dưỡng · <b>HA</b> huyết áp (HATT tâm thu, HATTr tâm trương) · <b>TM</b> tĩnh mạch · <b>TB</b> tiêm bắp · <b>TDD</b> tiêm dưới da · <b>SpO₂</b> độ bão hòa oxy qua da · <b>NMCT</b> nhồi máu cơ tim · <b>HCVC</b> hội chứng vành cấp · <b>PCI</b> can thiệp mạch vành qua da · <b>TSH</b> tiêu sợi huyết · <b>ECG</b> điện tâm đồ · <b>CPR</b> hồi sinh tim phổi · <b>PVC</b> kim luồn TM ngoại vi · <b>G5%</b> glucose 5% · <b>NaCl 0,9%</b> nước muối sinh lý · <b>RL</b> Ringer lactat · <b>KCl</b> kali clorid · <b>ACT</b> thời gian đông máu hoạt hóa · <b>NEWS2</b> thang cảnh báo sớm · <b>Fr</b> French (cỡ ống) · <b>G</b> gauge (cỡ kim).</p>
<div class="box note"><span class="lab">Phạm vi</span>Người lớn, khoa tim mạch. Sổ tay hỗ trợ thực hành; mọi thuốc, liều, tốc độ truyền thực hiện theo <b>y lệnh</b> và quy trình của bệnh viện. Liều trong sổ chỉ để ĐD kiểm tra chéo y lệnh, không để tự kê.</div>
''')
