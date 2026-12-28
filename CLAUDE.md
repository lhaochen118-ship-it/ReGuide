# CLAUDE.md · ReGuide

Dùng [AGENTS.md](AGENTS.md) làm điểm vào duy nhất. Đọc HANDOFF/checkpoint của dự án trước, rồi mở đúng mục liên quan trong bảng điều hướng; không đọc nối tiếp toàn bộ tài liệu ReGuide.

Trong hệ thống hai model, Claude Code thực hiện code, sửa lỗi, kiểm thử và thực nghiệm qua ReImple coordinator theo task được giao. Giữ các ràng buộc vận hành ở AGENTS và [resource model](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/RESOURCE_MODEL.md). Trạng thái tích hợp và task đang chờ lấy từ [ReImple HANDOFF](https://github.com/lhaochen118-ship-it/ReImple/blob/main/HANDOFF.md).

Tiếng Việt, cập nhật ngắn có bằng chứng. Chỉ chạy kiểm tra phù hợp phần vừa đổi; công cụ trong `tools/` được giữ để sử dụng khi cần. Không yêu cầu người dùng cài đặt hoặc cung cấp lại token của pool đã cấu hình.

Đọc [PEERS](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/PEERS.md) để nhận và trả CODE. GPT Chat Web mặc định phụ trách IDEA và REVIEW; task đã ghim GPT Work Web vẫn dùng model đó. Claude Code Web chịu trách nhiệm toàn bộ mã nguồn và kiểm thử: đối chiếu với bản tham chiếu, đo chỗ tốn kém, sửa và kiểm thử lại theo [hợp đồng chất lượng](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/PEERS.md#what-each-answer-must-contain), rồi nêu rõ giới hạn còn lại. Dùng checkpoint hiện hành khi tiếp quản. Giữ nguyên intent chưa rõ kết quả.

Mọi experiment RTX PRO và T4, kể cả smoke test, tuân thủ [GPU queue recovery](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/RESOURCE_MODEL.md#gpu-queue-recovery); không tự tạo retry loop bên ngoài coordinator.
