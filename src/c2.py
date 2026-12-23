# -*- coding: utf-8 -*-
from c0 import page

page('B', 'suy-tim-cap', 'Suy tim mất bù cấp & phù phổi cấp', '''
<div class="box warn"><span class="lab">Nhận biết phù phổi cấp</span>Khó thở dữ dội, phải ngồi dậy, vã mồ hôi, ho bọt hồng, ran ẩm hai phổi, SpO₂ tụt, HA thường cao (hoặc thấp nếu sốc). <b>Gọi BS ngay</b>, không để BN đi lại.</div>
<div class="flow">
<div class="fb fill"><span class="time">0–5 phút</span> Đỡ BN <b>ngồi thẳng, chân thả thấp</b> · monitor, SpO₂, HA mỗi 5–15 phút · ECG 12 chuyển đạo</div>
<div class="arr">↓</div>
<div class="fb soft"><b>Oxy khi SpO₂ &lt;90%</b> (hoặc PaO₂ &lt;60 mmHg); không thở oxy thường quy khi không thiếu oxy<sup class="rf">[[ESCHF21]]</sup>. Thở máy không xâm lấn (CPAP/BiPAP) theo y lệnh khi nhịp thở &gt;25, SpO₂ &lt;90% dù oxy</div>
<div class="arr">↓</div>
<div class="fb soft">Đặt kim luồn, lấy máu (điện giải, creatinin, troponin, NT-proBNP, khí máu theo y lệnh) · <b>furosemide TM</b> theo y lệnh · nitrat truyền TM nếu HATT &gt;110 theo y lệnh</div>
<div class="arr">↓</div>
<div class="fb">Sonde tiểu nếu cần đo nước tiểu từng giờ ({{sonde-tieu}}) · ghi dịch vào–ra · tìm nguyên nhân thúc đẩy: NMCT, loạn nhịp, THA, nhiễm khuẩn, bỏ thuốc, ăn mặn, truyền dịch nhiều</div></div>
<h3>Đáp ứng với lợi tiểu: ĐD theo dõi và báo</h3>
<table class="t">
<tr><th style="width:36%">Chỉ số</th><th>Đáp ứng tốt (ESC 2021, HFA 2019)<sup class="rf">[[ESCHF21]]</sup><sup class="rf">[[DIU19]]</sup></th></tr>
<tr><td>Natri niệu mẫu ngẫu nhiên sau liều đầu 2 giờ</td><td>≥50–70 mmol/L</td></tr>
<tr><td>Lượng nước tiểu 6 giờ đầu</td><td>≥100–150 mL/giờ</td></tr>
<tr><td>Liều furosemide TM ban đầu</td><td>Thường 1–2 lần tổng liều uống hằng ngày (BN đang uống lợi tiểu); 20–40 mg nếu chưa dùng</td></tr></table>
<p class="small">Không đạt: báo BS để tăng liều hoặc phối hợp. Cách theo dõi dịch, cân, điện giải chi tiết: {{bilan-dich}}, {{loi-tieu}}.</p>
<div class="box note"><span class="lab">Chăm sóc tiếp theo</span><ul>
<li>Cân nặng mỗi sáng; muối ăn &lt;5 g/ngày; hạn chế nước 1,5–2 L/ngày khi BS chỉ định (ứ dịch nặng, hạ natri)</li>
<li>Đường truyền: dùng bơm tiêm điện, hạn chế dịch pha; ghi cả lượng dịch pha thuốc vào bilan</li>
<li>Theo dõi da vùng phù, xương cùng (nằm ngồi lâu, phù → loét ép nhanh)</li>
<li>Phòng huyết khối TM theo y lệnh ({{phong-nga}}); vận động sớm khi hết khó thở khi nghỉ</li></ul></div>
''')

