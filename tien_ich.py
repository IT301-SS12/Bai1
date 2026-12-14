"""Các hàm tiện ích dùng chung (chuẩn hoá biển số, định dạng tiền)."""
import re

BIEN_SO_PATTERN = re.compile(r"^\d{2}[A-Z]-\d{3}\.\d{2}$")


def chuan_hoa_bien_so(bien_so_text):
    """Chuẩn hoá và kiểm tra định dạng biển số xe (VD: 51K-123.45)."""
    if not isinstance(bien_so_text, str):
        raise ValueError("Biển số không hợp lệ")
    bs = bien_so_text.strip().upper()
    if not BIEN_SO_PATTERN.match(bs):
        raise ValueError("Biển số không hợp lệ")
    return bs


def dinh_dang_tien(so_tien):
    """Định dạng số nguyên thành chuỗi phân cách hàng nghìn bằng dấu chấm."""
    return f"{int(so_tien):,}".replace(",", ".")
