# -*- coding: utf-8 -*-
# Bổ sung lần 5 (23/12/2026): cấy máu tự động/thủ công, lượng máu, chai hai pha
from c0 import page

page('D', 'cay-mau-he', 'Cấy máu: máy hay thủ công, lượng máu', '''
<div class="box key"><span class="lab">Điều cần nhớ</span><ul>
<li><b>Lượng máu</b> là yếu tố quyết định kết quả: càng nhiều máu, càng dễ tìm thấy vi khuẩn<sup class="rf">[[CDCBC]]</sup>. Lấy thiếu máu thì máy hiện đại cũng có thể báo âm tính giả</li>
<li>Dù cấy bằng máy hay thủ công, quy trình vô khuẩn và <b>lấy trước kháng sinh</b> như nhau ({{cay-mau}})</li></ul></div>
<h3>Lượng máu người lớn</h3>
<table class="t">
<tr><th style="width:27%">Nội dung</th><th>Khuyến cáo<sup class="rf">[[CDCBC]]</sup></th></tr>
<tr><td>Mỗi bộ (set)</td><td>1 chai hiếu khí + 1 chai kỵ khí từ <b>một lần chọc tĩnh mạch</b>; tổng <b>20–30 mL</b> máu mỗi bộ (khoảng <b>10 mL mỗi chai</b>)</td></tr>
<tr><td>Số bộ</td><td><b>2–4 bộ</b> mỗi đợt sốt, ở các vị trí chọc khác nhau, tổng 40–60 mL với 2 bộ</td></tr>
<tr><td>Thứ tự bơm máu</td><td>Lấy bằng kim cánh bướm: bơm vào <b>chai hiếu khí trước</b>, rồi chai kỵ khí, để không khí trong dây không vào chai kỵ khí<span class="ck">ĐỐI CHIẾU</span></td></tr>
<tr><td>Trẻ em</td><td>Lượng máu tính theo <b>cân nặng</b> (bảng của CLSI M47)<sup class="rf">[[CLSIM47]]</sup>. Không áp số của người lớn cho trẻ</td></tr></table>
<div class="box warn"><span class="lab">Lấy 5 mL vào một chai là thiếu</span>Một bộ chuẩn người lớn cần khoảng 20 mL chia cho 2 chai. Lấy 5 mL vào một chai làm giảm khả năng tìm thấy vi khuẩn. Nếu khoa dùng loại chai thủ công có lượng máu quy định riêng, làm theo hướng dẫn của hãng chai và phòng xét nghiệm <span class="ck">ĐỐI CHIẾU</span>.</div>
<h3>So sánh hai cách cấy</h3>
<table class="t">
<tr><th style="width:22%"></th><th>Cấy tự động (máy)</th><th>Cấy thủ công</th></tr>
<tr><td>Cách phát hiện</td><td>Máy đo liên tục, tự báo khi chai có vi khuẩn</td><td>Người đọc bằng mắt mỗi ngày: canh thang đục, tan huyết, bọt khí, khuẩn lạc trên thạch</td></tr>
<tr><td>Loại chai</td><td>Chai hiếu khí và chai kỵ khí riêng</td><td>Thường một loại chai, nhiều nơi chỉ có chai hiếu khí hoặc chai hai pha</td></tr>
<tr><td>Ưu điểm</td><td>Báo sớm, theo dõi suốt ngày đêm, có chai kỵ khí</td><td>Rẻ, không cần máy và điện; trong thử nghiệm phòng xét nghiệm, tỷ lệ mọc vi khuẩn gần bằng máy<sup class="rf">[[OMBELET22]]</sup></td></tr>
<tr><td>Nhược điểm</td><td>Cần máy, chi phí và bảo trì</td><td>Phát hiện chậm hơn máy; phụ thuộc người đọc; mở chai nhiều lần dễ nhiễm tạp<sup class="rf">[[OMBELET22]]</sup></td></tr></table>
<p class="small">Hệ thống mà khoa đang dùng là loại nào, chai gì, lấy bao nhiêu mL: hỏi phòng xét nghiệm và ghi vào quy trình của khoa. Chai hai pha: xem {{chai-hai-pha}}.</p>
''')

