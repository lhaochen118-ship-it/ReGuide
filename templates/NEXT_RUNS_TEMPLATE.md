# Hàng đợi task ACTIVE và nhật ký quyết định · <hướng>

Trong phạm vi được phép tiếp tục, chạy các mục OPEN đã chọn đủ điều kiện theo dependency, ngân sách và ownership, không giới hạn số hướng. Nếu requests.json đã là hàng đợi chuẩn, dùng file này cho lịch sử/quyết định và liên kết thay vì tạo hàng đợi cạnh tranh (quy tắc #5, #49–51). Tiếp nối theo [ReImple AGENTS](https://github.com/lhaochen118-ship-it/ReImple/blob/main/AGENTS.md#mandatory-research-cycle-operator-directive-28-dec-2026), không đợi prompt thường lệ. Mục đã có kết quả hợp lệ không chạy lại (quy tắc #6, #22).

- Candidate ID / scheduling status: ACTIVE / BACKLOG / PAUSED / BLOCKED:
- Hướng trọng tâm hiện tại / owner / milestone / job còn chạy:
- Cursor kết quả đã REVIEW / mốc đọc batch tiếp theo do GPT chọn:
- Nếu BACKLOG: priority, lý do hoãn, điều kiện promote; không launch job.

## Bảng trạng thái (cập nhật mỗi batch; chi tiết bên dưới giữ làm lịch sử)
| Mục | Trạng thái (DONE / PARTIAL / OPEN / CLOSED) | Kết quả hoặc lý do |
|---|---|---|

## Mục hàng đợi (xếp theo giá trị kỳ vọng)
### A1. <tên>
- Giả thuyết:
- Vì sao đáng thử (quan sát nào dẫn tới):
- Quy trình chính xác (job spec/mailbox, source commit, cấu hình chỉ phần còn thiếu):
- Tiêu chí kill / success:
- Chi phí (phút × thiết bị), process/job ID và dependency cần coordinator cấp:
- Dự đoán (viết trước):

---

# Nhật ký quyết định

## D0 — <ngày> · <tiêu đề>
Quyết định, lý do, bằng chứng, ảnh hưởng.

## Dn — <ngày> · Tự audit / rà code trước batch
**Lỗi tìm được (theo thứ tự):**
1. <mô tả> → <cách sửa>. Ảnh hưởng tới kết quả cũ: <không / có, định lượng>.
**Chấm batch theo dự đoán đã chốt:** P1 … PASS/MISS (mild)/…

## Hàng đợi thí nghiệm hoãn vì kết nối
Sau tối đa 3 lần thử cùng sự cố, gắn DEFERRED_CONNECTIVITY cho job chưa submit; job đã submit nhưng chưa xác minh dùng UNKNOWN và đối chiếu trước khi retry. Chuẩn bị đủ FREEZE, code/config và lệnh chạy. Không tự gán kết quả. Khi phục hồi, gom job đủ điều kiện theo dependency và tài nguyên thực tế, chạy thành đợt phối hợp, không vượt giới hạn.

| Run ID | Trạng thái | FREEZE / code-config hash / data-model revision | Lệnh / device / budget | Dependency / priority | Tiêu chí kiểm / output path | Job ID đã submit nếu có |
|---|---|---|---|---|---|---|
| | | | | | | |
