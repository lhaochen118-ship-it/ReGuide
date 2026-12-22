# Quy trình phân bổ tài nguyên: tài khoản Kaggle, CPU/GPU, phiên Claude

Phạm vi: chỉ kinh nghiệm thực thi, cấu hình kỹ thuật, giới hạn lập lịch do người dùng đặt và lỗi/cách sửa có giá trị thực tế. Không chủ động đọc, tìm hay lưu quy định chung của Kaggle; chỉ kiểm điểm tối thiểu cần thiết khi quyền hoặc giới hạn thực tế trực tiếp ảnh hưởng tác vụ (#63).


Quy định của người dùng (21/12/2026) cộng với kinh nghiệm đo được ở QuantizeMath. Áp dụng cho **mọi repo nghiên cứu**. Phần nào là quy định của người dùng thì ghi "(quy định)". Phần nào chưa đo thì ghi "chưa đo", không đoán.

**Chế độ điều phối tập trung ReImple (áp dụng cho mọi tài khoản trong pool):** [ReImple](https://github.com/lhaochen118-ship-it/ReImple) là đường duy nhất cấp lease/submit/poll/collect; [ReImple-Lab](https://github.com/lhaochen118-ship-it/ReImple-Lab) lưu kết quả theo branch TOPIC / folder DIRECTION / runs/PROCESS_ID. Đọc [hướng dẫn worker](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/WORKERS.md) và [resource model](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/RESOURCE_MODEL.md). Không xin/đọc token pool trong Agent, không tự push Kaggle, không dùng ledger/queue_guard cục bộ để cấp slot hoặc đổi tài khoản. Khi hệ thống chưa nghiệm thu, làm offline/local và lưu job chờ; không bypass. Mọi hướng dẫn push trực tiếp trong tài liệu cũ chỉ là kinh nghiệm lịch sử hoặc áp dụng cho môi trường cô lập ngoài pool, có quyền riêng và được xác nhận không tranh chấp.

## 0. Hợp đồng điều phối đa tiến trình (2026-12-22)
- Một account identity thực tế chỉ được giữ bởi một process trong hệ thống tại cùng thời điểm. Alias là khóa nối Secret, không phải mặc định một tài khoản độc lập. Nếu nhiều token cùng user_id, dùng chung lease và quota. Không dùng thêm tài khoản để vượt giới hạn của provider.
- Coordinator dùng nhánh reimple-state với RESOURCE_STATE.json làm nguồn chuẩn; ACCOUNTS.csv chỉ là view, không sửa trực tiếp. Cấp phát nguyên tử, giữ reservation trước push, cập nhật trạng thái theo các chuyển tiếp và poll provider. Agent dùng mailbox và heartbeat, trả lease khi không dùng.
- Giới hạn 3 CPU + 1 GPU Commit/tài khoản không đổi. Số phiên trong bảng có thể lớn hơn nếu quan sát thật; không mở thêm vượt ngưỡng. Xếp GPU trước theo số phiên GPU, rồi CPU, quota đủ và quyền; CPU theo tải CPU. Unknown không phải 0; large-scale cần quota đã kiểm cùng dự phòng. Smoke vẫn tôn trọng quota và grant.
- Tài khoản dùng chung chỉ được cấp khi có phối hợp với bên ngoài và kiểm kê provider đủ; không thể bảo đảm khóa toàn provider chỉ bằng GitHub. Trạng thái bên ngoài chưa rõ => không cấp. Lease hết hạn/Agent hết token không đồng nghĩa job kết thúc; drain và xác minh terminal/output trước trả.
- Mọi push/cancel/retry trong hệ thống phải qua coordinator. Không sử dụng ngưỡng queue cũ như lệnh tự động xóa, không retry unknown. Điều kiện giới hạn theo ngày và grant RTX phải được thực thi; nếu không chứng minh được hard cutoff thì hoãn.
- Chưa nghiệm thu live: chạy mock/test theo tài liệu ReImple, chỉ mở live khi có evidence. Giữ tối đa 3 hướng ACTIVE, nhiều process có thể phục vụ cùng một hướng. Giữ checkpoint và job ID ổn định qua gián đoạn.

## 1. Thứ tự chọn nơi chạy

1. **CPU local** (container của phiên, 4 vCPU / 15 GB): unit test, Monte Carlo nhỏ, audit, tổng hợp số, kiểm toán tài liệu, mô hình tí hon. Mỗi lúc một job nặng; `OPENBLAS_NUM_THREADS=1` khi chạy nhiều tiến trình.
2. **Kaggle CPU session** (4 lõi / ~30 GB RAM, không tốn giờ GPU): job CPU nặng RAM, chứng chỉ fp64, nhiều cấu hình độc lập. Mỗi kernel chạy `par` tiến trình × `cpu // par` luồng.
3. **Kaggle GPU**: mô hình 1–70B end-to-end, PPL, đo kernel GPU. Chọn loại GPU theo §3.

Chỉ dùng Kaggle khi tổng thời gian (xếp hàng + tải dữ liệu + chạy) ngắn hơn chạy local (quy tắc #24). Trong lúc Kaggle chạy, việc nhẹ chạy local song song.

## 2. Số phiên mỗi tài khoản (quy định)

- **Mỗi tài khoản Kaggle được phép: tối đa 3 CPU Commit sessions + 1 GPU Commit session tại một thời điểm.** Dùng nhiều hơn dễ bị treo/chậm hàng đợi theo kinh nghiệm; đây không phải cam kết về giới hạn chính thức của Kaggle. Tính tất cả commit đang RESERVED/QUEUED/STARTING/RUNNING/chưa xác minh terminal, không chỉ job đã bắt đầu chạy. Một phiên T4 ×2 là một GPU Commit session. Tuân thủ điều khoản, grant, quota và giới hạn thật; nếu thấp hơn thì dùng giới hạn thấp hơn.
- Với N tài khoản thì trần là 3N kernel CPU + N kernel GPU cùng lúc. QuantizeMath có 4 tài khoản, tức 12 CPU + 4 GPU. Wave 5 dùng 13 kernel (3+3+3+2 và 1+1): xong trong 92 phút, so với tổng 8.7 giờ lệnh, tức nhanh hơn khoảng 5.7×.
- Nếu cần thêm tài nguyên được phép và phù hợp điều khoản, hỏi người dùng theo quy tắc #7; không dùng tài khoản để lách giới hạn.

## 3. Chọn GPU: RTX PRO 6000 hay T4 ×2 (quy định + ước lượng)

| | RTX PRO 6000 | T4 ×2 |
|---|---|---|
| VRAM | 96 GB, một vùng nhớ | 2 × ~14.56 GiB, **không** tự gộp thành một vùng |
| Hàng đợi | dễ treo 20–30 phút | thường chạy ngay |
| Ngưỡng treo (quy định) | **> 30 phút** → huỷ + đẩy lại | **> 15 phút** → huỷ + đẩy lại |
| Sau 3 lần vẫn treo | chuyển sang tài khoản khác, lặp lại quy trình | chuyển sang tài khoản khác, lặp lại quy trình |
| Internet | kernel theo grant cuộc thi **không có internet** (quan sát) | có internet |
| bf16 | có | không native trên T4 (fp16 hoặc fp32) |

**Cách chọn:** ước lượng `T = t_queue + t_load + t_run` cho mỗi loại rồi chọn T nhỏ hơn. `t_queue` lấy theo bảng trên (RTX ≈ 25 phút, T4 ≈ 0), `t_run` lấy từ các lượt đã đo (`quant_min`, `total_min`, `peak_gb` trong `results.jsonl`).
- Chọn **T4 ×2** khi mô hình đã lượng tử hoặc fp16 vừa 1 GPU (≤ ~13 GB kể cả activation), hoặc chia được theo lớp. Đây là trường hợp của mọi lượt GPTQ 7B trong QuantizeMath.
- Chọn **RTX PRO 6000** khi mô hình hoặc activation không vừa 2×T4 kể cả khi chia theo lớp: MoE lớn (Qwen‑MoE, Mixtral), 7B+ fp32 toàn mô hình, batch dài cần > 28 GB một khối. Chọn cả khi một lượt dài mà RTX rút ngắn hơn 30 phút so với T4.
- **Kiểm trước khi chọn cách dùng 2 T4** (bắt buộc):
  - *Data parallel*: mỗi GPU một bản mô hình, chia batch/cửa sổ/cấu hình. Dùng khi mô hình vừa một GPU. Đơn giản nhất: **hai tiến trình độc lập, `CUDA_VISIBLE_DEVICES=0` và `=1`, mỗi tiến trình một nửa danh sách lượt**. Không cần đồng bộ, gần gấp đôi throughput.
  - *Model parallel* (chia lớp): `device_map="auto"` / `max_memory` chia lớp qua hai GPU. Dùng khi mô hình không vừa một GPU. **Không copy GPU↔GPU trực tiếp trên T4×2**: đã gây illegal memory access, phải đi qua CPU (`mv()` trong `qcal_e2e_gpu.py`). MoE nhỏ thì chạy `single_gpu`.
  - Ghi lựa chọn và lý do (bộ nhớ đỉnh dự kiến mỗi GPU) vào FREEZE.md của lượt.
- **Tận dụng batch:** tăng batch tới khi `peak_gb` ≈ 85–90 % VRAM, đo trên lượt đầu và ghi lại. Với RTX, ưu tiên ghép nhiều cấu hình vào một kernel để bù thời gian xếp hàng. Không đổi batch giữa các phương pháp được so sánh nếu batch ảnh hưởng kết quả số (ví dụ ước lượng Hessian).

## 4. GPU RTX PRO 6000 theo grant cuộc thi: cách dùng và metadata

Nguồn: `[QM-G] docs/HANDOFF.md` §12 (quan sát kernel của một dự án khác của người dùng); Kaggle CLI 2.2.5 (`kaggle/api/kaggle_api_extended.py`).

- **Quyền dùng:** GPU này được cấp cho tài khoản đã tham gia một competition có grant. Kernel phải gắn competition đó và chạy **không có internet**. Trước khi dùng, hỏi người dùng tài khoản nào có grant và slug của cuộc thi. Không đoán, và không dùng cho việc trái luật cuộc thi.
- **Tên máy (`machine_shape`) không có sẵn trong CLI.** CLI 2.2.5 chỉ nêu `NvidiaTeslaT4` (T4 ×2) và `TpuV5E8`. `--accelerator X` được ghi thẳng vào `machine_shape` (dòng `request.machine_shape = acc …`). **Cách lấy chính xác:**
  ```bash
  export KAGGLE_API_TOKEN=$(cat /root/.kaggle_<acc>/access_token)
  kaggle kernels pull <acc>/<kernel-đã-chạy-trên-RTX> -p /tmp/ref -m   # -m: kèm kernel-metadata.json của server
  python3 -c "import json;m=json.load(open('/tmp/ref/kernel-metadata.json'));print(m.get('machine_shape'),m.get('competition_sources'),m.get('enable_internet'))"
  ```
  Ghi chuỗi `machine_shape` vừa đọc vào ghi chú môi trường của dự án, bỏ tên tài khoản đi. Không commit metadata gốc vì có tên tài khoản. Khi chuỗi đã biết thì đẩy bằng `kaggle kernels push -p DIR --accelerator <machine_shape>`.
- **Metadata cho kernel RTX** (`kernel-metadata.json`):
  ```json
  {"id": "<user>/<name>", "kernel_type": "script", "language": "python", "is_private": true,
   "enable_gpu": true, "enable_internet": false,
   "competition_sources": ["<slug-cuộc-thi-có-grant>"],
   "kernel_sources": ["<user>/<asset-kernel-chứa-trọng-số>"],
   "dataset_sources": [], "model_sources": [], "machine_shape": "<đọc từ kernel mẫu>"}
  ```
  `tools/kaggle/make_kernels.py` tự sinh metadata này từ job: `dict(..., accelerator="rtx", machine_shape="<chuỗi thật>", competition_sources=["<slug>"], kernel_sources=["<user>/<asset>"])`. Thiếu `machine_shape` hay `competition_sources` thì generator dừng và báo lỗi. Với RTX, `internet` mặc định là false. Đẩy bằng `tools/kaggle/queue_guard.sh rtx DIR ACC1 ACC2 …`: công cụ đọc `machine_shape` từ metadata.
- T4 ×2: chạy `smoke_test.py` một lần để in `peer_access_0_1`. Dù kết quả là True, vẫn không copy trực tiếp GPU↔GPU (đã gây illegal memory access); chuyển tensor qua CPU khi chia lớp.
- **Mẫu "asset kernel"** (vì kernel RTX không có internet):
  1. Một kernel **CPU có internet** tải trọng số và dữ liệu (HF, WikiText‑2, C4) thành **file thật** trong `/kaggle/working/` (không để symlink tới cache HF), rồi để công khai hoặc dùng chung trong các tài khoản.
  2. Kernel RTX gắn nó qua `kernel_sources`. Đọc từ `/kaggle/input/<asset-kernel>/…`, đặt `HF_HUB_OFFLINE=1`, `TRANSFORMERS_OFFLINE=1`.
  3. Ghi SHA‑256 của file trọng số và dữ liệu trong asset kernel, rồi kiểm lại trong kernel RTX trước khi chạy.
  4. Lần đầu chạy một kernel thăm dò ngắn (`smoke_test.py`: `nvidia-smi`, phiên bản, `free -g`, đĩa) trên RTX để biết image và driver, vì có thể khác T4.
- Hạn mức giờ của grant: **chưa đo**. Ghi vào sổ theo dõi (§5) khi biết.

## 5. Sổ theo dõi tài khoản và kernel

- Sổ đặt **ngoài repo**: `/root/.kaggle_ledger.tsv`, chmod 600, có tên tài khoản. Công cụ: `tools/kaggle/ledger.py`.
  - `ledger.py add <acc> <kernel> <cpu|t4|rtx> <est_h>` **trước** khi push: giữ chỗ có khóa file, trả mã 2 nếu tài khoản đã đủ phiên.
  - `ledger.py done [<acc>/]<kernel> <giờ_thật>` khi kernel dừng; cần `<acc>/` nếu nhiều tài khoản có cùng tên kernel.
  - `ledger.py status` in giờ GPU đã dùng trong tuần (tính từ **thứ Bảy 00:00 UTC**, theo `refreshAt` mà `kaggle quota` trả về ngày 22/12/2026) và số phiên đang chạy của từng tài khoản.
  - `ledger.py pick <cpu|t4|rtx> <est_h>` chọn tài khoản còn chỗ (≤ 3 CPU, ≤ 1 GPU đang chạy) và còn nhiều giờ GPU nhất (hạn mức T4 ~30 giờ/tuần/tài khoản).
- Trong repo chỉ ghi **tên kernel**, loại máy và kết quả (HANDOFF / NEXT_RUNS), không ghi tên tài khoản. Phiên sau cần tải output thì xin người dùng token của đúng tài khoản. Người dùng biết tài khoản nào chạy kernel nào.
- Đầu mỗi lượt chạy `ledger.py status`. Một tài khoản đã dùng ≥ 27 giờ GPU trong tuần thì không đẩy kernel GPU dài vào đó nữa.

## 6. Xếp job vào tài khoản

1. Lập danh sách lượt còn thiếu (không chạy lại số đã có, quy tắc #22), mỗi lượt có `est_min` và bộ nhớ đỉnh dự kiến.
2. Gom lượt thành kernel. Mỗi kernel ≤ 11.3 giờ (`budget_h`) và có `SKIP (time budget)`. RAM đỉnh < 30 GB (CPU). VRAM đỉnh < 90 % (GPU). Lượt chung dữ liệu hay mô hình thì gom chung để khỏi nạp lại.
3. Xếp **dài trước** (LPT): sắp kernel theo thời gian giảm dần, mỗi kernel vào tài khoản còn chỗ và đang có tổng giờ thấp nhất (`ledger.py pick`). Kernel GPU dài ưu tiên tài khoản còn nhiều giờ GPU nhất.
4. Chỉ đẩy task đủ điều kiện thuộc 2–3 hướng ACTIVE, trong giới hạn §2, sau khi kiểm trạng thái thực tế và giữ slot. Dùng `tools/kaggle/queue_guard.sh` cho từng kernel GPU để áp ngưỡng treo §3 và tự chuyển tài khoản.
5. Một kernel OOM hay lỗi thì không chặn cả batch: runner bắt OOM theo lượt ([kaggle-compute-guide.md](kaggle-compute-guide.md) §7b). Lượt hỏng được xếp lại ở batch sau với cấu hình nhỏ hơn.

## 7. Theo dõi tiến độ

- Người dùng chỉ thấy **một dòng %**: `tools/kaggle/progress.sh START TONG_PHUT acc/k1 acc/k2 …` gồm mọi kernel của batch.
- `wait_done.sh` chạy tối đa 2 giờ mỗi lần (giới hạn công cụ nền), nên kernel dài phải bật lại nhiều lần. Sau mỗi kernel dừng: tải output ngay, chép vào `results/`, chạy tổng hợp, so với FREEZE.md.
- Kết thúc batch thì báo "tích cực / tiêu cực trên N test case", với N do máy đếm.

## 8. Nhiều phiên Claude cùng lúc

Đã xảy ra: một tiến trình khác của cùng phiên đẩy commit vào Research‑Experience trong lúc phiên này đang chép file, và lệnh `cp` đã ghi đè lên bản đó trong working tree (21/12/2026). Quy định:
- **Mỗi phiên một nhánh hoặc một thư mục `ideas/NN-…/` riêng.** Ghi phiên đang giữ thư mục đó vào dòng đầu mục Bàn giao (`Đang làm: <phiên/ngày>`). Không sửa thư mục do phiên khác giữ. Tài liệu dùng chung (`docs/`, `ideas/README.md`) sửa bằng commit nhỏ.
- **Trước khi ghi vào một repo:** `git fetch` + `git status` + `git log origin/<nhánh> -3`. Nhánh đã có commit lạ thì đọc trước, không `cp` đè cả cây, không `reset --hard`. Lỡ ghi đè thì đảo ngược đúng patch của mình (`git diff > p; git apply -R p`).
- **Push bị từ chối** vì nhánh có commit mới: `git fetch` + merge, không force-push.
- **Tên kernel có tiền tố theo hướng** (ví dụ `qq-r1-…`) để hai phiên không đẩy trùng tên. Mỗi phiên ghi kernel của mình vào sổ §5.
- Chia tài khoản giữa các phiên: phiên nào dùng tài khoản nào thì ghi vào sổ §5. Tổng số phiên của mọi phiên Claude cộng lại vẫn theo giới hạn §2.

## 9. Checklist trước khi đẩy một batch
- [ ] Đã rà code (optimization §8), FREEZE.md đã chốt dự đoán.
- [ ] `ledger.py status`: không tài khoản nào vượt 3 CPU + 1 GPU; giờ GPU còn đủ.
- [ ] Đã chọn loại GPU theo §3 và ghi lý do. Nếu dùng T4×2 thì đã ghi data parallel hay model parallel.
- [ ] Kernel RTX: đã có `machine_shape` thật, `competition_sources`, asset kernel, `enable_internet=false`, kiểm SHA.
- [ ] Mỗi kernel ≤ 11.3 giờ, có `SKIP (time budget)`, bắt OOM theo lượt, ghi `peak_gb`.
- [ ] `queue_guard.sh` cho mọi kernel GPU; `progress.sh` cho cả batch.

## 10. Preflight Commit session và điều phối an toàn
Nguồn: yêu cầu người dùng ngày 21/12/2026. Dùng một coordinator và ledger chung có cơ chế giữ slot nguyên tử nếu nhiều process cùng launch; nếu các container không chia sẻ ledger/lock, chỉ coordinator được quyền push. Kiểm trạng thái provider (kể cả phiên mở ngoài tool) và quota trước mỗi lần push; đặt reservation trước push, cập nhật sau phản hồi. Không coi timeout/push lỗi là chắc chắn chưa tạo commit: xác minh server, giữ slot nếu trạng thái UNKNOWN. Chỉ release sau khi server xác nhận terminal/canceled; không xóa kernel đã chạy/đã có output. Retry trong giới hạn, có backoff; không dùng nhiều tài khoản để vượt quota, điều khoản hoặc restriction. Sổ cục bộ hiện có chỉ là công cụ hỗ trợ, không tự phát hiện phiên từ server hoặc container khác. [Incident RE-20261221-001](../lessons/RE-20261221-001-kaggle-ledger.md) ghi hạn chế đã phát hiện; áp dụng preflight cho tới khi có guard được kiểm chứng.

### Dual T4 và batch size
Thăm dò VRAM từng GPU, topology/P2P, peak activation và workspace; dùng hai worker độc lập hoặc data parallel khi mô hình vừa một GPU; dùng model/tensor/pipeline parallel hoặc sharding hợp lệ nếu không vừa. VRAM không tự gộp; kiểm copy/communication và so với GPU lớn khi được phép. Pilot batch size theo throughput thực, headroom và reference equivalence; batch lớn nhất vừa VRAM chưa chắc nhanh nhất. Ghi batch, throughput, utilization, peak mỗi GPU, queue/load/run/retrieval và độ chính xác. Không hy sinh độ chính xác hoặc giao thức đóng băng. Mọi lỗi ghi về [error-learning protocol](error-learning-protocol.md).

## 11. Chuyển offline khi mất kết nối
**Mất kết nối không phải lý do dừng nghiên cứu:** nếu Kaggle, DNS, API, internet hoặc môi trường tính toán không kết nối được sau 2–3 lần thử có giới hạn (tối đa 3 lần cho cùng sự cố, dừng sớm nếu lỗi rõ ràng không thể sửa trong phiên), chuyển ngay sang chế độ offline/local. Không tốn token retry liên tục. Tiếp tục chứng minh, phát triển ý tưởng, viết/tối ưu code, chạy CPU local và kiểm thử nhỏ khi khả thi, phân tích artifact đã có, chuẩn bị thí nghiệm. Ghi mọi thí nghiệm cần GPU hoặc CPU từ xa chưa chạy vào NEXT_RUNS.md của hướng ACTIVE, trạng thái DEFERRED_CONNECTIVITY, kèm run ID ổn định, giả thuyết/FREEZE, code/config hash, dataset/model revision, lệnh chính xác, thiết bị, ngân sách, dependency, tiêu chí kiểm chứng, priority và output dự kiến. Không giả kết quả hoặc thay CPU pilot cho bằng chứng GPU cần thiết. Ghi sự cố và biện pháp phục hồi một lần, không log lặp; checkpoint cả danh sách chờ. Khi kết nối thực sự phục hồi trong phiên hiện tại hoặc phiên sau, tự đối chiếu job đã submit/UNKNOWN, bỏ job trùng hoặc đã hoàn tất hợp lệ, kiểm điều kiện FREEZE và slot, rồi gom các job đủ điều kiện thành một đợt chạy có tổ chức theo dependency và giới hạn 3 CPU Commit + 1 GPU Commit mỗi tài khoản được phép, không đẩy vượt giới hạn đồng thời. Tự thu kết quả, kiểm chứng và cập nhật trạng thái. Chỉ thử lại kết nối tại mốc hợp lý (batch/checkpoint/phiên mới), không ngắt công việc offline để retry liên tục. Không giả định có runtime nền. Nếu GitHub cũng mất kết nối, lưu hồ sơ vào workspace được phép và đánh dấu pending sync.
