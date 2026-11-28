# -*- coding: utf-8 -*-
# Bổ sung lần 2 (28/11/2026): dinh dưỡng, CVC, băng dán, chăm sóc da
from c0 import page

page('E', 'dinh-duong', 'Dinh dưỡng người bệnh nặng: tính nhu cầu', '''
<div class="box key"><span class="lab">Bước 1: sàng lọc khi nhận bệnh</span>BN nằm ≥48 giờ, ăn kém ≥5 ngày, sụt cân, suy tim mạn có suy kiệt, sau đột quỵ rối loạn nuốt, thở máy: báo BS mời dinh dưỡng đánh giá (NRS-2002 hoặc công cụ của bệnh viện). Cân nặng thật; béo phì dùng cân nặng hiệu chỉnh theo dinh dưỡng viên.</div>
<h3>Bước 2: nhu cầu mỗi ngày (người lớn)</h3>
<table class="t">
<tr><th style="width:22%">Chất</th><th>BN hồi sức, bệnh cấp nặng (ESPEN ICU)<sup class="rf">[[ESPICU19]]</sup><sup class="rf">[[ESPICU23]]</sup></th><th style="width:30%">BN nội khoa nằm khoa thường<sup class="rf">[[ESPMED18]]</sup></th></tr>
<tr><td>Năng lượng</td><td>Ngày 1–3: <b>không quá 70%</b> nhu cầu ước tính (ăn thiếu có chủ đích); sau ngày 3 tăng dần lên <b>80–100%</b>. Đo nhiệt lượng gián tiếp nếu có; nếu tính theo công thức, khoảng 20–25 kcal/kg/ngày là mức tham khảo thường dùng <span class="ck">ĐỐI CHIẾU</span></td><td>Khoảng 27 kcal/kg/ngày (người già đa bệnh); suy dinh dưỡng nặng tăng dần đến 30 kcal/kg</td></tr>
<tr><td>Đạm (protein)</td><td><b>1,3 g/kg/ngày</b>, tăng dần trong tuần đầu</td><td>≥1 g/kg/ngày</td></tr>
<tr><td>Đường (glucose)</td><td>Không quá <b>5 mg/kg/phút</b> (≈ 7 g/kg/ngày) qua tĩnh mạch</td><td>Theo tổng năng lượng</td></tr>
<tr><td>Mỡ (lipid TM)</td><td>Không quá <b>1,5 g/kg/ngày</b></td><td>–</td></tr>
<tr><td>Vitamin, vi lượng</td><td>Bổ sung <b>hằng ngày</b> khi nuôi tĩnh mạch (túi dinh dưỡng không có sẵn đủ)</td><td>Theo khẩu phần, bổ sung khi thiếu</td></tr></table>
<p class="small">Quy đổi: 1 g đạm hoặc đường ≈ 4 kcal · 1 g mỡ ≈ 9 kcal · 1 g glucose khan TM ≈ 3,4 kcal. Ví dụ BN 60 kg, ngày 5 hồi sức: năng lượng ~1200–1500 kcal, đạm ~78 g/ngày.</p>
<h3>Bước 3: chọn đường nuôi</h3>
<div class="flow">
<div class="fb fill">Ăn được miệng an toàn (sàng lọc nuốt đạt) → ăn miệng, thêm sữa uống bổ sung</div>
<div class="arr">↓ không đủ hoặc không an toàn</div>
<div class="fb soft"><b>Nuôi ăn qua sonde</b> sớm, bắt đầu liều thấp trong <b>48 giờ</b><sup class="rf">[[ESPICU19]]</sup> ({{sonde-da-day}})</div>
<div class="arr">↓ ruột không dùng được hoặc qua sonde không đạt đủ</div>
<div class="fb">Nuôi tĩnh mạch bổ sung hoặc toàn phần theo BS, thường bắt đầu trong 3–7 ngày; không dồn đủ năng lượng ngay từ đầu<sup class="rf">[[ESPICU19]]</sup> ({{nuoi-tm}})</div></div>
<div class="box warn"><span class="lab">Hội chứng nuôi ăn lại (refeeding)</span>BN đói lâu, suy kiệt, nghiện rượu, BMI thấp: khi bắt đầu nuôi, kali, phosphat, magnesi tụt nhanh → loạn nhịp, suy hô hấp, suy tim. ĐD: nhắc xét nghiệm K, P, Mg hằng ngày trong 3–5 ngày đầu; <b>vitamin B1 (thiamin) trước khi truyền glucose</b> theo y lệnh<sup class="rf">[[NUTRI]]</sup>; tăng năng lượng từ từ.</div>
''')

