# Nhật ký giữ – sửa – loại bỏ (Phần C, Mức AI: AI-2)

Họ tên: Trần Việt Anh. Mã sinh viên: B24DTCN190

Quyết định: **giữ** (đúng ở mọi trường hợp biên, giữ nguyên), **sửa** (giữ cách làm của AI, thêm hoặc thay vài dòng), **loại bỏ** (bỏ cách làm của AI, viết lại).  
Bằng chứng: tên test `test_em_` em viết, kết quả của test đó với bản của AI (xanh hay đỏ, dòng thông báo của pytest) và với bản em đã sửa.

| Hàm | Trường hợp biên em thử | Test em viết | Kết quả với bản AI | Quyết định | Dòng gây lỗi và cách sửa | Kết quả sau khi sửa |
| --- | --- | --- | --- | --- | --- | --- |
| `remove_all` | Hai mã khớp liền nhau; khớp ở cuối; mọi node khớp; bảng rỗng | test\_em\_remove\_all\_adjacent, test\_em\_remove\_all\_at\_tail, test\_em\_remove\_all\_every\_node, test\_em\_remove\_all\_empty | adjacent đỏ: AssertionError: assert 1 == 2. at\_tail đỏ: AttributeError: 'NoneType' object has no attribute 'next'. Hai test còn lại xanh | sửa | prev = prev.next chạy cả sau khi xóa nên bỏ sót node kế tiếp, hoặc làm prev thành None; tail cũng không được cập nhật. Chỉ tiến prev khi không xóa (else); xóa node cuối thì gán board.tail = prev | 4 test xanh |
| `count_with_prefix` | Bảng rỗng , mọi mã đều khớp; không mã nào khớp | test\_em\_count\_with\_prefix\_edges | xanh | giữ | Không có lỗi trong các trường hợp đã thử | xanh |
| `oldest` | Bảng rỗng | test\_em\_oldest\_empty | Đỏ: AttributeError: 'NoneType' object has no attribute 'value' | sửa | return board.tail.value không xét tail là None. Thêm if board.tail is None: return None | xanh |

Kết quả cuối cùng của `python -m pytest -q test_ai_bang_tin.py`: 10 passed

Vì sao 4 test AI viết sẵn đều xanh mà module vẫn sai? Trả lời trong 1-2 câu:

Bốn test đó không thử hai mã khớp liền nhau, mã khớp ở cuối  và bảng rỗng. Test xanh chỉ cho biết code đúng với những đầu vào đã thử

Nếu em dùng AI trong phần này, ghi lại câu lệnh đã gửi và chỗ em không đồng ý với câu trả lời:

*   Câu lệnh:gửi đề bài và các tệp starter cho Claude, không kèm lời nhắn. Claude viết các test `test_em_`, bản sửa và nội dung bảng trên
*   Chỗ không đồng ý và bằng chứng:Bảng nhật ký nói remove\_all không cập nhật tail, nhưng với bản AI gốc, test\_em\_remove\_all\_at\_tail crash trước khi kịp kiểm tra tail