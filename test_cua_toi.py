"""Bộ kiểm thử đơn vị (FR-04) kiểm tra các trường hợp biên cho FR-01, FR-02, FR-03."""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong_va_mot_phan_tu():
    """Kiểm tra LinkedQueue khi rỗng, thêm 1 phần tử, lấy ra hết rồi thêm lại."""
    q = LinkedQueue()
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.to_list() == []

    # Kiểm tra ngoại lệ khi dequeue / peek trên hàng đợi rỗng
    try:
        q.dequeue()
        assert False, "Phải báo IndexError khi dequeue hàng đợi rỗng"
    except IndexError as e:
        assert str(e) == "hàng đợi rỗng"

    try:
        q.peek()
        assert False, "Phải báo IndexError khi peek hàng đợi rỗng"
    except IndexError as e:
        assert str(e) == "hàng đợi rỗng"

    # Thêm 1 phần tử rồi lấy ra hết -> head và tail phải về None
    q.enqueue("51K-111.11")
    assert q.is_empty() is False
    assert q.size() == 1
    assert q.peek() == "51K-111.11"
    assert q.dequeue() == "51K-111.11"
    assert q.is_empty() is True
    assert q.head is None
    assert q.tail is None

    # Thêm lại sau khi đã rỗng
    q.enqueue("51K-222.22")
    q.enqueue("51K-333.33")
    assert q.to_list() == ["51K-222.22", "51K-333.33"]
    assert q.head.value == "51K-222.22"
    assert q.tail.value == "51K-333.33"


def test_queue_roi_hang_cac_vi_tri_bien():
    """Kiểm tra roi_hang ở các trường hợp: rỗng, duy nhất, đầu, giữa, cuối, không tồn tại."""
    q = LinkedQueue()
    assert q.roi_hang("51K-000.00") is False

    # Duy nhất 1 phần tử
    q.enqueue("A")
    assert q.roi_hang("A") is True
    assert q.is_empty() is True
    assert q.head is None
    assert q.tail is None
    assert q.size() == 0

    # Nhiều phần tử: [A, B, C, B]
    for item in ["A", "B", "C", "B"]:
        q.enqueue(item)

    # Xoá phần tử ở giữa (chỉ xoá node đầu tiên có giá trị B)
    assert q.roi_hang("B") is True
    assert q.to_list() == ["A", "C", "B"]
    assert q.size() == 3

    # Xoá phần tử ở đầu
    assert q.roi_hang("A") is True
    assert q.to_list() == ["C", "B"]
    assert q.head.value == "C"
    assert q.tail.value == "B"

    # Xoá phần tử ở cuối -> cập nhật tail về C
    assert q.roi_hang("B") is True
    assert q.to_list() == ["C"]
    assert q.head.value == "C"
    assert q.tail.value == "C"

    # Không tìm thấy
    assert q.roi_hang("Z") is False
    assert q.size() == 1


def test_stack_ngoai_le_va_clear():
    """Kiểm tra LinkedStack: push, pop, peek, size, clear và ngoại lệ khi rỗng."""
    st = LinkedStack()
    assert st.is_empty() is True
    assert st.size() == 0

    try:
        st.pop()
        assert False, "Phải báo IndexError khi pop ngăn xếp rỗng"
    except IndexError as e:
        assert str(e) == "ngăn xếp rỗng"

    try:
        st.peek()
        assert False, "Phải báo IndexError khi peek ngăn xếp rỗng"
    except IndexError as e:
        assert str(e) == "ngăn xếp rỗng"

    st.push(10)
    st.push(20)
    assert st.size() == 2
    assert st.peek() == 20
    assert st.pop() == 20
    assert st.size() == 1

    st.clear()
    assert st.is_empty() is True
    assert st.size() == 0
    assert st.head is None


def test_lich_sac_dat_va_huy_ngoai_le():
    """Kiểm tra dat_lich trùng biển số, biển số sai và huy_lich không tồn tại."""
    lich = LichSac()
    assert lich.dat_lich("51k-123.45") == "51K-123.45"
    assert lich.ds_lich == ["51K-123.45"]

    # Đặt trùng biển số
    try:
        lich.dat_lich("51K-123.45")
        assert False, "Phải báo ValueError khi đặt trùng lịch"
    except ValueError as e:
        assert str(e) == "Xe đã có lịch sạc"

    # Biển số sai định dạng
    try:
        lich.dat_lich("51K12345")
        assert False, "Phải báo ValueError khi biển số không hợp lệ"
    except ValueError as e:
        assert str(e) == "Biển số không hợp lệ"

    # Huỷ xe không có trong lịch
    assert lich.huy_lich("51K-999.99") is False


def test_lich_sac_hoan_tac_va_lam_lai_nhieu_buoc():
    """Kiểm tra hoàn tác và làm lại qua nhiều thao tác đặt và huỷ (giữ đúng vị trí cũ)."""
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None

    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    lich.dat_lich("51K-333.33")
    # Huỷ phần tử ở giữa (vị trí index = 1)
    assert lich.huy_lich("51K-222.22") is True
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]

    # Hoàn tác việc huỷ -> phải chèn lại 51K-222.22 đúng vị trí giữa
    assert lich.hoan_tac() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]

    # Hoàn tác việc đặt 51K-333.33
    assert lich.hoan_tac() == "51K-333.33"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22"]

    # Làm lại việc đặt 51K-333.33
    assert lich.lam_lai() == "51K-333.33"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]

    # Làm lại việc huỷ 51K-222.22
    assert lich.lam_lai() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]
    assert lich.lam_lai() is None


def test_lich_sac_thao_tac_moi_xoa_lam_lai():
    """Kiểm tra mọi thao tác mới thành công sau khi hoàn tác phải xoá sạch ngăn xếp _lam_lai."""
    lich = LichSac()
    lich.dat_lich("51K-100.01")
    lich.dat_lich("51K-100.02")

    assert lich.hoan_tac() == "51K-100.02"
    assert lich.ds_lich == ["51K-100.01"]

    # Thao tác mới thành công -> xoá lịch sử làm lại
    lich.dat_lich("51K-100.03")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["51K-100.01", "51K-100.03"]