page('B', 'suy-tim-theo-doi', 'Suy tim: theo dõi hằng ngày & dấu hiệu xấu đi', '''
<table class="t">
<tr><th style="width:26%">Theo dõi</th><th>Tần suất & mục tiêu</th><th style="width:30%">Báo BS khi</th></tr>
<tr><td>Cân nặng</td><td>Mỗi sáng, cùng điều kiện; giảm dần 0,5–1 kg/ngày khi đang thải dịch</td><td>Tăng ≥1 kg/ngày, hoặc không giảm sau 24–48 giờ lợi tiểu</td></tr>
<tr><td>Dịch vào–ra</td><td>Tổng kết mỗi ca và 24 giờ ({{bilan-dich}})</td><td>Bilan dương; nước tiểu &lt;0,5 mL/kg/giờ trong 6 giờ</td></tr>
<tr><td>Khó thở, tư thế</td><td>Mỗi ca: số gối kê, khó thở khi nằm, cơn khó thở về đêm</td><td>Phải ngồi dậy để thở, ran phổi tăng, SpO₂ giảm</td></tr>
<tr><td>Huyết áp, mạch</td><td>Theo y lệnh, trước thuốc hạ áp</td><td>HATT &lt;90, mạch &gt;110 hoặc &lt;50, nhịp không đều mới</td></tr>
<tr><td>Điện giải, creatinin</td><td>Hằng ngày khi lợi tiểu TM (theo y lệnh)</td><td>K &lt;3,5 hoặc &gt;5,5; Na &lt;130; creatinin tăng nhanh</td></tr>
<tr><td>Tưới máu</td><td>Da, đầu chi, tri giác, nước tiểu</td><td>Chi lạnh, nổi vân tím, lơ mơ, lactat tăng: nghĩ <b>sốc tim</b></td></tr></table>
<div class="box warn"><span class="lab">Sốc tim: dấu hiệu sớm ĐD phát hiện được</span>HATT &lt;90 kéo dài hoặc cần thuốc vận mạch, chi lạnh ẩm, tiểu &lt;30 mL/giờ, lú lẫn, thở nhanh. Báo BS ngay, chuẩn bị đường truyền lớn, thuốc tăng co bóp/vận mạch ({{van-mach}}), chuyển hồi sức theo y lệnh.</div>
<h3>Thuốc suy tim và việc của điều dưỡng</h3>
<table class="t">
<tr><th style="width:30%">Nhóm</th><th>Theo dõi</th></tr>
<tr><td>Sacubitril/valsartan, ƯCMC, ARB</td><td>Tụt HA tư thế, K, creatinin, ho, phù mạch. ƯCMC ngừng ≥36 giờ trước khi chuyển sang sacubitril/valsartan</td></tr>
<tr><td>Chẹn beta</td><td>Mạch chậm, mệt, khó thở tăng khi mới tăng liều</td></tr>
<tr><td>Kháng aldosteron (spironolacton)</td><td>Tăng kali; vú to ở nam</td></tr>
<tr><td>Ức chế SGLT2 (dapagliflozin, empagliflozin)</td><td>Nhiễm khuẩn tiết niệu–sinh dục, mất nước; nhiễm toan ceton ở BN nhịn ăn, phẫu thuật</td></tr>
<tr><td>Lợi tiểu</td><td>Mất nước, hạ K, Na, Mg; chuột rút; tiểu đêm (cho uống buổi sáng)</td></tr></table>
<p class="small">Bốn nhóm thuốc nền giảm tử vong ở suy tim phân suất tống máu giảm; không tự ý bỏ liều khi BN không có triệu chứng hạ HA<sup class="rf">[[ESCHF21]]</sup><sup class="rf">[[AHAHF22]]</sup>.</p>
''')

page('B', 'acs', 'Hội chứng vành cấp: tiếp nhận & giờ đầu', '''
<div class="box warn"><span class="lab">Đau ngực = báo động</span>Đau, đè nặng, bóp nghẹt sau xương ức, lan tay trái, hàm, lưng, kéo dài &gt;10–20 phút, kèm vã mồ hôi, khó thở, buồn nôn. Người già, đái tháo đường, phụ nữ có thể chỉ mệt, khó thở, đau thượng vị.</div>
<div class="flow">
<div class="fb fill"><span class="time">≤10 phút</span> ECG 12 chuyển đạo, BS đọc ngay<sup class="rf">[[ACS25]]</sup> · monitor liên tục · máy sốc điện cạnh giường</div>
<div class="arr">↓</div>
<div class="fb soft">Kim luồn (ưu tiên tay trái; giữ động mạch quay phải cho chụp mạch) · troponin độ nhạy cao (lặp lại sau 1–2 giờ theo y lệnh) · điện giải, công thức máu, đông máu</div>
<div class="arr">↓</div>
<div class="fb soft"><b>Oxy chỉ khi SpO₂ &lt;90%</b><sup class="rf">[[ACS25]]</sup> · aspirin nhai và thuốc ức chế P2Y12 theo y lệnh · nitroglycerin ngậm nếu còn đau và HA cho phép</div>
<div class="arr">↓</div>
<div class="fb red"><b>ST chênh lên</b>: báo kíp can thiệp ngay. Mục tiêu từ khi tiếp xúc y tế đến mở thông mạch ≤90 phút<sup class="rf">[[ACS25]]</sup>; chuẩn bị BN đi phòng thông tim ({{pci-chuan-bi}})</div></div>
<h3>Nitroglycerin ngậm dưới lưỡi</h3>
<ul class="small">
<li>0,4 mg (hoặc xịt) mỗi 5 phút, tối đa 3 lần, theo y lệnh; đo HA trước mỗi liều</li>
<li><b>Không dùng</b> khi HATT &lt;90 mmHg, mạch &lt;50 hoặc &gt;100, nghi NMCT thất phải (NMCT thành dưới + tụt HA), dùng sildenafil/vardenafil &lt;24 giờ, tadalafil &lt;48 giờ</li></ul>
<h3>Ghi nhận cơn đau (mỗi lần đau)</h3>
<p class="small">Giờ bắt đầu–kết thúc, mức độ 0–10, vị trí, lan, yếu tố giảm, ECG lúc đau, sinh hiệu, thuốc đã dùng và đáp ứng.</p>
<div class="box note"><span class="lab">Thuốc chống huyết khối: theo dõi chảy máu</span>Chân răng, mũi, tiểu máu, phân đen, nôn máu, vị trí tiêm, đau đầu dữ dội, tụt Hb. Không tiêm bắp. Hạn chế chọc kim; gộp các lần lấy máu.</div>
''')

