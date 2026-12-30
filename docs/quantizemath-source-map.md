# Bản đồ nguồn: QuantizeMath (để đọc lại khi cần chi tiết)

Repo `lhaochen118-ship-it/QuantizeMath`, trạng thái lúc chuyển giao (20/12/2026). Nhánh `main` chỉ có README. Đọc bằng `git fetch origin '+refs/heads/*:refs/remotes/origin/*'` rồi `git show origin/<nhánh>:<đường dẫn>`.

| Nhánh | Commit cuối | Nội dung | File nên đọc trước |
|---|---|---|---|
| `claude/gptq-calibration-minimax-free-probability` (`[QM-G]`) | `aa0054c` (17/12) | Lý thuyết calibration GPTQ (Định lý 1–4, Stein‑GPTQ, MoE), CPU Granite, Kaggle T4 OLMoE/Qwen2.5‑7B (≈ 100 lượt) | `docs/RULES.md`, `docs/HANDOFF.md`, `docs/RESEARCH.md` (Part II, VIII), `experiments/kaggle/` |
| `research/minimax-rotation-feedback` (`[QM-R]`) | `ff3bdbe` (18/12) | Kế thừa `[QM-G]` + minimax rotation V3–V15, sổ tay `ideas/` (10 hướng, ~50 biến thể), kernel Triton/CUDA Graph trên T4 | `AGENTS.md`, `docs/RULES.md` (27 quy tắc), `ideas/README.md`, `ideas/TEMPLATE.md`, `docs/Research_Execution_Specification.md`, `docs/QuantizeMath_V3.md`, `ideas/01-minimax-rotation/AI_REVIEW.md`, `experiments/ideas_check.py` |
| `research/cassq-v1` (`[QM-C]`) | `19ef8f1` (17/12) | CASS-Q: chứng chỉ sai số cho scan affine lượng tử hoá (Mamba2 130m–1.3b), 1184 test, 848 M checks, 13+ kernel Kaggle CPU | `research/cassq/HANDOFF.md`, `DECISION_LOG.md` (D8, D9, D12), `REPRODUCE.md`, `NEXT_RUNS.md`, `PRIOR_ART_AUDIT.md`, `kaggle/make_cassq_kernels.py`, `scripts/verify_claims.py`, `package_v2/AGENT_IMPLEMENTATION_PROMPT.md` |
| `claude/sweet-curie-uy9l4o` (`[QM-S]`) | `fc66512` (12/12) | Tài liệu giới hạn kiểu Brascamp–Lieb của phép quay, quy ước nhãn trung thực | `docs/RESEARCH.md`, `experiments/rotation_limits.py` |
| `claude/elegant-sagan-r990hq` | `f8c7e04` (16/12) | Dữ liệu tabular, đã chuyển đi (không liên quan quantization) | – |
| `claude/brave-planck-w3tu1r`, `main` | `838af7e` | Chỉ README | – |

