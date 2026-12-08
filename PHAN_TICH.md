# Phân tích và thiết kế: hàng chờ Viettel Post

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp biên / lỗi |
|---|---|---|---|
| Xem hàng chờ | Không có | In chuỗi liên kết từ `head` đến `None` và tổng số khách | Hàng trống hiển thị `None` và `Đang chờ: 0 khách` |
| Lấy số | Không có | Tạo số `VP` theo bộ đếm đã cấp, thêm vào cuối hàng và in số khách đang đứng trước | Số đã cấp không giảm khi khách được gọi hoặc bỏ về; không tái sử dụng số cũ |
| Gọi khách tiếp theo | Không có | Lấy khách tại `head` và in lời mời đến quầy | Hàng trống in `Không còn khách trong hàng chờ.`; nếu lấy node cuối thì `head` và `tail` cùng thành `None` |
| Tra vị trí | Số thứ tự, ví dụ `vp003` | Chuẩn hóa thành chữ hoa, trả vị trí bắt đầu từ 1 và số khách phía trước | Sai định dạng báo `Số thứ tự phải có dạng VP và 3 chữ số`; đúng định dạng nhưng không tồn tại báo `Không có số <số> trong hàng chờ` |
| Khách bỏ về | Số thứ tự | Xóa node tương ứng và in xác nhận | Hỗ trợ xóa đầu, giữa, cuối; sai định dạng hoặc không tồn tại báo lỗi, không làm dừng chương trình |
| Thoát | Lựa chọn `6` | In `Bưu cục đóng cửa. Hẹn gặp lại!` và kết thúc vòng lặp | Lựa chọn ngoài 1–6 in thông báo không hợp lệ và quay lại menu |

## 2. Luồng chương trình

1. Tạo hàng chờ mẫu bằng `make_line()`, cấp lần lượt `VP001` đến `VP004`.
2. Hiển thị menu trong vòng lặp và nhận lựa chọn của người dùng.
3. Với lựa chọn 1, duyệt danh sách để in hàng chờ và số node.
4. Với lựa chọn 2, ghi nhận số khách hiện tại, cấp số mới rồi nối node vào `tail`.
5. Với lựa chọn 3, lấy node tại `head`; nếu danh sách rỗng thì hiển thị thông báo tương ứng.
6. Với lựa chọn 4 hoặc 5, nhận số thứ tự, chuẩn hóa dữ liệu, kiểm tra định dạng rồi tìm hoặc xóa node. Lỗi dữ liệu được bắt tại menu để chương trình tiếp tục.
7. Với lựa chọn 6, in lời chào và kết thúc. Lựa chọn khác hiển thị thông báo không hợp lệ.

## 3. Sơ đồ `head`, `tail` sau các thao tác

Ký hiệu `head` là node sẽ được gọi tiếp theo; `tail` là node mới nhất. Mỗi mũi tên biểu diễn liên kết `next`.

**Ban đầu – bốn khách:**

```text
head                                         tail
 |                                            |
 v                                            v
[VP001] -> [VP002] -> [VP003] -> [VP004] -> None
```

**Sau khi gọi khách VP001:**

```text
head                              tail
 |                                 |
 v                                 v
[VP002] -> [VP003] -> [VP004] -> None
```

**Sau khi cấp VP005:**

```text
head                                                  tail
 |                                                     |
 v                                                     v
[VP002] -> [VP003] -> [VP004] -> [VP005] -> None
```

**Sau khi khách cuối VP005 bỏ về:**

```text
head                               tail
 |                                  |
 v                                  v
[VP002] -> [VP003] -> [VP004] -> None
```

Khi xóa `tail`, phải duyệt đến node đứng ngay trước nó để cập nhật `tail`; node mới ở cuối có `next = None`.

**Sau khi gọi hết khách:**

```text
head = None
tail = None
```

## 4. Trường hợp biên

| Phương thức | Trường hợp | Trước thao tác | Kết quả mong đợi |
|---|---|---|---|
| `remove_first` | Danh sách rỗng | `head = None`, `tail = None` | Ném `IndexError("danh sách rỗng, không có phần tử để lấy")` |
| `remove_first` | Một node | `A` | Trả `A`; `head = None`, `tail = None` |
| `remove_first` | Nhiều node | `A -> B` | Trả `A`; còn `B`, `head` và `tail` trỏ `B` |
| `remove` | Danh sách rỗng | Rỗng | Trả `False` |
| `remove` | Một node, tìm thấy | `A` | Trả `True`; `head = None`, `tail = None` |
| `remove` | Trúng `head` | `A -> B -> C` | Xóa `A`, `head` chuyển sang `B` |
| `remove` | Trúng node giữa | `A -> B -> C` | Xóa `B`, nối `A` trực tiếp với `C` |
| `remove` | Trúng `tail` | `A -> B -> C` | Xóa `C`, cập nhật `tail` thành `B`, `B.next = None` |
| `remove` | Không có giá trị | `A -> B` | Không đổi danh sách, trả `False` |

## 5. Big-O

Gọi `n` là số node hiện có trong hàng chờ.

| Phương thức | Big-O | Lý do |
|---|---|---|
| `add_last` | `O(1)` | Có sẵn `tail`, nối node mới trực tiếp vào cuối |
| `remove_first` | `O(1)` | Chỉ cập nhật `head`, và `tail` nếu danh sách trở thành rỗng |
| `count` | `O(n)` | Duyệt toàn bộ node để đếm |
| `find` | `O(n)` | Trong trường hợp xấu nhất phải duyệt hết danh sách |
| `remove` | `O(n)` | Có thể phải duyệt đến cuối để tìm node và node đứng trước |
| `take_ticket` | `O(1)` | Tăng bộ đếm và gọi `add_last` |
| `normalize` | `O(1)` | Kiểm tra chuỗi có độ dài cố định 5 ký tự |
| `call_next` | `O(1)` | Gọi `remove_first` |
| `position` | `O(n)` | Chuẩn hóa rồi tìm số thứ tự |
| `leave` | `O(n)` | Chuẩn hóa rồi tìm và xóa node |
| `to_text` | `O(n)` | Duyệt toàn bộ node để tạo chuỗi hiển thị |
