# CLAUDE.md · Research-Experience

Kho **kinh nghiệm làm việc dùng chung** cho các dự án nghiên cứu Quantization / Efficient AI nhắm hội nghị hạng A* (NeurIPS/ICML/ICLR): quy tắc người dùng đã đặt, quy trình nghiên cứu, quản lý và điều phối nhiều phiên / tài khoản / subagent, kỹ thuật quantization và tối ưu, dùng CPU/GPU Kaggle, bài học từ lỗi. Nguồn: repo `lhaochen118-ship-it/QuantizeMath` (mọi nhánh, xem [docs/quantizemath-source-map.md](docs/quantizemath-source-map.md)) và các phiên làm việc sau đó (`Qualcomm-Quantization`). Khởi tạo một dự án mới từ repo này: [docs/new-project-bootstrap.md](docs/new-project-bootstrap.md).

Khi làm việc **trong repo này**: chỉ thêm/sửa kinh nghiệm, luôn kèm nguồn (`[QM-G]`/`[QM-R]`/`[QM-C]`/`[QM-S]` + đường dẫn, hoặc tên dự án + ngày). Không xoá kinh nghiệm cũ; nếu sai thì ghi đính chính bên cạnh.

## Chỉ thị thực thi ưu tiên · v2.3 (21/12/2026)
**Đọc [Autonomous Mathematical AI Research Agent](docs/autonomous-research-agent.md) trước khi ra quyết định nghiên cứu.** Đây là master prompt mới: mục tiêu danh mục ≥20 paper A* độc lập, khám phá toán học từ nguyên lý, cổng kiểm chứng, phản biện đối nghịch và đánh giá NeurIPS khách quan. Mục tiêu 70–90% là khát vọng, không phải xác suất đã biết. Khi nội dung cũ nói ngang vài chỉ số là đủ thành paper, hiểu là đủ qua sàng lọc kỹ thuật; chỉ G6 mới là submission-ready. Với nghiên cứu lý thuyết, yêu cầu bằng chứng phù hợp dạng đóng góp, không ép benchmark không liên quan. Giữ nguyên quy trình tiết kiệm tài nguyên, trung thực, bảo mật và nhánh được giao. Xem [portfolio template](templates/PORTFOLIO_TEMPLATE.md), [review template](templates/REVIEW_TEMPLATE.md). Nguồn: yêu cầu nâng cấp prompt ngày 21/12/2026.

**Giới hạn tập trung (yêu cầu mới 21/12/2026):** chỉ đào sâu đồng thời 2–3 hướng ưu tiên nhất, tối đa 3 trên toàn portfolio kể cả các phiên/subagent. Mọi ý tưởng tiềm năng còn lại tạo folder/hồ sơ riêng trong `ideas/`, ghi đầy đủ trực giác, cơ chế toán, mức ưu tiên, lý do hoãn và bước khôi phục, đưa vào BACKLOG. Chỉ promote khi có slot trống hoặc quyết định thay thế có căn cứ. Song song hóa công việc bên trong các hướng ACTIVE, không chạy hàng loạt hướng backlog. Ưu tiên quy định này hơn mọi câu cũ nói chạy tất cả hướng đồng loạt. Mục tiêu ≥20 paper là tích lũy qua nhiều đợt.

**Quy định kỹ thuật v2.2:** rà từng dòng code và sửa mọi lỗi/chỗ lãng phí đã phát hiện dù nhỏ nhất; dùng profiling + reference/regression test để chứng minh tối ưu không giảm chính xác. Tận dụng batch size và cả hai T4 bằng data parallel hoặc model parallel/sharding phù hợp; không coi VRAM tự gộp. Mỗi lỗi phải có nguyên nhân, cách sửa, kiểm chứng, bài học tổng quát và phòng tái diễn; commit bài học đã khử thông tin nhạy cảm về Research-Experience. Xem [bản đồ thực thi](docs/execution-map.md), [quy trình học từ lỗi](docs/error-learning-protocol.md) và [sổ lỗi](lessons/README.md).