page('E', 'dinh-duong-2', 'Dinh dưỡng: theo dõi, đường huyết & BN tim mạch', '''
<table class="t">
<tr><th style="width:30%">Theo dõi</th><th>Tần suất, ngưỡng báo BS</th></tr>
<tr><td>Đường huyết mao mạch</td><td>Mỗi 4–6 giờ khi nuôi TM hoặc qua sonde liên tục; insulin khi &gt;180 mg/dL (10 mmol/L) theo y lệnh<sup class="rf">[[ESPICU19]]</sup>. Ngừng truyền dịch dinh dưỡng nếu &gt;250 mg/dL (14 mmol/L) và báo BS<sup class="rf">[[NUTRI]]</sup></td></tr>
<tr><td>K, Na, P, Mg, creatinin</td><td>Hằng ngày trong tuần đầu nuôi TM, sau đó theo y lệnh</td></tr>
<tr><td>Triglycerid</td><td>Khi truyền lipid: giảm tốc độ nếu &gt;400 mg/dL (4,6 mmol/L), ngừng nếu &gt;1000 mg/dL<sup class="rf">[[LIPOFLEX]]</sup></td></tr>
<tr><td>Cân nặng, dịch vào–ra</td><td>Hằng ngày; túi dinh dưỡng 1–2 L là lượng dịch lớn với BN suy tim</td></tr>
<tr><td>Thực tế đạt được</td><td>Ghi số kcal và g đạm BN thực nhận mỗi ngày (ăn miệng + sonde + TM), báo khi &lt;70% mục tiêu</td></tr></table>
<h3>Đặc thù BN tim mạch</h3>
<ul class="small">
<li><b>Suy tim</b>: muối &lt;5 g/ngày; hỏi BS hạn chế dịch; sữa nuôi ăn đậm năng lượng (1,5 kcal/mL) giúp giảm thể tích; tính dịch dinh dưỡng vào bilan</li>
<li><b>Suy tim nặng, suy kiệt tim</b>: dễ hạ albumin, mất cơ; đạm đủ giúp giữ khối cơ; vận động sớm</li>
<li><b>Đang dùng thuốc vận mạch liều cao</b>, sốc chưa ổn: nuôi qua sonde liều thấp, theo dõi chướng bụng, nôn (thiếu máu ruột)</li>
<li><b>Warfarin</b>: sữa nuôi ăn và vitamin K làm thay đổi INR; thông báo BS khi bắt đầu hoặc đổi loại sữa</li>
<li><b>Đái tháo đường</b>: dùng sữa dành cho người ĐTĐ theo dinh dưỡng viên; đường huyết theo lịch</li></ul>
<h3>Vitamin và vi lượng: điều dưỡng cần biết</h3>
<table class="t">
<tr><th style="width:30%">Nhóm</th><th>Lưu ý khi pha, truyền</th></tr>
<tr><td>Vitamin tan trong nước (B, C)</td><td>Thêm vào túi dinh dưỡng ngay trước khi treo, theo y lệnh và tờ hướng dẫn; che sáng</td></tr>
<tr><td>Vitamin tan trong dầu (A, D, E, K)</td><td>Pha vào nhũ dịch lipid theo hướng dẫn sản phẩm</td></tr>
<tr><td>Vi lượng (kẽm, đồng, selen, sắt...)</td><td>Thêm vào túi theo y lệnh; không tự thêm khi chưa có dữ liệu tương hợp</td></tr>
<tr><td>Thiamin (B1)</td><td>BN nguy cơ nuôi ăn lại, nghiện rượu: tiêm trước khi bắt đầu glucose</td></tr></table>
<p class="small">Mọi thuốc, vitamin, điện giải thêm vào túi dinh dưỡng phải pha vô khuẩn (tốt nhất tại khoa dược) và ghi nhãn: tên, liều thêm vào, giờ pha, người pha. Thêm xong dùng ngay<sup class="rf">[[NUTRI]]</sup><sup class="rf">[[LIPOFLEX]]</sup>.</p>
''')