page('B', 'acs-bien-chung', 'Nhồi máu cơ tim: biến chứng & chăm sóc những ngày đầu', '''
<table class="t">
<tr><th style="width:26%">Biến chứng</th><th>Dấu hiệu ĐD phát hiện</th><th style="width:26%">Làm ngay</th></tr>
<tr><td>Rung thất, nhịp nhanh thất</td><td>Báo động monitor, mất mạch, mất ý thức</td><td>Gọi cấp cứu, CPR, sốc điện ({{ngung-tim}})</td></tr>
<tr><td>Nhịp chậm, block AV</td><td>Mạch &lt;40–50, choáng váng, tụt HA (hay gặp NMCT thành dưới)</td><td>Báo BS; chuẩn bị atropine, máy tạo nhịp tạm thời</td></tr>
<tr><td>Suy tim, sốc tim</td><td>Khó thở, ran phổi, HATT &lt;90, chi lạnh, tiểu ít</td><td>{{suy-tim-cap}}, {{van-mach}}</td></tr>
<tr><td>Thiếu máu cơ tim tái phát, tắc stent</td><td>Đau ngực lại, ST thay đổi</td><td>ECG ngay, báo BS, nitrat theo y lệnh</td></tr>
<tr><td>Biến chứng cơ học (hở hai lá cấp, thủng vách)</td><td>Âm thổi mới, phù phổi hoặc tụt HA đột ngột ngày 2–7</td><td>Báo BS khẩn, siêu âm tim</td></tr>
<tr><td>Chảy máu</td><td>Vị trí chọc mạch, tiêu hóa, tiết niệu, não</td><td>Ép cầm máu, báo BS, xét nghiệm Hb</td></tr>
<tr><td>Viêm màng ngoài tim</td><td>Đau ngực thay đổi theo tư thế, cọ màng tim, sốt nhẹ</td><td>Báo BS</td></tr></table>
<h3>Chăm sóc 24–72 giờ đầu</h3>
<div class="grid2"><div><ul class="small">
<li>Monitor nhịp liên tục ít nhất 24 giờ (dài hơn nếu nguy cơ cao, theo y lệnh)</li>
<li>Nghỉ ngơi, giảm lo âu; giải thích thủ thuật</li>
<li>Chẹn beta uống trong 24 giờ đầu nếu không chống chỉ định (theo y lệnh); statin liều cao<sup class="rf">[[ACS25]]</sup></li>
<li>Tránh táo bón, gắng sức khi đi tiêu (thuốc nhuận tràng theo y lệnh)</li></ul></div>
<div><ul class="small">
<li>Vận động sớm theo y lệnh khi hết đau, huyết động ổn: ngồi dậy → đi quanh giường → đi trong phòng</li>
<li>Dừng vận động khi: đau ngực, khó thở, mạch tăng &gt;20–30 lần/phút so với nghỉ, HA tụt, loạn nhịp</li>
<li>Tư vấn bỏ thuốc lá, tham gia phục hồi chức năng tim ({{xuat-vien}})</li></ul></div></div>
''')

