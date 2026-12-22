# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên:**Nguyễn Hữu Đại
- **Lớp:** CNTT3
- **Link repository:**
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):**Gemini
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:**
https://share.gemini.google/lgVwev0pTcgG
https://share.gemini.google/obAFx4Rtfy1H
https://share.gemini.google/BxzaZK5E1lqD
https://share.gemini.google/H8MCeJnDZfra
## 4.6. Khách tiêm rời hàng chờ

> Chấm trực tiếp trên file vaxpoint/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file vaxpoint/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

![alt text](image.png)

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
py kiem_chung.py
TH1. Hàng rỗng, gọi roi_hang("VX-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có VX-111, khách tiêm đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng VX-111, VX-222, VX-333; khách tiêm cuối rời hàng, sau đó thêm VX-444
   roi_hang trả True; to_list() = ['VX-111', 'VX-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm VX-444: to_list() = ['VX-111', 'VX-222', 'VX-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng VX-111, VX-222; gọi roi_hang("VX-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['VX-111', 'VX-222']; size() = 2; head is None: False; tail is None: False


|                                 Trường hợp            | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|-------------------------------------------------------|---|---|
| TH1. Hàng rỗng                                        | Đúng | |
| TH2. Hàng chỉ có 1 khách tiêm, khách tiêm đó rời hàng | Đúng | |
| TH3. Khách tiêm cuối rời hàng, sau đó thêm 1 khách tiêm mới |  Đúng| |
| TH4. Mã tiêm chủng không có trong hàng                | Đúng | |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n) |  Trường hợp xấu nhất phải duyệt tuần tự qua cả n node từ head đến tail (không tìm thấy hoặc ở cuối hàng)|
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) |O(1) | Chỉ cần đổi vài con trỏ next, cập nhật head/tail nếu cần và giảm _size.|

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không giảm, vẫn là O(n). Danh sách liên kết đôi chỉ giúp thao tác gỡ node hoặc lùi về node trước nhanh hơn khi đã có sẵn tham chiếu, nhưng vẫn phải duyệt tuyến tính từ đầu để tìm node có value khớp