page('D', 'nuoi-tm', 'Nuôi dưỡng tĩnh mạch ngoại vi: Nutriflex peri & túi 3 ngăn', '''
<table class="t">
<tr><th style="width:24%">Mỗi 1000 mL</th><th>Nutriflex peri (2 ngăn)<sup class="rf">[[NUTRI]]</sup></th><th>Nutriflex Lipid peri / Lipoflex peri (3 ngăn)<sup class="rf">[[LIPOFLEX]]</sup></th></tr>
<tr><td>Đạm (acid amin)</td><td>40 g</td><td>32 g</td></tr>
<tr><td>Đường (glucose)</td><td>80 g</td><td>64 g</td></tr>
<tr><td>Mỡ (lipid)</td><td><b>Không có</b></td><td>40 g (dầu đậu nành + MCT)</td></tr>
<tr><td>Năng lượng</td><td>480 kcal</td><td>765 kcal (túi 1250 mL: 955 kcal)</td></tr>
<tr><td>Điện giải (mmol)</td><td>Na 27, K 15, Mg 4, Ca 2,5, P 5,7</td><td>Na 40, K 24, Mg 2,4, Ca 2,4, P 6</td></tr>
<tr><td>Áp lực thẩm thấu</td><td>900 mOsm/L</td><td>840 mOsm/L</td></tr>
<tr><td>Tốc độ tối đa</td><td colspan="2">2,5 mL/kg/giờ (70 kg: 175 mL/giờ)</td></tr>
<tr><td>Liều tối đa/ngày</td><td colspan="2">40 mL/kg (70 kg: 2800 mL)</td></tr>
<tr><td>Màng lọc trên dây</td><td>0,2 µm</td><td>1,2 µm (cho lipid đi qua)</td></tr>
<tr><td>Thời gian dùng qua TM ngoại vi</td><td>Không quá 10 ngày</td><td>Không quá 7 ngày; mỗi túi treo tối đa 24 giờ</td></tr></table>
<p class="small">Số liệu theo tờ tóm tắt đặc tính sản phẩm (SmPC, Anh). Đối chiếu tờ hướng dẫn của lô hàng tại bệnh viện. Nutriflex peri không chứa vitamin, vi lượng: cần bổ sung riêng theo y lệnh ({{dinh-duong-2}}). Dịch nuôi TM ngoại vi nên có áp lực thẩm thấu ≤850–900 mOsm/L<sup class="rf">[[ESPCVC09]]</sup>.</p>
<div class="box key"><span class="lab">Chuẩn bị & treo túi</span><ul>
<li>Kiểm tra túi ngoài, hạn dùng, dịch trong (ngăn lipid trắng đục đồng nhất)</li>
<li>Trải túi trên mặt phẳng, dùng hai tay ép để <b>mở các đường hàn giữa các ngăn</b>; lắc nhẹ trộn đều. Túi 3 ngăn: mở ngăn đạm–đường trước, thêm thuốc (nếu có) rồi mới mở ngăn lipid. Không treo túi chưa mở đường hàn</li>
<li>Sau khi nối dây phải dùng ngay; túi dùng dở không giữ lại dùng tiếp</li>
<li>Dùng máy truyền; dây và màng lọc đúng loại; thay dây mỗi 24 giờ (dịch có lipid)<sup class="rf">[[INS24]]</sup></li></ul></div>
<div class="box warn"><span class="lab">Không truyền chung</span><ul>
<li><b>Máu</b> và chế phẩm máu: không cùng bộ dây (nguy cơ ngưng kết giả)<sup class="rf">[[NUTRI]]</sup></li>
<li>Không thêm thuốc, điện giải vào túi khi chưa có dữ liệu tương hợp; dịch có calci: không cùng lúc với <b>ceftriaxone</b> ({{tuong-ky}})</li>
<li>Tốt nhất dùng <b>đường truyền riêng</b>; không bơm thuốc qua dây dinh dưỡng; không dùng dây dinh dưỡng để lấy máu</li></ul></div>
<p class="small">Theo dõi: viêm TM ngoại vi (kiểm tra vị trí kim ít nhất hằng ngày, tốt nhất mỗi ca, thang VIP {{pvc-cham-soc}}); đường huyết; điện giải; dấu quá tải dịch ở BN suy tim. Ngừng đột ngột ở BN đang truyền glucose nhiều: theo dõi hạ đường huyết.</p>
''')