page('B', 'dot-quy', 'Đột quỵ não cấp: nhận biết & giờ đầu', '''
<div class="box warn"><span class="lab">BE-FAST: nghi đột quỵ, báo BS và kích hoạt quy trình ngay</span>
<b>B</b> mất thăng bằng · <b>E</b> nhìn mờ, mất thị lực · <b>F</b> méo mặt · <b>A</b> yếu tay chân · <b>S</b> nói khó, nói ngọng · <b>T</b> thời gian: ghi giờ khởi phát, hoặc <b>giờ cuối cùng thấy BN bình thường</b>.
Đột quỵ có thể xảy ra ngay trên khoa tim mạch: sau chụp/can thiệp mạch vành, rung nhĩ, sau phẫu thuật tim.</div>
<div class="flow">
<div class="fb fill">Sinh hiệu, SpO₂, <b>đường huyết mao mạch ngay</b> (hạ đường huyết giả đột quỵ) · GCS ({{thang-diem}}) · ghi giờ</div>
<div class="arr">↓</div>
<div class="fb soft">Nhịn ăn uống cả thuốc uống đến khi sàng lọc nuốt đạt · nằm đầu bằng hoặc cao ≤30° tùy dung nạp; đầu cao 30° nếu nôn, nguy cơ sặc · kim luồn tay bên <b>không liệt</b></div>
<div class="arr">↓</div>
<div class="fb soft">Chuẩn bị chụp CT/MRI khẩn · lấy máu (đông máu, công thức máu) không làm chậm chụp · cân nặng (để tính liều TSH)</div>
<div class="arr">↓</div>
<div class="fb">Oxy chỉ khi SpO₂ &lt;94% · sốt &gt;38 °C: hạ sốt, tìm nguyên nhân · <b>không truyền dịch có glucose</b> (G5%) trừ khi hạ đường huyết · NaCl 0,9% nếu cần dịch <span class="ck">ĐỐI CHIẾU</span></div></div>
<h3>Huyết áp trong đột quỵ nhồi máu</h3>
<table class="t">
<tr><th style="width:42%">Tình huống</th><th>Ngưỡng thường dùng (theo y lệnh)</th></tr>
<tr><td>Trước tiêu sợi huyết</td><td>Phải hạ xuống <b>&lt;185/110</b> mới được truyền <span class="ck">ĐỐI CHIẾU</span></td></tr>
<tr><td>Trong và 24 giờ sau TSH</td><td>Giữ <b>≤180/105</b> <span class="ck">ĐỐI CHIẾU</span></td></tr>
<tr><td>Không TSH, không lấy huyết khối</td><td>Thường không hạ nếu &lt;220/120, trừ bệnh kèm cần hạ (theo BS)</td></tr>
<tr><td>Sau tái thông</td><td>Hạ tích cực HATT &lt;140 <b>không được khuyến cáo</b> (AHA/ASA 2026)<sup class="rf">[[STROKE26]]</sup></td></tr></table>
<p class="small">Đường huyết: điều trị hạ đường huyết; kiểm soát đường huyết quá chặt 80–130 mg/dL không được khuyến cáo vì tăng hạ đường huyết nặng<sup class="rf">[[STROKE26]]</sup>. Khung giờ TSH: trong 4,5 giờ (chọn lọc đến 9 giờ hoặc không rõ giờ khởi phát với hình ảnh học nâng cao)<sup class="rf">[[STROKE26]]</sup>.</p>
''')

