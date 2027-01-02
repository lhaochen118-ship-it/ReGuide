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
- Quy mô bằng chứng cần thiết theo [§5](https://github.com/lhaochen118-ship-it/ReGuide/blob/main/docs/autonomous-research-agent.md#5-evidence-architecture--strongest-criticism-first), level E0–E3 dự kiến, lý do chọn CPU local/remote/GPU, output gốc cần giữ và route phù hợp trước OPEN; ngân sách (`est_min`, tổng giờ, device) và process/job dự kiến:
- Các cấu hình **đã có số trong repo và sẽ không chạy lại**:

## So với bài gốc (chỉ thị D6–D10, `docs/research-directive.md`)
| Chỉ số | Số bài gốc khai báo (bảng/trang) | Giao thức của bài gốc (mô hình, bit, calib, tập đánh giá, ngữ cảnh) | Nguồn số so sánh: reported / reproduced from description / ours | Mục tiêu ngang/vượt |
|---|---|---|---|---|
- Chỉ số nào cần ngang/vượt số reported để qua mốc sàng lọc kỹ thuật (không tự đủ thành paper):
- Số nào bài gốc không cung cấp nên phải reproduce theo mô tả (ghi đoạn mô tả đã dùng):
- Benchmark đã có số (của bài gốc hay repo) và **sẽ không chạy lại**:

## Lập luận toán (chỉ thị D11–D13)
- Định lý / mệnh đề dự kiến, giả thiết, vì sao giải thích được kết quả trước khi chạy:

## Tài nguyên (`docs/resource-allocation.md`)
- Nơi chạy (CPU local / Kaggle CPU / T4 ×2 / RTX PRO 6000) và ước lượng `T = t_queue + t_load + t_run`; với shared compute, khai báo output gốc hỗ trợ claim thiết bị theo [WORKERS](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/WORKERS.md#requested-versus-actual-compute):
- T4 ×2: data parallel hay model parallel, bộ nhớ đỉnh dự kiến mỗi GPU; batch size:
- Số job, process/request IDs và canonical receipts/reservations theo ReImple RESOURCE_MODEL hiện hành (không yêu cầu worker tạo lease ID):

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

## Khóa quyết định và kiểm thống kê trước dữ liệu
- Claim ID, hướng tốt của metric (higher/lower), smallest meaningful effect, margin non-inferiority/equivalence nếu áp dụng:
- Phân biệt exploratory / confirmatory; split/holdout chưa dùng; đơn vị độc lập và phương pháp paired/uncertainty/multiple testing phù hợp:
- Giao thức tuning đối chứng, ngân sách công bằng, cách ghi endpoint âm và lỗi kỹ thuật:
- Giả thuyết đối nghịch và kết quả phân biệt; điều kiện dừng/pivot; id biến thể nếu mở test mới:
- Mục tiêu ngang/vượt chỉ số là milestone kỹ thuật, không phải bằng chứng đủ để submit A*. Giữ mọi kết quả và freeze gốc; dùng [master prompt](https://github.com/lhaochen118-ship-it/ReGuide/blob/main/docs/autonomous-research-agent.md).
