# Phân tích và thiết kế: sao kê MB Bank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| `make_txs()` | Không có | Bản sao 5 giao dịch mẫu; mỗi giao dịch được copy nên sửa bản sao không ảnh hưởng `SAMPLE` | — |
| `make_big_txs(n)` | `n`: số nguyên ≥ 0 | List `n` giao dịch giả, mã `MB000001` … `MB00000n` | — |
| `money(amount)` | `amount`: số nguyên khác 0 | Chuỗi tiền có dấu và dấu chấm hàng nghìn, ví dụ `+120.000đ`, `-650.000đ` | — |
| `statement_slow(txs)` | `txs`: list giao dịch | List **mới** xếp mới nhất trước, dựng bằng `insert(0, ...)`; không đổi `txs` | — |
| `add_tx(txs, content, amount_text)` | `content`: chuỗi; `amount_text`: chuỗi số có dấu `+`/`-` tùy chọn | Thêm `[MÃ, nội dung, tiền]` vào cuối list, trả về giao dịch mới với mã MB kế tiếp (ví dụ `MB006`) | `ValueError("Nội dung không được để trống")`; `ValueError("Số tiền phải là số nguyên khác 0 (âm là tiền ra)")` khi rỗng, chỉ có dấu, chứa chữ/số thập phân, bằng `0` hoặc `-0` |
| `latest_first(txs, k)` | `txs`: list giao dịch; `k`: số nguyên dương | List tối đa `k` giao dịch mới nhất, mới nhất trước; `k` lớn hơn độ dài thì lấy toàn bộ; không đổi `txs` | Không ném lỗi: `k` không phải `int` hoặc `k ≤ 0` thì trả `[]` |
| `capacity_steps(n)` | `n`: số nguyên 1–100 | List các mốc `(số phần tử, sys.getsizeof)` tại lúc đầu và mỗi khi dung lượng list đổi | — |
| `benchmark(sizes, number=3)` | `sizes`: các kích thước `n`; `number`: số lần đo | List `(n, ms của insert(0), ms của đọc từ cuối)` | — |
| Menu 1 – Xem sao kê gần nhất | Số giao dịch `k` | In tối đa `k` dòng `MÃ \| NỘI DUNG \| +/-TIỀN`, mới nhất trước | `"Lỗi: Số giao dịch phải là số nguyên dương"` |
| Menu 2 – Ghi giao dịch | Nội dung; số tiền | In `"Đã ghi <MÃ>: <số tiền>."` | In `"Lỗi: <thông báo>"` theo `add_tx` |
| Menu 3 – Quan sát dung lượng list | Số phần tử `n` (1–100) | In bảng `số phần tử \| getsizeof (byte)` | `"Lỗi: Số phần tử phải là số nguyên từ 1 đến 100"` |
| Menu 4 – Đo bản cũ và bản mới | Không cần nhập | In bảng `n \| insert(0) (ms) \| đọc từ cuối (ms)` cho 20.000, 40.000, 80.000 | — |
| Menu 5 – Thoát | Lựa chọn `5` | In `"Cảm ơn quý khách đã sử dụng MB Bank!"` rồi kết thúc | Lựa chọn chính khác 1–5: `"Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."` |

## 2. Luồng chương trình

1. `main()` gọi `make_txs()` để tạo bản sao lịch sử giao dịch mẫu (cũ trước, mới sau).
2. Lặp vô hạn: `show_menu()` in menu 1–5, đọc lựa chọn đã `strip()`.
3. Rẽ nhánh:
   - `"1"` — đọc `k`, kiểm tra là chuỗi chữ số và `k ≥ 1`; gọi `latest_first(txs, k)`, in từng giao dịch với `money(...)`. `k` sai in `"Lỗi: Số giao dịch phải là số nguyên dương"` rồi quay lại menu.
   - `"2"` — đọc nội dung và số tiền; `try` gọi `add_tx`; thành công in `"Đã ghi <MÃ>: <số tiền>."`, `ValueError` in `"Lỗi: ..."` (lịch sử không đổi khi lỗi).
   - `"3"` — đọc `n`, kiểm tra `1 ≤ n ≤ 100`; gọi `capacity_steps(n)` và in các mốc dung lượng. Sai in `"Lỗi: Số phần tử phải là số nguyên từ 1 đến 100"`.
   - `"4"` — gọi `benchmark((20000, 40000, 80000))` và in bảng thời gian.
   - `"5"` — in `"Cảm ơn quý khách đã sử dụng MB Bank!"` rồi `break`.
   - khác — in `"Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."`.
4. Sau mỗi thao tác in dòng trống rồi quay lại bước 2; chỉ thao tác "Ghi giao dịch" mới thay đổi `txs`.

## 3. insert(0) và đọc từ cuối

Phiên bản Python, máy đo: **Python 3.12.10**, Windows 10 (10.0.19044), CPU Intel64 Family 6 Model 61. Đo bằng `timeit` qua `benchmark`, mỗi kích thước lấy trung bình 3 lần; `statement_slow` dựng lại toàn bộ sao kê bằng `insert(0, tx)`, `latest_first` đọc ngược từ cuối và `append`.

| n | insert(0) (ms) | Đọc từ cuối (ms) |
|---|---|---|
| 20.000 | 293,14 | 8,88 |
| 40.000 | 872,86 | 10,06 |
| 80.000 | 4.532,06 | 27,18 |

`insert(0)` phải dịch toàn bộ phần tử đã có sang phải mỗi lần chèn, nên tổng số lượt dịch là `0 + 1 + … + (n-1) = n(n-1)/2`, tức `O(n²)`; khi `n` gấp đôi, thời gian tăng xấp xỉ 3–5 lần (20k → 40k ≈ 3,0 lần; 40k → 80k ≈ 5,2 lần). `latest_first` chỉ lấy `min(k, n)` phần tử từ cuối rồi `append`, mỗi phần tử đọc một lần nên là `O(min(k, n))` — tuyến tính, không dịch phần tử và không đảo list, cũng không sửa lịch sử gốc.

## 4. Mốc dung lượng list (n = 40)

Đo bằng `capacity_steps(40)` trên cùng máy (Python 3.12.10): bắt đầu từ list rỗng, `append` từng phần tử và chỉ ghi mốc khi `sys.getsizeof` thay đổi.

| Số phần tử | getsizeof (byte) | Tăng thêm |
|---|---|---|
| 0 | 56 | — |
| 1 | 88 | +32 |
| 5 | 120 | +32 |
| 9 | 184 | +64 |
| 17 | 248 | +64 |
| 25 | 312 | +64 |
| 33 | 376 | +64 |

Vì sao append tính trung bình vẫn nhanh: Python cấp phát dư dung lượng cho list theo kiểu tăng dần (khi đầy mới mở rộng, thường lớn hơn nhu cầu thực tế), nên phần lớn lần `append` chỉ ghi vào ô đã có sẵn mà không cấp phát lại. Chỉ thỉnh thoảng, khi vùng nhớ hết chỗ, Python mới mở rộng và sao chép các tham chiếu sang vùng mới — lần này tốn `O(n)` nhưng rất ít khi xảy ra. Vì chi phí đắt được "trả góp" trên nhiều lần append rẻ, chi phí trung bình mỗi lần `append` là `O(1)` khấu hao (amortized), dù một lần mở rộng đơn lẻ có thể là `O(n)`.
