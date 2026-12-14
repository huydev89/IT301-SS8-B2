from sap_xep import EditablePlaylist


def make():
    p = EditablePlaylist()
    for c, t in [("ZM001", "Bình minh trên phố"), ("ZM002", "Mưa đêm"), ("ZM003", "Đường về nhà")]:
        p.add_song(c, t)
    return p


def codes(p):
    res, cur = [], p.head
    while cur is not None:
        res.append(cur.value[:5])
        cur = cur.next
    assert len(res) == p.size
    if res:
        assert p.tail.value[:5] == res[-1] and p.tail.next is None
    else:
        assert p.tail is None
    return res


def test_them():
    p = EditablePlaylist()
    assert p.to_lines() == ["Danh sách phát đang trống."]
    assert p.add_song("  zm001 ", " Bình minh trên phố ") == "Đã thêm: ZM001 - Bình minh trên phố"
    assert p.add_song("ZM001", "Bình minh trên phố") == "Bài ZM001 đã có trong danh sách phát."
    assert p.add_song("ZM002", "Mưa đêm") == "Đã thêm: ZM002 - Mưa đêm"
    assert p.to_lines() == ["1. ZM001 - Bình minh trên phố", "2. ZM002 - Mưa đêm"]
    assert codes(p) == ["ZM001", "ZM002"]


def test_chen():
    p = make()
    assert p.insert_after(" zm001 ", " zm004", "Phố cũ ") == "Đã chèn: ZM004 - Phố cũ (sau ZM001)"
    assert codes(p) == ["ZM001", "ZM004", "ZM002", "ZM003"]


def test_trung():
    p = make()
    assert p.insert_after("ZM001", "zm003", "Đường về nhà") == "Bài ZM003 đã có trong danh sách phát."
    assert p.insert_after("ZM999", "ZM003", "Đường về nhà") == "Bài ZM003 đã có trong danh sách phát."
    assert codes(p) == ["ZM001", "ZM002", "ZM003"]


def test_moc_rong():
    p = make()
    assert p.insert_after("ZM999", "ZM004", "Phố cũ") == "Không tìm thấy bài ZM999 để chèn sau."
    assert codes(p) == ["ZM001", "ZM002", "ZM003"]
    assert EditablePlaylist().insert_after("ZM001", "ZM004", "Phố cũ") == "Không tìm thấy bài ZM001 để chèn sau."


def test_chen_cuoi():
    p = make()
    assert p.insert_after("ZM003", "ZM004", "Phố cũ") == "Đã chèn: ZM004 - Phố cũ (sau ZM003)"
    assert p.tail.value == "ZM004 - Phố cũ"
    p.add_song("ZM005", "Gió qua thềm")
    assert codes(p) == ["ZM001", "ZM002", "ZM003", "ZM004", "ZM005"]


def test_len_dau():
    p = make()
    assert p.move_to_top("zm002") == "Đã đưa lên đầu: ZM002 - Mưa đêm"
    assert codes(p) == ["ZM002", "ZM001", "ZM003"]


def test_cuoi_len_dau():
    p = make()
    assert p.move_to_top("ZM003") == "Đã đưa lên đầu: ZM003 - Đường về nhà"
    assert p.tail.value == "ZM002 - Mưa đêm"
    p.add_song("ZM004", "Phố cũ")
    assert codes(p) == ["ZM003", "ZM001", "ZM002", "ZM004"]


def test_bien_len_dau():
    p = make()
    assert p.move_to_top("ZM001") == "Bài ZM001 đã ở đầu danh sách phát."
    assert p.move_to_top("ZM999") == "Không tìm thấy bài ZM999 trong danh sách phát."
    assert EditablePlaylist().move_to_top("ZM001") == "Không tìm thấy bài ZM001 trong danh sách phát."
    one = EditablePlaylist()
    one.add_song("ZM001", "Bình minh trên phố")
    assert one.move_to_top("ZM001") == "Bài ZM001 đã ở đầu danh sách phát." and codes(one) == ["ZM001"]