page('B', 'dot-quy-tsh', 'Đột quỵ: chăm sóc khi và sau tiêu sợi huyết', '''
<h3>Thuốc tiêu sợi huyết (ĐD kiểm tra chéo liều)</h3>
<table class="t">
<tr><th style="width:24%">Thuốc</th><th>Liều & cách dùng</th></tr>
<tr><td>Alteplase</td><td>0,9 mg/kg (tối đa 90 mg): 10% tiêm TM trong 1 phút, phần còn lại truyền 60 phút bằng bơm tiêm/máy truyền. Hết thuốc: tráng dây bằng NaCl 0,9% cùng tốc độ để BN nhận đủ liều trong dây</td></tr>
<tr><td>Tenecteplase</td><td>0,25 mg/kg (tối đa 25 mg) tiêm TM một lần trong 5–10 giây</td></tr></table>
<div class="box key"><span class="lab">Theo dõi thần kinh + HA sau bắt đầu TSH</span>
<table class="t plain"><tr><td style="width:38%">Mỗi 15 phút</td><td>trong 2 giờ đầu</td></tr>
<tr><td>Mỗi 30 phút</td><td>trong 6 giờ tiếp</td></tr>
<tr><td>Mỗi 1 giờ</td><td>đến đủ 24 giờ</td></tr></table>
<p class="small">Theo khuyến cáo AHA/ASA trước đây, đa số trung tâm vẫn dùng <span class="ck">ĐỐI CHIẾU</span>. Mỗi lần: HA, mạch, GCS, đồng tử, sức cơ hoặc NIHSS theo người được đào tạo<sup class="rf">[[NIHSS]]</sup>.</p></div>
<div class="box warn"><span class="lab">Nghi chảy máu não: dừng truyền alteplase, báo BS ngay</span>Đau đầu dữ dội, buồn nôn–nôn, tri giác giảm, yếu liệt nặng thêm (NIHSS tăng ≥4), HA tăng vọt. Chuẩn bị CT khẩn, xét nghiệm đông máu, fibrinogen.<br><b>Phù mạch</b> (sưng môi, lưỡi, họng, nhất là BN dùng ƯCMC): báo BS, chuẩn bị xử trí đường thở.</div>
<h3>24 giờ đầu sau TSH</h3>
<ul class="small">
<li>Trì hoãn đặt sonde dạ dày, sonde tiểu, catheter động mạch nếu BN chịu được mà không cần</li>
<li>Không dùng kháng đông, kháng kết tập trong 24 giờ đầu trừ khi BS chỉ định; chụp lại CT trước khi bắt đầu</li>
<li>Không tiêm bắp; ép lâu hơn các vị trí chọc kim; quan sát chảy máu chân răng, tiểu, phân</li>
<li>Sàng lọc nuốt trước khi cho ăn uống, uống thuốc; nghi sặc: nhịn, báo BS</li>
<li>Tư thế chống co cứng, đỡ vai liệt; xoay trở mỗi 2 giờ ({{xoay-tro}}); phòng ngã ({{phong-nga}})</li></ul>
<h3>Sàng lọc nuốt tại giường (đơn giản)</h3>
<p class="small">BN tỉnh, ngồi thẳng, ho được. Cho uống 1 thìa nước ×3 lần, rồi 50–90 mL uống liên tục. <b>Không đạt</b> nếu ho, sặc, giọng ướt/khàn, chảy nước ra miệng, SpO₂ giảm ≥2%: nhịn ăn uống qua miệng, báo BS (đặt sonde dạ dày sau 24 giờ nếu đã TSH) <span class="ck">ĐỐI CHIẾU</span>.</p>
''')

page('B', 'tha', 'Tăng huyết áp nặng & cơn tăng huyết áp', '''
<table class="t">
<tr><th style="width:26%"></th><th>Cấp cứu tăng huyết áp</th><th>THA nặng không tổn thương cơ quan</th></tr>
<tr><td>Định nghĩa</td><td>HA rất cao (thường ≥180/110) <b>kèm tổn thương cơ quan cấp</b>: đau ngực, phù phổi, bóc tách động mạch chủ, đột quỵ, lú lẫn, co giật, suy thận cấp, sản giật</td><td>HA ≥180/110, không triệu chứng tổn thương cơ quan</td></tr>
<tr><td>Điều trị</td><td>Thuốc truyền TM, theo dõi sát (nên ở hồi sức)</td><td>Thuốc uống, hạ từ từ trong 24–48 giờ</td></tr>
<tr><td>Tốc độ hạ</td><td>Thường giảm <b>không quá 25%</b> HA trung bình trong giờ đầu, rồi về ~160/100 trong 2–6 giờ tiếp<sup class="rf">[[ESCHTN24]]</sup><sup class="rf">[[PEIX]]</sup></td><td>Không hạ nhanh bằng thuốc ngậm dưới lưỡi (nifedipine ngậm: không dùng)</td></tr></table>
<div class="box warn"><span class="lab">Ngoại lệ: mục tiêu nhanh hơn</span>Bóc tách động mạch chủ cấp: HATT &lt;120 và mạch &lt;60 trong vòng 1 giờ (theo y lệnh). Đột quỵ: theo ngưỡng riêng ({{dot-quy}}).</div>
<h3>Thuốc truyền thường dùng (kiểm tra chéo y lệnh)</h3>
<table class="t">
<tr><th style="width:22%">Thuốc</th><th>Liều thường dùng</th><th style="width:32%">Điều dưỡng lưu ý</th></tr>
<tr><td>Nicardipine</td><td>Khởi đầu 5 mg/giờ, tăng 2,5 mg/giờ mỗi 5–15 phút, tối đa 15 mg/giờ</td><td>Viêm TM ngoại vi: đổi vị trí kim mỗi 12 giờ nếu truyền ngoại vi (theo hướng dẫn nhà sản xuất); tương kỵ RL, bicarbonat ({{tuong-ky}})</td></tr>
<tr><td>Nitroglycerin</td><td>5 µg/phút, tăng 5 µg/phút mỗi 3–5 phút theo đáp ứng</td><td>Dùng dây truyền không PVC; đau đầu, tụt HA; ưu tiên khi phù phổi, HCVC</td></tr></table>
<p class="small">Ví dụ cách pha và đổi µg/phút ra mL/giờ: {{bom-tiem}}.</p>
<h3>Chăm sóc</h3>
<ul class="small">
<li>Đo HA mỗi 5–15 phút khi chỉnh liều; tốt nhất máy đo tự động cài chu kỳ, hoặc HA động mạch xâm lấn</li>
<li>Hạ quá nhanh: chóng mặt, lơ mơ, đau ngực, tiểu ít → giảm/dừng truyền theo y lệnh, báo BS</li>
<li>Hỏi bỏ thuốc, đau, bí tiểu, lo âu (nguyên nhân làm tăng HA giả); đo lại đúng kỹ thuật ({{sinh-hieu}}) trước khi báo "HA cao"</li></ul>
''')

