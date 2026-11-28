# -*- coding: utf-8 -*-
from c0 import page

page('A', 'tiep-nhan', 'Tiếp nhận & nhận định ban đầu người bệnh tim mạch', '''
<div class="box key"><span class="lab">5 phút đầu: ABCDE</span>
<table class="t plain">
<tr><td style="width:17%"><b>A</b> Đường thở</td><td>Nói được? Thở rít, ứ đàm, nôn → hút, nghiêng đầu, gọi hỗ trợ</td></tr>
<tr><td><b>B</b> Thở</td><td>Nhịp thở, co kéo, SpO₂, ran phổi, tư thế BN tự chọn (ngồi = khó thở nặng)</td></tr>
<tr><td><b>C</b> Tuần hoàn</td><td>Mạch (đều/không đều), HA hai tay nếu đau ngực–lưng, da lạnh ẩm, thời gian đổ đầy mao mạch &gt;3 giây, nước tiểu, TM cổ nổi, phù</td></tr>
<tr><td><b>D</b> Thần kinh</td><td>Tri giác (AVPU/GCS), dấu yếu liệt, méo miệng, nói khó (BE-FAST, {{dot-quy}}), đường huyết mao mạch</td></tr>
<tr><td><b>E</b> Toàn thân</td><td>Nhiệt độ, da, vết loét ép, vị trí chọc mạch, đường truyền đang có, cân nặng</td></tr></table></div>
<div class="box warn"><span class="lab">Báo bác sĩ ngay khi</span><ul>
<li>Đau ngực, khó thở tăng, ngất, hồi hộp kèm choáng váng</li>
<li>HATT &lt;90 hoặc ≥180 mmHg; mạch &lt;40 hoặc &gt;130 lần/phút; SpO₂ &lt;90%; nhịp thở &gt;24 hoặc &lt;9</li>
<li>Rối loạn ý thức mới, yếu liệt mới; NEWS2 ≥5 hoặc một thông số 3 điểm ({{news2}})</li></ul></div>
<h3>Hỏi và ghi nhận khi nhận bệnh</h3>
<div class="grid2"><div><ul class="small">
<li><b>Lý do vào viện</b> và giờ khởi phát (đau ngực, yếu liệt: ghi giờ chính xác)</li>
<li><b>Dị ứng</b> thuốc, thuốc cản quang, hải sản, latex</li>
<li><b>Thuốc đang dùng</b>: kháng đông (warfarin, apixaban, rivaroxaban, dabigatran), kháng kết tập (aspirin, clopidogrel, ticagrelor), lợi tiểu, insulin, metformin, thuốc cường dương nhóm PDE5 (sildenafil, tadalafil)</li></ul></div>
<div><ul class="small">
<li><b>Tiền sử</b>: suy tim, NMCT, đặt stent, máy tạo nhịp, bệnh thận, đái tháo đường, chảy máu, đột quỵ</li>
<li><b>Cân nặng, chiều cao</b> thật (cân nếu được): cần cho liều heparin, thuốc vận mạch, theo dõi dịch</li>
<li>Khả năng tự chăm sóc, nguy cơ ngã ({{phong-nga}}), loét ép ({{loet-ep}}), người nhà liên hệ</li></ul></div></div>
<h3>Việc làm ngay theo y lệnh thường quy</h3>
<ul class="chk small">
<li>Gắn monitor, ECG 12 chuyển đạo trong 10 phút nếu đau ngực ({{monitor}})</li>
<li>Đặt kim luồn, lấy máu xét nghiệm (tránh cổ tay phải nếu có thể chụp mạch vành qua đường quay)</li>
<li>Đeo vòng tay nhận diện; ghi phiếu theo dõi, phiếu chăm sóc; phân cấp chăm sóc ({{ban-giao}})</li></ul>
''')