**Checkpoint bộ nhớ khoa học v2.3:** ghi ngay insight/sự cố, sau tối đa 3 bước nghiên cứu có ý nghĩa hoặc ranh giới an toàn sau 30 phút, sau batch và trước gate/chuyển hướng/bàn giao, tự gom delta từ nguồn thật. Incident đã sanitize → Research-Experience; mọi finding lớn/nhỏ → repo đề tài research/contributions/ (ID, proof/evidence, novelty, I0–I4, dependency, paper role). Cập nhật research/paper-plans/ để dễ chọn workshop/subset, A/A* tổng quát hoặc nhiều paper độc lập không trùng lặp. Commit đúng repo, kiểm read-back, ghi pending nếu bị chặn. Đọc [research-memory protocol](docs/research-memory-protocol.md), [finding template](templates/FINDING_TEMPLATE.md) và [checkpoint](templates/RESEARCH_CHECKPOINT_TEMPLATE.md). Không viết paper sớm trái #27, không mở hơn 3 ACTIVE.

## Đọc trước khi làm (theo thứ tự)
0. [Bản đồ thực thi](docs/execution-map.md), master prompt và [sổ lỗi dùng chung](lessons/README.md) — đồng bộ bản mới nhất được phép, xác định quy trình và bài học cần áp dụng trước khi làm.
1. [docs/working-rules.md](docs/working-rules.md) — 59 quy tắc người dùng đã đặt và quy trình thực thi; bắt buộc. #31–#40 là [chỉ thị nghiên cứu chung 21/12/2026](docs/research-directive.md) (nguyên văn + giải thích), ưu tiên khi lệch với quy tắc cũ.
2. [ideas/README.md](ideas/README.md) — sổ tay ý tưởng, rồi hồ sơ đang làm và mục Bàn giao của nó.
3. Tuỳ việc: [research-playbook](docs/research-playbook.md) · [quản lý & điều phối](docs/management-and-coordination.md) · [kỹ thuật quantization & tối ưu](docs/optimization-and-quantization-engineering.md) · [Kaggle](docs/kaggle-compute-guide.md) · [phân bổ tài khoản/CPU/GPU/phiên](docs/resource-allocation.md) · [bài học](docs/lessons-learned.md).

