# Hàng đợi chạy đồng loạt + nhật ký quyết định · <hướng>

Lượt chạy tiếp theo chạy **tất cả** mục OPEN cùng lúc, không dừng hỏi (quy tắc #5). Mục đã có kết quả hợp lệ không chạy lại (quy tắc #6, #22).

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