page('A', 'sinh-hieu', 'Đo sinh hiệu đúng kỹ thuật', '''
<h3>Huyết áp</h3>
<div class="box key"><span class="lab">Chuẩn đo tại giường</span><ul>
<li>BN nghỉ <b>5 phút</b>, lưng tựa, chân chạm sàn không bắt chéo; nằm nếu không ngồi được (ghi tư thế)</li>
<li>Bao quấn đúng cỡ: túi hơi ôm 80% chu vi cánh tay; quấn trên nếp khuỷu 2–3 cm; tay ngang mức tim</li>
<li>Không nói chuyện khi đo; đo ≥2 lần cách 1–2 phút, ghi trung bình<sup class="rf">[[ESCHTN24]]</sup><sup class="rf">[[AHAHTN25]]</sup></li>
<li>Lần đầu: đo cả hai tay, lấy tay cao hơn. Chênh &gt;20 mmHg kèm đau ngực–lưng: nghĩ <b>bóc tách động mạch chủ</b>, báo BS</li>
<li>Hạ HA tư thế: HATT giảm ≥20 hoặc HATTr giảm ≥10 mmHg sau đứng 1–3 phút (BN lớn tuổi, dùng lợi tiểu, giãn mạch)</li></ul></div>
<p class="small"><b>Không đo HA</b> ở tay đang truyền dịch, tay có lỗ dò động–tĩnh mạch, tay vừa chọc động mạch quay (đang băng ép), tay bên vét hạch nách, tay liệt.</p>
<h3>Mạch, nhịp thở, SpO₂, nhiệt độ</h3>
<table class="t">
<tr><th style="width:22%">Thông số</th><th>Cách làm đúng</th><th style="width:28%">Bẫy thường gặp</th></tr>
<tr><td>Mạch</td><td>Bắt đủ <b>1 phút</b> khi không đều; so với tần số trên monitor</td><td>Rung nhĩ: mạch quay &lt; tần số tim (mạch hụt) → nghe tim</td></tr>
<tr><td>Nhịp thở</td><td>Đếm đủ 1 phút, không báo trước cho BN</td><td>Ước lượng nhịp thở là lỗi phổ biến nhất</td></tr>
<tr><td>SpO₂</td><td>Đợi sóng ổn định; ghi kèm "khí trời" hay "oxy X L/phút"</td><td>Tay lạnh, sơn móng, rung, sốc → sai; đối chiếu khí máu</td></tr>
<tr><td>Nhiệt độ</td><td>Cùng vị trí đo mỗi lần</td><td>Sốt sau PCI, sau đặt catheter: tìm nhiễm khuẩn vị trí đặt</td></tr>
<tr><td>Cân nặng</td><td>Sáng, sau tiểu, trước ăn, cùng cân, cùng quần áo</td><td>Suy tim: tăng &gt;2 kg/3 ngày là ứ dịch ({{bilan-dich}})</td></tr></table>
<div class="box note"><span class="lab">Tần suất</span>Theo y lệnh và phân cấp chăm sóc; tối thiểu theo NEWS2 ({{news2}}). Khi chỉnh liều thuốc vận mạch, hạ áp truyền TM: đo HA mỗi 5–15 phút đến khi ổn định.</div>
''')

