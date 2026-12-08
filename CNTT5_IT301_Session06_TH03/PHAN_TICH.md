# Phân tích và thiết kế: dọn đơn Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (Xem danh sách) | Không cần nhập thêm | Từng dòng `<i>. <MÃ> \| <TRẠNG THÁI> \| <tiền>` kèm `Tổng: <n> đơn` | Danh sách rỗng in `Chưa có đơn nào.` |
| 2 (Nhận đơn) | `code` (`str`), `amount_text` (`str`) | Thêm đơn trạng thái `"MOI"` vào cuối và in `Đã nhận đơn <MÃ> (<tiền>).` | Sai mã: `Lỗi: Mã đơn phải có dạng PC và 4 chữ số`; sai tiền (`0`, âm, chữ): `Lỗi: Số tiền phải là số nguyên dương` (danh sách giữ nguyên) |
| 3 (Hủy đơn) | `code` (`str`) | Chuyển mọi đơn mã đó đang `"MOI"` sang `"HUY"` và in `Đã hủy <k> đơn.` | Không có đơn đang `"MOI"`: `Lỗi: Không có đơn <MÃ> đang chờ` |
| 4 (Dọn danh sách) | `choice` (`str`: `1`, `2`, `3`) | `1`: `Đã bỏ <k> đơn hủy. Còn <n> đơn.`; `2`: `Đã gộp <k> đơn trùng. Còn <n> đơn.`; `3`: `Đã đảo thứ tự danh sách.` | Chỉ gộp đơn trùng **liền nhau** (`A, B, A` không gộp); danh sách rỗng hoặc 1 đơn vẫn chạy không lỗi |
| Menu chính, menu phụ | `choice` (`str`) | Thực hiện chức năng tương ứng; chọn `5` in `Đã chốt danh sách đơn. Tạm biệt!` và thoát | Menu phụ sai: `Lựa chọn không hợp lệ.`; Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```text
Khởi tạo orders = make_orders() (9 đơn mẫu)
Lặp vô hạn:
    In menu chính (1..5) và đọc lựa chọn
    Nếu chọn 1 (Xem danh sách):
        Nếu rỗng: in "Chưa có đơn nào."
        Ngược lại: in từng đơn kèm số thứ tự và dòng "Tổng: n đơn"
    Nếu chọn 2 (Nhận đơn):
        Đọc mã đơn và số tiền
        Kiểm tra dạng PC + 4 chữ số và số nguyên dương -> thêm cuối list hoặc in "Lỗi: <thông báo>"
    Nếu chọn 3 (Hủy đơn):
        Đọc mã đơn -> duyệt tìm mọi đơn mã đó đang "MOI" đổi thành "HUY"
        Nếu số đơn hủy > 0: in "Đã hủy k đơn."
        Ngược lại: in "Lỗi: Không có đơn <MÃ> đang chờ"
    Nếu chọn 4 (Dọn danh sách):
        Đọc thao tác (1: bỏ đơn hủy bằng compact + del đuôi, 2: gộp trùng liền nhau, 3: đảo tại chỗ)
        Nếu khác 1..3: in "Lựa chọn không hợp lệ."
    Nếu chọn 5 (Thoát):
        In lời chào và dừng vòng lặp
    Khác:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Chạy tay compact

Với 9 đơn mẫu `[PC1001(MOI), PC1002(HUY), PC1003(MOI), PC1003(MOI), PC1004(HUY), PC1005(MOI), PC1005(MOI), PC1005(MOI), PC1006(MOI)]`, dùng hai chỉ số đổi chỗ tại chỗ (`write = 0`, `assigns = 0`):

| Chỉ số đọc | Chỉ số ghi (sau bước) | Danh sách mã sau bước | Số lần gán |
|---:|---:|---|---:|
| `0` | `1` | `['PC1001', 'PC1002', 'PC1003', 'PC1003', 'PC1004', 'PC1005', 'PC1005', 'PC1005', 'PC1006']` | `0` |
| `1` | `1` | `['PC1001', 'PC1002', 'PC1003', 'PC1003', 'PC1004', 'PC1005', 'PC1005', 'PC1005', 'PC1006']` | `0` |
| `2` | `2` | `['PC1001', 'PC1003', 'PC1002', 'PC1003', 'PC1004', 'PC1005', 'PC1005', 'PC1005', 'PC1006']` | `2` |
| `3` | `3` | `['PC1001', 'PC1003', 'PC1003', 'PC1002', 'PC1004', 'PC1005', 'PC1005', 'PC1005', 'PC1006']` | `4` |
| `4` | `3` | `['PC1001', 'PC1003', 'PC1003', 'PC1002', 'PC1004', 'PC1005', 'PC1005', 'PC1005', 'PC1006']` | `4` |
| `5` | `4` | `['PC1001', 'PC1003', 'PC1003', 'PC1005', 'PC1004', 'PC1002', 'PC1005', 'PC1005', 'PC1006']` | `6` |
| `6` | `5` | `['PC1001', 'PC1003', 'PC1003', 'PC1005', 'PC1005', 'PC1002', 'PC1004', 'PC1005', 'PC1006']` | `8` |
| `7` | `6` | `['PC1001', 'PC1003', 'PC1003', 'PC1005', 'PC1005', 'PC1005', 'PC1004', 'PC1002', 'PC1006']` | `10` |
| `8` | `7` | `['PC1001', 'PC1003', 'PC1003', 'PC1005', 'PC1005', 'PC1005', 'PC1006', 'PC1002', 'PC1004']` | `12` |

Kết thúc: giữ nguyên `7` đơn `"MOI"` ở đầu đúng thứ tự, `2` đơn `"HUY"` về cuối, tổng cộng `12` lần gán phần tử vào list.

## 4. remove trong vòng lặp và dồn tại chỗ

| Cách | Số phần tử bị dịch | Big-O |
|---|---|---|
| `remove` trong vòng lặp | Mỗi lần xóa 1 đơn hủy phải dịch tối đa $O(n)$ phần tử phía sau; với $k$ đơn hủy ($\approx n/2$) tổng số dịch cỡ $\frac{n^2}{4}$ (với `200.000` đơn có thể lên tới hàng tỷ lượt dịch) | $O(n^2)$ |
| Dồn tại chỗ (`compact` + `del` cuối) | Duyệt đúng 1 lượt, mỗi đơn `"MOI"` dịch/đổi chỗ tối đa 1 lần $\le 2n$ phép gán (với `200.000` đơn dưới 2 giây) | $O(n)$ thời gian, $O(1)$ bộ nhớ phụ |

- **Vì sao `del orders[k:]` ở cuối chỉ chạy một lần là chấp nhận được?** Vì toàn bộ đơn cần giữ đã nằm liên tiếp từ đầu tới `k - 1`, nên phần xóa chỉ cắt một đoạn liên tiếp ở **đuôi list** (không phải dịch phần tử nào phía sau lên lấp chỗ trống). Thao tác cắt đuôi chạy đúng 1 lần sau vòng lặp nên giữ nguyên chi phí tuyến tính $O(n)$ và đáp ứng tốt quy mô `200.000` đơn trong dưới 2 giây.