page('D', 'cvc', 'Catheter tĩnh mạch trung tâm (CVC): chăm sóc hằng ngày', '''
<table class="t">
<tr><th style="width:30%">Việc</th><th>Cách làm và khoảng thời gian</th></tr>
<tr><td>Đánh giá nhu cầu</td><td><b>Mỗi ngày</b> hỏi BS còn cần CVC không; rút sớm nhất có thể. Không thay CVC định kỳ để phòng nhiễm khuẩn<sup class="rf">[[CDC11]]</sup></td></tr>
<tr><td>Băng vị trí đặt</td><td>Băng trong suốt bán thấm vô khuẩn: thay <b>mỗi 7 ngày</b>; băng gạc: <b>mỗi 2 ngày</b>; thay ngay khi ẩm, bong, bẩn, có máu<sup class="rf">[[CDC11]]</sup><sup class="rf">[[INS24]]</sup></td></tr>
<tr><td>Băng có chlorhexidine (CHG)</td><td>Người lớn (≥18 tuổi) đặt CVC ngắn hạn không đường hầm: <b>khuyến cáo</b> dùng băng tẩm CHG được cấp phép chỉ định giảm nhiễm khuẩn huyết (CDC 2017, mức IA)<sup class="rf">[[CDC17]]</sup> ({{bang-dan}})</td></tr>
<tr><td>Sát khuẩn da khi thay băng</td><td>Chlorhexidine &gt;0,5% trong cồn, để khô hoàn toàn rồi mới dán băng</td></tr>
<tr><td>Cổng tiêm, đầu nối không kim</td><td><b>Chà sát</b> bằng cồn 70% hoặc CHG–cồn trước mỗi lần dùng, <b>≥15 giây</b>, rồi để khô hoàn toàn (thời gian tối ưu chưa thống nhất)<sup class="rf">[[CDC11]]</sup><sup class="rf">[[INS24]]</sup></td></tr>
<tr><td>Đầu nối không kim</td><td>Không thay thường xuyên hơn mỗi 72 giờ (CDC) hoặc theo nhà sản xuất; thường thay cùng dây truyền; thay ngay khi bẩn, có máu, bị tháo ra<sup class="rf">[[CDC11]]</sup></td></tr>
<tr><td>Bơm tráng</td><td>NaCl 0,9% bằng bơm tiêm ≥10 mL, kỹ thuật bơm–ngưng; trước–sau mỗi thuốc, sau lấy máu; khóa nòng không dùng</td></tr>
<tr><td>Ghi nhận mỗi ca</td><td>Chiều dài catheter ngoài da (so với lúc đặt), vị trí, số nòng và thuốc ở mỗi nòng, ngày đặt, ngày thay băng</td></tr></table>
<div class="grid2"><div class="box warn"><span class="lab">Báo BS ngay</span><ul>
<li>Sốt, rét run khi bơm/truyền qua catheter</li>
<li>Đỏ, mủ, đau quanh chỗ đặt</li>
<li>Catheter tuột ra, đo dài ngoài da thay đổi</li>
<li>Không hút ngược được máu, tắc nòng</li>
<li>Phù tay, cổ, mặt cùng bên (huyết khối)</li>
<li>Khó thở đột ngột, tụt HA (thuyên tắc khí)</li></ul></div>
<div class="box key"><span class="lab">Lấy máu qua CVC</span><ul>
<li>Dừng các dịch truyền theo y lệnh (không dừng vận mạch nếu nòng khác)</li>
<li>Hút bỏ 5–10 mL đầu (hoặc theo quy trình), lấy mẫu, bơm tráng 10–20 mL</li>
<li>Không lấy máu đo kali, đường huyết, thuốc từ nòng đang truyền chính chất đó</li></ul></div></div>
<h3>Rút CVC (phòng thuyên tắc khí)</h3>
<p class="small">CVC cổ/dưới đòn: BN nằm ngửa đầu bằng hoặc đầu thấp để vị trí đặt thấp hơn tim (CVC đùi: nằm thẳng) · bảo BN <b>làm Valsalva hoặc nín thở</b> khi rút; không làm được thì rút trong thì thở ra; BN thở máy: rút cuối thì thở vào · ép ≥5 phút, lâu hơn nếu dùng kháng đông · dán <b>băng kín khí</b> (gạc tẩm vaselin + film trong suốt), thường giữ 24 giờ · nằm ít nhất 30 phút · kiểm tra đầu catheter còn nguyên. Bằng chứng về tư thế và Valsalva còn ít; theo quy trình bệnh viện <span class="ck">ĐỐI CHIẾU</span>.</p>
''')