page('A', 'news2', 'Thang cảnh báo sớm NEWS2', '''
<p class="small">Tính ở mỗi lần đo sinh hiệu. Tổng điểm quyết định tần suất theo dõi và mức báo động<sup class="rf">[[NEWS2]]</sup>.</p>
<table class="t dose news">
<tr><th style="width:22%">Thông số</th><th>3</th><th>2</th><th>1</th><th>0</th><th>1</th><th>2</th><th>3</th></tr>
<tr><td>Nhịp thở (lần/phút)</td><td>≤8</td><td></td><td>9–11</td><td>12–20</td><td></td><td>21–24</td><td>≥25</td></tr>
<tr><td>SpO₂ thang 1 (%)</td><td>≤91</td><td>92–93</td><td>94–95</td><td>≥96</td><td></td><td></td><td></td></tr>
<tr><td>Thở oxy</td><td></td><td>Có</td><td></td><td>Khí trời</td><td></td><td></td><td></td></tr>
<tr><td>HATT (mmHg)</td><td>≤90</td><td>91–100</td><td>101–110</td><td>111–219</td><td></td><td></td><td>≥220</td></tr>
<tr><td>Mạch (lần/phút)</td><td>≤40</td><td></td><td>41–50</td><td>51–90</td><td>91–110</td><td>111–130</td><td>≥131</td></tr>
<tr><td>Ý thức</td><td></td><td></td><td></td><td>Tỉnh</td><td></td><td></td><td>Lú lẫn mới, V, P, U</td></tr>
<tr><td>Nhiệt độ (°C)</td><td>≤35,0</td><td></td><td>35,1–36,0</td><td>36,1–38,0</td><td>38,1–39,0</td><td>≥39,1</td><td></td></tr></table>
<p class="small">SpO₂ <b>thang 2</b> (88–92% là đích, dùng khi BS ghi BN có nguy cơ tăng CO₂ như COPD nặng): xem bản gốc RCP. V, P, U: chỉ đáp ứng lời nói, đau, hoặc không đáp ứng (AVPU).</p>
<table class="t">
<tr><th style="width:24%">Tổng điểm</th><th style="width:22%">Nguy cơ</th><th>Theo dõi tối thiểu & hành động</th></tr>
<tr><td>0</td><td>Thấp</td><td>Mỗi 12 giờ</td></tr>
<tr><td>1–4</td><td>Thấp</td><td>Mỗi 4–6 giờ; ĐD đánh giá, quyết định tăng tần suất</td></tr>
<tr><td>Một thông số = 3</td><td>Thấp–vừa</td><td>Mỗi 1 giờ; <b>báo BS</b> đánh giá khẩn tại khoa</td></tr>
<tr><td>5–6</td><td>Trung bình</td><td>Mỗi 1 giờ; <b>báo BS ngay</b>, đánh giá khẩn</td></tr>
<tr><td>≥7</td><td>Cao</td><td><b>Theo dõi liên tục</b>; gọi BS/nhóm cấp cứu ngay, cân nhắc chuyển hồi sức</td></tr></table>
<div class="box warn"><span class="lab">NEWS2 không thay thế lo lắng lâm sàng</span>BN "trông không ổn", đau ngực mới, loạn nhịp mới, chảy máu, yếu liệt mới: báo BS ngay dù điểm thấp. BN dùng chẹn beta có thể không tăng mạch khi sốc.</div>
''')

page('A', 'monitor', 'Monitor tim & ECG 12 chuyển đạo', '''
<h3>Gắn điện cực monitor (3–5 dây)</h3>
<div class="grid2"><div><ul class="small">
<li>Da khô, sạch, cạo lông nếu cần; tránh xương, cơ lớn, vết thương, vị trí sốc điện</li>
<li>5 dây (chuẩn AHA): <b>trắng</b> dưới xương đòn phải (RA), <b>đen</b> dưới đòn trái (LA), <b>đỏ</b> hạ sườn trái (LL), <b>xanh lá</b> hạ sườn phải (RL), <b>nâu</b> vị trí V1–V6 theo y lệnh</li>
<li>Thay điện cực mỗi 24 giờ hoặc khi bong, nhiễu</li></ul></div>
<div><ul class="small">
<li>Đặt <b>ngưỡng báo động</b> theo BN (ví dụ mạch 50–120, SpO₂ 90%); không tắt báo động</li>
<li>Báo động: nhìn BN trước, màn hình sau. "VF" mà BN tỉnh nói chuyện → nhiễu/rời dây</li>
<li>In dải nhịp khi có loạn nhịp; dán vào hồ sơ, ghi giờ và triệu chứng</li></ul></div></div>
<h3>ECG 12 chuyển đạo</h3>
<table class="t">
<tr><th style="width:18%">Điện cực</th><th>Vị trí</th></tr>
<tr><td>V1 / V2</td><td>Khoang liên sườn 4 sát bờ phải / trái xương ức</td></tr>
<tr><td>V4</td><td>Khoang liên sườn 5, đường giữa đòn trái</td></tr>
<tr><td>V3</td><td>Giữa V2 và V4</td></tr>
<tr><td>V5 / V6</td><td>Cùng mức V4, đường nách trước / nách giữa</td></tr>
<tr><td>Chi</td><td>Đỏ tay phải, vàng tay trái, xanh chân trái, đen chân phải (bộ màu IEC)</td></tr>
<tr><td>V3R–V4R</td><td>Đối xứng V3–V4 bên phải: NMCT thành dưới (nghi thất phải), theo y lệnh</td></tr>
<tr><td>V7–V9</td><td>Cùng mức V6: nách sau, góc xương bả vai, cạnh cột sống trái (NMCT thành sau)</td></tr></table>
<div class="box key"><span class="lab">Khi nào làm ECG ngay (không chờ y lệnh viết)</span><ul>
<li>Đau ngực mới hoặc tái phát: ECG trong <b>10 phút</b>, báo BS đọc<sup class="rf">[[ACS25]]</sup>; ghi giờ, mức đau (0–10) lên tờ ECG</li>
<li>Sau PCI có đau ngực, loạn nhịp mới trên monitor, ngất, hồi hộp</li>
<li>Kali máu bất thường, trước và sau dùng thuốc chống loạn nhịp theo y lệnh</li></ul></div>
<p class="small">Mẹo chất lượng: BN nằm yên, thở đều, tay chân thả lỏng; tắt điện thoại gần máy; chuyển đạo nhiễu thì kiểm tra gel và tiếp xúc trước khi in.</p>
''')

