"""Báo cáo thống kê cuối ngày (mã nguồn AI sinh sẵn kèm hàm tự viết bo_phien_xong)."""


def ai_tong_doanh_thu(ds_phien):
    """Hàm 1 (AI viết): Tính tổng tiền các phiên đã hoàn thành ('xong')."""
    tong = 0
    for p in ds_phien:
        if p.get("trang_thai") == "xong":
            tong += p.get("tien", 0)
    return tong


def ai_xe_sac_nhieu_nhat(ds_phien):
    """Hàm 2 (AI viết - ĐÃ SỬA): Tìm biển số có tổng số kWh sạc cao nhất trong các phiên 'xong'.
    Lỗi gốc của AI: Dùng dict không tuân thủ C-03 và không lọc trạng thái 'xong' / trả về sai khi rỗng.
    """
    ds_bien_so = []
    ds_kwh = []
    for p in ds_phien:
        if p.get("trang_thai") != "xong":
            continue
        bs = p.get("bien_so")
        kwh = p.get("kwh", 0)
        if bs in ds_bien_so:
            idx = ds_bien_so.index(bs)
            ds_kwh[idx] += kwh
        else:
            ds_bien_so.append(bs)
            ds_kwh.append(kwh)

    if not ds_bien_so:
        return None

    max_idx = 0
    for i in range(1, len(ds_kwh)):
        if ds_kwh[i] > ds_kwh[max_idx]:
            max_idx = i
    return ds_bien_so[max_idx]


def ai_phan_tram_uu_tien(ds_phien):
    """Hàm 3 (AI viết - BỊ LOẠI BỎ/THAY THẾ): Tính tỉ lệ phần trăm phiên ưu tiên.
    Lỗi gốc của AI: Chia cho 0 (ZeroDivisionError) khi ds_phien rỗng.
    """
    if not ds_phien:
        return 0.0
    dem_uu_tien = 0
    for p in ds_phien:
        if p.get("uu_tien"):
            dem_uu_tien += 1
    return round(dem_uu_tien * 100 / len(ds_phien), 1)


def bo_phien_xong(ds_phien):
    """Trả về list mới gồm các phiên có trang_thai khác 'xong', giữ nguyên thứ tự, không sửa đầu vào - O(n)."""
    ket_qua = []
    for phien in ds_phien:
        if phien.get("trang_thai") != "xong":
            ket_qua.append(phien)
    return ket_qua