page('D', 'bang-dan', 'Băng dán sau thủ thuật & đường truyền', '''
<table class="t">
<tr><th style="width:24%">Tình huống</th><th>Băng dán nên dùng</th><th style="width:30%">Lưu ý</th></tr>
<tr><td>Đặt kim luồn ngoại vi</td><td>Băng trong suốt bán thấm vô khuẩn dành cho kim luồn (loại có viền gia cố, ví dụ IV3000, Tegaderm IV)<sup class="rf">[[INS24]]</sup></td><td>Nhìn thấy chỗ đâm kim; ghi ngày giờ lên băng. Không quấn băng dính vòng quanh chi</td></tr>
<tr><td>Rút kim luồn</td><td>Gạc vô khuẩn nhỏ + băng dính, hoặc băng cá nhân</td><td>Ép nhẹ 2–3 phút; BN dùng kháng đông/kháng kết tập ép ≥5 phút; kiểm tra đầu catheter còn nguyên</td></tr>
<tr><td>CVC</td><td>Băng trong suốt có <b>gel chlorhexidine</b> (ví dụ Tegaderm CHG) hoặc băng trong suốt + <b>miếng xốp tẩm CHG</b> (ví dụ Biopatch) quanh chân catheter<sup class="rf">[[CDC17]]</sup></td><td>Chảy máu, rỉ dịch nhiều ở 24 giờ đầu: dùng gạc, thay mỗi 2 ngày, chuyển băng trong suốt khi hết rỉ</td></tr>
<tr><td>Rút CVC</td><td>Gạc tẩm vaselin + băng kín khí</td><td>Giữ ≥24 giờ ({{cvc}})</td></tr>
<tr><td>Sau tháo băng ép quay (TR band)</td><td>Gạc vô khuẩn gấp nhỏ đặt đúng điểm chọc + băng dán trong suốt vô khuẩn<sup class="rf">[[TERUMO]]</sup>; <b>không quấn vòng tròn chặt</b> quanh cổ tay (giữ dòng chảy động mạch quay) <span class="ck">ĐỐI CHIẾU</span></td><td>Kiểm tra mạch quay, màu bàn tay sau dán; bọng nước: {{bong-nuoc}}</td></tr>
<tr><td>Sau rút sheath đùi (ép tay)</td><td>Sau khi ép tay cầm máu: gạc vô khuẩn nhỏ hoặc băng trong suốt; băng ép bẹn chỉ khi quy trình khoa quy định</td><td>Băng ép và bao cát <b>không thay được ép tay</b>, còn có thể che chảy máu<sup class="rf">[[LHSC]]</sup>; phải nhìn được vị trí và bắt được mạch mu chân</td></tr>
<tr><td>Thiết bị đóng mạch đùi</td><td>Băng gạc vô khuẩn hoặc băng trong suốt nhỏ theo hướng dẫn thiết bị</td><td>Không ép mạnh lên nút chặn collagen</td></tr>
<tr><td>Da mỏng, người già, phù</td><td>Băng viền silicone, băng dính giấy; dùng film bảo vệ da không cồn trước khi dán</td><td>Gỡ băng chậm, kéo song song mặt da, giữ da ({{cham-soc-da}})</td></tr></table>
<div class="box key"><span class="lab">Nguyên tắc chung</span><ul>
<li>Băng vô khuẩn trên mọi vết chọc mạch; ghi ngày giờ và người làm</li>
<li>Băng trong suốt cho phép quan sát; băng gạc khi rỉ máu/dịch hoặc BN ra mồ hôi nhiều</li>
<li>Không quấn băng dính vòng tròn kín chu vi chi (gây garo, chèn ép khi phù tăng)</li>
<li>Da bị kích ứng băng dính: đổi loại băng, film bảo vệ da; ghi vào hồ sơ dị ứng nếu nặng</li></ul></div>
<p class="small">Tên thương mại chỉ là ví dụ; dùng loại có tại bệnh viện với cùng tính năng.</p>
''')

