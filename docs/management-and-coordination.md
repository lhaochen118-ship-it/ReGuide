# Quản lý, điều hành, chia việc và bàn giao giữa các phiên

Cách tổ chức công việc đã được người dùng kiểm nghiệm trong QuantizeMath: nhiều hướng nghiên cứu song song, nhiều phiên Claude nối tiếp nhau, 4 tài khoản Kaggle, và các lần "kiểm tra xem còn thiếu gì không" lặp lại. Ký hiệu nguồn ở [working-rules.md](working-rules.md).

---

**Chế độ điều phối tập trung ReImple (áp dụng cho mọi tài khoản trong pool):** [ReImple](https://github.com/lhaochen118-ship-it/ReImple) là đường duy nhất cấp lease/submit/poll/collect; [ReImple-Lab](https://github.com/lhaochen118-ship-it/ReImple-Lab) lưu kết quả theo branch TOPIC / folder DIRECTION / runs/PROCESS_ID. Đọc [hướng dẫn worker](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/WORKERS.md) và [resource model](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/RESOURCE_MODEL.md). Không xin/đọc token pool trong Agent, không tự push Kaggle, không dùng ledger/queue_guard cục bộ để cấp slot hoặc đổi tài khoản. Khi hệ thống chưa nghiệm thu, làm offline/local và lưu job chờ; không bypass. Mọi hướng dẫn push trực tiếp trong tài liệu cũ chỉ là kinh nghiệm lịch sử hoặc áp dụng cho môi trường cô lập ngoài pool, có quyền riêng và được xác nhận không tranh chấp.

## 0. Điều phối nhiều Claude Web/CLI
Mỗi phiên có process_id bền vững. Đăng ký topic/direction, dùng lease do coordinator cấp, lưu kết quả tại folder riêng của process. Một topic là một branch, một direction là một folder; nếu hai process cùng hướng, không ghi đè đường dẫn của nhau. Đọc receipt/status thay vì tự chỉnh resource state. Chỉ coordinator giữ Kaggle Secret và launch job. Khi phiên khôi phục, giữ process_id, đối chiếu checkpoint, job ID, lease rồi tiếp tục. Không hứa tự kích hoạt lại chat nếu runtime không hỗ trợ. Quy tắc WIP tối đa 3 hướng không đổi, không giới hạn số Agent hỗ trợ các hướng đó.

## 1. Nguyên tắc nền

- **Repo là bộ nhớ duy nhất giữa các phiên.** Container là tạm thời: token, cache mô hình, scratchpad đều mất. Mọi thứ cần cho phiên sau (giả thuyết, suy luận, kết quả âm, lỗi, hàng đợi) phải nằm trên GitHub, không nén ZIP (`[QM-R] docs/RULES.md` #26).
- **Phiên mới đọc theo thứ tự cố định**: `CLAUDE.md` → `docs/working-rules.md` → `ideas/README.md` → hồ sơ ý tưởng được chọn → handoff. Lệnh mở đầu chung dán vào chat mới có ở `[QM-R] ideas/README.md`; bản dùng cho repo này ở [CLAUDE.md](../CLAUDE.md).
- **Không dừng hỏi; ghi hướng mới vào backlog; chỉ chạy task thuộc 2–3 hướng ACTIVE** (quy tắc #5, #49–51).

---

## 2. Hệ thống tài liệu bàn giao

### 2.1 Sổ tay ý tưởng `ideas/` (từ 18/12/2026, `[QM-R]` commit `6e219b3`)
- Mỗi hướng chính một thư mục `NN-ten-huong/`, mỗi biến thể có giả thuyết riêng một thư mục con. Tạo **ngay khi mở ý tưởng**, kể cả ý tưởng chưa chạy và kết quả âm.
- `README.md` của mỗi thư mục có đúng 6 mục theo thứ tự: **Trực giác · Công thức · Bằng chứng · Thực thi · Điều kiện quyết định · Bàn giao** ([templates/IDEA_TEMPLATE.md](../templates/IDEA_TEMPLATE.md)). Mục Bàn giao kết thúc bằng một **câu lệnh dán được vào chat mới** (repo, nhánh, thư mục, thứ tự đọc, điều đã biết, việc chưa làm, cách kiểm, hành động tiếp).
- `FREEZE.md` cạnh README: kế hoạch + dự đoán chốt trước khi chạy.
- `ideas/README.md` là mục lục: bảng "Hồ sơ | Vị trí trong bài | Câu hỏi quyết định".
- `python tools/ideas_check.py` kiểm cơ học: mọi thư mục có README, được index, đủ 6 heading đúng thứ tự, có đoạn bàn giao, mọi link nội bộ tồn tại (nguồn: `[QM-R] experiments/ideas_check.py`).
- Khi hồ sơ dẫn sang nhánh khác: **ghim commit**, không tự gộp nhánh hay đổi cơ sở so sánh.

### 2.2 HANDOFF.md (bàn giao toàn bộ trạng thái một hướng)
Cấu trúc đã dùng ở `[QM-G] docs/HANDOFF.md` (72 KB) và `[QM-C] research/cassq/HANDOFF.md`; mẫu ở [templates/HANDOFF_TEMPLATE.md](../templates/HANDOFF_TEMPLATE.md):
0. Cách đọc nhanh (10 phút) / TL;DR dạng bảng.
1. **Yêu cầu của người dùng theo thứ tự thời gian** + ràng buộc + bảo mật + git.
2. Bảng trạng thái một trang (kết quả × toán × kiểm tổng hợp × mô hình thật × ghi chú).
3. Quá trình nghiên cứu: quyết định và **lý do** (kể cả pivot do prior art).
4. Giả thuyết đã kiểm, kết luận, bằng chứng.
5. Kết quả (bảng số, dữ liệu gốc ở đâu), **kể cả âm**.
6. Lượt chạy còn dở + **các bước khôi phục nếu phiên chết khi kernel đang chạy**.
7. Hạ tầng: kinh nghiệm và bảng lỗi đã gặp → nguyên nhân → sửa.
8. Hướng tiếp theo xếp theo lợi ích/chi phí + "Hàng đợi task đủ điều kiện thuộc ACTIVE" (mới nhất ở trên, cũ giữ làm lịch sử).
9. Câu hỏi mở cho người đánh giá.
10. Bản đồ file.
11. Nhật ký prior art đầy đủ.
12. Môi trường, dữ liệu, **những gì cố ý không đưa vào repo và lý do**.
13. Kiểm toán tính đầy đủ (quy trình cơ học, mục 5 dưới).

Tài liệu handoff **không lặp lại chứng minh**; nó ghi ngữ cảnh, lý do và những gì chưa có ở nơi khác.

### 2.3 DECISION_LOG.md và NEXT_RUNS.md (`[QM-C]`)
- **Decision log** đánh số `D0, D1, …` kèm ngày: quyết định novelty, ngữ nghĩa, lỗi thiết kế test được giữ lại, pre-registration, thay đổi sau pre-registration (khai báo), chấm lại theo thang mới, mỗi lần tự audit (liệt kê từng lỗi đã tìm, cách sửa, ảnh hưởng tới kết quả cũ).
- **NEXT_RUNS**: mỗi mục có giả thuyết, vì sao đáng thử, quy trình chính xác, tiêu chí kill/success, chi phí; xếp theo giá trị kỳ vọng; **bảng trạng thái ở đầu file** (DONE/PARTIAL/OPEN) để không ai chạy lại việc đã xong — audit D9 phát hiện NEXT_RUNS còn ghi mục đã xong là "open". Mẫu: [templates/NEXT_RUNS_TEMPLATE.md](../templates/NEXT_RUNS_TEMPLATE.md).

### 2.4 Đặc tả thực thi (khi người dùng gửi gói spec)
- Người dùng đã gửi gói ZIP đặc tả (`QuantizeMath_CASSQ_Research_Execution_V2.zip`). Cách làm: chép nguyên vào repo (`SPECIFICATION.md`, `package_v2/`), chạy đúng thứ tự wave, giữ trạng thái kiểm thử tham chiếu (`REFERENCE_TEST_STATUS.md`, `SMOKE_TEST_MATRIX.csv`) (`[QM-C]` commit `3b0be12`).
- Cũng có thể tự viết đặc tả cho agent khác: `[QM-R] docs/Research_Execution_Specification.md` gồm bảng cổng + chỉ thị, "hợp đồng toán học" (chuẩn chỉ số, chiều, thứ tự), danh sách chứng minh bắt buộc, hợp đồng module/interface, pseudocode chuẩn, ma trận smoke test có dung sai, lệnh tái lập, ngân sách và điều kiện mở GPU.
- Gói được gửi lại lần hai giống hệt byte → kiểm bằng hash trước khi làm lại (`[QM-C] HANDOFF.md` §1 mục 9).

---

## 3. Chia việc và điều phối song song

### 3.1 Theo hướng nghiên cứu / nhánh
- Mỗi hướng lớn một nhánh riêng: `claude/<topic>` (do phiên tạo) hoặc `research/<line>-v1`. Hai nhánh tham chiếu chéo nhau bằng ghi chú, quy tắc chung sao chép sang cả hai (`[QM-C] docs/RULES.md` #5, #12).
- Đừng để một nhánh chứa dữ liệu không liên quan: 35 bộ dữ liệu tabular từng bị đẩy vào QuantizeMath, sau đó phải chuyển sang repo khác (`claude/elegant-sagan-r990hq`, commit `f8c7e04`).

### 3.2 Theo tài nguyên
- **4 tài khoản Kaggle chạy song song, mỗi kernel dài một tài khoản**; 12 kernel Wave 5 rải trên 4 tài khoản (`[QM-C] DECISION_LOG.md` D12 #6).
- **Ví dụ đo được (CASS‑Q Wave 5):** 11 + 2 kernel Kaggle CPU/GPU rải trên 4 tài khoản theo **3 + 3 + 3 + 2** (Wave 5) và **1 + 1** (Wave 5b), mỗi kernel 2–4 tiến trình (`par`); hai việc A4 và E2 chạy local cùng lúc. Cả batch mất **92 phút** thời gian thực (từ lần push đầu tới kernel cuối xong), trong khi tổng thời gian từng lệnh trong các `progress.log` là **8.7 giờ** ⇒ tiết kiệm ~**5.7×** thời gian chờ. (Mỗi tiến trình ít luồng hơn, nên đây không phải tăng tốc thuần của một lệnh.) Cách đo: lấy giờ push đầu và giờ kernel cuối dừng, rồi cộng thời gian từng lệnh trong `progress.log` (`[QM-C] reports/WAVE5_REPORT.md`; `REPRODUCE.md` §Wave 5).
- **Ai chạy kernel nào:** tên tài khoản không bao giờ ghi trong repo; repo chỉ ghi tên kernel. Người dùng giữ bảng tài khoản ↔ kernel để phiên sau xin lại đúng token khi cần tải output (`[QM-G] HANDOFF.md` §7.1).
- Mô hình lớn chạy song song ở tài khoản khác (người dùng yêu cầu: Qwen2.5‑7B song song với OLMoE) (`[QM-G] HANDOFF.md` §1).
- **Việc nhẹ chạy local trong lúc Kaggle chạy** (audit, phân tích file damping, viết dự đoán) (`[QM-C] RULES.md` #21).
- Trong một kernel: nhiều tiến trình (`par`), mỗi tiến trình `cpu // par` luồng.
- Kernel quá dài (> ngân sách giờ) → **chia nhỏ** và tái dùng kết quả trung gian (damping CV nạp qua `rel_init`) (`[QM-G] HANDOFF.md` §7.1).

- Quy định số phiên (3 CPU + 1 GPU mỗi tài khoản), chọn GPU, xếp job, sổ tài khoản, nhiều phiên Claude cùng lúc: [resource-allocation.md](resource-allocation.md).

### 3.3 Subagent
- Dùng subagent cho việc đọc/tra cứu song song: đọc toàn văn PDF prior art (qua `pdftotext`), "fetch closest prior-art pages" (`[QM-G] HANDOFF.md` §11: 2 subagent; `[QM-C]`: 6 subagent).
- **Bài học:** báo cáo của subagent phải được ghi vào repo ngay. MaCa đã được subagent đọc nhưng không được ghi, chỉ lộ ra ở audit D10 khi trích mọi arXiv id từ các báo cáo subagent và đối chiếu với repo.
- Subagent có thể dùng làm **phản biện độc lập** cho chứng minh (`AI_REVIEW.md`), nhưng ghi rõ đó không phải xác nhận bên ngoài.

### 3.4 Lập lịch theo ngân sách
- Mỗi lượt trong job có `est_min`; kernel có `budget_h` (11.3 h); trước mỗi lượt kiểm `elapsed + est > budget` → ghi `SKIP (time budget)` vào progress log thay vì bị giết giữa chừng (`[QM-R] experiments/kaggle/qcal_e2e_gpu.py`). Kernel Qwen 9 lượt mất 10.8 h và vẫn bỏ 2 lượt → lần sau chia nhỏ ngay từ đầu.
- Tạo hàng đợi CPU dạng script (`queue.sh`: đợi tiến trình trước xong bằng `pgrep`, chạy lần lượt các cấu hình) và lưu lại thứ tự thực tế đã dùng (`[QM-R] experiments/cpu_queues/`).

---

## 4. Báo cáo cho người dùng

- Trong lúc chạy: **một dòng** `[#######             ]  35% | kernel-a:RUNNING kernel-b:QUEUED`.
- Khi xong phần lớn: tích cực/tiêu cực **trên N test case**, ví dụ thật: "Wave 5: 19 test case, 12 PASS, 6 hơi âm, 1 âm, 0 FAIL" (`[QM-C] HANDOFF.md` §0).
- Chỉ hỏi khi vướng môi trường hoặc cần tài khoản.
- Không cảnh báo token trong chat; nhưng một lần duy nhất có thể khuyên người dùng xoay vòng (rotate) token đã dán và không dán secret vào chat (`[QM-G] HANDOFF.md` §1).

---

## 5. Kiểm toán tính đầy đủ (khi người dùng hỏi "còn thiếu gì không?")

Người dùng hỏi câu này nhiều lần và **mỗi lần kiểm lại theo trí nhớ đều lộ thêm lỗi** (audit D8: 13 lỗi; D9: 13 lỗi). Từ đó chuyển sang quy trình **cơ học** (`[QM-G] HANDOFF.md` §13, `[QM-C] DECISION_LOG.md` D9–D11, `HANDOFF.md` §10):

1. **Số liệu:** trích tự động mọi số thập phân 3–4 chữ số trong các tài liệu, so với mọi số trong `results/**` (làm tròn 1–4 chữ số). Duy trì `verify_claims.py` (167 claim ở CASS-Q), exit 1 nếu lệch. Thêm claim mỗi khi viết số mới.
2. **File:** mọi file trong git phải được nhắc trong handoff/README (trừ thư mục dữ liệu lớn); mọi `.py` phải được mô tả.
3. **Scratchpad:** liệt kê mọi file ngoài repo, phân loại: đã có bản trong repo / cố ý không đưa (lý do) — ví dụ activation 579 MB, cache mô hình 6.1 GB, PDF, thư mục kernel có tên tài khoản, smoke test.
4. **Transcript:** trích mọi tin nhắn của mình (170 block text) và của người dùng (21 tin), đối chiếu số + định danh (arXiv id, P/R/E/C id) với repo; trích mọi truy vấn web và báo cáo subagent; liệt kê mọi loại lỗi trong output công cụ (OOM ×6, solver, import, API…) và kiểm từng loại đã được ghi.
5. **Bảo mật:** quét token và tên tài khoản (kể cả trong log tải về từ Kaggle).
6. **Tính cũ (staleness):** TL;DR, bảng trạng thái, NEXT_RUNS có còn đúng không.
7. **Kết quả Kaggle:** mọi kernel đã tải output về chưa; progress.log có exit 0 cho mọi lệnh.
8. Kiểm chạy: compile mọi `.py`, `bash -n` mọi `.sh`, chạy test, generator sinh đúng số lượt.

---

## 6. Quy ước Git

- Nhánh làm việc do phiên chỉ định; **không tạo PR khi chưa được yêu cầu**; không force-push.
- Commit message mô tả *kết quả* chứ không chỉ "update": ví dụ `Fixed-damping baseline (OLMoE, Qwen; 41 test cases) with pre-registered predictions; working rules (docs/RULES.md); batch queue of next runs; progress bar tool` (`[QM-G] d87e18d`), `RULES 21-23: time optimisation, no reruns inside a benchmark, pre-run code review` (`aa0054c`).
- Kết thúc commit bằng các dòng attribution theo hướng dẫn của phiên.
- Mỗi kết quả commit kèm **dữ liệu thô** (`.jsonl`, progress log, stdout tail), không chỉ bảng tóm tắt. Lượt hỏng giữ ở `results/.../failed_runs/<mô tả>/`.
- **Không commit**: token/tên tài khoản, PDF bài báo, activation/cache mô hình (`.gitignore`: `__pycache__/ *.pyc *.npy *.pt act/`), thư mục kernel sinh tự động (có tên tài khoản trong metadata), mã nguồn bị kernel chép vào output.
- File > 100 MB không lên được GitHub: tách thành `*.part00…` và ghi lệnh ghép + SHA‑256 (PR #1 của QuantizeMath). Tốt hơn: không để dữ liệu lớn trong repo nghiên cứu.
- Trước push: `python tools/ideas_check.py`, các audit liên quan, `bash tools/audit/secret_scan.sh`, xem `git diff`.
- Không sửa lịch sử tài liệu theo thời điểm (`ROTATION_PREDICTIONS.md`, FREEZE cũ): chỉ thêm mới.

## 7. Điều phối nhóm ACTIVE và backlog
Nguồn: yêu cầu mới của người dùng. Điều phối chung portfolio với tối đa 3 ý tưởng ACTIVE kể cả qua nhiều phiên/nhánh/subagent; chia công việc song song bên trong nhóm này. Mọi ý tưởng tiềm năng ngoài nhóm phải có hồ sơ riêng, index và priority BACKLOG, không tự chạy. Khi một slot trống thật sự, tự chọn hướng khả thi ưu tiên cao nhất; lưu handoff trước khi thay thế. Cập nhật active IDs, owner, job đang chạy, milestone, lý do ưu tiên và backlog trong mỗi handoff. Các hàng đợi chỉ chạy task OPEN đủ điều kiện của nhóm ACTIVE. Xem [master prompt](autonomous-research-agent.md) §2.1.

## 8. Kiểm soát chất lượng và tài nguyên
Mục tiêu ≥20 bài A* hướng NeurIPS 70–90% (không bảo đảm), theo wave 2–3 hướng. Bàn giao có commit chuẩn Research-Experience, incident IDs mới, nguyên nhân/fix/test/guard, SHA write-back hoặc CENTRAL_SYNC_PENDING; trước mỗi session/batch đọc incident liên quan. Coordinator xác minh slot thực tế 3 CPU Commit + 1 GPU Commit/tài khoản và giữ slot trước push; kiểm từng dòng code và reference trước batch, ghi hiệu năng và độ chính xác. Xem [execution map](execution-map.md), [error learning](error-learning-protocol.md).

## 9. Checkpoint hai kho và bàn giao
Mỗi agent ghi insight/sự cố ngay, tự tổng hợp sau tối đa 3 bước có ý nghĩa hoặc ranh giới an toàn sau 30 phút, sau batch/trước gate/chuyển hướng/bàn giao. Coordinator đối chiếu nguồn thực sự đã đọc với F-ID/incident ID, hợp nhất trùng, cập nhật index và dependency/overlap. Ghi lỗi đã sanitize về Research-Experience main, findings chỉ về repo chủ đề, cập nhật paper plan. Phân quyền file/ID để nhiều phiên không ghi đè; đọc lại head và reconcile khi có conflict, không force push. Commit từng repo riêng (Research-Experience main, repo đề tài trên nhánh được giao), ghi receipt thật sau commit hoặc pending; không giả định transaction xuyên repo. Đọc [research-memory protocol](research-memory-protocol.md) và [checkpoint template](../templates/RESEARCH_CHECKPOINT_TEMPLATE.md). Giữ tối đa 3 ACTIVE, lưu hướng khác cho sau.


### Chế độ sinh ý tưởng tùy chọn của người dùng
Mỗi process trong ReImple có thể được người dùng chọn `gpt-work-web` hoặc `gpt-chat-web`. Khi GPT Work hết hạn mức, người dùng có thể đổi sang GPT Chat cho cùng task; giữ process ID, brief, ReGuide SHA và checkpoint đã xác minh, tăng attempt/revision để chặn phản hồi cũ. Khi Work khả dụng, chọn lại Work. Agent code/compute tiếp tục độc lập; không thay lease/Kaggle job, không vượt WIP cap. Tuân thủ [giao thức IDEA_MODES của ReImple](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/IDEA_MODES.md). Không tự đổi model nếu người dùng chưa chọn; không yêu cầu API key GPT/Claude hoặc giả định khả năng kích hoạt lại phiên web hay reset quota tự động.