page('B', 'phu', 'Phù: đánh giá & chăm sóc da phù', '''
<h3>Phân độ phù ấn lõm (thường dùng)</h3>
<table class="t dose">
<tr><th>Độ</th><th>Độ sâu vết lõm</th><th>Thời gian trở lại</th></tr>
<tr><td>1+</td><td>≈2 mm</td><td>Mất ngay</td></tr>
<tr><td>2+</td><td>≈4 mm</td><td>Vài giây (&lt;15 giây)</td></tr>
<tr><td>3+</td><td>≈6 mm</td><td>15–60 giây</td></tr>
<tr><td>4+</td><td>≈8 mm</td><td>&gt;1 phút</td></tr></table>
<p class="small">Thang bán định lượng, không thống nhất giữa các tài liệu <span class="ck">ĐỐI CHIẾU</span>. Quan trọng hơn: ghi <b>vị trí, mức lan</b> (mắt cá, cẳng chân, đùi, xương cùng, thành bụng) và so sánh hằng ngày; đo chu vi bắp chân cùng một mốc.</p>
<div class="box warn"><span class="lab">Phù cần báo bác sĩ ngay</span><ul>
<li><b>Phù một bên chân</b>, đau, nóng, đỏ: nghi huyết khối TM sâu</li>
<li>Phù mặt, môi, lưỡi, họng: phù mạch (ƯCMC, sacubitril/valsartan) hoặc phản vệ ({{phan-ve}})</li>
<li>Phù tăng nhanh kèm khó thở, tăng cân &gt;2 kg/3 ngày: suy tim mất bù</li>
<li>Bắp chân/cẳng tay căng cứng, đau tăng, tê, mất mạch: hội chứng chèn ép khoang (sau thoát mạch, chọc mạch)</li></ul></div>
<h3>Chăm sóc da phù</h3>
<div class="grid2"><div><ul class="small">
<li>Kê cao chân khi nằm/ngồi (trừ khi khó thở nằm: ưu tiên tư thế ngồi; bệnh động mạch chi dưới: hỏi BS)</li>
<li>Da phù mỏng, dễ trợt: lau nhẹ, thấm khô kẽ ngón, dưỡng ẩm, không dán băng dính trực tiếp lên da phù</li>
<li>Xoay trở thường hơn; đệm gót, xương cùng ({{loet-ep}})</li></ul></div>
<div><ul class="small">
<li>Tránh tiêm bắp, đặt kim luồn vùng phù (hấp thu kém, dễ thoát mạch, nhiễm khuẩn)</li>
<li>Bìu, âm hộ phù: nâng đỡ bằng gối/khăn, giữ khô</li>
<li>Vớ áp lực: chỉ khi BS cho phép (chống chỉ định khi thiếu máu chi, suy tim mất bù chưa kiểm soát)</li>
<li>Giày dép rộng, cắt móng cẩn thận (đái tháo đường)</li></ul></div></div>
''')

