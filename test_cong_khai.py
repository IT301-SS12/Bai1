"""Bộ test công khai kiểm tra các chức năng cơ bản của hệ thống VoltGo Station."""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac
from tram_sac import TramSac
from tien_sac import tien_sac
from do_hieu_nang import do_goi_het
from ai_thong_ke import bo_phien_xong


def test_co_ban():
    q = LinkedQueue()
    q.enqueue("A")
    q.enqueue("B")
    assert q.dequeue() == "A"
    assert q.size() == 1

    st = LinkedStack()
    st.push(1)
    assert st.pop() == 1

    lich = LichSac()
    lich.dat_lich("51K-123.45")
    assert lich.hoan_tac() == "51K-123.45"
    assert lich.lam_lai() == "51K-123.45"

    tram = TramSac()
    assert tram.xe_den("51K-111.11", "15") == ("uu_tien", "51K-111.11")
    assert tram.xe_den("51K-222.22", "50") == ("thuong", "51K-222.22")
    assert tram.goi_xe() == "51K-111.11"

    assert tien_sac(35) == 137500

    kq = do_goi_het((100, 200))
    assert len(kq) == 2

    ds = [{"bien_so": "51K-111.11", "trang_thai": "xong"}, {"bien_so": "51K-222.22", "trang_thai": "dang_sac"}]
    assert bo_phien_xong(ds) == [{"bien_so": "51K-222.22", "trang_thai": "dang_sac"}]
