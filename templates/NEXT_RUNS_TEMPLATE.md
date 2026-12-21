# Hàng đợi chạy đồng loạt + nhật ký quyết định · <hướng>

Lượt chạy tiếp theo tự chạy các mục OPEN đủ điều kiện **chỉ thuộc tối đa 3 hướng ACTIVE đã chọn**, theo dependency và ngân sách; không launch BACKLOG, không dừng hỏi (quy tắc #49–51, ưu tiên hơn #5 cũ). Mục đã có kết quả hợp lệ không chạy lại (quy tắc #6, #22).

- Candidate ID / scheduling status: ACTIVE / BACKLOG / PAUSED / BLOCKED:
- Active IDs của portfolio (tối đa 3) / slot / owner / milestone:
- Nếu BACKLOG: priority, lý do hoãn, điều kiện promote; không launch job.

## Bảng trạng thái (cập nhật mỗi batch; chi tiết bên dưới giữ làm lịch sử)
| Mục | Trạng thái (DONE / PARTIAL / OPEN / CLOSED) | Kết quả hoặc lý do |
|---|---|---|

## Mục hàng đợi (xếp theo giá trị kỳ vọng)
### A1. <tên>
- Giả thuyết:
- Vì sao đáng thử (quan sát nào dẫn tới):
- Quy trình chính xác (lệnh, job trong generator, cấu hình chỉ phần còn thiếu):
- Tiêu chí kill / success:
- Chi phí (phút × thiết bị) và tài khoản/kernel dự kiến:
- Dự đoán (viết trước):

---

# Nhật ký quyết định

## D0 — <ngày> · <tiêu đề>
Quyết định, lý do, bằng chứng, ảnh hưởng.

## Dn — <ngày> · Tự audit / rà code trước batch
**Lỗi tìm được (theo thứ tự):**
1. <mô tả> → <cách sửa>. Ảnh hưởng tới kết quả cũ: <không / có, định lượng>.
**Chấm batch theo dự đoán đã chốt:** P1 … PASS/MISS (mild)/…
