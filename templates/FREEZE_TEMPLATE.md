# FREEZE · <tên ý tưởng> · <ngày>

Viết và **commit trước khi xem bất kỳ kết quả nào** của lượt này. Không sửa file này sau khi có kết quả; thay đổi ghi vào mục "Thay đổi sau khi chốt" kèm lý do (khai báo công khai).

## Câu hỏi và quyết định phụ thuộc
- Câu hỏi có thể bị bác bỏ:
- Kết quả nào sẽ thay đổi quyết định nghiên cứu (tiếp tục / đổi thiết lập / dừng):

## Thiết lập đã khóa
- Mô hình (revision/hash), lớp/ma trận, dtype compute và lưu trữ:
- Dữ liệu calibration và đánh giá (nguồn + SHA-256, split, số chuỗi × độ dài, offset):
- Seed (calibration, rounding):
- Phương pháp mới và **mọi đối chứng** (baseline mặc định, baseline mạnh như hằng số tốt, đối chứng cùng ngân sách byte, ablation):
- Chỉ số chính (endpoint) và chỉ số phụ; đơn vị; cách ghép cặp; quy tắc hoà:
- Ngân sách: thời gian ước lượng mỗi lượt (`est_min`), tổng giờ, thiết bị (CPU/T4/…), tài khoản (không ghi tên):
- Các cấu hình **đã có số trong repo và sẽ không chạy lại**:

## Dự đoán (có khoảng số)
1. …  (ví dụ: "phương pháp X thắng baseline ở ≥ 8/12 cấu hình; trung vị gain 2–5 %")
2. …  (dự đoán phản chứng: "nếu Y xảy ra thì nguyên nhân là Z")

## Tiêu chí chấm
- PASS:
- PARTIAL:
- NOT YET:
- FAIL (chỉ khi rất tiêu cực sau khi soát code + thử ít nhất một thiết lập khác):
- Vô hiệu do lỗi kỹ thuật khi:

## Smoke test trước khi chạy
- [ ] Tham chiếu fp64 / mô hình tí hon khớp trong dung sai `abs(x-y) <= atol + rtol*abs(y)` (atol=…, rtol=…)
- [ ] Cờ CLI thu hẹp thí nghiệm được ghi vào output
- [ ] Hash đầu vào khớp

## Thay đổi sau khi chốt (nếu có)
- <ngày> · thay đổi · lý do · ảnh hưởng tới so sánh
