"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục vaxpoint: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""

from hang_doi import LinkedQueue


def test_roi_khach_tiem_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("VX-01")
    q.enqueue("VX-02")
    q.enqueue("VX-03")

    assert q.roi_hang("VX-03") is True
    q.enqueue("VX-04")

    assert q.to_list() == ["VX-01", "VX-02", "VX-04"]
    assert q.size() == 3


def test_roi_khach_tiem_dau_hang():
    q = LinkedQueue()
    q.enqueue("VX-01")
    q.enqueue("VX-02")

    ket_qua = q.roi_hang("VX-01")

    assert ket_qua is True
    assert q.dequeue() == "VX-02"
    assert q.size() == 0
