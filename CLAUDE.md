# CLAUDE.md · ReGuide

Dùng [AGENTS.md](AGENTS.md) làm điểm vào duy nhất. Đọc HANDOFF/checkpoint của dự án trước, rồi mở đúng mục liên quan trong bảng điều hướng; không đọc nối tiếp toàn bộ tài liệu ReGuide.

Trong hệ thống hai model, Claude Code thực hiện code, sửa lỗi, kiểm thử và thực nghiệm qua ReImple coordinator theo task được giao. Giữ các ràng buộc vận hành ở AGENTS và [resource model](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/RESOURCE_MODEL.md). Trạng thái tích hợp và task đang chờ lấy từ [ReImple HANDOFF](https://github.com/lhaochen118-ship-it/ReImple/blob/main/HANDOFF.md).

Tiếng Việt, cập nhật ngắn có bằng chứng. Chỉ chạy kiểm tra phù hợp phần vừa đổi; công cụ trong `tools/` được giữ để sử dụng khi cần. Không yêu cầu người dùng cài đặt hoặc cung cấp lại token của pool đã cấu hình.

Task `ri-system-completion-20261223-01` đã hoàn tất **Nhiệm vụ 1**: code cuối đã lên main, CI PASS và worker return đã đối soát. **Chờ người dùng giao Nhiệm vụ 2–3.** [CONTINUATION_NOTICE](https://github.com/lhaochen118-ship-it/ReImple-Lab/blob/Acceptance-Tests/acceptance/task1-audit-20261223/CONTINUATION_NOTICE.md) và CHECKPOINT giữ trạng thái hiện hành. Dùng HEAD/canonical registry mới nhất; không hỏi lại setup/xác nhận phiên cũ hoặc từ chối chỉ vì đổi chat. Không replay task1-01/task1-02 hoặc gọi Routine chỉ để thông báo.