page('B', 'nhip-nhanh', 'Nhịp nhanh: nhận diện trên monitor', '''
<div class="box warn"><span class="lab">Đầu tiên: BN có ổn định không?</span>Không ổn định khi có một trong: tụt HA/sốc, đau ngực kiểu thiếu máu, suy tim cấp, rối loạn ý thức, ngất. → Gọi BS + chuẩn bị <b>sốc điện đồng bộ</b> ngay. Mất mạch → CPR ({{ngung-tim}}).</div>
<table class="t">
<tr><th style="width:24%">Nhịp</th><th>Đặc điểm trên monitor/ECG</th><th style="width:30%">ĐD chuẩn bị</th></tr>
<tr><td>Nhanh xoang</td><td>Đều, có P trước mỗi QRS, tăng giảm từ từ</td><td>Tìm nguyên nhân: sốt, đau, thiếu dịch, thiếu máu, thiếu oxy</td></tr>
<tr><td>Rung nhĩ</td><td>QRS hẹp, <b>không đều hoàn toàn</b>, không có sóng P, đường nền lăn tăn</td><td>Đếm tần số 1 phút; chống đông theo y lệnh; nguy cơ đột quỵ ({{dot-quy}})</td></tr>
<tr><td>Cuồng nhĩ</td><td>Sóng F răng cưa (DII, DIII, aVF), tần số thất thường ~150</td><td>Như rung nhĩ</td></tr>
<tr><td>Nhịp nhanh kịch phát trên thất</td><td>QRS hẹp, rất đều 150–250, khởi phát và kết thúc đột ngột</td><td>Nghiệm pháp Valsalva cải tiến, adenosine ({{nhip-nhanh-xu-tri}})</td></tr>
<tr><td>Nhịp nhanh thất</td><td><b>QRS rộng</b> (≥0,12 s), đều, ≥100–120 lần/phút</td><td>Coi QRS rộng là nhịp nhanh thất đến khi BS kết luận khác; máy sốc sẵn sàng</td></tr>
<tr><td>Xoắn đỉnh</td><td>QRS rộng xoắn quanh đường đẳng điện; thường QT dài, hạ K, hạ Mg</td><td>Magnesium sulfat TM theo y lệnh; ngừng thuốc kéo dài QT</td></tr>
<tr><td>Rung thất</td><td>Sóng hỗn loạn, không QRS</td><td>CPR + sốc điện không đồng bộ</td></tr></table>
<p class="small">Luôn in dải nhịp và làm ECG 12 chuyển đạo nếu BN ổn định (giúp BS chẩn đoán, tìm nguyên nhân). Kiểm tra dây điện cực trước khi kết luận: run tay, cử động, đánh răng có thể giống nhịp nhanh thất.</p>
<h3>Rung nhĩ trên khoa: việc của ĐD</h3>
<ul class="small">
<li>Tần số mục tiêu khi nghỉ thường &lt;110 lần/phút (theo BS)<sup class="rf">[[ESCAF24]]</sup>; báo khi &gt;120 hoặc &lt;50, có triệu chứng</li>
<li>Theo dõi chảy máu khi dùng chống đông; hỏi ngày giờ liều cuối trước thủ thuật</li>
<li>Trước sốc điện chuyển nhịp chương trình: kiểm tra chống đông đủ thời gian hoặc siêu âm qua thực quản, nhịn ăn, ký cam kết, kali máu</li></ul>
''')

page('B', 'nhip-nhanh-xu-tri', 'Nhịp nhanh: Valsalva, adenosine, sốc điện, amiodarone', '''
<h3>Nghiệm pháp Valsalva cải tiến (BN ổn định, QRS hẹp đều)</h3>
<div class="num"><span class="n">1</span><div>BN <b>ngồi 45°</b>, thổi vào bơm tiêm 10 mL (đẩy được pít-tông, áp lực ~40 mmHg) trong <b>15 giây</b>.</div></div>
<div class="num"><span class="n">2</span><div>Ngay sau đó đặt BN <b>nằm ngửa và nâng hai chân 45° trong 15 giây</b>, rồi về tư thế ngồi. Theo dõi monitor suốt.</div></div>
<p class="small">Thử nghiệm REVERT: chuyển nhịp xoang 43% so với 17% của Valsalva chuẩn<sup class="rf">[[REVERT]]</sup>; ESC 2019 khuyến cáo nghiệm pháp phế vị đầu tiên <span class="cls g">ESC I</span><sup class="rf">[[ESCSVT19]]</sup>. Không xoa xoang cảnh ở người già, có âm thổi động mạch cảnh, tiền sử đột quỵ.</p>
<h3>Adenosine (theo y lệnh, BS có mặt)</h3>
<ul class="small">
<li>Kim luồn ≥20G ở <b>tĩnh mạch lớn gần tim</b> (khuỷu tay); khóa ba chạc, bơm 20 mL NaCl 0,9% chuẩn bị sẵn</li>
<li>Tiêm <b>nhanh</b> 6 mg, ngay lập tức bơm đẩy 20 mL NaCl, nâng tay; nếu không đáp ứng: 12 mg, có thể 18 mg<sup class="rf">[[ESCSVT19]]</sup></li>
<li>Ghi dải nhịp liên tục khi tiêm. Báo trước BN: nóng mặt, tức ngực, khó thở vài giây; có thể ngừng tim ngắn</li>
<li>Thận trọng hen phế quản nặng; giảm liều khi qua TM trung tâm, ghép tim, dùng dipyridamole</li></ul>
<h3>Sốc điện chuyển nhịp đồng bộ</h3>
<ul class="chk small">
<li>Oxy, đường truyền, monitor, bóng–mask, máy hút, thuốc cấp cứu; an thần theo BS</li>
<li>Bật chế độ <b>SYNC</b>, kiểm tra dấu đồng bộ trên mỗi sóng R; bật lại SYNC sau mỗi lần sốc (nhiều máy tự tắt)</li>
<li>Năng lượng theo BS: rung nhĩ ≥200 J máy hai pha (AHA 2025)<sup class="rf">[[ALS25]]</sup></li>
<li>Hô "tránh ra" và nhìn quanh giường; sau sốc: nhịp, HA, SpO₂, tri giác, da vùng dán điện cực</li></ul>
<h3>Amiodarone TM</h3>
<ul class="small">
<li>Nhịp nhanh thất còn mạch (AHA): 150 mg truyền trong 10 phút, có thể lặp lại; sau đó truyền duy trì theo y lệnh</li>
<li>Pha trong <b>G5%</b>; nồng độ &gt;2 mg/mL nên truyền qua TM trung tâm; ngoại vi dễ viêm TM, dùng TM lớn, kiểm tra vị trí kim thường xuyên ({{pvc-cham-soc}})</li>
<li>Theo dõi: tụt HA, nhịp chậm, QT kéo dài; tương kỵ nhiều thuốc ({{tuong-ky}})</li></ul>
''')

