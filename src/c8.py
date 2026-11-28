# -*- coding: utf-8 -*-
from c0 import page

page('F', 'thang-diem', 'Thang điểm: Glasgow & Braden', '''
<h3>Thang Glasgow (GCS)<sup class="rf">[[GCS]]</sup></h3>
<table class="t">
<tr><th style="width:26%">Mắt (E)</th><th style="width:36%">Lời nói (V)</th><th>Vận động (M)</th></tr>
<tr><td>4 Tự mở</td><td>5 Định hướng đúng</td><td>6 Làm theo lệnh</td></tr>
<tr><td>3 Mở khi gọi</td><td>4 Lú lẫn</td><td>5 Đáp ứng đúng chỗ đau</td></tr>
<tr><td>2 Mở khi kích thích đau</td><td>3 Từ ngữ không phù hợp</td><td>4 Co tay rút lại khi đau</td></tr>
<tr><td>1 Không mở</td><td>2 Âm thanh vô nghĩa</td><td>3 Co cứng kiểu vỏ (gấp)</td></tr>
<tr><td></td><td>1 Không đáp ứng</td><td>2 Duỗi cứng</td></tr>
<tr><td></td><td></td><td>1 Không đáp ứng</td></tr></table>
<p class="small">Tổng 3–15; ghi từng thành phần (ví dụ E3V4M6 = 13). BN đặt nội khí quản: ghi V = T. Giảm ≥2 điểm: báo BS ngay. ≤8: nguy cơ mất bảo vệ đường thở.</p>
<h3>Thang Braden (nguy cơ loét do tì đè)</h3>
<table class="t nih">
<tr><th style="width:18%">Mục</th><th>1</th><th>2</th><th>3</th><th>4</th></tr>
<tr><td>Cảm giác</td><td>Mất hoàn toàn</td><td>Rất hạn chế</td><td>Hạn chế nhẹ</td><td>Bình thường</td></tr>
<tr><td>Độ ẩm da</td><td>Luôn ướt</td><td>Thường ướt</td><td>Thỉnh thoảng ướt</td><td>Hiếm khi ướt</td></tr>
<tr><td>Hoạt động</td><td>Nằm tại giường</td><td>Ngồi ghế</td><td>Thỉnh thoảng đi lại</td><td>Đi lại thường xuyên</td></tr>
<tr><td>Vận động</td><td>Bất động hoàn toàn</td><td>Rất hạn chế</td><td>Hạn chế nhẹ</td><td>Không hạn chế</td></tr>
<tr><td>Dinh dưỡng</td><td>Rất kém</td><td>Có thể thiếu</td><td>Đủ</td><td>Rất tốt</td></tr>
<tr><td>Ma sát, trượt</td><td>Có vấn đề</td><td>Có thể có</td><td>Không có</td><td></td></tr></table>
<p class="small">Tổng 6–23. ≤18 có nguy cơ · 15–18 nhẹ · 13–14 trung bình · 10–12 cao · ≤9 rất cao. Áp dụng phòng ngừa ({{loet-ep}}).</p>
<h3>AVPU nhanh</h3>
<p class="small"><b>A</b> tỉnh táo · <b>V</b> đáp ứng lời nói · <b>P</b> đáp ứng đau · <b>U</b> không đáp ứng. V, P, U hoặc lú lẫn mới = 3 điểm NEWS2 ({{news2}}).</p>
''')

page('F', 'bang-tra', 'Bảng tra nhanh: con số điều dưỡng tim mạch cần nhớ', '''
<table class="t">
<tr><th style="width:42%">Nội dung</th><th>Con số</th></tr>
<tr><td>ECG khi đau ngực</td><td>Trong 10 phút</td></tr>
<tr><td>Oxy trong HCVC / suy tim / đột quỵ</td><td>SpO₂ &lt;90% / &lt;90% / &lt;94%</td></tr>
<tr><td>Đích SpO₂ chung / nguy cơ tăng CO₂</td><td>94–98% / 88–92%</td></tr>
<tr><td>Nitroglycerin ngậm</td><td>0,4 mg mỗi 5 phút, tối đa 3 lần; không khi HATT &lt;90</td></tr>
<tr><td>Thiểu niệu</td><td>&lt;0,5 mL/kg/giờ trong 6 giờ</td></tr>
<tr><td>Đáp ứng lợi tiểu TM</td><td>Nước tiểu ≥100–150 mL/giờ (6 giờ đầu); natri niệu 2 giờ ≥50–70 mmol/L</td></tr>
<tr><td>Ứ dịch suy tim</td><td>Tăng &gt;2 kg trong 3 ngày</td></tr>
<tr><td>Furosemide TM liều cao</td><td>≤4 mg/phút</td></tr>
<tr><td>KCl ngoại vi</td><td>≤40 mmol/L; ≤10 mmol/giờ; 1 g KCl ≈ 13,4 mmol</td></tr>
<tr><td>Tăng kali cần báo ngay</td><td>&gt;5,5 hoặc có thay đổi ECG</td></tr>
<tr><td>Đột quỵ: HA trước / sau TSH</td><td>&lt;185/110 / ≤180/105 trong 24 giờ</td></tr>
<tr><td>Theo dõi sau TSH</td><td>15 phút × 2 giờ → 30 phút × 6 giờ → 1 giờ đến 24 giờ</td></tr>
<tr><td>Cấp cứu THA</td><td>Giảm ≤25% trong giờ đầu</td></tr>
<tr><td>Sau PCI theo dõi</td><td>15 phút × 1 giờ → 30 phút × 1 giờ → 1 giờ × 4 giờ</td></tr>
<tr><td>Rút sheath đùi</td><td>ACT &lt;150–180 giây (theo y lệnh); ép ≥15–20 phút</td></tr>
<tr><td>CPR</td><td>100–120 lần/phút, sâu 5–6 cm, 30:2; có NKQ 1 nhịp thở/6 giây</td></tr>
<tr><td>Adrenaline ngừng tim / phản vệ</td><td>1 mg TM mỗi 3–5 phút / 0,5 mg tiêm bắp, nhắc lại 3–5 phút</td></tr>
<tr><td>Adenosine</td><td>6 mg → 12 mg (→ 18 mg) tiêm nhanh + 20 mL NaCl</td></tr>
<tr><td>Kim luồn: số lần chọc</td><td>≤2 lần/người, ≤4 lần/BN</td></tr>
<tr><td>Dây truyền liên tục / ngắt quãng / máu</td><td>96 giờ–7 ngày / 24 giờ / mỗi đơn vị hoặc 4 giờ</td></tr>
<tr><td>Số giọt/phút (bộ 20 giọt/mL)</td><td>= mL/giờ ÷ 3</td></tr>
<tr><td>Bơm tiêm điện</td><td>mL/giờ = µg/kg/phút × kg × 60 ÷ µg/mL</td></tr>
<tr><td>Mask đơn giản</td><td>Không dưới 5 L/phút</td></tr>
<tr><td>Sonde dạ dày: vị trí</td><td>X-quang hoặc pH dịch hút ≤5; không dựa vào nghe hơi</td></tr>
<tr><td>Braden / Morse / Padua nguy cơ cao</td><td>≤12 / ≥45 / ≥4</td></tr>
<tr><td>NEWS2 báo BS khẩn / cấp cứu</td><td>≥5 hoặc một thông số 3 / ≥7</td></tr></table>
''')
