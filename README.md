# Research-Experience

Kho kinh nghiệm dùng chung để làm (và làm tiếp) các đề tài nghiên cứu **Quantization / Efficient AI** đạt chuẩn hội nghị hạng A*. Chắt lọc từ dự án QuantizeMath (4 nhánh nghiên cứu: GPTQ calibration, minimax rotation, CASS‑Q, giới hạn phép quay) và từ dự án Qualcomm-Quantization, đã qua 3 lượt kiểm toán cơ học (tài liệu, commit, comment trong code, log chạy, đối chiếu số liệu).

Phiên Claude mới: đọc [CLAUDE.md](CLAUDE.md) trước. Bắt đầu dự án mới: [docs/new-project-bootstrap.md](docs/new-project-bootstrap.md).

## Master prompt v2.3 · Autonomous Mathematical AI Research Agent
- [Master prompt](docs/autonomous-research-agent.md): phát triển danh mục ≥20 bài A* độc lập, math-first, prior-art tribunal, proof audit, claim-evidence, compute-efficient execution, red-team và cổng G0–G6. Mục tiêu 70–90% accept là khát vọng; không giả định hay bảo đảm.
- [AGENTS.md](AGENTS.md): entry point đa agent; [portfolio template](templates/PORTFOLIO_TEMPLATE.md) và [review template](templates/REVIEW_TEMPLATE.md) cho dự án nghiên cứu.

## Thứ tự thực thi (đọc theo lớp, không đọc rời rạc)

| Lớp | Mục đích | Tài liệu chuẩn |
|---|---|---|
| 0 | Khởi động, phân cấp chỉ thị, đồng bộ bài học | [Bản đồ thực thi](docs/execution-map.md) · [AGENTS](AGENTS.md) · [CLAUDE](CLAUDE.md) |
| 1 | Mục tiêu, chiến lược, quy tắc | [Master prompt v2.3](docs/autonomous-research-agent.md) · [working rules](docs/working-rules.md) · [directive](docs/research-directive.md) |
| 2 | Khám phá, chọn 2–3 hướng, lý thuyết, bằng chứng | [Research playbook](docs/research-playbook.md) · [idea index](ideas/README.md) · [portfolio](templates/PORTFOLIO_TEMPLATE.md) |
| 3 | Điều phối, tối ưu code, CPU/GPU, Kaggle | [Coordination](docs/management-and-coordination.md) · [Engineering](docs/optimization-and-quantization-engineering.md) · [Resources](docs/resource-allocation.md) · [Kaggle](docs/kaggle-compute-guide.md) |
| 4 | Học từ lỗi, findings, checkpoint, phòng tái diễn và bàn giao | [Research memory](docs/research-memory-protocol.md) · [Error-learning protocol](docs/error-learning-protocol.md) · [Incident index](lessons/README.md) · [Lessons learned](docs/lessons-learned.md) · [Handoff](templates/HANDOFF_TEMPLATE.md) |
| 5 | Review, hoàn thiện và kiểm toán trước nộp | [Review template](templates/REVIEW_TEMPLATE.md) · [Master prompt](docs/autonomous-research-agent.md) §7–9 |

**Mục tiêu toàn repo: viết ra ít nhất 20 bài báo A* và hướng tới khả năng accept NeurIPS 70–90%.** Phát triển qua nhiều đợt, mỗi đợt chỉ 2–3 hướng ACTIVE. Đánh giá khả năng accept theo bằng chứng, không tự gán xác suất.

## Tài liệu (`docs/`)

