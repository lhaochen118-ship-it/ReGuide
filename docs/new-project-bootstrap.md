# Dựng một dự án nghiên cứu mới từ kho kinh nghiệm

## Các bước
1. Tạo/clone repo dự án, làm trên nhánh được giao (không tạo PR khi chưa được yêu cầu, không force-push).
2. Chép `docs/`, `templates/`, `tools/`, `ideas/README.md`, `.gitignore` và `CLAUDE.md` sang; sửa phần đầu `CLAUDE.md` thành mục tiêu cụ thể của dự án (bài gốc, hội nghị đích, dữ liệu đặc thù, file không được sửa). Giữ nguyên phần "Cách làm việc", "Chạy và tính toán", "Trước mỗi commit".
3. Ghi các file do tiến trình khác quản lý (ví dụ danh sách bài báo `.xlsx`) vào `CLAUDE.md` với quy định rõ: được commit hay không, được sửa hay không. Thiếu quy định này từng làm hook "untracked files" và quy tắc repo mâu thuẫn nhau nhiều lượt (`Qualcomm-Quantization`, 12/2026) ⇒ hỏi người dùng một lần rồi ghi lại.
3b. Đọc [research-directive.md](research-directive.md) (chỉ thị chung của người dùng: mục tiêu ≥ 70 % accept A\*, tiêu chí so với số bài gốc, toán là nền tảng, quy định Kaggle) và ghi bài gốc cùng các chỉ số đã khai báo của nó vào `CLAUDE.md` của dự án.
3c. Thiết lập Kaggle theo [resource-allocation.md](resource-allocation.md): lưu token (chmod 600), tạo sổ `/root/.kaggle_ledger.tsv` qua `tools/kaggle/ledger.py`, chạy `smoke_test.py` một lần cho mỗi loại máy (CPU, T4 ×2, RTX nếu có grant), ghi `machine_shape` của RTX.
4. Chạy `python tools/ideas_check.py` và `bash tools/audit/secret_scan.sh` (phải "clean") trước commit đầu tiên.
5. Khi có số liệu đầu tiên: chép `tools/audit/verify_claims_template.py` thành `experiments/verify_claims.py` và thêm claim cho mọi số trong tài liệu.
6. Rà prior art theo [research-playbook.md](research-playbook.md) §2 (kèm công cụ tra cứu §2b) trước khi chọn hướng; mở `ideas/01-…/` theo mẫu.
7. Nếu dự án học được kinh nghiệm mới: thêm vào repo này (kèm nguồn) để dự án sau dùng.

## Bổ sung bootstrap v2.0 (21/12/2026)
Nguồn: yêu cầu nâng cấp prompt ngày 21/12/2026. Chép thêm AGENTS.md; giữ [master prompt](autonomous-research-agent.md) và các quy tắc. Ở repo dự án, tạo research/PORTFOLIO.md từ [portfolio template](../templates/PORTFOLIO_TEMPLATE.md), lập index các ý tưởng cũ trước khi scout thêm, khai báo ngân sách/phạm vi, kiểm gate và overlap theo từng manuscript. Khi gần G5, dùng [review template](../templates/REVIEW_TEMPLATE.md). Không ghi paper-ready hoặc xác suất accept nếu chưa có bằng chứng. Không chép hoặc công bố secret.

## Chuyển kinh nghiệm giữa các repo (bài học từ chính việc dựng kho này)
- Một lượt chép ban đầu bởi subagent (đọc mọi nhánh) vẫn sót; người dùng hỏi lại "còn sót không?" 3 lần, mỗi lần kiểm cơ học lại tìm thêm: lần 2 ≈ 15 mục (đo kernel CPU, lỗi solver/dung sai, hậu kiểm/holdout, báo cáo đợt); lần 3 tìm trong transcript phiên (công cụ tra cứu tài liệu) và trong comment code + log chạy (bắt OOM theo lượt, log `peak_gb`, cảnh báo vô hại).
- Quy trình kiểm cơ học đã dùng (nên làm ngay từ lượt đầu):
  1. Lấy mọi nhánh: `git fetch --depth=200 origin '+refs/heads/*:refs/remotes/origin/*'`; liệt kê mọi file văn bản; file nào chưa được nhắc trong docs đích thì phân loại (kinh nghiệm / mã nghiên cứu riêng).
  2. **Độ phủ từng dòng**: với mỗi dòng nguồn, tỉ lệ token đặc trưng có trong docs đích; in các dòng < 40 % có từ khoá (kaggle, gpu, cpu, oom, thread, quota, rule, audit, seed, cache, lỗi, …) rồi đọc từng dòng.
  3. Commit message của mọi nhánh (lọc theo từ khoá fix/oom/kaggle/rule/audit…).
  4. Comment + docstring trong mọi `.py`/`.sh`.
  5. Log chạy (`*_progress.log`, stdout kernel, `failed_runs/`): chuẩn hoá số → đếm theo loại lỗi/cảnh báo → kiểm từng loại đã được ghi.
  6. Mọi số trong docs đích phải tìm thấy trong nguồn.
  7. Transcript phiên hiện tại: kinh nghiệm của chính phiên (công cụ, lỗi mạng, quyết định) cũng phải ghi.
  8. Kiểm chạy: compile mọi `.py`, `bash -n` mọi `.sh`, sinh thử kernel mẫu.

