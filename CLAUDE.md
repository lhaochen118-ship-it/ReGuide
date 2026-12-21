# CLAUDE.md · Research-Experience

Kho **kinh nghiệm làm việc dùng chung** cho các dự án nghiên cứu Quantization / Efficient AI nhắm hội nghị hạng A* (NeurIPS/ICML/ICLR): quy tắc người dùng đã đặt, quy trình nghiên cứu, quản lý và điều phối nhiều phiên / tài khoản / subagent, kỹ thuật quantization và tối ưu, dùng CPU/GPU Kaggle, bài học từ lỗi. Nguồn: repo `lhaochen118-ship-it/QuantizeMath` (mọi nhánh, xem [docs/quantizemath-source-map.md](docs/quantizemath-source-map.md)) và các phiên làm việc sau đó (`Qualcomm-Quantization`). Khởi tạo một dự án mới từ repo này: [docs/new-project-bootstrap.md](docs/new-project-bootstrap.md).

Khi làm việc **trong repo này**: chỉ thêm/sửa kinh nghiệm, luôn kèm nguồn (`[QM-G]`/`[QM-R]`/`[QM-C]`/`[QM-S]` + đường dẫn, hoặc tên dự án + ngày). Không xoá kinh nghiệm cũ; nếu sai thì ghi đính chính bên cạnh.

## Đọc trước khi làm (theo thứ tự)
1. [docs/working-rules.md](docs/working-rules.md) — 30 quy tắc người dùng đã đặt; bắt buộc.
2. [ideas/README.md](ideas/README.md) — sổ tay ý tưởng, rồi hồ sơ đang làm và mục Bàn giao của nó.
3. Tuỳ việc: [research-playbook](docs/research-playbook.md) · [quản lý & điều phối](docs/management-and-coordination.md) · [kỹ thuật quantization & tối ưu](docs/optimization-and-quantization-engineering.md) · [Kaggle](docs/kaggle-compute-guide.md) · [bài học](docs/lessons-learned.md).

## Cách làm việc (tóm tắt)
- **Giao tiếp:** tiếng Việt, ngắn. Trong lúc chạy chỉ hiện một dòng `%` (`tools/kaggle/progress.sh`). Khi xong: "tích cực/tiêu cực trên N test case", N tính bằng máy. Không dán log dài. Không cảnh báo token trong chat.
- **Tự chủ:** không dừng hỏi về hướng đi; hướng mới ghi vào `ideas/` + hàng đợi để chạy đồng loạt lượt sau. Chỉ hỏi khi vướng môi trường (không GPU, kẹt hàng đợi mọi tài khoản, license/luật thi, hết quota) hoặc cần thêm tài khoản Kaggle.
- **Không chạy lại** cái đã có số hợp lệ (kể cả bên trong một benchmark: chỉ chạy cửa sổ/lớp/cấu hình còn thiếu).
- **Ý tưởng mới → thư mục `ideas/NN-ten/`** theo [templates/IDEA_TEMPLATE.md](templates/IDEA_TEMPLATE.md) ngay khi mở; **`FREEZE.md` với dự đoán có khoảng số trước khi chạy** ([mẫu](templates/FREEZE_TEMPLATE.md)).
- **Chấm:** PASS / PARTIAL / NOT YET / FAIL. FAIL chỉ khi rất tiêu cực *sau khi* soát code (chiều, đơn vị, dữ liệu, baseline) và thử ít nhất một thiết lập khác. Hơi âm → biến thể có lý do, chạy lượt sau. Lỗi kỹ thuật ≠ FAIL khoa học. Không đổi endpoint sau khi thấy số.
- **Rà code trước mỗi batch** (cờ CLI có được tôn trọng, glob đệ quy, tính thừa, ép kiểu bão hoà, fail-closed) — checklist ở [docs/optimization-and-quantization-engineering.md §8](docs/optimization-and-quantization-engineering.md).
- **Chất lượng bằng chứng:** baseline mạnh (kể cả một hằng số tốt), cùng ngân sách byte, nhiều seed, chỉ số đầu-cuối (PPL WikiText‑2 + C4 theo giao thức GPTQ), báo "x/y" + trung vị gain ghép cặp, không coi cặp lồng nhau là độc lập. Phân biệt lỗi số (fp16 overflow/NaN) với lỗi thuật toán trước khi kết luận.
- **Prior art trước khi gọi là đóng góp:** tìm theo phương pháp *và* hiện tượng, đọc toàn văn bài gần nhất, ghi nguyên văn truy vấn, ghi ngay báo cáo của subagent. Không bịa trích dẫn. Không hứa "90 % accept".
- **Paper + REPRODUCE chỉ viết một lần khi xong cả hướng** (quy tắc #27).

## Chạy và tính toán
- CPU local trước (unit test, mô hình tí hon, kiểm Monte Carlo, audit); GPU Kaggle chỉ khi giảm thời gian thực. `export OPENBLAS_NUM_THREADS=1` khi chạy nhiều tiến trình; một job mô hình nặng một lúc trên host 15 GB; lệnh dài đặt timeout dài / chạy nền.
- Kaggle: token chỉ trong container (`/root/.kaggle_<acc>/access_token`, chmod 600), chọn tài khoản bằng `KAGGLE_API_TOKEN=$(cat …)` (KAGGLE_CONFIG_DIR bị bỏ qua). Sinh kernel bằng `python tools/kaggle/make_kernels.py --jobs <jobs.py> OUTDIR USER JOB…`, push với `--accelerator NvidiaTeslaT4` cho GPU. Hàng đợi > 10 phút → delete + push lại hoặc đổi tài khoản (`tools/kaggle/watch.sh`). Output chỉ tải được sau khi kernel dừng. Chi tiết: [docs/kaggle-compute-guide.md](docs/kaggle-compute-guide.md).
- Mỗi lượt ghi kết quả ngay (jsonl), kèm lệnh chính xác, seed, phiên bản, SHA‑256 dữ liệu; kiểm ngân sách giờ trước mỗi lượt (`SKIP (time budget)`).

## Trước mỗi commit / push
```bash
python tools/ideas_check.py                 # cấu trúc ideas/ và link nội bộ
python experiments/verify_claims.py         # khi đã có (copy từ tools/audit/verify_claims_template.py): mọi số trong docs khớp dữ liệu thô
QQ_ACCOUNT_NAMES="<tên tài khoản từ chat>" bash tools/audit/secret_scan.sh   # phải "clean"
git diff --stat
```
- Commit kèm dữ liệu thô và kết quả âm; lượt hỏng vào `results/**/failed_runs/`. Không commit token, tên tài khoản, PDF bài báo, activation/cache mô hình, thư mục kernel sinh ra.
- Làm trên nhánh được giao, không tạo PR khi chưa được yêu cầu, không force-push. Kết thúc commit bằng các dòng attribution theo hướng dẫn của phiên.
- Khi người dùng hỏi "còn thiếu gì không?": chạy kiểm toán cơ học ở [docs/management-and-coordination.md §5](docs/management-and-coordination.md), không rà theo trí nhớ.