GitHub: 1 PR (#1, dữ liệu tabular, open), không có issue/comment chứa kinh nghiệm thêm.

## Những gì đã được chép/chuyển thể sang repo này

| Ở đây | Nguồn |
|---|---|
| `docs/working-rules.md` | `[QM-R] docs/RULES.md`, `[QM-C] docs/RULES.md`, `[QM-R] AGENTS.md` |
| `templates/IDEA_TEMPLATE.md` | `[QM-R] ideas/TEMPLATE.md` |
| `templates/FREEZE_TEMPLATE.md` | tổng hợp từ các `FREEZE.md` của `[QM-R]` và pre-registration D4/D6 của `[QM-C]` |
| `templates/HANDOFF_TEMPLATE.md` | cấu trúc `[QM-G] docs/HANDOFF.md`, `[QM-C] research/cassq/HANDOFF.md` |
| `templates/NEXT_RUNS_TEMPLATE.md` | `[QM-C] research/cassq/NEXT_RUNS.md`, `DECISION_LOG.md` |
| [watch.sh, wait_done.sh, progress.sh (lịch sử)](https://github.com/lhaochen118-ship-it/ReGuide/tree/59ab0f48f45005972636f1664283011dd96aca53/tools/kaggle) | `[QM-R] experiments/kaggle/tools/` (thêm biến `KAGGLE_TOKEN_DIR`) |
| `tools/kaggle/make_kernels.py` | hợp nhất `[QM-R] experiments/kaggle/make_kernels.py` + `[QM-C] research/cassq/kaggle/make_cassq_kernels.py` |
| `tools/kaggle/smoke_test.py` | `[QM-R] experiments/kaggle/smoke_test.py` (tổng quát hoá) |
| `tools/audit/verify_claims_template.py` | `[QM-C] scripts/verify_claims.py` |
| `tools/audit/secret_scan.sh` | quy tắc #10 |
| `tools/ideas_check.py` | `[QM-R] experiments/ideas_check.py` (bỏ ràng buộc đúng 10 hướng) |

## Kiểm toán bổ sung (20/12/2026, lần 2)
Rà cơ học từng dòng (độ phủ token) trên các tài liệu nguồn còn lại: `[QM-C]` HANDOFF, DECISION_LOG, NEXT_RUNS, REPRODUCE, `reports/WAVE1_REPORT.md`; `[QM-R]` `Research_Execution_Specification.md`, `ideas/01-minimax-rotation/{packed-gemv/VBMI,gpu-gemv/GRAPH,gpu-gemv/WORD,long-ppl/SEGMENT,paired-docs/TAIL,shared-control/HOLDOUT,plane-code/FREEZE}.md`, `docs/BOUNDED_GRID_FREEZE.md`. Phần đã thêm: đo kernel CPU, lỗi số/solver Wave 1, ngưỡng hoà, non-determinism, checklist rà code mở rộng ([optimization §6b, §7b, §8](optimization-and-quantization-engineering.md)); baseline chặt nhất, hậu kiểm, holdout mới, báo cáo đợt và nhất quán tài liệu ([playbook §4.3–4.5](research-playbook.md)); OOM Kaggle → chạy lại local ([kaggle §7](kaggle-compute-guide.md)). Phần còn lại không có trong docs là mã nghiên cứu riêng của từng hướng (đọc trực tiếp khi cần).

## Kiểm toán khi dựng Research-Experience (21/12/2026)
Độ phủ từng dòng của **toàn bộ 165 file `.md`** trên 4 nhánh nghiên cứu so với repo này: 764 dòng phủ thấp, 124 dòng có từ khoá kinh nghiệm; sau khi bỏ danh mục file/lệnh/kết quả, thêm: giao thức đo CPU một luồng (31 lần sau 3 lượt làm nóng, trung vị tỷ số p50), đo token/s CPU và phân biệt cùng kích thước / cùng ngân sách ([optimization §6b](optimization-and-quantization-engineering.md)); mục "không nhận là của tôi" và khai báo đặc tả chốt sau khi thấy số ([playbook §7](research-playbook.md)).
- Rà lại độc lập (21/12/2026, sau khi dựng repo): chạy lại độ phủ trên cả 165 file `.md` (735 dòng phủ thấp; gần hết là danh mục file, lệnh, kết quả, trích dẫn). Thêm: ghi mức xác minh từng nguồn và lượt tải thất bại ([playbook §2](research-playbook.md)); capture theo từng lớp ([optimization §4](optimization-and-quantization-engineering.md)).
- Lịch sử 21/12/2026 (các helper pool cũ đã nghỉ, xem Git tại https://github.com/lhaochen118-ship-it/ReGuide/tree/59ab0f48f45005972636f1664283011dd96aca53/tools/kaggle): thêm quy định của người dùng (không đến từ QuantizeMath): [research-directive.md](research-directive.md) (nguyên văn + D1–D31), [resource-allocation.md](resource-allocation.md), `tools/kaggle/queue_guard.sh`, `tools/kaggle/ledger.py`.
- Kiểm lại sau khi thêm chỉ thị (21/12/2026): mọi câu của chỉ thị được phần tách quy định phủ ≥ 75 % token. Thêm cho khớp: `make_kernels.py` hỗ trợ `accelerator=cpu|t4|rtx`, `machine_shape`, `competition_sources`; `queue_guard.sh` đọc `machine_shape` từ metadata; `smoke_test.py` in peer access của 2 T4; mẫu FREEZE/IDEA có mục "So với bài gốc", "Lập luận toán", "Tài nguyên"; bootstrap thêm bước 3b–3c.
