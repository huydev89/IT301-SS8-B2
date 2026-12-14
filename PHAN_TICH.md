PHÂN TÍCH VÀ THIẾT KẾ

1. Input / Output
- add_song(code, title): vào str, str -> bỏ khoảng trắng, in hoa mã, thêm cuối; trùng mã -> báo đã có.
- insert_after(after_code, code, title): vào 3 str -> kiểm tra trùng mã trước, tìm bài mốc sau, chèn sau mốc (dời tail nếu mốc là tail); trùng mã/không thấy mốc -> báo lỗi.
- move_to_top(code): vào str -> gỡ node trùng mã đưa lên head (không tạo node mới); đang ở đầu -> báo đã ở đầu; không thấy/rỗng -> báo không tìm thấy.
- to_lines(): trả list dòng đánh số từ 1; rỗng -> ["Danh sách phát đang trống."].

2. Giải pháp
- insert_after: phải gán node.next = anchor.next trước rồi mới gán anchor.next = node. Nếu gán ngược lại thì anchor.next bị ghi đè mất dấu phần sau, khi gán node.next = anchor.next sẽ khiến node tự trỏ chính nó và rơi mất các bài phía sau.
- move_to_top: khi duyệt giữ cur và prev.
  + Bài ở giữa (A -> B -> C, đưa B lên đầu): prev.next (A.next) = C; B.next = A; head = B (B -> A -> C -> None).
  + Bài ở cuối (A -> B -> C, đưa C lên đầu): prev.next (B.next) = None; tail = B; C.next = A; head = C (C -> A -> B -> None).

3. Mã giả
insert_after: kiểm tra trùng code -> tìm anchor theo after_code -> node.next = anchor.next; anchor.next = node -> nếu anchor == tail thì tail = node -> size += 1.
move_to_top: duyệt cur, prev -> thấy code: nếu cur == head thì báo đã ở đầu; ngược lại prev.next = cur.next, nếu cur == tail thì tail = prev, cur.next = head, head = cur.

4. Big-O (n là số bài)
- add_song, insert_after, move_to_top, to_lines: đều là O(n).
- Trong move_to_top: phần tìm node tốn O(n), phần gỡ và nối lên đầu tốn O(1). So với list Python (dời phần tử tốn O(n) khi chèn giữa hoặc đưa lên đầu), danh sách liên kết không phải dịch phần tử trong phần gỡ/nối.
