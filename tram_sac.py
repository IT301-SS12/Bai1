"""Điều phối hàng chờ hai mức ưu tiên tại trạm sạc VoltGo."""
from collections import deque
from ctdl import LinkedQueue
from tien_ich import chuan_hoa_bien_so


class TramSac:
    """Quản lý hàng chờ ưu tiên (<20% pin), hàng thường (>=20% pin) và 5 xe gọi gần nhất."""

    def __init__(self):
        self.hang_uu_tien = LinkedQueue()
        self.hang_thuong = LinkedQueue()
        self.gan_day = deque(maxlen=5)
        self._dem_uu_tien_lien_tiep = 0

    def _co_trong_hang(self, bien_so):
        """Kiểm tra xe đã có mặt trong một trong hai hàng chờ chưa."""
        curr = self.hang_uu_tien.head
        while curr is not None:
            if curr.value == bien_so:
                return True
            curr = curr.next
        curr = self.hang_thuong.head
        while curr is not None:
            if curr.value == bien_so:
                return True
            curr = curr.next
        return False

    def xe_den(self, bien_so_text, pin_text):
        """Tiếp nhận xe mới vào hàng chờ tương ứng với mức pin."""
        bien_so = chuan_hoa_bien_so(bien_so_text)

        # Kiểm tra phần trăm pin là số nguyên từ 0 đến 100 (loại trừ bool)
        if isinstance(pin_text, bool):
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")
        try:
            if isinstance(pin_text, str):
                s = pin_text.strip()
                if not s or (s.startswith("-") and not s[1:].isdigit()) or (not s.startswith("-") and not s.isdigit()):
                    raise ValueError("Pin phải là số nguyên từ 0 đến 100")
                pin = int(s)
            elif isinstance(pin_text, int):
                pin = pin_text
            else:
                raise ValueError("Pin phải là số nguyên từ 0 đến 100")
        except ValueError:
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")

        if pin < 0 or pin > 100:
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")

        if self._co_trong_hang(bien_so):
            raise ValueError("Xe đã có trong hàng chờ")

        if pin < 20:
            self.hang_uu_tien.enqueue(bien_so)
            return ("uu_tien", bien_so)
        else:
            self.hang_thuong.enqueue(bien_so)
            return ("thuong", bien_so)

    def goi_xe(self):
        """Gọi xe tiếp theo vào trụ sạc theo quy tắc chống bỏ đói (tối đa 3 ưu tiên liên tiếp)."""
        if self.hang_uu_tien.is_empty() and self.hang_thuong.is_empty():
            return None

        # Nếu đã gọi 3 xe ưu tiên liên tiếp và hàng thường có xe -> gọi 1 xe thường
        if self._dem_uu_tien_lien_tiep >= 3 and not self.hang_thuong.is_empty():
            xe = self.hang_thuong.dequeue()
            self._dem_uu_tien_lien_tiep = 0
        elif not self.hang_uu_tien.is_empty():
            xe = self.hang_uu_tien.dequeue()
            self._dem_uu_tien_lien_tiep += 1
        else:
            xe = self.hang_thuong.dequeue()
            self._dem_uu_tien_lien_tiep = 0

        self.gan_day.append(xe)
        return xe

    def roi_hang(self, bien_so_text):
        """Cho phép xe rời khỏi hàng chờ (tìm ở hàng ưu tiên trước, sau đó hàng thường)."""
        bien_so = chuan_hoa_bien_so(bien_so_text)
        if self.hang_uu_tien.roi_hang(bien_so):
            return True
        if self.hang_thuong.roi_hang(bien_so):
            return True
        return False

    def so_xe_cho(self):
        """Trả về bộ (số xe ưu tiên, số xe thường) đang chờ."""
        return (self.hang_uu_tien.size(), self.hang_thuong.size())