page('A', 'ban-giao', 'Bàn giao ca, phân cấp chăm sóc & hồ sơ', '''
<div class="box key"><span class="lab">Bàn giao theo SBAR (tại giường BN nặng)</span>
<table class="t plain">
<tr><td style="width:24%"><b>S</b> Tình huống</td><td>Họ tên, tuổi (đối chiếu vòng tay), chẩn đoán, vấn đề hiện tại</td></tr>
<tr><td><b>B</b> Bối cảnh</td><td>Ngày nằm viện, thủ thuật (PCI giờ nào, đường vào), dị ứng, kháng đông</td></tr>
<tr><td><b>A</b> Đánh giá</td><td>Sinh hiệu, NEWS2, dịch vào–ra, cân nặng, vị trí chọc mạch, đường truyền và thuốc đang chạy (tốc độ, nồng độ), da</td></tr>
<tr><td><b>R</b> Đề nghị</td><td>Việc còn chờ: xét nghiệm, kết quả cần báo, giờ rút sheath, giờ nới băng ép, thuốc sắp dùng</td></tr></table></div>
<p class="small">Dùng SBAR cả khi gọi BS: nói rõ "em cần anh/chị đến xem BN trong X phút".</p>
<h3>Phân cấp chăm sóc <span class="vn">VN</span></h3>
<p class="small">Thông tư 31/2021/TT-BYT quy định hoạt động điều dưỡng: BS điều trị và ĐD phối hợp đánh giá, phân cấp chăm sóc khi nhận bệnh và khi tình trạng thay đổi<sup class="rf">[[TT31]]</sup>.</p>
<table class="t">
<tr><th style="width:16%">Cấp</th><th>Người bệnh</th><th style="width:32%">Ví dụ ở khoa tim mạch</th></tr>
<tr><td>Cấp I</td><td>Bệnh nặng, nguy kịch, không tự thực hiện được hoạt động cá nhân; ĐD chăm sóc toàn diện, theo dõi liên tục</td><td>Sốc tim, phù phổi cấp, NMCT cấp giờ đầu, sau TSH, đang truyền vận mạch</td></tr>
<tr><td>Cấp II</td><td>Cần ĐD hỗ trợ một phần hoạt động cá nhân</td><td>Sau PCI đường đùi đang bất động, suy tim đang lợi tiểu TM</td></tr>
<tr><td>Cấp III</td><td>Tự thực hiện được; ĐD hướng dẫn, theo dõi</td><td>Chuẩn bị xuất viện, chờ thủ thuật chương trình</td></tr></table>
<h3>Ghi hồ sơ chăm sóc</h3>
<ul class="small">
<li>Ghi <b>giờ thực tế</b>, nhận định cụ thể bằng số đo (không ghi "ổn"), can thiệp đã làm, đáp ứng của BN</li>
<li>Thuốc: ghi giờ dùng thật, tốc độ truyền, đổi tốc độ theo y lệnh nào; thuốc không dùng được ghi lý do</li>
<li>Y lệnh miệng trong cấp cứu: nhắc lại to, ghi ngay, đề nghị BS ký bổ sung</li></ul>
''')