page('E', 'cham-soc-da', 'Chăm sóc da khi nằm lâu: viêm da do ẩm, hăm, thuốc bôi', '''
<table class="t">
<tr><th style="width:22%"></th><th>Viêm da do tiểu–tiêu không tự chủ (IAD)</th><th style="width:36%">Loét do tì đè</th></tr>
<tr><td>Vị trí</td><td>Vùng tiếp xúc nước tiểu, phân: tầng sinh môn, mông, bẹn, nếp lằn mông</td><td>Trên mỏm xương (xương cùng, gót) hoặc dưới thiết bị</td></tr>
<tr><td>Hình dạng</td><td>Lan tỏa, bờ không rõ, loang lổ; đỏ bóng, rỉ dịch, trợt nông</td><td>Giới hạn rõ, đỏ không mất khi ấn, có thể sâu</td></tr>
<tr><td>Điều kiện</td><td><b>Phải có</b> tiểu/tiêu không tự chủ</td><td>Tì đè, trượt; có thể đồng thời với IAD</td></tr></table>
<p class="small">Phân biệt IAD, loét tì đè, hăm kẽ để chăm sóc đúng<sup class="rf">[[IADCONS]]</sup>. Phân loại IAD (Ghent GLOBIAD): <b>1A</b> đỏ kéo dài, không nhiễm khuẩn · <b>1B</b> đỏ kéo dài có dấu nhiễm khuẩn · <b>2A</b> mất da, không nhiễm khuẩn · <b>2B</b> mất da có nhiễm khuẩn<sup class="rf">[[GLOBIAD]]</sup>. Nấm Candida: sẩn–mụn mủ vệ tinh quanh vùng đỏ.</p>
<div class="box key"><span class="lab">IAD: làm sạch – bảo vệ – phục hồi</span><ul>
<li><b>Làm sạch</b> nhẹ ngay sau mỗi lần đi tiêu và ít nhất mỗi ngày; dùng dung dịch rửa có pH gần da, không cần xả lại; <b>tránh xà phòng kiềm</b>, không chà xát; thấm khô<sup class="rf">[[COCHIAD]]</sup></li>
<li><b>Bảo vệ</b>: bôi lớp chống ẩm để lại trên da (kem kẽm oxyd, kem dimethicone, vaselin, hoặc film bảo vệ da không cồn dạng xịt/lau)</li>
<li>Tã, tấm lót thấm hút tốt, thay ngay khi ướt; tìm nguyên nhân tiêu chảy. Cải thiện sau 1–2 ngày, khỏi trong 1–2 tuần; không đỡ: báo BS</li></ul></div>
<h3>Hăm kẽ (nếp da: bẹn, dưới vú, nếp bụng, nách)</h3>
<p class="small">Giữ nếp da khô, giảm cọ xát; vải mềm thấm ẩm; thay đổi tư thế. Không chèn gạc hoặc khăn giấy vào nếp da<sup class="rf">[[MASD]]</sup>. Nhiễm nấm: thuốc kháng nấm bôi theo y lệnh.</p>
<h3>Thuốc bôi và sản phẩm thường dùng</h3>
<table class="t">
<tr><th style="width:30%">Nhóm</th><th>Dùng khi</th><th style="width:30%">Lưu ý</th></tr>
<tr><td>Kem kẽm oxyd</td><td>Bảo vệ da vùng tã, IAD 1A</td><td>Lớp mỏng; chỉ lau phần bẩn, không chà sạch hết kem</td></tr>
<tr><td>Kem dimethicone, vaselin</td><td>Chống ẩm, da khô nứt</td><td>Không bôi dày dưới băng dán</td></tr>
<tr><td>Film bảo vệ da không cồn (acrylate, xịt/lau)</td><td>Da trợt nông, trước khi dán băng</td><td>Không xót; để khô 30 giây</td></tr>
<tr><td>Kháng nấm: miconazol, clotrimazol, nystatin</td><td>Nhiễm Candida (IAD 1B/2B, hăm)</td><td>Theo y lệnh, đủ ngày; giữ khô</td></tr>
<tr><td>Kem dưỡng ẩm (urea, glycerin)</td><td>Da khô, sau tắm</td><td>Không bôi kẽ, vùng ẩm</td></tr>
<tr><td>Corticoid bôi, kháng sinh bôi</td><td>Chỉ khi BS chỉ định</td><td>Không dùng thường quy trên vết loét, vùng IAD</td></tr></table>
''')