page('B', 'van-mach', 'Thuốc vận mạch, tăng co bóp & thoát mạch', '''
<table class="t">
<tr><th style="width:22%">Thuốc</th><th>Liều thường dùng (theo y lệnh)</th><th style="width:36%">Lưu ý</th></tr>
<tr><td>Noradrenaline</td><td>0,2–1,0 µg/kg/phút; thường khởi đầu thấp, khoảng 0,05, rồi tăng dần theo MAP</td><td>Vận mạch chính trong sốc; ưu tiên TM trung tâm</td></tr>
<tr><td>Adrenaline</td><td>0,05–0,5 µg/kg/phút</td><td>Nhịp nhanh, tăng lactat</td></tr>
<tr><td>Dobutamine</td><td>2–20 µg/kg/phút</td><td>Tăng co bóp; có thể tụt HA, nhịp nhanh, loạn nhịp</td></tr>
<tr><td>Dopamine</td><td>3–5 µg/kg/phút tác dụng tăng co; &gt;5 co mạch</td><td>Nhiều loạn nhịp hơn noradrenaline</td></tr>
<tr><td>Milrinone</td><td>0,375–0,75 µg/kg/phút</td><td>Tụt HA; giảm liều khi suy thận</td></tr></table>
<p class="small">Khoảng liều theo ESC 2021 suy tim<sup class="rf">[[ESCHF21]]</sup>; liều khởi đầu noradrenaline theo thực hành hồi sức. Cách tính mL/giờ: {{bom-tiem}}.</p>
<div class="box key"><span class="lab">Nguyên tắc truyền thuốc vận mạch</span><ul>
<li>Đường truyền <b>riêng</b>, không bơm thuốc khác hay đẩy nhanh qua đường này (gây bolus vận mạch)</li>
<li>Bơm tiêm điện; dán nhãn nồng độ; <b>pha sẵn bơm kế tiếp</b>, thay nối tiếp nhanh để không gián đoạn</li>
<li>Không đo HA ở tay đang truyền; HA mỗi 5–15 phút khi chỉnh liều; tốt nhất HA động mạch xâm lấn</li>
<li>Truyền ngoại vi tạm thời: TM lớn, gần (khuỷu hoặc cao hơn), kim ≥20G, kiểm tra vị trí mỗi giờ, chuyển TM trung tâm sớm</li></ul></div>
<div class="box warn"><span class="lab">Thoát mạch thuốc vận mạch (da trắng bệch, lạnh, sưng quanh kim)</span>
<div class="num"><span class="n">1</span><div>Dừng truyền ngay, <b>để nguyên kim</b>, hút ngược thuốc còn lại qua kim nếu được, báo BS.</div></div>
<div class="num"><span class="n">2</span><div>Chuyển thuốc sang đường truyền khác ngay (BN cần vận mạch không được gián đoạn).</div></div>
<div class="num"><span class="n">3</span><div>Theo y lệnh: <b>phentolamine</b> 5–10 mg pha 10–15 mL NaCl 0,9% tiêm dưới da quanh vùng thoát mạch (theo tờ hướng dẫn noradrenaline); vẽ ranh giới vùng tổn thương, chụp ảnh, theo dõi hoại tử.</div></div></div>
''')
