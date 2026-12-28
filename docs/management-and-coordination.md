# Quản lý, điều hành, chia việc và bàn giao giữa các phiên

Cách tổ chức công việc đã được người dùng kiểm nghiệm trong QuantizeMath: nhiều hướng nghiên cứu song song, nhiều phiên Claude nối tiếp nhau, 4 tài khoản Kaggle, và các lần "kiểm tra xem còn thiếu gì không" lặp lại. Ký hiệu nguồn ở [working-rules.md](working-rules.md).

---

**Pool ReImple:** submit/poll/collect chỉ qua [coordinator](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/WORKERS.md); identity, quota và grant theo [resource model](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/RESOURCE_MODEL.md).

## 0. Điều phối nhiều Claude Web/CLI
Mỗi phiên có process_id bền vững. Nghiên cứu độc lập dùng checkpoint; khi giao việc hoặc dùng compute chung, đăng ký topic/direction/process và lưu kết quả tại route đã cấp. Một topic là một branch, một direction là một folder; nếu hai process cùng hướng, không ghi đè đường dẫn của nhau. Đọc receipt/status thay vì tự chỉnh resource state. Chỉ coordinator giữ Kaggle Secret và launch job. Khi phiên khôi phục, giữ process_id, đối chiếu checkpoint, job ID và reservation rồi tiếp tục. Một lượt GPT gồm 3 chu kỳ thực chất, checkpoint từng chu kỳ, không chờ giữa các chu kỳ. Dùng 2 Agent A (:00) và B (:30), mỗi Agent một tác vụ theo giờ, controller/chat/checkpoint riêng và cùng portfolio nếu runtime cho phép. Chọn hướng đủ điều kiện điểm cao nhất chưa thuộc phiên khác, ghi và xác minh quyền sở hữu trên portfolio chung qua HEAD/CAS trước khi nghiên cứu hoặc giao việc. Hai Agent có thể làm đồng thời hai hướng khác nhau; khởi chạy đúng mốc khi tiến trình khác đang chạy; bỏ qua nếu hết quota hoặc không có hướng độc lập, không chạy bù, theo [ReImple AGENTS](https://github.com/lhaochen118-ship-it/ReImple/blob/main/AGENTS.md#mandatory-research-cycle-operator-directive-28-dec-2026); nếu không hỗ trợ thì báo blocker thực tế. Không giới hạn số hướng nghiên cứu; mỗi bước của mô hình sinh ý tưởng chọn hướng đủ điều kiện có điểm cao nhất. Số job/agent phụ thuộc năng lực, quyền và tài nguyên thật.

## 1. Nguyên tắc nền

- **Repo là bộ nhớ duy nhất giữa các phiên.** Container là tạm thời: token, cache mô hình, scratchpad đều mất. Mọi thứ cần cho phiên sau (giả thuyết, suy luận, kết quả âm, lỗi, hàng đợi) phải nằm trên GitHub, không nén ZIP (`[QM-R] docs/RULES.md` #26).
- **Phiên mới đọc HANDOFF/checkpoint và HEAD trước**, rồi mở mục liên quan theo [AGENTS](../AGENTS.md). Dùng source cursor/diff để tiếp tục, không nạp lại toàn bộ kho.
- **Không dừng hỏi; ghi/chấm điểm hướng tiếp nối và chọn hướng điểm cao nhất; chạy task đã chọn đủ điều kiện** (quy tắc #5, #49–51).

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
1. **Yêu cầu hiện hành của người dùng**, phạm vi, branch/commit và nguồn chuẩn; lịch sử dẫn bằng link.
2. Bảng trạng thái một trang (kết quả × toán × kiểm tổng hợp × mô hình thật × ghi chú).
3. Quá trình nghiên cứu: quyết định và **lý do** (kể cả pivot do prior art).
4. Giả thuyết đã kiểm, kết luận, bằng chứng.
5. Kết quả (bảng số, dữ liệu gốc ở đâu), **kể cả âm**.
6. Lượt chạy còn dở + **các bước khôi phục nếu phiên chết khi kernel đang chạy**.
7. Hạ tầng: kinh nghiệm và bảng lỗi đã gặp → nguyên nhân → sửa.
8. Hướng tiếp theo xếp theo lợi ích/chi phí + "Hàng đợi task đủ điều kiện thuộc ACTIVE" (mới nhất ở trên, cũ giữ làm lịch sử).
9. Câu hỏi mở cho người đánh giá.
10. Bản đồ file.
11. Liên kết hồ sơ prior art, nguồn đã dùng, độ sâu đọc và khoảng trống cần xác minh.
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
- Theo route hiện hành của ReImple-Lab: một topic là một branch, direction là folder và mỗi process lưu tại `DIRECTION/runs/PROCESS_ID/`. Các nhánh `claude/...` / `research/...` trong ví dụ QuantizeMath là cấu trúc lịch sử, không thay route đã cấp.
- Đừng để một nhánh chứa dữ liệu không liên quan: 35 bộ dữ liệu tabular từng bị đẩy vào QuantizeMath, sau đó phải chuyển sang repo khác (`claude/elegant-sagan-r990hq`, commit `f8c7e04`).

### 3.2 Theo tài nguyên
Các số account/kernel và ngân sách trong ví dụ dưới đây là kết quả lịch sử; capacity và runtime hiện tại lấy từ coordinator/grant.
- **4 tài khoản Kaggle chạy song song, mỗi kernel dài một tài khoản**; 12 kernel Wave 5 rải trên 4 tài khoản (`[QM-C] DECISION_LOG.md` D12 #6).
- **Ví dụ đo được (CASS‑Q Wave 5):** 11 + 2 kernel Kaggle CPU/GPU rải trên 4 tài khoản theo **3 + 3 + 3 + 2** (Wave 5) và **1 + 1** (Wave 5b), mỗi kernel 2–4 tiến trình (`par`); hai việc A4 và E2 chạy local cùng lúc. Cả batch mất **92 phút** thời gian thực (từ lần push đầu tới kernel cuối xong), trong khi tổng thời gian từng lệnh trong các `progress.log` là **8.7 giờ** ⇒ tiết kiệm ~**5.7×** thời gian chờ. (Mỗi tiến trình ít luồng hơn, nên đây không phải tăng tốc thuần của một lệnh.) Cách đo: lấy giờ push đầu và giờ kernel cuối dừng, rồi cộng thời gian từng lệnh trong `progress.log` (`[QM-C] reports/WAVE5_REPORT.md`; `REPRODUCE.md` §Wave 5).
- **Ai chạy job nào:** mapping process/job/identity và reservation do coordinator giữ; checkpoint ghi stable IDs để tiếp quản, không xin lại token.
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
- Chỉ báo blocker có hành động cụ thể; yêu cầu operator khi thật sự thiếu quyền, không yêu cầu lại tài khoản/setup đã cấu hình.

---

## 5. Kiểm toán tính đầy đủ (khi người dùng hỏi "còn thiếu gì không?")

Người dùng hỏi câu này nhiều lần và **mỗi lần kiểm lại theo trí nhớ đều lộ thêm lỗi** (audit D8: 13 lỗi; D9: 13 lỗi). Từ đó chuyển sang quy trình **cơ học** (`[QM-G] HANDOFF.md` §13, `[QM-C] DECISION_LOG.md` D9–D11, `HANDOFF.md` §10):

1. **Số liệu:** đối chiếu claim mới/đã đổi với raw results và provenance trong phạm vi kiểm tra. Mở rộng sang kết quả cũ khi lỗi có thể ảnh hưởng chúng; kiểm toán toàn bộ khi được giao. `verify_claims.py` của CASS-Q là ví dụ kiểm cơ học, không phải yêu cầu quét lại mọi số ở mỗi checkpoint.
2. **File:** đối chiếu inventory và các entrypoint/artifact mới với chỉ mục; handoff dẫn tới nguồn chuẩn, không liệt kê lại từng file đã được chỉ mục.
3. **Scratchpad:** kiểm artifact mới hoặc chưa đồng bộ thuộc nhiệm vụ hiện tại bằng inventory metadata; ghi path/hash, nơi lưu bền vững hoặc lý do chưa lưu. Chỉ mở nội dung khi cần kiểm chứng, không quét lại file ngoài phạm vi.
4. **Delta từ checkpoint:** đối chiếu yêu cầu mới, quyết định, truy vấn/báo cáo có liên quan và lỗi mới với hồ sơ đã lưu. Chỉ đọc transcript cũ khi source cursor hoặc bằng chứng còn thiếu; không thu thập lại toàn bộ mỗi lượt.
5. **Phạm vi lưu trữ:** kinh nghiệm tái sử dụng vào ReGuide; raw evidence và kết quả riêng vào repo đề tài.
6. **Tính cũ (staleness):** TL;DR, bảng trạng thái, NEXT_RUNS có còn đúng không.
7. **Kết quả Kaggle:** đối chiếu các job thuộc phạm vi kiểm tra với coordinator receipts, manifest/output và exit codes; giữ jobs UNKNOWN để reconcile.
8. **Kiểm chạy:** syntax/test cho phần thay đổi và dependency bị ảnh hưởng; kiểm generator khi tác vụ đụng tới nó. Khi được giao audit toàn bộ, mở rộng kiểm tra theo inventory đầy đủ.

---

## 6. Quy ước Git

- Nhánh làm việc do phiên chỉ định; **không tạo PR khi chưa được yêu cầu**; không force-push.
- Commit message mô tả *kết quả* chứ không chỉ "update": ví dụ `Fixed-damping baseline (OLMoE, Qwen; 41 test cases) with pre-registered predictions; working rules (docs/RULES.md); batch queue of next runs; progress bar tool` (`[QM-G] d87e18d`), `RULES 21-23: time optimisation, no reruns inside a benchmark, pre-run code review` (`aa0054c`).
- Kết thúc commit bằng các dòng attribution theo hướng dẫn của phiên.
- Mỗi kết quả commit kèm **dữ liệu thô** (`.jsonl`, progress log, stdout tail), không chỉ bảng tóm tắt. Lượt hỏng giữ ở `results/.../failed_runs/<mô tả>/`.
- Artifact nghiên cứu theo route Lab; tài liệu tái sử dụng ở ReGuide. Cache/scratch tái tạo được chỉ cần dependency, revision và hash liên quan để khôi phục.
- Artifact lớn dùng kho artifact phù hợp và manifest/hash; cách tách file thành parts từng dùng trong QuantizeMath là lịch sử, không phải quy trình upload mặc định của coordinator.
- Trước push: kiểm diff, link và các kiểm tra liên quan phần vừa đổi; dùng `python tools/ideas_check.py` khi đổi cấu trúc idea.
- Không sửa lịch sử tài liệu theo thời điểm (`ROTATION_PREDICTIONS.md`, FREEZE cũ): chỉ thêm mới.

## 7. Điều phối nhóm ACTIVE và backlog
Nguồn: chỉ thị mới nhất 25/12/2026. Một portfolio chuẩn lưu toàn bộ hướng, điểm và liên kết cha/bằng chứng. Mỗi bước chọn một hướng đủ điều kiện điểm cao nhất, đào sâu, ghi kết quả, sinh và chấm điểm các hướng tiếp nối. Các job của hướng khác vẫn chạy; không đợi slot hướng. GPT ghi requests.json, Claude tổng hợp results.json, GPT tự chọn mốc review batch theo thời lượng/giá trị thông tin. Đối chiếu ownership, FREEZE, dependency và job thật; không mở trùng. Xem [master prompt](autonomous-research-agent.md#21-ranked-opportunity-loop).

## 8. Kiểm soát chất lượng và tài nguyên
Mục tiêu ≥20 bài A* hướng NeurIPS 70–90% (không bảo đảm), qua các bước nghiên cứu có bằng chứng. Bàn giao có commit chuẩn ReGuide, incident IDs mới, nguyên nhân/fix/test/guard, SHA write-back hoặc CENTRAL_SYNC_PENDING; tra incident liên quan khi thao tác/thông tin thay đổi; tái dùng bài học đã xác minh. Coordinator xác minh slot thực tế 3 CPU Commit + 1 GPU Commit/tài khoản và giữ slot trước push; kiểm từng dòng code và reference trước batch, ghi hiệu năng và độ chính xác. Xem [execution map](execution-map.md), [error learning](error-learning-protocol.md).

## 9. Checkpoint hai kho và bàn giao
Mỗi agent ghi insight/sự cố ngay, tự tổng hợp sau tối đa 3 bước có ý nghĩa hoặc ranh giới an toàn sau 30 phút, sau batch/trước gate/chuyển hướng/bàn giao. Riêng GPT Work Web, commit/push và xác minh remote từng phần nhỏ hữu ích cùng checkpoint/next action ngay khi có; lưu WIP đúng trạng thái, không chờ mốc tổng hợp, theo [ReImple AGENTS](https://github.com/lhaochen118-ship-it/ReImple/blob/main/AGENTS.md). Agent phụ trách hồ sơ đối chiếu nguồn thực sự đã đọc với F-ID/incident ID, hợp nhất trùng, cập nhật index và dependency/overlap. Ghi lỗi đã sanitize về ReGuide main, findings chỉ về repo chủ đề, cập nhật paper plan. Phân quyền file/ID để nhiều phiên không ghi đè; đọc lại head và reconcile khi có conflict, không force push. Commit từng repo riêng (ReGuide main, repo đề tài trên nhánh được giao), ghi receipt thật sau commit hoặc pending; không giả định transaction xuyên repo. Đọc [research-memory protocol](research-memory-protocol.md) và [checkpoint template](../templates/RESEARCH_CHECKPOINT_TEMPLATE.md). Giữ một ranked portfolio và ghi hướng tiếp nối có căn cứ.


### Chế độ sinh ý tưởng tùy chọn của người dùng
Với [PEERS](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/PEERS.md), GPT Chat Web hoặc GPT Work Web được ghim theo phân công phụ trách ý tưởng và đánh giá. Claude Code Web phụ trách code, kiểm thử và thực nghiệm. Vai trò đã ghim trong OPEN được giữ suốt process. Khi hết quota, giữ checkpoint, chờ phiên khả dụng và đối chiếu revision trước khi tiếp tục. Không tự chuyển sang GPT Chat Web hoặc API.

Chỉ các process cũ dùng [IDEA_MODES](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/IDEA_MODES.md) mới dùng cơ chế đổi model của giao thức đó. Giữ nguyên process ID, brief, ReGuide SHA, checkpoint và job đã xác minh.
