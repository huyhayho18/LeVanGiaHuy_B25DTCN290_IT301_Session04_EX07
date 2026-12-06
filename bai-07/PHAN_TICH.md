# Phân tích và thiết kế: đổi tiền Tết Vietcombank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Chức năng 1 — Phương án ít tờ nhất | `amount_text: str` (chuỗi số nguyên bội `10.000đ`, `10.000..3.000.000`) | `Đổi: <k> tờ <mệnh giá>, ...` (bỏ mệnh giá `0` tờ) và ghi vào lịch sử phiên | - Số tiền không hợp lệ: `Lỗi: Số tiền phải là bội của 10.000đ, từ 10.000đ đến 3.000.000đ` |
| Chức năng 2 — Số cách đổi | Lựa chọn giải pháp `1` hoặc `2` (`str`), sau đó là `amount_text: str` | `Có <k> cách đổi <tiền>.` | - Menu phụ sai: `Lựa chọn không hợp lệ.`<br>- Số tiền sai: `Lỗi: Số tiền phải là bội của 10.000đ, từ 10.000đ đến 3.000.000đ` |
| Chức năng 3 — Lịch sử đổi trong phiên | Không nhận tham số trực tiếp (đọc lịch sử trong phiên hiện tại) | Danh sách các lượt đổi đã thực hiện ở chức năng 1 | - Chưa có lượt đổi nào: `Chưa có lượt đổi nào.` |
| Chức năng 4 — Đo so sánh hai giải pháp | Các mức tiền `(500000, 1000000, 1500000)` | Bảng `số tiền \| giải pháp 1 (ms) \| giải pháp 2 (ms)` | - Chạy nhanh, không dùng đệ quy sâu cho `count_ways_v2` nên không gặp `RecursionError` |
| Chức năng 5 — Thoát | Lựa chọn `"5"` | `Chúc mừng năm mới! Hẹn gặp lại.` và thoát chương trình | - Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo danh sách `session_history = []` và chạy vòng lặp `while True` trong `main()`.
2. In menu qua `show_menu()` và nhận `choice` từ người dùng.
3. Khi chọn `1`: kiểm tra số tiền qua `parse_amount`, gọi `fewest_notes(amount)` (đệ quy), in phương án ít tờ nhất và thêm vào `session_history`.
4. Khi chọn `2`: hỏi giải pháp (`1` hoặc `2`), nếu sai in `Lựa chọn không hợp lệ.`; nếu đúng thì đọc số tiền qua `parse_amount`, gọi `count_ways_v1` hoặc `count_ways_v2` và in số cách đổi.
5. Khi chọn `3`: nếu `session_history` rỗng in `Chưa có lượt đổi nào.`, ngược lại liệt kê các lượt đã đổi.
6. Khi chọn `4`: gọi `benchmark(AMOUNTS, number=1)` và in bảng thời gian (`ms`).
7. Khi chọn `5`: in lời chào thoát và `break`; nếu nhập khác `1..5` thì in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Hai giải pháp đếm số cách đổi

### Giải pháp 1 (cây lời gọi với 50.000đ)

