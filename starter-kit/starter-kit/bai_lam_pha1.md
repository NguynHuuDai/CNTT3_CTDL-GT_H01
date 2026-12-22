# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên:** Nguyễn Hữu Đại
- **Lớp:** CNTT3
- **Link repository:**
- **Hệ điều hành (Windows/macOS):** Windows
- **Phiên bản Python (gõ `python --version`):** Python 3.14.10

## 4.1. Phân tích độ phức tạp

| Hàm            | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu)       |
|----------------|---------------|------------------------------------------|
| tim_khach_tiem |      O(n^2)   | Đây là vòng lặp for trường hợp xấu nhất  | 
|                |               |sẽ phải duyệt hết danh sách               |
| loc_trung      |      O(n^2)   | Đây là vòng lặp for trường hợp xấu nhất  | 
|                |               |sẽ phải duyệt hết danh sách               |
| goi_het        |      O(n^2)   | Vòng while sẽ duyệt hết danh sách đến khi|
|                |               | không còn ai trong danh sách             |       

## 4.2. Hàng khách tiêm chờ tiêm

> Chấm trực tiếp trên file vaxpoint/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [ ] enqueue
- [ ] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [ ] size

## 4.3. Lịch tiêm có nút Hoàn tác

> Chấm trực tiếp trên file vaxpoint/lich_tiem.py.

- [ ] huy_tiem
- [ ] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file vaxpoint/lich_tiem.py.

- [ ] hoan_tac đẩy thao tác vào _lam_lai
- [ ] lam_lai
- [ ] dat_tiem, huy_tiem xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file vaxpoint/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
(Ghi mã đã thử vào đây – xoá dòng này)

```

### b) Tên lỗi Python báo

```text
(Dán dòng lỗi cuối cùng vào đây – xoá dòng này)

```

### b) Nguyên nhân

(Viết 1-2 câu – xoá dòng này)
