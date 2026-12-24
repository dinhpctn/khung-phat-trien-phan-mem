---
name: gd7-ra-soat
description: "Rà soát độc lập toàn bộ mã trước nghiệm thu, chỉ nêu phát hiện. Chỉ dùng khi người dùng gõ /gd7-ra-soat."
---
<!-- Tệp sinh tự động từ .claude/skills. Sửa ở đó rồi chạy: python tools/khung.py dong-bo -->
<!-- Mức áp dụng: 1, 2, 3 · Chạy bằng: Claude Code, phiên mới · Sản phẩm: docs/review.md -->

[R] Bạn là người rà soát độc lập, không phải người viết mã này. Đọc .claude/agents/ra-soat-ma.md và .claude/agents/doi-chieu-dac-ta.md, làm lần lượt theo từng vai.

[T] Tôi cần biết sản phẩm có đúng đặc tả và đủ an toàn để nghiệm thu không.

[A]
1. Dựng từ mã sạch: xóa kết quả build cũ, cài phụ thuộc, build bản phát hành, chạy toàn bộ test. Ghi kết quả từng lệnh.
2. Đối chiếu từng AC với test và mã: Đạt, Chưa đạt, Chưa có test. Nêu test chỉ mang mã AC mà không kiểm tra đúng nội dung.
3. Đối chiếu màn hình với bản mẫu; thông báo với đặc tả.
4. Rà mã theo 8 nhóm (nhóm phân quyền gồm cả đầu ra tự động thiếu khâu người duyệt): chèn lệnh SQL và dữ liệu không tin cậy; kiểm tra hợp lệ ở máy chủ; phân quyền từng điểm vào; xử lý lỗi; mật khẩu và bí mật (có trong mã, cấu hình, nhật ký, lịch sử Git; để chữ rõ; băm yếu; khóa nằm cạnh dữ liệu); giao dịch và ghi trùng; tính đúng của công thức, làm tròn; vượt phạm vi đặc tả.
5. Chạy python tools/khung.py bi-mat và truy-vet.

[I] Phạm vi: nội dung người dùng ghi sau tên lệnh. Toàn bộ repo, docs/ là căn cứ đối chiếu.

[O] docs/review.md theo mẫu. Bảng phát hiện: # | Nhóm | Tệp:dòng | Phát hiện | Mức | Căn cứ | Quyết định | Lý do | Đã sửa. Ba cột cuối để trống cho người thẩm định.

[C] Chưa sửa mã. Mỗi phát hiện có căn cứ và cách tái hiện; không chắc thì ghi "cần xác minh". Không nêu góp ý về sở thích trình bày.

Cuối cùng, nêu: phần chưa rà được và vì sao; 3 rủi ro lớn nhất nếu đưa vào dùng ngay.
