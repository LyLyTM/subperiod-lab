# subperiod-lab — Chu kỳ thắng/thua so với chu kỳ Grundy trong trò chơi trừ

Lab kiểm chứng bằng census toàn bộ (số học nguyên chính xác, thư viện
chuẩn Python thuần) khẳng định: trong trò chơi trừ (subtraction game)
với tối đa ba nước trừ, dãy Grundy và dãy thắng/thua (outcome) luôn có
cùng chu kỳ cuối cùng nhỏ nhất, kể cả khi tiền chu kỳ dương — và giới
hạn ba nước là sắc, vì bốn nước đã có phản ví dụ.

## Nguồn và phạm vi — đọc kỹ trước khi dùng

- Lab này chỉ dựa trên **abstract** của arXiv:2612.36820 (Richard M.
  Low, "Equality of Outcome and Grundy Periods in Three-Move
  Subtraction Games", nộp 22/12/2026): phỏng đoán của Ho (2012) rằng
  hai dãy luôn cùng chu kỳ cuối cùng nhỏ nhất là sai ở bốn nước nhưng
  đúng với tối đa ba nước, kể cả tiền chu kỳ dương; chứng minh dùng
  tính lan truyền chặn khoảng cách giữa các vị trí thua trong cấp số
  cộng, một bất biến từ điều kiện đầu, tái dựng dãy Grundy cuối cùng
  từ một cửa sổ outcome bị chặn, và chặn hiệu hai tiền chu kỳ.
- Lab **không** tái lập chứng minh đó và không đọc toàn văn. Lab tính
  chính xác tiền chu kỳ/chu kỳ nhỏ nhất của cả hai dãy bằng phát hiện
  lặp trạng thái cửa sổ `max(S)` giá trị Grundy gần nhất, rồi tối
  thiểu hoá chu kỳ (theo ước của chu kỳ phát hiện) và tiền chu kỳ.
  Một oracle độc lập (`verify_period_claim`) kiểm chứng lại cặp
  (tiền chu kỳ, chu kỳ) chỉ từ một dãy dài tính trực tiếp: đuôi phải
  tuần hoàn đúng chu kỳ đó, không chu kỳ nhỏ hơn nào khớp đuôi, và
  tiền chu kỳ không rút ngắn được.
- Các công thức họ/hằng đẳng thức dưới đây do lab khớp từ census và
  kiểm chứng trong khoảng ghi rõ; lab không khẳng định chứng minh
  cho chúng, và không gán chúng cho tác giả.

## Phát hiện chính (số liệu từ `benchmarks/bench.py`, 8 bảng)

### 1. Ba nước: chu kỳ bằng nhau ở mọi nơi đã kiểm; 1–2 nước không có tiền chu kỳ

Census toàn bộ: 1 nước (max ≤ 60, 60 tập), 2 nước (max ≤ 60, 1.770
tập), 3 nước (max ≤ 50, 19.600 tập) — **0 lệch chu kỳ** ở cả ba.
Nhưng tiền chu kỳ chỉ xuất hiện từ ba nước: 1–2 nước tiền chu kỳ luôn
0, còn 3 nước có 6.175/19.600 tập (31,5% tại max ≤ 50) tiền chu kỳ
Grundy dương, tỉ lệ tăng theo max nước (8,3% tại max ≤ 10 → 31,5% tại
max ≤ 50).

### 2. Chu kỳ và tiền chu kỳ đều lớn cỡ bình phương max nước, và cực trị không đi cùng nhau

Chu kỳ lớn nhất: 45 tại (3,7,10), 162 tại (6,13,19), 378 tại
(9,20,29), 715 tại (11,29,40), 1.105 tại (13,37,50) — cỡ ~0,45·c².
Tiền chu kỳ lớn nhất lại ở tập khác hẳn và đi kèm chu kỳ ngắn: 572
tại (16,23,40) với chu kỳ chỉ 7; 331 tại (6,24,29) chu kỳ 5; 921 tại
(14,35,48) chu kỳ 62. Tiền chu kỳ dài hơn chu kỳ ở 2.183/9.880 tập
(max ≤ 40) — "tuần hoàn cuối cùng" ở đây phần lớn là chờ rất lâu rồi
lặp một vòng ngắn.

### 3. Tiền chu kỳ Grundy không bao giờ ngắn hơn tiền chu kỳ outcome

Trên 9.880 tập 3 nước max ≤ 40: hiệu (Grundy − outcome) ≥ 0 ở mọi
tập, bằng 0 ở 70,8%, và lớn nhất 64 tại (15,34,39) (212 so 148, chu
kỳ 73). Đây là chiều bất đẳng thức mà abstract nói tác giả chặn hiệu
hai tiền chu kỳ; lab chỉ đo phân bố, không tái lập chặn của tác giả.
Họ tường minh: (1,4,5m) với m ≥ 2 có tiền chu kỳ Grundy 5m+6, outcome
5m+1, chu kỳ chung 5m+1 (m = 2..12 đã kiểm, test giữ m = 2..8) — hiệu
đúng 5, và m = 1 là ngoại lệ thuần tuần hoàn (0, 8).

### 4. Bốn nước gãy ngay, nhưng hiếm và tỉ lệ chu kỳ luôn nguyên

Census 4 nước max ≤ 30 (27.405 tập): **49 phản ví dụ (0,179%)**, tỉ
lệ chu kỳ Grundy/outcome luôn nguyên: 2 (25 tập), 3 (14), 4 (6), 5
(3), 6 (1) — outcome là phép chiếu nên chu kỳ outcome luôn ước chu kỳ
Grundy, và census cho thấy tỉ lệ không bao giờ là phân số. Phản ví dụ
nhỏ nhất theo (max nước, tổng): (4,6,11,14) với Grundy (tiền 18, chu
kỳ 34) so outcome (tiền 12, chu kỳ 17). Năm nước max ≤ 18: 39/8.568
(0,455%) lệch, tỉ lệ 2–5, nhỏ nhất (3,4,5,8,12) chu kỳ 45 so 9. Giới
hạn ba nước của abstract là sắc đúng theo nghĩa này: thêm một nước là
đủ gãy, dù phải tìm mới thấy.

### 5. Co giãn tập nước nhân mọi thứ theo hệ số

S → kS nhân đúng k cả tiền chu kỳ lẫn chu kỳ của cả hai dãy (kiểm
k = 2,3,5 trên (1,4,10), (4,5,10,18), (2,3,7), (11,29,40); test giữ
ba tập đầu) — hệ quả trực tiếp của việc dãy chỉ sống trên các lớp
đồng dư modulo k, và là cách nhân phản ví dụ 4 nước thành họ vô hạn.
Chiều ngược cũng đáng nhớ: tập có ước chung d là bản co giãn của tập
rút gọn, nên census theo max nước đếm trùng các họ này.

### 6. Cửa sổ outcome tái dựng được Grundy, và độ dài cần thiết ≤ max nước (3 nước)

Định nghĩa của lab: cửa sổ outcome nhỏ nhất w sao cho
(o(n−w+1),…,o(n)) quyết định g(n) trên toàn đuôi. Census 3 nước
max ≤ 25 (2.300 tập): w trải 1..25, **không tập nào cần w > max(S)**,
cực trị w = 25 tại (1,24,25); (11,29,40) cần w = 34, còn (1,4,10)
chỉ cần 2 và (16,23,40) cần 3. Đây là bản đo được của khẳng định
"tái dựng từ cửa sổ outcome bị chặn" trong abstract, với chặn tự
nhiên max(S) khớp census — lab không khẳng định đây là chặn của tác
giả. Ở phản ví dụ (4,6,11,14) không tồn tại cửa sổ nào (chu kỳ
outcome 17 < 34 nên hai vị trí cùng cửa sổ outcome mọi độ dài vẫn
khác Grundy); hàm tìm kiếm trả `None` đúng như lý thuyết đòi.

### 7. Trong một chu kỳ, số vị trí Grundy 0 bằng đúng số vị trí Grundy 1

Census 3 nước max ≤ 30 (4.060 tập): count(0) = count(1) trong chu kỳ
ở **4.060/4.060** tập (và 9.880/9.880 tại max ≤ 40 trong probe; 4
nước max ≤ 20 cũng 4.845/4.845). Mật độ trung bình theo giá trị:
0 và 1 đều 0,3833 (khoảng [0,25; 0,50]), 2 là 0,1920, 3 là 0,0413 —
giá trị 3 hiếm và có tập không bao giờ đạt. Khoảng cách lớn nhất
giữa hai vị trí thua liên tiếp trong chu kỳ đạt 31 tại (1,29,30),
tức cỡ max nước chứ không bị chặn hằng số.

## Cách chạy

```bash
python3 -m unittest discover -s tests   # 15 test
python3 -m benchmarks.bench             # 8 bảng, ~21 giây
```

`analyze(S)` trả tiền chu kỳ/chu kỳ nhỏ nhất của cả hai dãy;
`verify_period_claim` là oracle độc lập; `census(k, cmax)` quét toàn
bộ tập k nước; `outcome_window`, `tail_counts`, `losing_gaps` đo cấu
trúc đuôi.

## English summary

Exact-census lab for equality of outcome and Grundy eventual periods
in subtraction games (abstract of arXiv:2612.36820 only; the proof is
not reproduced). All 19,600 three-move sets with max move ≤ 50 have
equal least eventual periods for the Grundy and win/lose sequences,
while one- and two-move games never have a positive preperiod and
31.5% of three-move sets do. Largest period 1105 at (13,37,50);
largest preperiod 921 at (14,35,48), and long preperiods pair with
short periods (572 with period 7 at (16,23,40)). The Grundy
preperiod is never shorter than the outcome preperiod (equal in
70.8%, max difference 64). Four moves break equality immediately but
rarely: 49/27,405 sets with max ≤ 30, period ratios always integral
(2–6), smallest counterexample (4,6,11,14) with periods 34 vs 17.
Scaling S→kS multiplies both preperiods and periods by exactly k.
The smallest outcome window determining g(n) on the tail never
exceeds max(S) in the three-move census (max ≤ 25), and no such
window exists for the four-move counterexample. In one period,
count(0) equals count(1) in every set checked.

## Giấy phép

MIT — xem `LICENSE`.