page('A', 'an-toan-thuoc', 'An toàn dùng thuốc trên khoa tim mạch', '''
<div class="box key"><span class="lab">Đúng trước mỗi lần cho thuốc</span>Đúng <b>người bệnh</b> (2 thông tin nhận diện) · đúng <b>thuốc</b> · đúng <b>liều</b> · đúng <b>đường dùng</b> · đúng <b>thời gian</b> · đúng ghi chép. Thêm: đúng <b>lý do</b>, kiểm tra <b>dị ứng</b>, <b>sinh hiệu</b> trước thuốc tim mạch.</div>
<h3>Thuốc nguy cơ cao: kiểm tra chéo hai người</h3>
<p class="small">Theo danh mục của ISMP<sup class="rf">[[ISMP]]</sup>: KCl đậm đặc, insulin, heparin và thuốc chống đông, thuốc vận mạch–tăng co bóp, thuốc chống loạn nhịp TM (amiodarone), magnesium sulfat, thuốc tiêu sợi huyết, thuốc an thần TM. Dán nhãn rõ trên bơm tiêm và dây truyền: tên thuốc, nồng độ, ngày giờ pha, người pha.</p>
<table class="t">
<tr><th style="width:24%">Thuốc</th><th>Kiểm tra trước khi cho</th><th style="width:30%">Hoãn và hỏi BS khi</th></tr>
<tr><td>Chẹn beta (bisoprolol, metoprolol, carvedilol)</td><td>Mạch, HA, khó thở</td><td>Mạch &lt;50–55, HATT &lt;90, block AV mới, phù phổi</td></tr>
<tr><td>Digoxin</td><td>Đếm mạch đỉnh tim đủ 1 phút; kali máu</td><td>Mạch &lt;60, buồn nôn, nhìn mờ/vàng, loạn nhịp mới, K &lt;3,5</td></tr>
<tr><td>Ức chế men chuyển, ARB, sacubitril/valsartan</td><td>HA, kali, creatinin</td><td>HATT &lt;90 có triệu chứng; phù môi lưỡi (phù mạch: ngừng, báo ngay)</td></tr>
<tr><td>Lợi tiểu (furosemide)</td><td>HA, nước tiểu, K, Na, creatinin</td><td>HA tụt, K &lt;3,5, tiểu ít dù đã dùng</td></tr>
<tr><td>Nitrat</td><td>HA, hỏi thuốc PDE5</td><td>HATT &lt;90; dùng sildenafil &lt;24 giờ, tadalafil &lt;48 giờ</td></tr>
<tr><td>Kháng đông, kháng kết tập</td><td>Dấu chảy máu, tiểu cầu, aPTT/INR theo y lệnh</td><td>Chảy máu tiêu hóa, tiểu máu, đau đầu dữ dội, sắp làm thủ thuật</td></tr>
<tr><td>Insulin</td><td>Đường huyết mao mạch, BN có ăn không</td><td>Đường huyết &lt;70 mg/dL (3,9 mmol/L), BN nhịn ăn</td></tr></table>
<div class="box warn"><span class="lab">Không được</span><ul>
<li>Tiêm TM trực tiếp KCl đậm đặc (gây ngừng tim) ({{kcl}})</li>
<li>Pha thuốc khi không rõ dung môi, nồng độ; truyền chung đường với thuốc tương kỵ ({{tuong-ky}})</li>
<li>Tự ý dừng kháng kết tập tiểu cầu kép sau đặt stent khi chưa có y lệnh</li></ul></div>
''')
