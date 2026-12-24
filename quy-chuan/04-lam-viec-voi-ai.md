# Làm việc với AI

## Chọn cách dùng
| Cách | Dùng khi | Người phải làm |
|---|---|---|
| Hỏi đáp | Cần hiểu khái niệm, lỗi, đoạn mã | Diễn đạt lại được bằng lời của mình |
| Câu lệnh có cấu trúc (chat) | Soạn tài liệu, rà soát, SQL | Đọc phần tự kiểm trước, rồi duyệt nội dung |
| Claude Code, chế độ Plan | Khảo sát mã, lập kế hoạch, đánh giá thay đổi | Duyệt kế hoạch |
| Claude Code, có sửa tệp | Hạng mục đã duyệt | Đọc diff, chạy thử, commit |

## Khung câu lệnh RTAIO-C
R Vai trò và giới hạn tự quyết · T Mục đích, ai dùng · A Việc làm, việc không làm, điểm dừng · I Chỉ căn cứ vào tệp nào, ưu tiên ra sao · O Tên tệp, cấu trúc, cột bảng · C Ràng buộc, người đọc · Tự kiểm: (a) thiếu, (b) mâu thuẫn, (c) chưa chắc chắn.

## Vòng lặp một lượt
1. Mở phiên mới cho mỗi tài liệu hoặc hạng mục. Đưa đúng các tệp ở [I], không đưa thừa.
2. Trả lời câu hỏi của AI. Không biết thì để TBD, không trả lời cho qua.
3. Đọc phần tự kiểm trước, nội dung sau.
4. Sửa bằng câu lệnh ngắn chỉ rõ mục nào, sai gì, đổi thành gì. Sửa 2 lần không đạt thì xem lại đầu vào.
5. Lưu, commit, ghi nhật ký.

## Kiểm chứng câu trả lời
| Loại nội dung | Cách kiểm chứng |
|---|---|
| Mã nguồn | Build, test, chạy tay, đọc diff |
| Số liệu | Tính lại bằng cách độc lập |
| Quy định, điều khoản | Mở văn bản gốc |
| Tính năng thư viện, lệnh | Tài liệu chính thức đúng phiên bản |
| Suy luận nguyên nhân | Yêu cầu phép thử có thể bác bỏ giả thuyết |

## Dấu hiệu phải dừng
- AI sửa tệp ngoài phạm vi, nới test để đạt, thêm thư viện không hỏi.
- Cùng một lỗi sửa đi sửa lại 3 lần.
- Bạn không giải thích được đoạn mã sắp chấp nhận.
- Phiên quá dài, AI quên quy tắc: ghi nhật ký, mở phiên mới.