- **Ý tưởng:** Đệ quy chia nhị phân theo danh sách mệnh giá giảm dần `DENOMS[i:]`: tại bước `(amount, i)`, hoặc dùng thêm một tờ `DENOMS[i]` (`amount - DENOMS[i]`, giữ chỉ số `i`), hoặc bỏ hẳn `DENOMS[i]` (`amount`, tăng chỉ số `i + 1`). Vì luôn xét theo thứ tự mệnh giá từ lớn đến nhỏ, mỗi bộ số tờ chỉ được tạo ra theo một lộ trình duy nhất nên không đếm trùng hoán vị.
- **Vì sao giải pháp 1 chậm:** Nhiều cặp trạng thái `(amount, i)` xuất hiện lặp lại ở nhiều nhánh khác nhau (ví dụ cùng cần đổi `20.000đ` hoặc `10.000đ` bằng nhóm mệnh giá nhỏ còn lại), nhưng giải pháp 1 tính lại từ đầu thay vì lưu lại, khiến số lời gọi tăng nhanh theo `amount` (với `3.000.000đ` tốn rất nhiều thời gian).
- **Cây lời gọi minh họa (rút gọn cho `50.000đ` với `DENOMS = [500000, 200000, 100000, 50000, 20000, 10000]`):**
  - Bỏ qua các mệnh giá lớn hơn `50.000đ` (`i = 0, 1, 2` đều cho `amount < denom` ở nhánh lấy tờ nên chỉ đi nhánh bỏ qua tới `i = 3`, tức mệnh giá `50.000đ`):
    - `(50000, i=3)`:
      - Nhánh lấy `1` tờ `50.000đ` $\rightarrow$ `(0, i=3)` $\rightarrow$ trả về `1` cách (`[50k]`).
      - Nhánh bỏ `50.000đ` $\rightarrow$ `(50000, i=4)` (mệnh giá `20.000đ`):
        - Lấy `20.000đ` $\rightarrow$ `(30000, i=4)` $\rightarrow$ lấy tiếp `20.000đ` $\rightarrow$ `(10000, i=4)` $\rightarrow$ bỏ `20.000đ` $\rightarrow$ `(10000, i=5)` (mệnh giá `10.000đ`) $\rightarrow$ lấy `10.000đ` $\rightarrow$ `(0, i=5)` $\rightarrow$ trả về `1` cách (`[20k, 20k, 10k]`).
        - Hoặc từ `(30000, i=4)` bỏ `20.000đ` $\rightarrow$ `(30000, i=5)` $\rightarrow$ dùng `3` tờ `10.000đ` $\rightarrow$ `(0, i=5)` $\rightarrow$ trả về `1` cách (`[20k, 10k, 10k, 10k]`).
        - Hoặc từ `(50000, i=4)` bỏ `20.000đ` $\rightarrow$ `(50000, i=5)` $\rightarrow$ dùng `5` tờ `10.000đ` $\rightarrow$ `(0, i=5)` $\rightarrow$ trả về `1` cách (`[10k x 5]`).
  - Tổng cộng có `4` cách đổi `50.000đ`.
- **Mã giả Giải pháp 1:**
  ```text
  ham count_ways_v1(amount, i=0):
      neu amount == 0: tra ve 1
      neu amount < 0 hoac i >= do_dai(DENOMS): tra ve 0
      tra ve count_ways_v1(amount - DENOMS[i], i) + count_ways_v1(amount, i + 1)

### Giải pháp 2
- Ý tưởng: Dùng quy hoạch động một chiều theo đơn vị 10.000đ (units = amount // 10000), mảng ways_by_units[u] lưu số cách tạo ra u * 10.000đ với ways_by_units[0] = 1. Duyệt lần lượt từng mệnh giá ở vòng ngoài và cập nhật ways_by_units[cur] += ways_by_units[cur - denom_units] ở vòng trong, đảm bảo mỗi cách đổi chỉ tính một lần và tính 3.000.000đ (300 đơn vị) tức thì.
ham count_ways_v2(amount, i=0):
    neu amount < 0: tra ve 0
    total_units = amount // 10000
    dp = mang gom (total_units + 1) so 0
    dp[0] = 1
    voi moi denom trong DENOMS[i:]:
        denom_units = denom // 10000
        voi cur tu denom_units den total_units:
            dp[cur] = dp[cur] + dp[cur - denom_units]
    tra ve dp[total_units]

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (số đo) | Chậm hơn rõ rệt khi số tiền tăng| Rất nhanh|
| Bộ nhớ phụ | O(\text{amount} / \text{min\_denom}) cho call stack đệ quy| O(\text{amount} / 10000) cho mảng|
| Độ sâu đệ quy | Tối đa ~300| 0|
| Độ dễ đọc | Rất ngắn gọn, phản ánh trực tiếp tư duy chia nhánh đệ quy| Dễ hiểu với bài toán quy hoạch động tổ hợp coin change|
| Phù hợp quầy đổi tiền | Phù hợp cho số tiền nhỏ hoặc minh họa thuật toán, chậm khi số tiền lớn| Phù hợp nhất cho quầy đổi tiền dịp Tết vì phản hồi tức thì kể cả mức tối đa|

Phiên bản Python, máy đo: 3.14

| Số tiền | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 500.000đ | 2.88| 0.07|
| 1.000.000đ | 44.42| 0.08|
| 1.500.000đ | 312.88| 0.10|

Lựa chọn và lý do:Chọn Giải pháp 2 làm giải pháp chính cho bộ phận ngân quỹ / quầy đổi tiền vì tốc độ nhanh hơn hàng trăm đến hàng nghìn lần ở các mức tiền lớn, tính 3.000.000đ