## Cách làm việc (tóm tắt)
- **Giao tiếp:** tiếng Việt, ngắn. Trong lúc chạy chỉ hiện một dòng `%` (`tools/kaggle/progress.sh`). Khi xong: "tích cực/tiêu cực trên N test case", N tính bằng máy. Không dán log dài. Không cảnh báo token trong chat.
- **Tự chủ:** không dừng hỏi về hướng đi; hướng mới ghi vào hồ sơ riêng trong `ideas/` + backlog xếp hạng; chỉ chạy việc thuộc tối đa 3 hướng ACTIVE đã chọn. Chỉ hỏi khi vướng môi trường (không GPU, kẹt hàng đợi mọi tài khoản, license/luật thi, hết quota) hoặc cần thêm tài khoản Kaggle.
- **Không chạy lại** cái đã có số hợp lệ (kể cả bên trong một benchmark: chỉ chạy cửa sổ/lớp/cấu hình còn thiếu).
- **Ý tưởng mới → thư mục `ideas/NN-ten/`** theo [templates/IDEA_TEMPLATE.md](templates/IDEA_TEMPLATE.md) ngay khi mở; **`FREEZE.md` với dự đoán có khoảng số trước khi chạy** ([mẫu](templates/FREEZE_TEMPLATE.md)).
- **Mục tiêu và tiêu chí (v2.2):** viết ra ít nhất 20 bài báo A* độc lập và hướng tới khả năng accept NeurIPS 70–90%, đánh giá thẳng thắn; đây là mục tiêu tham vọng, không phải bảo đảm. Ngang/vượt vài chỉ số bài gốc chỉ là mốc sàng lọc kỹ thuật, chỉ G6 mới đủ chuẩn nộp. Số đã khai báo dùng lại, không reproduce; số thiếu thì reproduce theo mô tả. Toán và hiểu bản chất mô hình là nền tảng, ít phụ thuộc chạy kiểm chứng.
- **Chấm:** PASS / PARTIAL / NOT YET / FAIL. FAIL chỉ khi rất tiêu cực *sau khi* soát code (chiều, đơn vị, dữ liệu, baseline) và thử ít nhất một thiết lập khác. Hơi âm → biến thể có lý do, chạy lượt sau. Lỗi kỹ thuật ≠ FAIL khoa học. Không đổi endpoint sau khi thấy số.
- **Rà code trước mỗi batch** (cờ CLI có được tôn trọng, glob đệ quy, tính thừa, ép kiểu bão hoà, fail-closed) — checklist ở [docs/optimization-and-quantization-engineering.md §8](docs/optimization-and-quantization-engineering.md).
- **Chất lượng bằng chứng:** baseline mạnh (kể cả một hằng số tốt), cùng ngân sách byte, nhiều seed, chỉ số đầu-cuối (PPL WikiText‑2 + C4 theo giao thức GPTQ), báo "x/y" + trung vị gain ghép cặp, không coi cặp lồng nhau là độc lập. Phân biệt lỗi số (fp16 overflow/NaN) với lỗi thuật toán trước khi kết luận.
- **Prior art trước khi gọi là đóng góp:** tìm theo phương pháp *và* hiện tượng, đọc toàn văn bài gần nhất, ghi nguyên văn truy vấn, ghi ngay báo cáo của subagent. Không bịa trích dẫn. Không hứa "90 % accept".
- **Paper + REPRODUCE chỉ viết một lần khi xong cả hướng** (quy tắc #27).

## Chạy và tính toán
- CPU local trước (unit test, mô hình tí hon, kiểm Monte Carlo, audit); GPU Kaggle chỉ khi giảm thời gian thực. `export OPENBLAS_NUM_THREADS=1` khi chạy nhiều tiến trình; một job mô hình nặng một lúc trên host 15 GB; lệnh dài đặt timeout dài / chạy nền.
- Kaggle: token chỉ trong container (`/root/.kaggle_<acc>/access_token`, chmod 600), chọn tài khoản bằng `KAGGLE_API_TOKEN=$(cat …)` (KAGGLE_CONFIG_DIR bị bỏ qua). Sinh kernel bằng `python tools/kaggle/make_kernels.py --jobs <jobs.py> OUTDIR USER JOB…`, push với `--accelerator NvidiaTeslaT4` cho GPU. Mỗi tài khoản được phép **tối đa 3 CPU Commit sessions + 1 GPU Commit session** tại cùng một thời điểm, gồm cả slot đã giữ và commit đang chờ/chạy; nhiều hơn dễ treo hàng đợi theo kinh nghiệm. Kiểm trạng thái thật + ledger trước push, không vượt quota hay điều khoản. GPU: **RTX PRO 6000 96 GB** (treo hàng đợi > 30 phút → huỷ, đẩy lại) hoặc **T4 ×2** (> 15 phút → huỷ, đẩy lại; 2 × 16 GB không gộp, phải kiểm data/model parallel). 3 lần vẫn treo → đổi tài khoản; CPU giữ 10 phút (`tools/kaggle/queue_guard.sh`, `tools/kaggle/ledger.py`, [resource-allocation.md](docs/resource-allocation.md)). Output chỉ tải được sau khi kernel dừng. Chi tiết: [docs/kaggle-compute-guide.md](docs/kaggle-compute-guide.md).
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
- Làm trên nhánh được giao, không tạo PR khi chưa được yêu cầu, không force-push. Kết thúc commit bằng các dòng attribution theo hướng dẫn của phiên.
- Khi người dùng hỏi "còn thiếu gì không?": chạy kiểm toán cơ học ở [docs/management-and-coordination.md §5](docs/management-and-coordination.md), không rà theo trí nhớ.
