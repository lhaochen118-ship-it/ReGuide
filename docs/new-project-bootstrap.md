# Dựng và tiếp quản một dự án nghiên cứu

Nguồn chuẩn duy nhất là Research-Experience main. Áp dụng [bản đồ thực thi](execution-map.md), [master prompt](autonomous-research-agent.md) và [quy tắc](working-rules.md). Giữ kinh nghiệm có nguồn từ QuantizeMath và các dự án sau; không tạo các bản hướng dẫn theo phiên bản.

Chỉ đồng bộ phần cần thiết cho dự án; dùng index/diff, không thu thập quy định nền tảng chung, không copy tài liệu không liên quan hoặc đọc lại nội dung không đổi. Giữ nguồn chuẩn và kiểm điểm ràng buộc cần thiết theo #63.

**Chế độ điều phối tập trung ReImple (áp dụng cho mọi tài khoản trong pool):** [ReImple](https://github.com/lhaochen118-ship-it/ReImple) là đường duy nhất cấp lease/submit/poll/collect; [ReImple-Lab](https://github.com/lhaochen118-ship-it/ReImple-Lab) lưu kết quả theo branch TOPIC / folder DIRECTION / runs/PROCESS_ID. Đọc [hướng dẫn worker](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/WORKERS.md) và [resource model](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/RESOURCE_MODEL.md). Không xin/đọc token pool trong Agent, không tự push Kaggle, không dùng ledger/queue_guard cục bộ để cấp slot hoặc đổi tài khoản. Khi hệ thống chưa nghiệm thu, làm offline/local và lưu job chờ; không bypass. Mọi hướng dẫn push trực tiếp trong tài liệu cũ chỉ là kinh nghiệm lịch sử hoặc áp dụng cho môi trường cô lập ngoài pool, có quyền riêng và được xác nhận không tranh chấp.

## 1. Khởi động và kiểm quyền
1. Tạo/clone repo đề tài, làm trên nhánh được giao, không force-push hoặc PR khi chưa được yêu cầu. Đồng bộ hướng dẫn từ Research-Experience main; nếu copy snapshot phục vụ chạy offline, ghi SHA nguồn và kiểm thay đổi trước mỗi phiên, không duy trì chỉ thị mâu thuẫn.
2. Xác định mục tiêu cụ thể, baseline, hội nghị, dữ liệu, quyền truy cập, ngân sách, giới hạn và file do tiến trình khác quản lý (ví dụ danh sách bài báo .xlsx được hay không được sửa/commit). Hỏi một lần nếu thực sự thiếu thông tin/quyền.
3. Chép hoặc ánh xạ AGENTS.md, CLAUDE.md, docs/, templates/, tools/, lessons/, ideas/README.md và .gitignore khi cần. Giữ nội dung nghiên cứu riêng tại repo đề tài, không công khai dữ liệu/secret/phát hiện riêng lên kho kinh nghiệm.
4. Đọc [chỉ thị người dùng](research-directive.md), [sổ lỗi](../lessons/README.md), [error learning](error-learning-protocol.md), [research memory](research-memory-protocol.md) và hồ sơ sẵn có. Mục tiêu ít nhất 20 A* hướng NeurIPS 70–90% là khát vọng có căn cứ; không bảo đảm accept.

## 2. Khởi tạo hoặc khôi phục hồ sơ đề tài
- ideas/ và [IDEA template](../templates/IDEA_TEMPLATE.md): rà prior art và các hướng hiện hữu trước khi chọn; 2–3 ACTIVE tối đa 3, mọi hướng khác lưu BACKLOG. Không mở thêm job chỉ vì có ý tưởng mới.
- research/PORTFOLIO.md từ [PORTFOLIO](../templates/PORTFOLIO_TEMPLATE.md); research/contributions/README.md từ [CONTRIBUTIONS_INDEX](../templates/CONTRIBUTIONS_INDEX_TEMPLATE.md), mỗi finding riêng theo [FINDING](../templates/FINDING_TEMPLATE.md).
- research/checkpoints/README.md từ [CHECKPOINTS_INDEX](../templates/CHECKPOINTS_INDEX_TEMPLATE.md), mỗi CP theo [RESEARCH_CHECKPOINT](../templates/RESEARCH_CHECKPOINT_TEMPLATE.md); research/paper-plans/README.md từ [PAPER_PLAN](../templates/PAPER_PLAN_TEMPLATE.md).
- Giữ [FREEZE](../templates/FREEZE_TEMPLATE.md), [NEXT_RUNS](../templates/NEXT_RUNS_TEMPLATE.md), [HANDOFF](../templates/HANDOFF_TEMPLATE.md), raw results, proof, decision log và source refs. Khi gần G5 dùng [REVIEW](../templates/REVIEW_TEMPLATE.md).
- Với repo cũ, ánh xạ cấu trúc tương đương thay vì nhân bản; backfill từ artifact/commit/log thật, ghi cursor và nguồn chưa đọc, không bịa kết quả.

## 3. Chuẩn bị compute, kiểm thử và bắt đầu
1. Nếu dùng pool ReImple, đăng ký process, cấp lease và submit qua coordinator; đối chiếu trạng thái, quota, grant và smoke test theo [resource allocation](resource-allocation.md). Không yêu cầu token riêng hoặc chạy ledger local để admission. Chỉ môi trường cô lập ngoài pool đã được xác nhận mới dùng quy trình CLI lịch sử.
2. Rà code từng chi tiết, profile và kiểm reference/regression, pilot batch/dual GPU; kiểm số và prior art theo [playbook](research-playbook.md). Khóa giao thức FREEZE trước data; chỉ chạy phần còn thiếu.
3. Chạy `python tools/ideas_check.py`, `bash tools/audit/secret_scan.sh` và test/compile phù hợp trước commit. Khi có số liệu, chép tools/audit/verify_claims_template.py thành experiments/verify_claims.py và khai báo claim để đối chiếu raw data.
4. Ghi ngay insight/sự cố; checkpoint sau tối đa 3 bước có ý nghĩa hoặc ranh giới an toàn sau 30 phút, sau batch/trước gate/handoff. Lỗi tổng quát đã sanitize commit Research-Experience main; findings/CP/paper plans commit repo đề tài. Kiểm read-back, ghi receipt/pending. Tiếp tục công việc trong giới hạn 3 ACTIVE; chỉ viết paper/REPRO cuối hướng sau G6.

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

## Đánh giá giá trị khoa học
Khởi tạo assessment ở repo đề tài theo [NEURIPS_ASSESSMENT](../templates/NEURIPS_ASSESSMENT_TEMPLATE.md), đọc [chuẩn NeurIPS](neurips-readiness-assessment.md), cập nhật panel và T70/forecast tại các gate; không dùng điểm tự chấm làm xác suất.

## Vòng lặp và phục hồi
Khởi tạo goal/venue/target, checkpoint và handoff có next action, job IDs/hash/status. Thực hiện liên tục các vòng nghiên cứu theo master prompt §1.2; khi runtime tiếp nối sau reset, tự phục hồi từ trạng thái đã lưu. Không giả định chạy nền.
