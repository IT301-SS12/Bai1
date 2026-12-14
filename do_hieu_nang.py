"""Đo lường hiệu năng lấy phần tử đầu giữa list.pop(0), LinkedQueue và collections.deque."""
from collections import deque
import timeit
from ctdl import LinkedQueue


def _chay_list(n):
    ds = list(range(n))
    for _ in range(n):
        ds.pop(0)


def _chay_linked_queue(n):
    q = LinkedQueue()
    for i in range(n):
        q.enqueue(i)
    for _ in range(n):
        q.dequeue()


def _chay_deque(n):
    dq = deque(range(n))
    for _ in range(n):
        dq.popleft()


def do_goi_het(cac_n=(20000, 40000, 80000)):
    """Đo thời gian (ms) dựng sẵn và lấy hết n phần tử của 3 cấu trúc dữ liệu."""
    ket_qua = []
    for n in cac_n:
        # Dựng sẵn dữ liệu trước khi đo quá trình lấy hết phần tử
        ds = list(range(n))
        t_list = timeit.timeit(lambda: [ds.pop(0) for _ in range(n)], number=1) * 1000

        q = LinkedQueue()
        for i in range(n):
            q.enqueue(i)

        def rut_het_linked():
            while not q.is_empty():
                q.dequeue()

        t_linked = timeit.timeit(rut_het_linked, number=1) * 1000

        dq = deque(range(n))

        def rut_het_deque():
            while dq:
                dq.popleft()

        t_deque = timeit.timeit(rut_het_deque, number=1) * 1000

        ket_qua.append((n, round(t_list, 1), round(t_linked, 1), round(t_deque, 1)))
    return ket_qua
