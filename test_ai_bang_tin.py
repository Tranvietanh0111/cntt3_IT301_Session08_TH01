"""Test do AI viết kèm ai_bang_tin.py. Chạy: python -m pytest -q test_ai_bang_tin.py"""
from ai_bang_tin import count_with_prefix, oldest, remove_all
from bang_tin import Node, NoticeBoard


def chain(ids):
    """Tạo bảng tin bằng cách nối node có sẵn (không cần post), gán head, tail, size."""
    board = NoticeBoard()
    for nid in reversed(ids):
        board.head = Node(nid, board.head)
        if board.tail is None:
            board.tail = board.head
    board.size = len(ids)
    return board


def test_remove_all_two_places():
    board = chain(["TB1", "KT2", "TB1", "TB3"])
    assert remove_all(board, "TB1") == 2
    assert board.to_text() == "KT2 -> TB3 -> None"
    assert board.size == 2


def test_remove_all_missing():
    board = chain(["TB1", "TB2"])
    assert remove_all(board, "TB9") == 0
    assert board.to_text() == "TB1 -> TB2 -> None"


def test_count_with_prefix():
    assert count_with_prefix(chain(["KT1", "TB2", "KT3"]), "KT") == 2
    assert count_with_prefix(chain([]), "KT") == 0


def test_oldest():
    assert oldest(chain(["TB3", "TB2", "TB1"])) == "TB1"


def check(board, ids):
    """Kiểm tra cả chuỗi, size và tail sau khi thao tác."""
    assert board.to_text() == " -> ".join(ids + ["None"])
    assert board.size == len(ids)
    if ids:
        assert board.tail.value == ids[-1]
        assert board.tail.next is None
    else:
        assert board.head is None
        assert board.tail is None


def test_em_remove_all_adjacent():
    board = chain(["KT2", "TB1", "TB1", "TB3"])
    assert remove_all(board, "TB1") == 2
    check(board, ["KT2", "TB3"])


def test_em_remove_all_at_tail():
    board = chain(["TB2", "TB3", "TB1"])
    assert remove_all(board, "TB1") == 1
    check(board, ["TB2", "TB3"])


def test_em_remove_all_every_node():
    board = chain(["TB1", "TB1", "TB1"])
    assert remove_all(board, "TB1") == 3
    check(board, [])


def test_em_remove_all_empty():
    board = chain([])
    assert remove_all(board, "TB1") == 0
    check(board, [])


def test_em_count_with_prefix_edges():
    assert count_with_prefix(chain(["KT1", "KT2"]), "KT") == 2
    assert count_with_prefix(chain(["TB1", "TB2"]), "KT") == 0


def test_em_oldest_empty():
    assert oldest(chain([])) is None