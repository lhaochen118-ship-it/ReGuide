# CLAUDE.md · Research-Experience

Kho kinh nghiệm dùng chung cho nghiên cứu AI. **Nguồn hiện hành duy nhất: nhánh main.** Giữ nguồn kinh nghiệm (`[QM-G]`, `[QM-R]`, `[QM-C]`, `[QM-S]` hoặc dự án/ngày/commit), dữ liệu và lịch sử Git; sửa quy tắc tại tài liệu chuẩn, không tạo bản sao theo phiên bản. Research-Experience chứa quy trình và bài học đã sanitize; repo đề tài chứa nghiên cứu riêng. Không ghi đè thay đổi của phiên khác.

**Tối giản ngữ cảnh:** chỉ đọc, tìm kiếm và ghi lại thông tin có tác động trực tiếp đến quyết định, tính đúng đắn, tốc độ hoặc giá trị khoa học của công việc hiện tại. Không chủ động tìm, đọc, sao chép hay tóm tắt quy định chung của Kaggle hoặc nền tảng khác khi không liên quan; không biến repo thành kho policy. Chỉ tra cứu điểm tối thiểu khi một yêu cầu cụ thể về quyền, giới hạn thực tế, bảo mật, an toàn hoặc xuất bản ảnh hưởng trực tiếp đến tác vụ; vẫn tuân thủ các ràng buộc áp dụng. Giữ kinh nghiệm kỹ thuật thực nghiệm, giới hạn lập lịch nội bộ, lỗi và cách sửa có thể tái sử dụng. Đọc index, diff và phần liên quan trước; không đọc lại tài liệu không đổi, không lưu trùng, không ghi log thừa.

## Đọc trước khi làm (theo thứ tự, chỉ phần liên quan hoặc đã thay đổi)
1. [Master prompt](docs/autonomous-research-agent.md), [bản đồ thực thi](docs/execution-map.md), [68 quy tắc](docs/working-rules.md) và [chỉ thị người dùng](docs/research-directive.md).
2. [Sổ lỗi](lessons/README.md), [error learning](docs/error-learning-protocol.md), [research memory](docs/research-memory-protocol.md); đồng bộ main được phép.
3. Trong repo đề tài: [bootstrap](docs/new-project-bootstrap.md), portfolio, [idea index](ideas/README.md), contributions, checkpoint, paper plan, handoff, FREEZE và raw results.
4. Theo tác vụ: [playbook](docs/research-playbook.md), [coordination](docs/management-and-coordination.md), [engineering](docs/optimization-and-quantization-engineering.md), [resources](docs/resource-allocation.md), [Kaggle](docs/kaggle-compute-guide.md).

