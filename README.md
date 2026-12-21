# Research-Experience

Kho kinh nghiệm dùng chung để làm (và làm tiếp) các đề tài nghiên cứu **Quantization / Efficient AI** đạt chuẩn hội nghị hạng A*. Chắt lọc từ dự án QuantizeMath (4 nhánh nghiên cứu: GPTQ calibration, minimax rotation, CASS‑Q, giới hạn phép quay) và từ dự án Qualcomm-Quantization, đã qua 3 lượt kiểm toán cơ học (tài liệu, commit, comment trong code, log chạy, đối chiếu số liệu).

Phiên Claude mới: đọc [CLAUDE.md](CLAUDE.md) trước. Bắt đầu dự án mới: [docs/new-project-bootstrap.md](docs/new-project-bootstrap.md).

## Tài liệu (`docs/`)

| File | Nội dung |
|---|---|
| [working-rules.md](docs/working-rules.md) | 30 quy tắc làm việc bắt buộc (giao tiếp, tự chủ, bảo mật, chấm kết quả, kiểm chứng, tối ưu thời gian, sổ tay ý tưởng, trung thực) |
| [research-playbook.md](docs/research-playbook.md) | Chọn đề tài, rà prior art, công cụ tra cứu, đi theo cổng, pre-registration, đối chứng, thống kê, hậu kiểm/holdout, báo cáo đợt, chứng minh và phản biện, tự đánh giá kiểu reviewer, viết bài |
| [management-and-coordination.md](docs/management-and-coordination.md) | Sổ tay `ideas/`, HANDOFF, decision log, hàng đợi, chia việc theo nhánh/tài khoản/subagent, báo cáo, kiểm toán đầy đủ cơ học, quy ước Git |
| [optimization-and-quantization-engineering.md](docs/optimization-and-quantization-engineering.md) | GPTQ/damping/CV/Stein, fp16 overflow, đếm byte, chứng chỉ sai số, bộ nhớ, luồng, cache, kernel Triton/CUDA Graph, đo kernel CPU, lỗi số/solver, tái lập, checklist rà code |
| [kaggle-compute-guide.md](docs/kaggle-compute-guide.md) | Token và tài khoản, lệnh CLI, generator kernel, môi trường T4/CPU, hàng đợi 10 phút, ngân sách giờ, khôi phục, lỗi GPU và cảnh báo vô hại, phân bổ tài nguyên, CPU local |
| [lessons-learned.md](docs/lessons-learned.md) | Lỗi quy trình và cách sửa, điều hiệu quả, bài học khoa học về quantization, câu hỏi mở |
| [new-project-bootstrap.md](docs/new-project-bootstrap.md) | Các bước dựng một repo nghiên cứu mới từ kho này; các dự án đã dùng |
| [quantizemath-source-map.md](docs/quantizemath-source-map.md) | Nhánh, commit, file nguồn trong QuantizeMath và bảng ánh xạ; nhật ký kiểm toán |

## Mẫu và công cụ (chép sang dự án mới)
- `templates/` — [IDEA](templates/IDEA_TEMPLATE.md), [FREEZE](templates/FREEZE_TEMPLATE.md), [HANDOFF](templates/HANDOFF_TEMPLATE.md), [NEXT_RUNS + decision log](templates/NEXT_RUNS_TEMPLATE.md).
- `tools/kaggle/` — `make_kernels.py` (sinh kernel: script+JOB hoặc tarball+lệnh song song), `jobs_example.py`, `smoke_test.py` (thăm dò môi trường), `watch.sh` (quy tắc hàng đợi 10 phút), `wait_done.sh`, `progress.sh` (thanh % một dòng).
- `tools/audit/` — `secret_scan.sh` (quét token/tên tài khoản trước commit), `verify_claims_template.py` (đối chiếu mọi số trong tài liệu với dữ liệu thô).
- `tools/ideas_check.py` — kiểm cấu trúc sổ tay ý tưởng và link nội bộ.
- `ideas/` — mẫu sổ tay ý tưởng (để trống trong repo này).
