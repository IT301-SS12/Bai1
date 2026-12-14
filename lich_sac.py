"""Quản lý lịch đặt sạc trong ngày kèm chức năng Hoàn tác (Undo) và Làm lại (Redo)."""
from ctdl import LinkedStack
from tien_ich import chuan_hoa_bien_so


class LichSac:
    """Quản lý danh sách biển số đặt lịch sạc với ngăn xếp lịch sử và làm lại."""

    def __init__(self):
        self.ds_lich = []
        self._lich_su = LinkedStack()
        self._lam_lai = LinkedStack()

    def dat_lich(self, bien_so_text):
        """Thêm biển số vào cuối danh sách lịch sạc."""
        bien_so = chuan_hoa_bien_so(bien_so_text)
        if bien_so in self.ds_lich:
            raise ValueError("Xe đã có lịch sạc")
        self.ds_lich.append(bien_so)
        self._lich_su.push(("dat", bien_so))
        self._lam_lai.clear()
        return bien_so

    def huy_lich(self, bien_so_text):
        """Huỷ lịch sạc của biển số. Trả về True nếu huỷ thành công, False nếu không tìm thấy."""
        bien_so = chuan_hoa_bien_so(bien_so_text)
        if bien_so not in self.ds_lich:
            return False
        vi_tri = self.ds_lich.index(bien_so)
        self.ds_lich.pop(vi_tri)
        self._lich_su.push(("huy", bien_so, vi_tri))
        self._lam_lai.clear()
        return True

    def hoan_tac(self):
        """Hoàn tác thao tác đặt/huỷ lịch gần nhất. Trả về biển số hoặc None."""
        if self._lich_su.is_empty():
            return None
        thao_tac = self._lich_su.pop()
        loai = thao_tac[0]
        bien_so = thao_tac[1]
        if loai == "dat":
            # Hoàn tác việc đặt lịch -> xoá khỏi ds_lich
            if bien_so in self.ds_lich:
                self.ds_lich.remove(bien_so)
        elif loai == "huy":
            # Hoàn tác việc huỷ lịch -> chèn lại đúng vị trí cũ
            vi_tri = thao_tac[2]
            self.ds_lich.insert(vi_tri, bien_so)
        self._lam_lai.push(thao_tac)
        return bien_so

    def lam_lai(self):
        """Làm lại thao tác vừa hoàn tác. Trả về biển số hoặc None."""
        if self._lam_lai.is_empty():
            return None
        thao_tac = self._lam_lai.pop()
        loai = thao_tac[0]
        bien_so = thao_tac[1]
        if loai == "dat":
            self.ds_lich.append(bien_so)
        elif loai == "huy":
            vi_tri = thao_tac[2]
            if 0 <= vi_tri < len(self.ds_lich) and self.ds_lich[vi_tri] == bien_so:
                self.ds_lich.pop(vi_tri)
            elif bien_so in self.ds_lich:
                self.ds_lich.remove(bien_so)
        self._lich_su.push(thao_tac)
        return bien_so