## Cách làm việc (tóm tắt)
- **Giao tiếp:** tiếng Việt, ngắn. Trong lúc chạy chỉ hiện một dòng `%` (`tools/kaggle/progress.sh`). Khi xong: "tích cực/tiêu cực trên N test case", N tính bằng máy. Không dán log dài. Không cảnh báo token trong chat.
- **Tự chủ:** không dừng hỏi về hướng đi; hướng mới ghi vào hồ sơ riêng trong `ideas/` + backlog xếp hạng; chỉ chạy việc thuộc tối đa 3 hướng ACTIVE đã chọn. Chỉ hỏi khi vướng môi trường (không GPU, kẹt hàng đợi mọi tài khoản, license/luật thi, hết quota) hoặc cần thêm tài khoản Kaggle.
- **Không chạy lại** cái đã có số hợp lệ (kể cả bên trong một benchmark: chỉ chạy cửa sổ/lớp/cấu hình còn thiếu).
- **Ý tưởng mới → thư mục `ideas/NN-ten/`** theo [templates/IDEA_TEMPLATE.md](templates/IDEA_TEMPLATE.md) ngay khi mở; **`FREEZE.md` với dự đoán có khoảng số trước khi chạy** ([mẫu](templates/FREEZE_TEMPLATE.md)).
- **Mục tiêu và tiêu chí:** viết ra ít nhất 20 bài báo A* độc lập và hướng tới khả năng accept NeurIPS 70–90%, đánh giá thẳng thắn; đây là mục tiêu tham vọng, không phải bảo đảm. Ngang/vượt vài chỉ số bài gốc chỉ là mốc sàng lọc kỹ thuật, chỉ G6 mới đủ chuẩn nộp. Số đã khai báo dùng lại, không reproduce; số thiếu thì reproduce theo mô tả. Toán và hiểu bản chất mô hình là nền tảng, ít phụ thuộc chạy kiểm chứng.
- **Chấm:** PASS / PARTIAL / NOT YET / FAIL. FAIL chỉ khi rất tiêu cực *sau khi* soát code (chiều, đơn vị, dữ liệu, baseline) và thử ít nhất một thiết lập khác. Hơi âm → biến thể có lý do, chạy lượt sau. Lỗi kỹ thuật ≠ FAIL khoa học. Không đổi endpoint sau khi thấy số.
- **Rà code trước mỗi batch** (cờ CLI có được tôn trọng, glob đệ quy, tính thừa, ép kiểu bão hoà, fail-closed) — checklist ở [docs/optimization-and-quantization-engineering.md §8](docs/optimization-and-quantization-engineering.md).
- **Chất lượng bằng chứng:** baseline mạnh (kể cả một hằng số tốt), cùng ngân sách byte, nhiều seed, chỉ số đầu-cuối (PPL WikiText‑2 + C4 theo giao thức GPTQ), báo "x/y" + trung vị gain ghép cặp, không coi cặp lồng nhau là độc lập. Phân biệt lỗi số (fp16 overflow/NaN) với lỗi thuật toán trước khi kết luận.
- **Prior art trước khi gọi là đóng góp:** tìm theo phương pháp *và* hiện tượng, đọc toàn văn bài gần nhất, ghi nguyên văn truy vấn, ghi ngay báo cáo của subagent. Không bịa trích dẫn. Không hứa "90 % accept".
- **Paper + REPRODUCE chỉ viết một lần khi xong cả hướng** (quy tắc #27).

- **Checkpoint:** ghi ngay phát hiện/sự cố; sau tối đa 3 bước có ý nghĩa hoặc ranh giới an toàn sau 30 phút, sau batch/trước gate/chuyển hướng/handoff, tổng hợp delta. Lỗi tổng quát về Research-Experience main; findings I0–I4, proof/evidence, novelty, dependency và paper plan ở repo đề tài; commit/read-back hoặc pending. Chỉ 2–3 hướng ACTIVE, không viết paper/REPRO trước G6. Xem [research memory](docs/research-memory-protocol.md).

- **Vòng lặp tự chủ:** tự nghĩ ý tưởng, toán/prior art, code/test, chạy local/Kaggle CPU/GPU khi cần, lấy kết quả, phân tích và tiếp tục cải tiến ngay, không đợi prompt vòng sau. Dừng thành công chỉ khi có căn cứ đạt mục tiêu NeurIPS 70–90% hoặc Q1 90% nếu người dùng yêu cầu; G6/T70 không tự bằng xác suất. Trước cạn token/context lưu checkpoint; khi runtime thực sự khôi phục, tự nối đúng bước, không chạy trùng job. Tạm dừng khi giới hạn thực tế, user stop hoặc blocker/no feasible action; không hứa tự chạy nền. Xem master prompt §1.2 và #64–68.

## Chạy và tính toán

**Chế độ điều phối tập trung ReImple (áp dụng cho mọi tài khoản trong pool):** [ReImple](https://github.com/lhaochen118-ship-it/ReImple) là đường duy nhất cấp lease/submit/poll/collect; [ReImple-Lab](https://github.com/lhaochen118-ship-it/ReImple-Lab) lưu kết quả theo branch TOPIC / folder DIRECTION / runs/PROCESS_ID. Đọc [hướng dẫn worker](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/WORKERS.md) và [resource model](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/RESOURCE_MODEL.md). Không xin/đọc token pool trong Agent, không tự push Kaggle, không dùng ledger/queue_guard cục bộ để cấp slot hoặc đổi tài khoản. Khi hệ thống chưa nghiệm thu, làm offline/local và lưu job chờ; không bypass. Mọi hướng dẫn push trực tiếp trong tài liệu cũ chỉ là kinh nghiệm lịch sử hoặc áp dụng cho môi trường cô lập ngoài pool, có quyền riêng và được xác nhận không tranh chấp.
- CPU local trước (unit test, mô hình tí hon, kiểm Monte Carlo, audit); GPU Kaggle chỉ khi giảm thời gian thực. `export OPENBLAS_NUM_THREADS=1` khi chạy nhiều tiến trình; một job mô hình nặng một lúc trên host 15 GB; lệnh dài đặt timeout dài / chạy nền.
- Kaggle: trong hệ thống ReImple, đăng ký process, yêu cầu lease, gửi job spec qua mailbox; coordinator giữ token, đối chiếu quota/identity và thực hiện submit. Mỗi tài khoản **tối đa 3 CPU + 1 GPU Commit** (kể cả reserved/queued/unknown); T4 ×2 là một GPU Commit. Chỉ dùng RTX PRO 6000 theo grant thực tế, competition sources/machine shape đã xác minh và mục đích cho phép. Không tự cancel/retry job không rõ trạng thái. Xem [resource allocation](docs/resource-allocation.md). Các mẹo CLI lịch sử chỉ dùng để tham khảo trong môi trường cô lập ngoài pool.
- Mỗi lượt ghi kết quả ngay (jsonl), kèm lệnh chính xác, seed, phiên bản, SHA‑256 dữ liệu; kiểm ngân sách giờ trước mỗi lượt (`SKIP (time budget)`).

## Trước mỗi commit / push
```bash
python tools/ideas_check.py                 # cấu trúc ideas/ và link nội bộ
python experiments/verify_claims.py         # khi đã có (copy từ tools/audit/verify_claims_template.py): mọi số trong docs khớp dữ liệu thô
QQ_ACCOUNT_NAMES="<tên tài khoản từ chat>" bash tools/audit/secret_scan.sh   # phải "clean"
git diff --stat
```
- Commit kèm dữ liệu thô và kết quả âm; lượt hỏng vào `results/**/failed_runs/`. Không commit token, tên tài khoản, PDF bài báo, activation/cache mô hình, thư mục kernel sinh ra.
- Kiểm checkpoint mới nhất, sổ finding và paper plans của đề tài; commit/receipt hoặc pending đúng repo, kiểm source coverage, ID/link, novelty/evidence, dependency/overlap.
- Kiểm các incident mới đã được ghi và đồng bộ về Research-Experience (hoặc có CENTRAL_SYNC_PENDING và lý do); không để lỗi đã biết tái diễn âm thầm.
- Cập nhật Research-Experience trên main; repo đề tài làm trên nhánh được giao, không tạo PR khi chưa được yêu cầu, không force-push. Kết thúc commit bằng các dòng attribution theo hướng dẫn của phiên.
- Khi người dùng hỏi "còn thiếu gì không?": chạy kiểm toán cơ học ở [docs/management-and-coordination.md §5](docs/management-and-coordination.md), không rà theo trí nhớ.

- **Đánh giá xứng đáng NeurIPS:** đọc [chuẩn NeurIPS](docs/neurips-readiness-assessment.md); so contribution thực chất với closest work, NeurIPS/A* tiêu biểu và A/B/Q1 liên quan. Ghi T70 và forecast riêng, không biến rank/score thành xác suất. Lưu assessment trong repo đề tài trước G5/G6, theo #60–62.

- **Không tự ý dừng nghiên cứu khi còn khả năng thực thi và chưa đạt chất lượng yêu cầu.** Khi mục tiêu chưa đạt, phải tự chọn và thực hiện ngay bước nghiên cứu hữu ích tiếp theo, không kết thúc chỉ vì đã hoàn thành một batch, có kết quả khả quan, đạt mốc trung gian, gửi báo cáo, lập kế hoạch hoặc cần thử hướng khác. Nếu một hướng bế tắc, chuyển sang phép chứng minh, kiểm chứng, phân tích kết quả, tối ưu, prior art hoặc hướng BACKLOG khả thi trong phạm vi được giao; không coi một job đang chờ là lý do dừng toàn bộ. Trước khi kết thúc phiên, kiểm tra còn công việc khả thi hay không; nếu còn, thực hiện tiếp. Chỉ tạm dừng khi thực sự cạn ngữ cảnh/giới hạn thực thi, người dùng yêu cầu dừng, hết nguồn lực được phép hoặc mọi hành động hữu ích trong phạm vi đều bị chặn. Ghi bằng chứng blocker, phương án đã xét và bước khôi phục; không bịa lý do dừng, không chạy lặp vô ích, không hạ chuẩn chất lượng hoặc gán xác suất accept thiếu căn cứ. Checkpoint để tiếp tục khi phiên thực sự được khôi phục.

- **Mất kết nối Kaggle/DNS/API:** thử 2–3 lần rồi chuyển offline/local, tiếp tục toán/code/CPU nhỏ; ghi đủ GPU/remote jobs vào NEXT_RUNS.md, DEFERRED_CONNECTIVITY. Khi phục hồi tự đối chiếu job cũ và gom chạy theo đợt trong giới hạn slot. Không dừng toàn bộ, không giả số liệu (#68).


### Chế độ sinh ý tưởng tùy chọn của người dùng
Mỗi process trong ReImple có thể được người dùng chọn `gpt-work-web` hoặc `gpt-chat-web`. Khi GPT Work hết hạn mức, người dùng có thể đổi sang GPT Chat cho cùng task; giữ process ID, brief, ReGuide SHA và checkpoint đã xác minh, tăng attempt/revision để chặn phản hồi cũ. Khi Work khả dụng, chọn lại Work. Agent code/compute tiếp tục độc lập; không thay lease/Kaggle job, không vượt WIP cap. Tuân thủ [giao thức IDEA_MODES của ReImple](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/IDEA_MODES.md). Không tự đổi model nếu người dùng chưa chọn; không yêu cầu API key GPT/Claude hoặc giả định khả năng kích hoạt lại phiên web hay reset quota tự động.