page('D', 'chai-hai-pha', 'Chai cấy máu hai pha', '''
<div class="box key"><span class="lab">Chai hai pha là gì</span>Một chai có <b>hai pha</b>: <b>canh thang</b> lỏng ở đáy và <b>thạch nghiêng</b> dính ở thành chai. Máu cho vào canh thang; mỗi ngày nghiêng chai cho canh thang tráng lên thạch. Vi khuẩn bám vào thạch mọc thành <b>khuẩn lạc</b> thấy bằng mắt, không cần cấy chuyển. Đây là cách cấy <b>thủ công</b>, không có máy báo động.</div>
<h3>Việc của điều dưỡng</h3>
<div class="num"><span class="n">1</span><div>Hỏi phòng xét nghiệm <b>lượng máu</b> cho loại chai này và làm đúng hướng dẫn của hãng <span class="ck">ĐỐI CHIẾU</span>. Vô khuẩn như các chai khác ({{cay-mau}}).</div></div>
<div class="num"><span class="n">2</span><div>Ghi trên nhãn: <b>chai hai pha</b>, vị trí lấy, giờ lấy, đã/chưa dùng kháng sinh. Gửi ngay phòng xét nghiệm, không để tủ lạnh.</div></div>
<div class="num"><span class="n">3</span><div>Chai đã ủ: không tự mở nắp. Thấy canh thang <b>đục</b>, <b>tan huyết</b>, có <b>khuẩn lạc</b> trên thạch: <b>báo BS ngay</b>.</div></div>
<h3>Ưu và nhược điểm</h3>
<table class="t">
<tr><th style="width:22%"></th><th>Nội dung</th></tr>
<tr><td>Ưu điểm</td><td>Rẻ, không cần máy. Khuẩn lạc mọc sẵn trên thạch, dùng được ngay để định danh. Trong một nghiên cứu ở người lớn (6.867 cặp cấy), chai có thạch tìm thấy nhiều vi khuẩn hiếu khí và nấm quan trọng hơn chai canh thang thường<sup class="rf">[[WEINSTEIN85]]</sup></td></tr>
<tr><td>Nhược điểm</td><td>Báo kết quả chậm hơn máy, thạch không giúp phát hiện sớm hơn<sup class="rf">[[OMBELET22]]</sup>; người đọc phải theo dõi mỗi ngày; mỗi lần nghiêng hoặc mở chai có nguy cơ nhiễm tạp</td></tr></table>
<div class="box warn"><span class="lab">Dễ bỏ sót</span><ul>
<li><b>Vi khuẩn kỵ khí bắt buộc</b> (ví dụ <i>Bacteroides</i>, <i>Clostridium</i>): chai hai pha chủ yếu cho vi khuẩn hiếu khí. Chai canh thang thường lấy được nhiều kỵ khí quan trọng hơn, và tác giả khuyên dùng kèm chai kỵ khí<sup class="rf">[[WEINSTEIN85]]</sup></li>
<li><b>Vi khuẩn ít trong máu</b> khi lấy thiếu máu: thể tích thấp làm giảm độ nhạy ({{cay-mau-he}})</li>
<li><b>Vi khuẩn mọc chậm</b> (ví dụ <i>Brucella</i>) cần ủ lâu hơn: báo phòng xét nghiệm khi BS nghi ngờ</li></ul></div>
<div class="box note"><span class="lab">Nghi viêm nội tâm mạc hoặc nhiễm khuẩn huyết nặng</span>BS thường chỉ định nhiều bộ cấy máu ở các vị trí chọc khác nhau: làm theo y lệnh, mỗi bộ đủ lượng máu. Khoa chỉ có chai hai pha: hỏi phòng xét nghiệm có chai kỵ khí đi kèm không.</div>
''')
