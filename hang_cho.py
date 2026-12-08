"""Nghiệp vụ hàng chờ nhận hàng tại bưu cục Viettel Post."""

EMPTY_MESSAGE = "danh sách rỗng, không có phần tử để lấy"


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class WaitingLine:
    """Danh sách liên kết đơn có head, tail và số lượt đã cấp."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.issued = 0

    def to_text(self):
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def add_last(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            return
        self.tail.next = new_node
        self.tail = new_node

    def remove_first(self):
        if self.head is None:
            raise IndexError(EMPTY_MESSAGE)
        value = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        return value

    def count(self):
        total = 0
        current = self.head
        while current is not None:
            total += 1
            current = current.next
        return total

    def find(self, value):
        current = self.head
        index = 0
        while current is not None:
            if current.value == value:
                return index
            current = current.next
            index += 1
        return None

    def remove(self, value):
        previous = None
        current = self.head
        while current is not None:
            if current.value == value:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                if current is self.tail:
                    self.tail = previous
                if self.head is None:
                    self.tail = None
                return True
            previous = current
            current = current.next
        return False


def take_ticket(line):
    line.issued += 1
    ticket = f"VP{line.issued:03d}"
    line.add_last(ticket)
    return ticket


def make_line():
    line = WaitingLine()
    for _ in range(4):
        take_ticket(line)
    return line


def normalize(text):
    ticket = str(text).strip().upper()
    if len(ticket) != 5 or not ticket.startswith("VP") or not ticket[2:].isdigit():
        raise ValueError("Số thứ tự phải có dạng VP và 3 chữ số")
    return ticket


def call_next(line):
    return line.remove_first()


def position(line, text):
    ticket = normalize(text)
    index = line.find(ticket)
    if index is None:
        raise ValueError(f"Không có số {ticket} trong hàng chờ")
    return index + 1


def leave(line, text):
    ticket = normalize(text)
    if not line.remove(ticket):
        raise ValueError(f"Không có số {ticket} trong hàng chờ")
    return ticket
