"""Thư viện cấu trúc dữ liệu tự cài đặt: LinkedQueue và LinkedStack."""


class Node:
    """Nút trong danh sách liên kết đơn."""

    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


class LinkedQueue:
    """Hàng đợi cài đặt bằng danh sách liên kết đơn."""

    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        """Kiểm tra hàng đợi có rỗng không."""
        return self._size == 0

    def size(self):
        """Trả về số phần tử hiện tại trong hàng đợi - O(1)."""
        return self._size

    def peek(self):
        """Xem phần tử đầu hàng đợi mà không lấy ra."""
        if self.is_empty():
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def enqueue(self, value):
        """Thêm phần tử vào cuối hàng đợi - O(1)."""
        new_node = Node(value)
        if self.is_empty():
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self._size += 1

    def dequeue(self):
        """Lấy và xoá phần tử ở đầu hàng đợi - O(1)."""
        if self.is_empty():
            raise IndexError("hàng đợi rỗng")
        val = self.head.value
        self.head = self.head.next
        self._size -= 1
        if self._size == 0:
            self.tail = None
        return val

    def roi_hang(self, value):
        """Xoá node đầu tiên có giá trị bằng value. Trả về True nếu xoá được, ngược lại False."""
        prev = None
        curr = self.head
        while curr is not None:
            if curr.value == value:
                if prev is None:
                    # Xoá ở đầu hàng đợi
                    self.head = curr.next
                    if self.head is None:
                        self.tail = None
                else:
                    # Xoá ở giữa hoặc cuối hàng đợi
                    prev.next = curr.next
                    if curr.next is None:
                        self.tail = prev
                self._size -= 1
                return True
            prev = curr
            curr = curr.next
        return False

    def to_list(self):
        """Chuyển các phần tử trong hàng đợi thành list Python."""
        res = []
        curr = self.head
        while curr is not None:
            res.append(curr.value)
            curr = curr.next
        return res


class LinkedStack:
    """Ngăn xếp cài đặt bằng danh sách liên kết đơn."""

    def __init__(self):
        self.head = None
        self._size = 0

    def is_empty(self):
        """Kiểm tra ngăn xếp có rỗng không."""
        return self._size == 0

    def size(self):
        """Trả về số phần tử hiện tại trong ngăn xếp - O(1)."""
        return self._size

    def push(self, value):
        """Đẩy phần tử vào đỉnh ngăn xếp - O(1)."""
        self.head = Node(value, self.head)
        self._size += 1

    def pop(self):
        """Lấy và xoá phần tử ở đỉnh ngăn xếp - O(1)."""
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        val = self.head.value
        self.head = self.head.next
        self._size -= 1
        return val

    def peek(self):
        """Xem phần tử ở đỉnh ngăn xếp mà không xoá - O(1)."""
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        return self.head.value

    def clear(self):
        """Xoá toàn bộ phần tử trong ngăn xếp - O(1)."""
        self.head = None
        self._size = 0
