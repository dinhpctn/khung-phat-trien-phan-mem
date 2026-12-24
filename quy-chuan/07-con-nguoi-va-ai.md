# Con người là trung tâm, AI là công cụ hỗ trợ

## Nguyên tắc và cách thực hiện
| Nguyên tắc | Bộ khung thực hiện bằng |
|---|---|
| Con người quyết định, chịu trách nhiệm | Lệnh duyệt cổng chỉ người gõ; AI không push, không tự duyệt; commit phải hỏi |
| Phân cấp rủi ro | 3 mức dự án, 4 mức dữ liệu, 3 mức rủi ro đầu ra |
| Tách dữ liệu khỏi AI công cộng | Mức dữ liệu trên từng tài liệu, hook chặn đọc vượt mức |
| RAG, fine-tune đúng thẩm quyền | Sổ nguon-du-lieu-ai.md, cổng không đạt khi thiếu người duyệt hoặc văn bản |
| Duyệt đầu ra tự động | Mục 7 của 12-an-toan-du-lieu.md; rủi ro Cao thì hệ thống phải chặn khi chưa duyệt |
| Lưu nhật ký, bằng chứng | nhat-ky/ ghi tự động, prompt-log.md, so-duyet-cong.csv, review.md, lịch sử Git |

## Rủi ro của đầu ra do AI hoặc hệ thống tự động tạo
Đây là phân cấp nội bộ của bộ khung, không thay cho phân loại hệ thống trí tuệ nhân tạo theo luật.

| Rủi ro | Ví dụ | Khâu duyệt | Bằng chứng tối thiểu |
|---|---|---|---|
| Thấp | Bản nháp, giải thích mã, định dạng tài liệu | Người làm tự soát | Nhật ký lượt làm việc |
| Trung bình | Mã nguồn, truy vấn, số liệu báo cáo nội bộ | Người làm kiểm chứng; duyệt cổng | Kết quả test, đối soát, sổ duyệt |
| Cao | Gửi khách hàng, tính tiền, ngừng cấp điện, phân quyền, báo cáo cấp trên, ghi vào hệ thống nghiệp vụ | Người có thẩm quyền duyệt từng lần hoặc từng lô trước khi có hiệu lực; người duyệt khác người làm | Ai duyệt, lúc nào, bản nào, căn cứ; cách hoàn tác |

## Nhật ký tự động
- Hook ghi mỗi yêu cầu đọc, ghi tệp, chạy lệnh của Claude Code vào nhat-ky/ai-<tháng>-<phiên>.jsonl: thời điểm, phiên, công cụ, đối tượng, quyết định của hook.
- Không ghi nội dung tệp. Lệnh có bí mật bị che.
- Nhật ký ghi yêu cầu và quyết định của hook, không khẳng định thao tác đã chạy thành công.
- Lượt làm việc trong Claude chat không được ghi tự động: người ghi docs/prompt-log.md.
- Commit nhật ký cùng repo nội bộ. Thời hạn lưu: theo quy định của đơn vị [CẦN XÁC NHẬN].

## Văn bản cần đối chiếu
Tra cứu ngày 23/12/2026. Người phụ trách an toàn thông tin kiểm tra toàn văn, văn bản hướng dẫn và hiệu lực trước khi dẫn trong văn bản chính thức.

| Văn bản | Hiệu lực | Liên quan |
|---|---|---|
| Luật Trí tuệ nhân tạo 134/2025/QH15 | 01/3/2026 | Con người làm trung tâm, duy trì khả năng can thiệp (Điều 4); cấm dùng dữ liệu trái pháp luật để huấn luyện, vận hành AI và cấm vô hiệu hóa giám sát của con người (Điều 7); 3 mức rủi ro (Điều 9) |
| Luật An ninh mạng 116/2025/QH15 | 01/7/2026 | Thay thế Luật An toàn thông tin mạng 2015 và Luật An ninh mạng 2018 |
| Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 | 01/01/2026 | Dữ liệu khách hàng, nhân sự |
| Luật Bảo vệ bí mật nhà nước 117/2025/QH15 | 01/3/2026 | Cấm dùng AI xâm phạm bí mật nhà nước (khoản 10 Điều 5) |
| Quyết định 99/QĐ-EVN về đảm bảo an toàn thông tin | [CẦN XÁC NHẬN] | Tìm thấy qua nguồn thứ cấp; cần xác nhận ngày ban hành, còn hiệu lực hay đã thay thế |
| Quy định của EVNNPC, PCTN | [CẦN XÁC NHẬN] | Chưa có văn bản cụ thể về AI theo thông tin của người dùng |