## Các dự án đã dùng kho này
| Repo | Mục tiêu | Ghi chú |
|---|---|---|
| `lhaochen118-ship-it/QuantizeMath` | nguồn gốc kinh nghiệm (GPTQ calibration, minimax rotation, CASS‑Q) | xem [quantizemath-source-map.md](quantizemath-source-map.md) |
| `lhaochen118-ship-it/Qualcomm-Quantization` | mở rộng / tổng quát hoá một bài của Qualcomm AI Research, nhắm NeurIPS | chứa danh sách bài Qualcomm AI (1 265 bài; 566 bài A*/A/Q1) dạng `.xlsx`; cũng có ở repo `lhaochen118-ship-it/Qualcomm` |

## Giới hạn tập trung v2.1 (21/12/2026)
Khởi tạo portfolio có nhóm ACTIVE 2–3 hướng khả thi nhất (không quá 3) và BACKLOG gồm hồ sơ riêng cho mọi hướng tiềm năng còn lại. Các phiên dùng chung nhóm ACTIVE; chỉ promote khi có slot thật sự. Xem [master prompt](autonomous-research-agent.md) §2.1.

## Bootstrap v2.2 (21/12/2026)
Đọc [execution map](execution-map.md) và đồng bộ [incident index](../lessons/README.md) từ Research-Experience; chép thêm thư mục lessons/ và template incident nếu cần snapshot. Mục tiêu danh mục ≥20 bài báo A* hướng NeurIPS 70–90% qua các đợt 2–3 ACTIVE. Xác minh quyền/slot Kaggle Commit, chạy preflight correctness + profiling, ghi lỗi tại dự án và commit bài học chung về Research-Experience theo [error-learning protocol](error-learning-protocol.md).

## Bootstrap v2.3 — sổ đóng góp và checkpoint
Nguồn: yêu cầu người dùng ngày 21/12/2026. Đọc [research-memory protocol](research-memory-protocol.md). Khởi tạo hoặc ánh xạ các hồ sơ trong **repo đề tài** (không khởi tạo kết quả giả trong Research-Experience):
- research/contributions/README.md từ [index template](../templates/CONTRIBUTIONS_INDEX_TEMPLATE.md); mỗi insight có F-ID/card từ [finding template](../templates/FINDING_TEMPLATE.md).
- research/checkpoints/README.md từ [checkpoint index](../templates/CHECKPOINTS_INDEX_TEMPLATE.md) và CP-ID từ [checkpoint template](../templates/RESEARCH_CHECKPOINT_TEMPLATE.md).
- research/paper-plans/README.md từ [paper plan template](../templates/PAPER_PLAN_TEMPLATE.md) để xếp nhóm central claim và F-ID, kiểm dependency/overlap.
- Với repo cũ, rà nguồn có thật theo phạm vi được phép, backfill có checkpoint/cursor, ghi phần chưa đọc; không tái tạo số/định lý từ trí nhớ. Giữ cấu trúc tương đương đang dùng, nối index thay vì nhân bản.
- Sau tối đa 3 bước có ý nghĩa hoặc ranh giới an toàn sau 30 phút, sau batch/trước gate/handoff, tự đồng bộ delta: lỗi đã sanitize → Research-Experience, findings → repo đề tài. Commit/read-back hoặc pending. Không tăng số ACTIVE, không viết paper sớm.