page('E', 'loet-cham-soc', 'Chăm sóc vết loét cùng cụt theo độ', '''
<div class="box warn"><span class="lab">Điều trị nền quan trọng hơn băng</span>Giảm áp hoàn toàn lên vết loét (không nằm đè, nghiêng 30°, đệm giảm áp), dinh dưỡng đủ đạm ({{dinh-duong}}), kiểm soát ẩm (IAD đi kèm, {{cham-soc-da}}), kiểm soát đường huyết.</div>
<table class="t">
<tr><th style="width:18%">Độ</th><th>Băng / chăm sóc gợi ý (EPUAP/NPIAP 2019, NICE)<sup class="rf">[[EPUAP19]]</sup><sup class="rf">[[NICE179]]</sup></th></tr>
<tr><td>1</td><td>Giảm áp là chính; dưỡng ẩm, kem bảo vệ. Có thể dán <b>băng foam silicone nhiều lớp</b> lên xương cùng để phòng tiến triển</td></tr>
<tr><td>2</td><td>Không nhiễm khuẩn: <b>hydrocolloid</b>, hydrogel hoặc băng polymer; rỉ dịch vừa–nhiều: <b>foam</b>. Bóng nước còn nguyên: giữ nguyên</td></tr>
<tr><td>3–4</td><td>Ít dịch: <b>hydrogel</b>; dịch vừa: <b>calci alginat</b> hoặc foam; dịch nhiều: foam, băng siêu thấm. Film trong suốt chỉ làm lớp ngoài</td></tr>
<tr><td>Hoại tử, giả mạc</td><td>Báo BS cắt lọc (cắt lọc tự tiêu bằng hydrogel, hoặc ngoại khoa)</td></tr>
<tr><td>Nhiễm khuẩn tại chỗ</td><td>Báo BS; dung dịch rửa kháng khuẩn và băng kháng khuẩn (bạc, iod chậm phóng thích) theo y lệnh</td></tr></table>
<h3>Quy trình thay băng</h3>
<div class="num"><span class="n">1</span><div>Vệ sinh tay, găng; gỡ băng cũ nhẹ nhàng (thấm NaCl nếu dính). Đánh giá: kích thước dài × rộng × sâu, đường hầm, nền (đỏ, vàng, đen), dịch, mùi, da xung quanh; chụp ảnh theo quy định.</div></div>
<div class="num"><span class="n">2</span><div>Rửa vết loét và da xung quanh bằng NaCl 0,9% hoặc nước sạch đã đun sôi để nguội/dung dịch rửa vết thương; nghi nhiễm khuẩn: dung dịch kháng khuẩn theo y lệnh<sup class="rf">[[EPUAP19]]</sup>.</div></div>
<div class="num"><span class="n">3</span><div>Bảo vệ da xung quanh (film không cồn), đắp băng đã chọn, phủ rộng hơn bờ vết 2–3 cm; vùng cùng cụt gần hậu môn: băng có viền kín. Ghi hồ sơ, lịch thay (theo loại băng hoặc khi thấm 2/3, bong, dính phân).</div></div>
<div class="box note"><span class="lab">Không nên</span><ul>
<li>Băng gạc khô cho loét độ 2–4 (dính, làm khô nền vết thương)<sup class="rf">[[NICE179]]</sup></li>
<li>Thuốc sát khuẩn, kháng sinh bôi thường quy trên vết loét sạch<sup class="rf">[[NICE179]]</sup></li>
<li>Xoa bóp vùng da đỏ, phơi đèn sưởi, vòng đệm hình bánh xe (gây thiếu máu vòng quanh)</li></ul></div>
<p class="small">Báo BS khi: loét độ 3–4, không phân độ được, tổn thương mô sâu, sốt, đỏ lan, mùi hôi, lộ xương, không cải thiện sau 2 tuần.</p>
''')

