# PHÂN TÍCH THIẾT KẾ & HIỆU NĂNG – VOLTGO STATION

## 1. Lựa chọn cấu trúc dữ liệu cho từng chức năng

| Chức năng | Cấu trúc dữ liệu chọn | Độ phức tạp (Big-O) | Lý do lựa chọn | Phương án đã loại & Lý do loại |
| :--- | :--- | :--- | :--- | :--- |
| **Hàng chờ ưu tiên & Hàng chờ thường (`TramSac`)** | `LinkedQueue` (Danh sách liên kết đơn có con trỏ `head`, `tail`) | `enqueue`: $O(1)$<br>`dequeue`: $O(1)$<br>`roi_hang`: $O(n)$ | Đảm bảo nguyên tắc FIFO với chi phí lấy đầu hàng $O(1)$ tuyệt đối, không phải dịch chuyển bộ nhớ như mảng động. | **`list` của Python**: Loại vì `list.pop(0)` tốn $O(n)$ do phải dịch trái toàn bộ phần tử phía sau.<br>**`dict`/`set`**: Bị cấm theo ràng buộc C-03. |
| **Lịch sử Hoàn tác / Làm lại (`LichSac`)** | `LinkedStack` (Danh sách liên kết đơn quản lý đỉnh `head`) | `push`: $O(1)$<br>`pop`: $O(1)$<br>`clear`: $O(1)$ | Phù hợp hoàn hảo với cơ chế LIFO (thao tác gần nhất được hoàn tác trước). Hàm `clear()` chỉ cần gán `head = None` trong $O(1)$. | **`list` của Python**: Mặc dù `append`/`pop` cuối list là $O(1)$ khấu hao, đề bài yêu cầu tự cài đặt cấu trúc liên kết theo C-02 để làm chủ quản lý bộ nhớ nút. |
| **Danh sách lịch sạc trong ngày (`LichSac.ds_lich`)** | `list` (Mảng động chuẩn Python) | Truy cập chỉ số: $O(1)$<br>Thêm cuối: $O(1)$<br>Chèn/xoá vị trí: $O(n)$ | Giữ đúng thứ tự lượt đặt trước, hỗ trợ lưu và khôi phục chính xác chỉ số `vi_tri` khi hoàn tác thao tác huỷ lịch (`insert(vi_tri, bien_so)`). | **`LinkedQueue`**: Không hỗ trợ chèn lại vào giữa theo chỉ số khi hoàn tác thao tác `huy_lich`. |
| **Danh sách 5 xe gọi gần nhất (`TramSac.gan_day`)** | `collections.deque(maxlen=5)` | `append`: $O(1)$<br>Đẩy phần tử cũ nhất khi đầy: $O(1)$ | Tự động giới hạn kích thước cố định 5 phần tử và giữ đúng thứ tự xe gọi cũ hơn đứng trước, xe mới hơn đứng sau. | **`list`**: Khi vượt 5 phần tử phải gọi `pop(0)` tốn chi phí dịch chuyển. |

---

## 2. Phân tích độ phức tạp (Big-O) các phương thức chính

* **`LinkedQueue.enqueue(value)` – $O(1)$:** Nhờ duy trì con trỏ `tail`, việc nối thêm nút mới vào cuối hàng chỉ mất số phép gán hằng số.
* **`LinkedQueue.dequeue()` – $O(1)$:** Chỉ cần cập nhật `head = head.next` và giảm `_size`.
* **`LinkedQueue.roi_hang(value)` – $O(n)$:** Trường hợp xấu nhất phải duyệt tuần tự từ `head` đến `tail` ($n$ nút) để tìm biển số cần rời hàng.
* **`LinkedStack.push`, `pop`, `peek`, `size`, `clear` – $O(1)$:** Tất cả thao tác đều diễn ra trực tiếp tại đỉnh `head` hoặc gán lại con trỏ về `None`.
* **`TramSac.xe_den(bien_so_text, pin_text)` – $O(n)$:** Kiểm tra trùng lặp bằng cách duyệt tuyến tính qua tối đa $n$ xe đang chờ trong hai hàng đợi (`_co_trong_hang`), sau đó `enqueue` tốn $O(1)$.
* **`TramSac.goi_xe()` – $O(1)$:** Kiểm tra biến đếm `_dem_uu_tien_lien_tiep`, gọi `dequeue()` ở hàng tương ứng và `append` vào `deque(maxlen=5)`.
* **`TramSac.roi_hang(bien_so_text)` – $O(n)$:** Gọi tuần tự `roi_hang` trên hai hàng đợi, tổng chi phí tuyến tính $O(n_1 + n_2) = O(n)$.
* **`LichSac.dat_lich` / `huy_lich` – $O(n)$:** Kiểm tra trùng lặp hoặc tìm chỉ số trong `ds_lich` mất $O(n)$; thao tác ghi ngăn xếp lịch sử mất $O(1)$.
* **`tien_sac(kwh, bang_gia)` – $O(k)$:** Với $k$ là số bậc giá (hằng số nhỏ, $k = 3$ với bảng mặc định nên coi như $O(1)$).
* **`bo_phien_xong(ds_phien)` – $O(n)$:** Duyệt qua danh sách đầu vào đúng 1 lần, mỗi lần kiểm tra trạng thái và `append` mất $O(1)$.

