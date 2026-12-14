"""Tính tiền sạc điện theo biểu giá bậc thang bằng đệ quy."""

BANG_GIA = [
    (10, 3500),
    (20, 4000),
    (None, 4500),
]


def tien_sac(kwh, bang_gia=BANG_GIA):
    """Tính tổng tiền sạc cho kwh theo danh sách bậc giá bằng đệ quy thuần tuý."""
    if isinstance(kwh, bool) or not isinstance(kwh, (int, float)) or kwh <= 0 or not bang_gia:
        return 0

    han_muc, don_gia = bang_gia[0]
    if han_muc is None or kwh <= han_muc:
        return kwh * don_gia

    return han_muc * don_gia + tien_sac(kwh - han_muc, bang_gia[1:])
