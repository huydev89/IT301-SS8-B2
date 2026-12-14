class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class EditablePlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def _find_node(self, code):
        cur = self.head
        while cur is not None:
            if cur.value.split(" - ")[0] == code:
                return cur
            cur = cur.next
        return None

    def add_song(self, code, title):
        code = code.strip().upper()
        title = title.strip()
        if self._find_node(code) is not None:
            return f"Bài {code} đã có trong danh sách phát."
        song = f"{code} - {title}"
        node = Node(song)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1
        return f"Đã thêm: {song}"

    def insert_after(self, after_code, code, title):
        after_code = after_code.strip().upper()
        code = code.strip().upper()
        title = title.strip()
        if self._find_node(code) is not None:
            return f"Bài {code} đã có trong danh sách phát."
        anchor = self._find_node(after_code)
        if anchor is None:
            return f"Không tìm thấy bài {after_code} để chèn sau."
        song = f"{code} - {title}"
        node = Node(song)
        node.next = anchor.next
        anchor.next = node
        if anchor is self.tail:
            self.tail = node
        self.size += 1
        return f"Đã chèn: {song} (sau {after_code})"

    def move_to_top(self, code):
        code = code.strip().upper()
        prev = None
        cur = self.head
        while cur is not None:
            if cur.value.split(" - ")[0] == code:
                if cur is self.head:
                    return f"Bài {code} đã ở đầu danh sách phát."
                prev.next = cur.next
                if cur is self.tail:
                    self.tail = prev
                cur.next = self.head
                self.head = cur
                return f"Đã đưa lên đầu: {cur.value}"
            prev = cur
            cur = cur.next
        return f"Không tìm thấy bài {code} trong danh sách phát."

    def to_lines(self):
        if self.head is None:
            return ["Danh sách phát đang trống."]
        lines = []
        cur = self.head
        i = 1
        while cur is not None:
            lines.append(f"{i}. {cur.value}")
            cur = cur.next
            i += 1
        return lines


if __name__ == "__main__":
    playlist = EditablePlaylist()
    print(playlist.add_song("ZM001", "Bình minh trên phố"))
    print(playlist.add_song("  zm002 ", " Mưa đêm "))
    print(playlist.add_song("ZM003", "Đường về nhà"))
    print(playlist.insert_after("zm001", "ZM004", "Phố cũ"))
    print(playlist.insert_after("ZM999", "ZM005", "Gió qua thềm"))
    print(playlist.insert_after("ZM002", "zm004", "Phố cũ"))
    print(playlist.insert_after("ZM003", "ZM005", "Gió qua thềm"))
    print(playlist.add_song("ZM006", "Ngày nắng"))
    for line in playlist.to_lines():
        print(line)
    print(playlist.move_to_top("ZM001"))
    print(playlist.move_to_top("ZM999"))
    print(playlist.move_to_top("zm006"))
    print(playlist.add_song("ZM007", "Đêm thành phố"))
    for line in playlist.to_lines():
        print(line)
    print("Số bài:", playlist.size, "| bài cuối:", playlist.tail.value)
