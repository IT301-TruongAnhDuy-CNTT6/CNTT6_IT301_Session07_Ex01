# Phân tích lỗi: đếm và tìm bài hát trong danh sách phát

## 1. Chạy tay count() trên danh sách bốn bài

| **Vòng lặp** | **current trước vòng** | **total sau vòng** | **current sau vòng** |
| ------------ | ---------------------- | ------------------ | -------------------- |
| 1            | ZM001                  | 1                  | ZM002                |
| 2            | ZM002                  | 2                  | ZM003                |
| 3            | ZM003                  | 3                  | ZM004                |

Vòng lặp dừng khi `current` ở node ZM004. Node này chưa được đếm nên kết quả bị thiếu một bài.

## 2. Điều kiện đúng của vòng while trong count

```python
while current is not None:
```

## 3. Vì sao empty.count() báo AttributeError? Sau khi sửa còn lỗi không?

Danh sách rỗng có `head = None`, nên `current = None`. Truy cập `current.next` gây lỗi AttributeError vì None không có thuộc tính next.

Sau khi sửa điều kiện thành `while current is not None`, vòng lặp không chạy và trả về 0, không còn lỗi.

## 4. Trong find, biến nào bị dời đi? Sau find("ZM003"), head trỏ tới node nào?

Biến bị dời là `self.head` do lệnh `self.head = self.head.next`.

Sau `find("ZM003")`, head trỏ tới node ZM003.

## 5. Các node ZM001, ZM002 còn trong bộ nhớ không? Còn đi tới được không?

Hai node không còn được tham chiếu từ danh sách nên có thể được Python thu hồi bộ nhớ. Không thể đi tới chúng thông qua head hoặc tail hiện tại.

## 6. Vì sao find("ZM999") trả về 2? Khi không tìm thấy phải trả về gì?

Vì chương trình duyệt qua ZM003 và ZM004, biến position tăng lên 2. Khi hết danh sách, code cũ trả về position.

Khi không tìm thấy, phải trả về `None`.

## 7. Vòng lặp của find viết lại với biến current

```python
def find(self, code):
    position = 0
    current = self.head

    while current is not None:
        if current.value == code:
            return position
        current = current.next
        position += 1

    return None
```

## 8. Big-O thời gian của count và find, kèm lý do

- `count()`: O(n) vì phải duyệt qua tất cả n node để đếm.
- `find()`: O(n) trong trường hợp xấu nhất vì phải duyệt tối đa n node để tìm bài hát hoặc xác định không tồn tạ

# PHÂN TÍCH - ZING MP3 PLAYLIST

## 1. Phân tích lỗi trong `count()`

Danh sách ban đầu:

`ZM001 -> ZM002 -> ZM003 -> ZM004 -> None`

Code cũ dùng điều kiện `while current.next is not None`. Bảng chạy tay:

| Lượt | `current` khi vào vòng | Điều kiện                | `total` sau khi tăng | `current` sau khi chuyển |
| ---: | ---------------------- | ------------------------ | -------------------: | ------------------------ |
|    1 | ZM001                  | `ZM001.next` khác `None` |                    1 | ZM002                    |
|    2 | ZM002                  | `ZM002.next` khác `None` |                    2 | ZM003                    |
|    3 | ZM003                  | `ZM003.next` khác `None` |                    3 | ZM004                    |

Sau lượt 3, `current` đang ở node ZM004. Điều kiện kiểm tra tiếp theo là `current.next is not None`, nhưng `ZM004.next` bằng `None`, nên vòng lặp dừng. ZM004 chưa được đếm. Vì vậy code cũ trả về 3 thay vì 4.

Điều kiện đúng là:

```python
while current is not None:
```

Với điều kiện này, mỗi node hiện tại đều được đếm trước khi chuyển sang node kế tiếp. Node cuối ZM004 cũng được xử lý; sau đó `current` trở thành `None` và vòng lặp kết thúc.

## 2. Vì sao danh sách rỗng gây AttributeError?

Danh sách mới tạo có `head = None`, nên `current = self.head` cũng nhận `None`. Code cũ lập tức đánh giá `current.next`, tương đương truy cập thuộc tính `next` của `None`. Việc này gây lỗi `AttributeError: 'NoneType' object has no attribute 'next'`.

Sau khi đổi điều kiện thành `current is not None`, với danh sách rỗng điều kiện sai ngay từ đầu. Vòng lặp không chạy và `count()` trả về 0, không còn lỗi.

## 3. Phân tích lỗi trong `find()`

Code cũ dời chính biến `self.head` sau mỗi vòng lặp:

```python
self.head = self.head.next
```

`head` là con trỏ đầu danh sách, vì vậy thay đổi nó làm mất lối truy cập đến các node đứng trước vị trí mới. Khi gọi `find("ZM003")`, `head` lần lượt đi từ ZM001 sang ZM002 rồi ZM003. Hàm trả về vị trí 2 khi `head` đang trỏ trực tiếp tới node ZM003.

Các node ZM001 và ZM002 không còn truy cập được từ `playlist.head`. Nếu không còn tham chiếu nào khác tới chúng, chúng trở thành đối tượng không còn được tham chiếu và có thể được bộ nhớ quản lý của Python thu hồi. Không nên dựa vào `head` đã bị dời để khôi phục danh sách.

Ở lần gọi `find("ZM999")` tiếp theo, danh sách mà hàm nhìn thấy chỉ còn ZM003 và ZM004. Hàm tiếp tục dời `head` qua hai node, sau đó kết thúc khi `head` là `None`. Biến `position` lúc này bằng 2 nên code cũ trả về 2. Đây là số node đã duyệt trong phần danh sách còn lại, không phải kết quả tìm thấy. Khi không tìm thấy mã bài, hàm phải trả về `None`.

Cách viết đúng dùng biến duyệt riêng `current`, không thay đổi `self.head`:

```python
position = 0
current = self.head
while current is not None:
    if current.value == code:
        return position
    current = current.next
    position += 1
return None
```

## 4. Độ phức tạp thuật toán

Gọi `n` là số node trong danh sách.

| Phương thức | Thời gian                      | Bộ nhớ phụ | Giải thích                                                                                                   |
| ----------- | ------------------------------ | ---------- | ------------------------------------------------------------------------------------------------------------ |
| `count()`   | O(n)                           | O(1)       | Phải đi qua từng node đúng một lần để đếm.                                                                   |
| `find()`    | O(n) trong trường hợp xấu nhất | O(1)       | Có thể phải duyệt toàn bộ danh sách nếu mã ở cuối hoặc không tồn tại; chỉ dùng thêm `current` và `position`. |

`find()` có thể kết thúc sớm ở O(1) nếu bài cần tìm nằm ngay tại `head`, nhưng độ phức tạp trường hợp xấu nhất vẫn là O(n). Cả hai phương thức chỉ đọc node và dùng biến cục bộ, không sửa liên kết `next`, `head` hoặc `tail`.

## 5. Kết quả mong đợi sau khi sửa

Chạy `python playlist.py` sẽ in:

```text
Số bài: 4
Vị trí của ZM003: 2
Danh sách phát: ZM001 -> ZM002 -> ZM003 -> ZM004 -> None
Vị trí của ZM999: None
Danh sách phát: ZM001 -> ZM002 -> ZM003 -> ZM004 -> None
Số bài của danh sách mới: 0
```

Bộ kiểm thử `test_playlist.py` kiểm tra đủ bốn trường hợp: đếm danh sách có dữ liệu, đếm danh sách rỗng, tìm thấy mà không thay đổi danh sách, và không tìm thấy mà không thay đổi danh sách.