| File | Nội dung |
|---|---|
| [working-rules.md](docs/working-rules.md) | 59 quy tắc làm việc bắt buộc (giao tiếp, tự chủ, bảo mật, chấm kết quả, kiểm chứng, tối ưu thời gian, sổ tay ý tưởng, trung thực; #31–#40 là chỉ thị 21/12/2026) |
| [research-directive.md](docs/research-directive.md) | **Chỉ thị nghiên cứu chung** của người dùng (21/12/2026): nguyên văn, tách thành 31 quy định D1–D31, cách áp dụng, thay đổi so với quy tắc cũ |
| [resource-allocation.md](docs/resource-allocation.md) | Quy trình phân bổ: thứ tự CPU local → Kaggle CPU → GPU; 3 CPU Commit sessions + 1 GPU Commit session tối đa mỗi tài khoản; chọn RTX PRO 6000 hay T4 ×2 (data/model parallel); cách dùng và metadata RTX theo grant cuộc thi; sổ theo dõi tài khoản; xếp job; tiến độ; nhiều phiên Claude cùng lúc |
| [research-playbook.md](docs/research-playbook.md) | Chọn đề tài, rà prior art, công cụ tra cứu, đi theo cổng, pre-registration, đối chứng, thống kê, hậu kiểm/holdout, báo cáo đợt, chứng minh và phản biện, tự đánh giá kiểu reviewer, viết bài |
| [management-and-coordination.md](docs/management-and-coordination.md) | Sổ tay `ideas/`, HANDOFF, decision log, hàng đợi, chia việc theo nhánh/tài khoản/subagent, báo cáo, kiểm toán đầy đủ cơ học, quy ước Git |
| [optimization-and-quantization-engineering.md](docs/optimization-and-quantization-engineering.md) | GPTQ/damping/CV/Stein, fp16 overflow, đếm byte, chứng chỉ sai số, bộ nhớ, luồng, cache, kernel Triton/CUDA Graph, đo kernel CPU, lỗi số/solver, tái lập, checklist rà code |
| [kaggle-compute-guide.md](docs/kaggle-compute-guide.md) | Token và tài khoản, lệnh CLI, generator kernel, môi trường T4/CPU, hàng đợi, ngân sách giờ, khôi phục, lỗi GPU và cảnh báo vô hại, phân bổ tài nguyên, CPU local |
| [lessons-learned.md](docs/lessons-learned.md) | Lỗi quy trình và cách sửa, điều hiệu quả, bài học khoa học về quantization, câu hỏi mở |
| [new-project-bootstrap.md](docs/new-project-bootstrap.md) | Các bước dựng một repo nghiên cứu mới từ kho này; các dự án đã dùng |
| [quantizemath-source-map.md](docs/quantizemath-source-map.md) | Nhánh, commit, file nguồn trong QuantizeMath và bảng ánh xạ; nhật ký kiểm toán |

## Mẫu và công cụ (chép sang dự án mới)
- `templates/` — [IDEA](templates/IDEA_TEMPLATE.md), [FREEZE](templates/FREEZE_TEMPLATE.md), [HANDOFF](templates/HANDOFF_TEMPLATE.md), [NEXT_RUNS + decision log](templates/NEXT_RUNS_TEMPLATE.md).
- `tools/kaggle/` — `make_kernels.py` (sinh kernel: script+JOB hoặc tarball+lệnh song song), `jobs_example.py`, `smoke_test.py` (thăm dò môi trường), `queue_guard.sh` (tự huỷ / đẩy lại / chuyển tài khoản: RTX 30 phút, T4 15 phút, CPU 10 phút, 3 lần mỗi tài khoản), `ledger.py` (sổ tài khoản ngoài repo: số phiên, giờ GPU/tuần, chọn tài khoản), `watch.sh` (theo dõi một kernel), `wait_done.sh`, `progress.sh` (thanh % một dòng).
- `tools/audit/` — `secret_scan.sh` (quét token/tên tài khoản trước commit), `verify_claims_template.py` (đối chiếu mọi số trong tài liệu với dữ liệu thô).
- `tools/ideas_check.py` — kiểm cấu trúc sổ tay ý tưởng và link nội bộ.
- `ideas/` — mẫu sổ tay ý tưởng (để trống trong repo này).

## Cập nhật v2.1 — tập trung chuyên sâu
Chỉ phát triển 2–3 hướng ưu tiên cùng lúc (tối đa 3 trên toàn portfolio). Mọi ý tưởng tiềm năng khác được lưu riêng trong ideas/ và backlog xếp hạng để phát triển sau. Mục tiêu ≥20 bài tích lũy qua nhiều đợt. Xem [master prompt](docs/autonomous-research-agent.md) §2.1.

## Cập nhật v2.2 — chất lượng thực thi và bộ nhớ lỗi
Kiểm tra slot Kaggle trước push; tối ưu từng dòng code có đo lường và đối chiếu độ chính xác; tận dụng batch/dual T4 đúng cơ chế; ghi từng lỗi và chuyển bài học tổng quát về Research-Experience. Dùng [incident template](templates/INCIDENT_TEMPLATE.md), không chỉ giữ lỗi trong chat.

## Cập nhật v2.3 — bộ nhớ khoa học và đóng gói paper
[Chỉ thị thực thi đầy đủ](docs/research-memory-protocol.md) yêu cầu checkpoint sau tối đa 3 bước nghiên cứu hoặc ranh giới an toàn sau 30 phút, sau batch và trước gate/handoff. Hai kho: lỗi tổng quát → Research-Experience/lessons; phát hiện lớn/nhỏ → repo đề tài/research/contributions. Dùng [index](templates/CONTRIBUTIONS_INDEX_TEMPLATE.md), [finding](templates/FINDING_TEMPLATE.md), [paper plan](templates/PAPER_PLAN_TEMPLATE.md), [checkpoint](templates/RESEARCH_CHECKPOINT_TEMPLATE.md). Xếp hạng I0–I4 độc lập với novelty/evidence, lưu dependencies và đề xuất chọn/ghép/tách paper không trùng. Mục tiêu ≥20 A* hướng NeurIPS 70–90% và 2–3 ACTIVE vẫn giữ nguyên.