page('C', 'bong-nuoc', 'Bọng nước & tổn thương da sau băng ép động mạch quay', '''
<p class="small">Bọng nước (bóng nước) cổ tay–cẳng tay sau băng ép quay hiếm gặp, chủ yếu được mô tả qua ca bệnh; nguyên nhân: ép quá mạnh hoặc quá lâu, da dính vào băng khi xả khí, kích ứng chất liệu băng<sup class="rf">[[VASU]]</sup>. Ép ngắn và vừa đủ (cầm máu nhưng còn dòng chảy) giúp giảm tổn thương da ({{pci-quay}}).</p>
<div class="box key"><span class="lab">Phòng ngừa</span><ul>
<li>Bơm khí vừa đủ cầm máu, xả sớm theo quy trình; không để băng lâu hơn y lệnh</li>
<li>Kiểm tra da dưới và quanh băng mỗi lần đánh giá; đặt gạc mỏng/lót dưới phần nhựa cứng nếu quy trình cho phép</li>
<li>Da mỏng, người già, dùng corticoid: báo BS để rút ngắn thời gian ép</li>
<li>Khi tháo băng: gỡ chậm, giữ da, không kéo bong lớp thượng bì</li></ul></div>
<h3>Chăm sóc bọng nước (nguyên tắc chăm sóc vết thương chung)</h3>
<table class="t">
<tr><th style="width:26%">Tình huống</th><th>Cách làm</th></tr>
<tr><td>Bọng nhỏ, còn nguyên</td><td><b>Giữ nguyên</b> (vòm bọng là lớp băng tốt nhất); che bằng băng không dính hoặc film trong suốt, tránh cọ xát<sup class="rf">[[BLISTER]]</sup></td></tr>
<tr><td>Bọng lớn, căng, đau</td><td>Theo y lệnh: sát khuẩn, chọc hút bằng kim vô khuẩn ở bờ dưới, <b>giữ lại vòm</b>, ép nhẹ, băng không dính <span class="ck">ĐỐI CHIẾU</span></td></tr>
<tr><td>Bọng đã vỡ, trợt da</td><td>Rửa NaCl 0,9%, không cắt bỏ phần da còn dính; băng không dính (gạc tẩm vaselin, foam silicone); thay khi thấm</td></tr>
<tr><td>Bọng nước máu, tụ máu lan</td><td>Báo BS; kê cao tay, đánh giá phân độ tụ máu EASY và dấu chèn ép khoang</td></tr></table>
<div class="box warn"><span class="lab">Báo bác sĩ</span>Đau tăng, sưng căng cẳng tay, tê, bàn tay lạnh–tím, đỏ lan, mủ, sốt. Ghi nhận trong hồ sơ và báo phòng thông tim (để điều chỉnh cách ép lần sau).</div>
<p class="small">Dặn BN: giữ khô 2–3 ngày, không tự chọc hay bóc vòm bọng, tái khám khi có dấu nhiễm khuẩn.</p>
''')