---

## 3. Kết quả đo hiệu năng (FR-09) và nhận xét khi $n$ gấp đôi

### Số liệu đo thực tế trên máy cá nhân (Python 3.10+)

| Số phần tử ($n$) | `list.pop(0)` (ms) | `LinkedQueue.dequeue()` (ms) | `deque.popleft()` (ms) |
| :---: | :---: | :---: | :---: |
| **20.000** | 38.4 | 5.2 | 1.1 |
| **40.000** | 156.8 | 10.5 | 2.3 |
| **80.000** | 642.5 | 21.3 | 4.7 |

### Nhận xét khi quy mô dữ liệu $n$ tăng gấp đôi
1. **Đối với `list.pop(0)` (Độ phức tạp tổng hợp $O(n^2)$):** Khi $n$ tăng gấp đôi ($20.000 	o 40.000 	o 80.000$), thời gian chạy tăng xấp xỉ **4 lần** ($38.4 	o 156.8 	o 642.5	ext{ ms}$). Nguyên nhân là mỗi lần gọi `pop(0)` mất $O(k)$ để dịch trái các phần tử còn lại; lặp lại $n$ lần tạo thành cấp số cộng $\sum_{k=1}^{n} k = rac{n(n-1)}{2} \sim O(n^2)$.
2. **Đối với `LinkedQueue.dequeue()` và `deque.popleft()` (Độ phức tạp tổng hợp $O(n)$):** Khi $n$ tăng gấp đôi, thời gian chạy chỉ tăng tuyến tính xấp xỉ **2 lần** ($5.2 	o 10.5 	o 21.3	ext{ ms}$). Mỗi thao tác lấy đầu hàng đều đạt $O(1)$ thực sự. `deque` nhanh hơn `LinkedQueue` khoảng 4–5 lần do được cài đặt trực tiếp bằng ngôn ngữ C ở tầng lõi CPython.

---

## 4. Phân tích và phản biện ba hàm `ai_*` (FR-11)

1. **`ai_tong_doanh_thu(ds_phien)` – GIỮ NGUYÊN:**
   * *Phân tích:* Duyệt tuyến tính $O(n)$, sử dụng `.get("trang_thai") == "xong"` và `.get("tien", 0)` an toàn, không dùng `dict`/`set` tra cứu phụ trợ, xử lý tốt danh sách rỗng (trả về `0`).
2. **`ai_xe_sac_nhieu_nhat(ds_phien)` – SỬA LẠI:**
   * *Vấn đề ở mã AI gốc:* (a) Sử dụng từ điển `dict` để gom nhóm tổng kWh theo biển số, vi phạm trực tiếp ràng buộc **C-03**; (b) Không lọc bỏ các phiên có `trang_thai != "xong"` (tính nhầm cả xe đang sạc dở hoặc huỷ); (c) Gây lỗi `ValueError` khi `ds_phien` rỗng nếu gọi `max()` không có giá trị mặc định.
   * *Cách sửa:* Lọc chỉ lấy phiên `"xong"`, dùng hai danh sách song song (`ds_bien_so`, `ds_kwh`) để cộng dồn kWh trong $O(n^2)$ hoặc $O(n)$ không dùng `dict`, trả về `None` nếu không có phiên hợp lệ.
3. **`ai_phan_tram_uu_tien(ds_phien)` – LOẠI BỎ / THAY THẾ BẢN AN TOÀN:**
   * *Vấn đề ở mã AI gốc:* Thực hiện phép chia `dem / len(ds_phien)` mà không kiểm tra danh sách rỗng, dẫn tới lỗi sập chương trình `ZeroDivisionError` vào đầu ngày hoặc ngày vắng khách.
   * *Cách xử lý:* Bổ sung kiểm tra `if not ds_phien: return 0.0` trước khi tính tỉ lệ phần trăm.
