# PHAN_TICH – Sửa lỗi tìm tất cả đơn của khách

## 1. Chạy tay `insert_position` bản cũ với `KH03`

`keys = [KH01, KH03, KH03, KH03, KH05, KH07, KH07]`.

| Vòng | lo | hi | mid | keys[mid] | ket_qua trước xét | Quyết định |
|---|---:|---:|---:|---|---:|---|
| 1 | 0 | 6 | 3 | KH03 | 7 | Bằng target nên `return 3` ngay |

Kết quả bản cũ là **3**, trong khi vị trí chèn đúng (chỉ số nhỏ nhất có khóa >= KH03) là **1**.

## 2. Nguyên nhân thiếu đơn KH03

Dòng `if keys[mid] == target: return mid` dừng ngay khi gặp một phần tử bằng target. Nó vi phạm bước B3 của đặc tả: khi `keys[mid] >= target`, phải lưu `ket_qua = mid` và tiếp tục tìm bên trái (`hi = mid - 1`), không được return khi bằng nhau. Vì `KH01` chỉ xuất hiện một lần nên vị trí bất kỳ bằng nó cũng chính là vị trí đầu tiên; do đó trường hợp này vẫn đúng.

## 3. Chạy tay `orders_of` bản cũ với KH07

`keys = [KH01, KH03, KH03, KH03, KH05, KH07, KH07]`. Từ tìm kiếm nhị phân cũ, `i = 5` (lần lượt xét mid 3 = KH03, mid 5 = KH07 rồi return 5).

| Lần | i | keys[i] | Hành động |
|---|---:|---|---|
| 1 | 5 | KH07 | Bằng KH07, thêm `GH10160`, tăng i thành 6 |
| 2 | 6 | KH07 | Bằng KH07, thêm `GH10194`, tăng i thành 7 |
| 3 | 7 | Không tồn tại | Đọc `keys[7]` gây `IndexError` |

Lỗi xảy ra với khách có đơn ở cuối list vì sau khi đọc đơn cuối, `i` tăng thành `len(keys)` nhưng điều kiện cũ vẫn truy cập `keys[i]`. Với khách không ở cuối, phần tử kế tiếp tồn tại và khác mã khách nên vòng lặp dừng trước khi vượt chỉ số.

Điều kiện đúng là `while i < len(keys) and keys[i] == customer:`. Python đánh giá `and` từ trái sang phải và short-circuit: nếu `i < len(keys)` sai thì vế `keys[i] == customer` không được đánh giá. Vì vậy phải đặt kiểm tra biên ở vế trái.

## 4. Chạy tay `insert_position` bản đã sửa với KH03

| Vòng | lo | hi | mid | keys[mid] | ket_qua trước xét | Quyết định |
|---|---:|---:|---:|---|---:|---|
| 1 | 0 | 6 | 3 | KH03 | 7 | `>=`, lưu 3; tìm trái, `hi = 2` |
| 2 | 0 | 2 | 1 | KH03 | 3 | `>=`, lưu 1; tìm trái, `hi = 0` |
| 3 | 0 | 0 | 0 | KH01 | 1 | `<`, tìm phải, `lo = 1` |

Dừng vì `lo > hi` (1 > 0), trả **1**, đúng là vị trí đầu tiên của nhóm KH03.

## 5. Độ phức tạp

Với n đơn và khách có k đơn, tạo `keys` tốn O(n); tìm vị trí đầu tiên tốn O(log n); lấy các đơn liên tiếp tốn O(k). Tổng thời gian `orders_of` là **O(n + log n + k) = O(n + k) = O(n)** do phải tạo list keys. Bộ nhớ phụ là O(n) cho `keys` và O(k) cho kết quả. Nếu keys được lưu sẵn/tái sử dụng thay vì tạo mới mỗi lần, phần tìm và lấy kết quả là O(log n + k).

Duyệt toàn bộ list để lọc khách cũng tốn O(n), nhưng không tận dụng thứ tự đã xếp. Cách tìm vị trí rồi quét nhóm liên tiếp đặc biệt hiệu quả khi keys đã có sẵn và k nhỏ.

Nếu cần đếm số đơn mà không quét từng đơn, dùng hai lần tìm nhị phân:
- `left = lower_bound(keys, customer)`: chỉ số đầu tiên có khóa >= customer.
- `right = upper_bound(keys, customer)`: chỉ số đầu tiên có khóa > customer.
- Số đơn = **right - left**.

## 6. Năm nhóm dữ liệu kiểm thử

| Trường hợp | Dữ liệu | Khách tra | Kết quả mong đợi | Kết quả chạy |
|---|---|---|---|---|
| List rỗng | `[]` | KH03 | `[]` | `[]` |
| Nhỏ hơn mọi mã | KH03/GH1, KH05/GH2 | KH01 | `[]` | `[]` |
| Lớn hơn mọi mã | KH01/GH1, KH03/GH2 | KH09 | `[]` | `[]` |
| Nhiều đơn ở giữa | KH01/GH1, KH03/GH2, KH03/GH3, KH03/GH4, KH05/GH5 | KH03 | `[GH2, GH3, GH4]` | `[GH2, GH3, GH4]` |
| Nhiều đơn ở cuối | KH01/GH1, KH03/GH2, KH07/GH3, KH07/GH4 | KH07 | `[GH3, GH4]` | `[GH3, GH4]` |

Các kết quả chạy được xác nhận bằng 4 test pytest trong `test_don_cua_khach.py`; test thứ hai bao gồm cả hai trường hợp khách nhỏ hơn và lớn hơn mọi mã.
