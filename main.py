"""Giao diện dòng lệnh (CLI) điều phối trạm sạc VoltGo Station."""
from do_hieu_nang import do_goi_het
from lich_sac import LichSac
from tien_ich import dinh_dang_tien
from tien_sac import tien_sac
from tram_sac import TramSac


def _dinh_dang_danh_sach(ds):
    """Nối danh sách phần tử bằng ', ', trả về 'trống' nếu rỗng."""
    if not ds:
        return "trống"
    return ", ".join(str(x) for x in ds)


def in_menu():
    """In tiêu đề và danh sách chức năng ban đầu."""
    print("===== VOLTGO - QUẢN LÝ TRẠM SẠC =====")
    print("1. Xe đến trạm")
    print("2. Gọi xe vào trụ sạc")
    print("3. Xe rời hàng chờ")
    print("4. Xem hàng chờ")
    print("5. Đặt lịch sạc")
    print("6. Huỷ lịch sạc")
    print("7. Hoàn tác lịch")
    print("8. Làm lại lịch")
    print("9. Tính tiền sạc")
    print("10. Đo hiệu năng")
    print("0. Thoát")


def main():
    """Vòng lặp chính điều khiển menu dòng lệnh."""
    tram = TramSac()
    lich = LichSac()
    in_menu()

    while True:
        chon = input("Chọn chức năng (0-10): ").strip()

        if chon == "0":
            print("Tạm biệt!")
            print()
            break

        elif chon == "1":
            bien_so_text = input("Biển số: ")
            pin_text = input("Phần trăm pin: ")
            try:
                loai_hang, bien_so = tram.xe_den(bien_so_text, pin_text)
                ten_hang = "hàng ưu tiên" if loai_hang == "uu_tien" else "hàng thường"
                print(f"Đã xếp {bien_so} vào {ten_hang}.")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif chon == "2":
            xe = tram.goi_xe()
            if xe is None:
                print("Không có xe đang chờ.")
            else:
                print(f"Mời xe {xe} vào trụ sạc.")

        elif chon == "3":
            bien_so_text = input("Biển số: ")
            try:
                da_roi = tram.roi_hang(bien_so_text)
                if da_roi:
                    # Chuẩn hoá lại để hiển thị đẹp
                    from tien_ich import chuan_hoa_bien_so
                    bs = chuan_hoa_bien_so(bien_so_text)
                    print(f"Xe {bs} đã rời hàng chờ.")
                else:
                    print("Lỗi: Không tìm thấy xe trong hàng chờ")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif chon == "4":
            ds_uu_tien = tram.hang_uu_tien.to_list()
            ds_thuong = tram.hang_thuong.to_list()
            ds_gan_day = list(tram.gan_day)
            print(f"Ưu tiên ({len(ds_uu_tien)}): {_dinh_dang_danh_sach(ds_uu_tien)}")
            print(f"Thường ({len(ds_thuong)}): {_dinh_dang_danh_sach(ds_thuong)}")
            print(f"Vừa gọi: {_dinh_dang_danh_sach(ds_gan_day)}")

        elif chon == "5":
            bien_so_text = input("Biển số: ")
            try:
                bs = lich.dat_lich(bien_so_text)
                print(f"Đã đặt lịch cho {bs}.")
                print(f"Lịch sạc: {_dinh_dang_danh_sach(lich.ds_lich)}")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif chon == "6":
            bien_so_text = input("Biển số: ")
            try:
                da_huy = lich.huy_lich(bien_so_text)
                if da_huy:
                    from tien_ich import chuan_hoa_bien_so
                    bs = chuan_hoa_bien_so(bien_so_text)
                    print(f"Đã huỷ lịch của {bs}.")
                else:
                    print("Lỗi: Không có lịch của xe này")
                print(f"Lịch sạc: {_dinh_dang_danh_sach(lich.ds_lich)}")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif chon == "7":
            bs = lich.hoan_tac()
            if bs is None:
                print("Không có thao tác để hoàn tác.")
            else:
                print(f"Đã hoàn tác thao tác của {bs}.")
            print(f"Lịch sạc: {_dinh_dang_danh_sach(lich.ds_lich)}")

        elif chon == "8":
            bs = lich.lam_lai()
            if bs is None:
                print("Không có thao tác để làm lại.")
            else:
                print(f"Đã làm lại thao tác của {bs}.")
            print(f"Lịch sạc: {_dinh_dang_danh_sach(lich.ds_lich)}")

        elif chon == "9":
            kwh_text = input("Số kWh: ").strip()
            try:
                if (kwh_text.startswith("-") and not kwh_text[1:].isdigit()) or (
                    not kwh_text.startswith("-") and not kwh_text.isdigit()
                ):
                    raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
                kwh = int(kwh_text)
                if kwh < 1 or kwh > 200:
                    raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
                so_tien = tien_sac(kwh)
                print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(so_tien)}đ")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif chon == "10":
            ket_qua = do_goi_het((20000, 40000, 80000))
            print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
            for n, t_list, t_linked, t_deque in ket_qua:
                print(f"{n} | {t_list} | {t_linked} | {t_deque}")

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")

        print()


if __name__ == "__main__":
    main()
