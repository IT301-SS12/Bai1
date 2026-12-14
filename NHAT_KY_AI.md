# NHẬT KÝ SỬ DỤNG AI (AI LOG) – VOLTGO STATION

## 1. Phạm vi tuân thủ quy định sử dụng AI
* **Nhóm A (`ctdl.py`, `lich_sac.py`, `test_cua_toi.py` – Mức AI-0):** Tự thiết kế, lập trình và kiểm thử hoàn toàn thủ công 100%, không sử dụng công cụ AI.
* **Nhóm B (`tram_sac.py`, `tien_sac.py`, `do_hieu_nang.py`, `main.py` – Mức AI-1):** Có tham khảo AI để gợi ý cấu trúc hàm đệ quy `tien_sac`, cách đo `timeit` và kiểm tra các thông báo chuẩn đầu ra giao diện menu; toàn bộ mã đều được tự kiểm tra và chạy thử lại.
* **Phản biện mã AI (`ai_thong_ke.py` – Mức AI-2):** Đánh giá, kiểm thử biên và chỉnh sửa 3 hàm do AI sinh sẵn.

---

## 2. Bảng đánh giá: Giữ – Sửa – Loại bỏ ba hàm `ai_*`

| Tên hàm | Quyết định | Lý do kỹ thuật & Ràng buộc | Dữ liệu thử nghiệm (Test Cases) |
| :--- | :---: | :--- | :--- |
| `ai_tong_doanh_thu(ds_phien)` | **GIỮ** | Logic chính xác, chỉ cộng tiền các phiên có `trang_thai == "xong"`, chạy $O(n)$, dùng `.get()` tránh `KeyError` và trả về `0` khi danh sách rỗng. | `[]` $	o 0$<br>`[{"trang_thai": "xong", "tien": 50000}, {"trang_thai": "huy", "tien": 30000}]` $	o 50000$ |
| `ai_xe_sac_nhieu_nhat(ds_phien)` | **SỬA** | Vi phạm ràng buộc **C-03** (dùng `dict` để gom nhóm biển số), tính gộp cả phiên chưa `"xong"` và gặp lỗi `ValueError` khi danh sách đầu vào rỗng. | `[]` $	o 	ext{None}$<br>`[{"bien_so": "51K-111.11", "kwh": 20, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 50, "trang_thai": "dang_sac"}]` $	o 	ext{"51K-111.11"}$ |
| `ai_phan_tram_uu_tien(ds_phien)` | **LOẠI BỎ** *(Thay bằng hàm kiểm tra rỗng)* | Gây lỗi `ZeroDivisionError` khi `ds_phien` là danh sách rỗng `[]`, vi phạm yêu cầu độ tin cậy **NFR-02**. | `[]` $	o 0.0$ (mã AI gốc sập chương trình)<br>`[{"uu_tien": True}, {"uu_tien": False}]` $	o 50.0$ |

---

## 3. Các lỗi AI gặp phải & Trường hợp biên đã tự kiểm chứng

1. **Lỗi AI dùng `isinstance(x, int)` nhận nhầm kiểu `bool`:**
   * *Chi tiết:* Khi gợi ý hàm kiểm tra `pin_text` và `kwh`, AI kiểm tra `isinstance(val, int)`, nhưng trong Python `bool` là lớp con của `int` (`isinstance(True, int) == True`), khiến đầu vào `True` bị hiểu nhầm thành `1`.
   * *Khắc phục:* Bổ sung điều kiện loại trừ `isinstance(val, bool)` rõ ràng ở cả `TramSac.xe_den` và `tien_sac`.
2. **Lỗi AI hiểu sai thứ tự hiển thị danh sách `Vừa gọi` ở chức năng 4:**
   * *Chi tiết:* AI ban đầu dùng `appendleft` vào `deque(maxlen=5)`, làm xe mới gọi đứng đầu danh sách, trái với yêu cầu mục 3.2 (`Vừa gọi: <ds, cũ trước>`).
   * *Khắc phục:* Chuyển sang dùng `self.gan_day.append(xe)` để phần tử cũ hơn luôn nằm bên trái (đầu `deque`), xe mới gọi nằm bên phải.
3. **Các trường hợp biên đã kiểm chứng thực tế:**
   * Nhập chuỗi rỗng `""`, khoảng trắng `"   "`, số âm `"-5"`, chữ cái `"abc"` ở tất cả các bước nhập biển số, phần trăm pin và số kWh.
   * Gọi xe khi hàng ưu tiên có 5 xe và hàng thường có 2 xe: xác nhận thứ tự gọi ra chính xác là `U1, U2, U3, T1, U4, U5, T2`.
   * Kiểm tra `tien_sac(35)` trả về đúng `137500` và định dạng chuỗi ra màn hình là `137.500đ`.
