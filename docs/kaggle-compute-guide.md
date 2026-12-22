# Hướng dẫn dùng Kaggle CPU/GPU (và CPU local)

Phạm vi: chỉ kinh nghiệm thực thi, cấu hình kỹ thuật, giới hạn lập lịch do người dùng đặt và lỗi/cách sửa có giá trị thực tế. Không chủ động đọc, tìm hay lưu quy định chung của Kaggle; chỉ kiểm điểm tối thiểu cần thiết khi quyền hoặc giới hạn thực tế trực tiếp ảnh hưởng tác vụ (#63).


Tổng hợp từ ~30 kernel đã chạy thật trong QuantizeMath (GPTQ trên OLMoE/Qwen bằng T4, CASS-Q trên CPU session, kernel Triton/CUDA Graph trên T4). Ký hiệu nguồn ở [working-rules.md](working-rules.md). **Không bao giờ ghi token hay tên tài khoản Kaggle vào repo.**

---

**Chế độ điều phối tập trung ReImple (áp dụng cho mọi tài khoản trong pool):** [ReImple](https://github.com/lhaochen118-ship-it/ReImple) là đường duy nhất cấp lease/submit/poll/collect; [ReImple-Lab](https://github.com/lhaochen118-ship-it/ReImple-Lab) lưu kết quả theo branch TOPIC / folder DIRECTION / runs/PROCESS_ID. Đọc [hướng dẫn worker](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/WORKERS.md) và [resource model](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/RESOURCE_MODEL.md). Không xin/đọc token pool trong Agent, không tự push Kaggle, không dùng ledger/queue_guard cục bộ để cấp slot hoặc đổi tài khoản. Khi hệ thống chưa nghiệm thu, làm offline/local và lưu job chờ; không bypass. Mọi hướng dẫn push trực tiếp trong tài liệu cũ chỉ là kinh nghiệm lịch sử hoặc áp dụng cho môi trường cô lập ngoài pool, có quyền riêng và được xác nhận không tranh chấp.

## 1. Thiết lập tài khoản và token (không có secret trong repo)

Phần bên dưới là tư liệu kỹ thuật lịch sử cho adapter hoặc môi trường cô lập; không dùng để trực tiếp quản lý token/push khi tham gia pool.

- Người dùng cung cấp token (đã từng dán vào chat 4 cặp tài khoản + API token, và một HF token). Khuyến nghị người dùng xoay vòng token đã dán và lần sau cung cấp qua kênh an toàn.
- Lưu **mỗi tài khoản một file, quyền 600**, chỉ trong container:
  ```bash
  mkdir -p ~/.kaggle && umask 077
  printf '%s' "<TOKEN>" > ~/.kaggle/access_token            # tài khoản mặc định
  mkdir -p /root/.kaggle_<ten>; printf '%s' "<TOKEN>" > /root/.kaggle_<ten>/access_token
  chmod 600 ~/.kaggle/access_token /root/.kaggle_*/access_token
  ```
- **Chọn tài khoản bằng biến môi trường cho từng lệnh**: `export KAGGLE_API_TOKEN=$(cat /root/.kaggle_<ten>/access_token)`. Với Kaggle CLI 2.2.5, **`KAGGLE_CONFIG_DIR` bị bỏ qua** — đã từng đẩy nhầm kernel sang tài khoản mặc định vì điều này (`[QM-G] docs/HANDOFF.md` §7.1).
- Container là tạm thời: phiên mới **không có** các file token; phải xin lại người dùng. Kernel đang chạy vẫn tiếp tục trên Kaggle và output được giữ.
- HF token không cần cho mô hình công khai (tải ẩn danh). Mô hình có license (Llama‑3) cần người dùng chấp nhận license → hỏi người dùng (`HANDOFF.md` §8).
- Trước commit: `bash tools/audit/secret_scan.sh` + grep danh sách tên tài khoản (chỉ có trong chat) — phải rỗng, kể cả trong log tải về từ Kaggle.

## 2. Lệnh Kaggle CLI đã dùng

```bash
kaggle kernels push   -p DIR --accelerator NvidiaTeslaT4      # GPU; bỏ --accelerator cho CPU session
kaggle kernels status ACC/KERNEL                              # KernelWorkerStatus.QUEUED/RUNNING/COMPLETE/ERROR...
kaggle kernels output ACC/KERNEL -p DIR                       # CHỈ hoạt động sau khi kernel dừng
kaggle kernels logs   ACC/KERNEL                              # log JSON-stream, cũng chỉ đầy đủ sau khi dừng
kaggle kernels delete ACC/KERNEL -y                           # KHÔNG có lệnh cancel: huỷ = delete rồi push lại
```

- `kernel-metadata.json` đã dùng: `id="<user>/<name>"`, `kernel_type="script"`, `language="python"`, `is_private=true`, `enable_gpu` (true cho GPU), `enable_internet=true` (tải HF/C4 trực tiếp), `dataset_sources/kernel_sources/competition_sources/model_sources=[]`.
- Thư mục kernel sinh ra theo từng tài khoản (chứa tên tài khoản) **không commit**; tái tạo bằng generator.

## 3. Hai mẫu generator kernel (đã kiểm chứng)

**(a) Một script + JOB nhúng** (`[QM-R] experiments/kaggle/make_kernels.py`): pipeline tự chứa `qcal_e2e_gpu.py` có dòng `JOB = None  # replaced by make_kernels.py`; generator thay bằng `JOB = json.loads(repr(json.dumps(job)))`. Nhúng thẳng `json.dumps` vào Python gây `NameError: name 'null'` (commit `c1f1ef1`). Mỗi job là danh sách lượt có `est_min`, kernel có `budget_h`.

**(b) Tarball base64 + danh sách lệnh + chạy song song** (`[QM-C] research/cassq/kaggle/make_cassq_kernels.py`): nhúng `tar.gz` (mã + dữ liệu nhỏ) dạng base64, `pip install -q transformers==<pin>`, chạy `CMDS` với pool `PAR` tiến trình (mỗi tiến trình `cpu // PAR` luồng), stdout từng lệnh vào `out/cmdN.stdout`, ghi `progress.log` có **exit code từng lệnh**, cuối cùng **xoá thư mục mã** để output chỉ còn `out/` + `progress.log` (tải về nhanh).

Bản tổng quát hoá dùng cho repo này: [tools/kaggle/make_kernels.py](../tools/kaggle/make_kernels.py).

## 4. Môi trường Kaggle đã quan sát (12/2026)

| Mục | Giá trị quan sát | Nguồn |
|---|---|---|
| Image GPU | torch 2.11.0+cu130, transformers 5.20.2, Python 3.13 | `[QM-G] HANDOFF.md` §7.1 |
| GPU | 2× Tesla T4, ≈ 14.56 GiB mỗi GPU | như trên |
| CPU session | 4 lõi, ~30 GB RAM | `[QM-C] make_cassq_kernels.py`, D12 |
| Hạn mức GPU | ~30 giờ/tuần/tài khoản | `HANDOFF.md` §7.1 |
| Ngân sách thời gian đặt trong code | 11.3 h mỗi kernel (chừa biên dưới giới hạn phiên); kernel dài nhất chạy 10.8 h | `make_kernels.py`, `HANDOFF.md` §6 |
| `mamba_ssm`, `causal_conv1d` | không có trên CPU/Kaggle image ⇒ fallback PyTorch (đúng nhưng chậm) | `[QM-C] REPRODUCE.md` §11 |

Luôn chạy một **kernel thăm dò môi trường** trước job thật (in `nvidia-smi`, phiên bản torch/transformers, `free -g`, dung lượng đĩa, cấu trúc lớp mô hình trên `meta` device, tốc độ tải C4): [tools/kaggle/smoke_test.py](../tools/kaggle/smoke_test.py). Lưu ý: kernel thăm dò của QuantizeMath kẹt hàng đợi > 10 phút và bị xoá, không cho output — nên kiểm thăm dò trên CPU session nếu GPU đang kẹt.

## 5. Hàng đợi, theo dõi và tiến độ

- **CPU QUEUED quá 10 phút**: xác minh chưa chạy/chưa có output trước khi hủy/retry; ngưỡng GPU khác nhau như dưới đây. Không xóa job đang chạy/đã có output.
- **Quy định hàng đợi:** RTX PRO 6000 treo > 30 phút, T4 ×2 treo > 15 phút → huỷ + đẩy lại; 3 lần vẫn treo → tài khoản khác, lặp lại. CPU giữ 10 phút. Tự động bằng `tools/kaggle/queue_guard.sh KIND DIR ACC1 ACC2 …`. Mỗi tài khoản tối đa 3 phiên CPU + 1 phiên GPU. Quy trình đầy đủ: [resource-allocation.md](resource-allocation.md).
- [tools/kaggle/watch.sh](../tools/kaggle/watch.sh) `ACC KERNEL RUN_MINUTES`: đợi rời hàng đợi tối đa 10 phút (in `STILL_QUEUED_10MIN`), rồi theo dõi trong RUN_MINUTES và in các dòng tiến độ cuối từ log.
- [tools/kaggle/wait_done.sh](../tools/kaggle/wait_done.sh) `MAX_MIN ACC/K1 [ACC/K2 ...]`: thoát khi một kernel bất kỳ dừng.
- [tools/kaggle/progress.sh](../tools/kaggle/progress.sh) `START_EPOCH TONG_PHUT ACC/K1 ...`: **một dòng** thanh % theo thời gian (giới hạn 99 % khi còn chạy) + trạng thái từng kernel — đây là thứ duy nhất hiện cho người dùng trong lúc chạy.
- Bộ theo dõi nền trong container bị giới hạn ≤ 2 giờ mỗi lần (timeout tối đa 7 200 000 ms) ⇒ với kernel 10–11 giờ phải chạy lại `wait_done.sh` nhiều lần (`HANDOFF.md` §7.1).
- Kaggle không cho xem log khi đang chạy ⇒ script trong kernel tự ghi `/kaggle/working/progress.log` (dòng `[i/N] start/exit`, `DONE`, `SKIP (time budget)`, `diag layer i`) để đọc sau.

## 6. Sống sót qua giới hạn phiên và lỗi

- **Kiểm ngân sách trước mỗi lượt**: `if elapsed + est_min > budget: log("SKIP (time budget)")` — mất 2 lượt Qwen thay vì mất cả kernel.
- **Ghi kết quả từng lượt ngay khi xong** (append `results.jsonl`, file damping/diag riêng mỗi lượt) — kernel chết giữa chừng vẫn còn phần đã xong.
- **Tái dùng tính toán đắt giữa các kernel**: damping CV (~150 phút trên Qwen) lưu ra JSON, kernel sau nạp qua `rel_init`. Chia kernel dài (> 11 h) thành nhiều kernel nhỏ ngay từ đầu.
- **Chỉ chạy phần thiếu**: `--win_start`, `--layers`; seed theo chỉ số tuyệt đối để gộp nhất quán.
- Lượt hỏng: giữ log gốc trong `results/kaggle/failed_runs/<mô_tả>/` (ví dụ `olmoe_cross_gpu_copy_crash`, `olmoe_v1_batched_cholesky_crash`, `qwen7b_v1_oom_and_cholesky_fail`).
- **Nếu phiên Claude kết thúc khi kernel còn chạy** (`HANDOFF.md` §6): xin lại token của đúng tài khoản → `kaggle kernels status` → `output` → chép vào `results/` theo bảng đổi tên đã ghi sẵn trong handoff (`results.jsonl` → `<job>_results.jsonl`, `damping_*` → `<job>_damping/`, `diag_*` → `<job>_diag/`, `progress.log` → `<job>_progress.log`, stdout → `<job>_kernel_stdout.log`) → chạy script tổng hợp → so với dự đoán đã chốt. Người dùng biết tài khoản nào chạy kernel nào (tên không ghi trong repo).

## 7. Lỗi Kaggle GPU đã gặp

| Lỗi | Nguyên nhân | Sửa | Nguồn |
|---|---|---|---|
| CUDA illegal memory access khi chạy trên 2 GPU | copy trực tiếp GPU↔GPU trên T4×2 | hàm `mv()` đi vòng qua CPU; MoE dùng `single_gpu` | commit `04d8d65` |
| Illegal memory access trong `magma_spotrs_batched` | `cholesky_inverse` batched | lặp từng ma trận | `a130d95` |
| OOM "Tried to allocate 1.34 GiB" | thống kê K-fold cho d = 18 944 | fold đã xong đẩy sang RAM | `cc51cbd` |
| `cholesky failed` / PPL NaN | GPTQ‑1 % fp16 sinh Q NaN ở lớp 3 | damping ≥ 0.1, hoặc compute fp32 theo lớp | `HANDOFF.md` §5.4 |
| Exit 137 (OOM kill) ở CPU session | capture fp64 24 lớp + logits 32K | capture lớp cần thiết, chạy backbone không LM head; chạy lại local | `[QM-C] DECISION_LOG.md` D9 #2 |
| `NameError: null` | nhúng JSON như Python | `json.loads(repr(json.dumps(job)))` | `c1f1ef1` |

- **OOM trên Kaggle → chạy lại local với phạm vi hẹp hơn đã đăng ký**: `cassq-long` 32K bị exit 137 cả hai lệnh; chạy lại local với `--layers 0,6,12,18`, peak ≈ 9.1 GB (`free -m`), ghi rõ nguồn file trong REPRODUCE (`[QM-C] REPRODUCE.md`, `DECISION_LOG.md` D9). Lần thử local đầu tiên cũng chết vì cùng lý do (logits) trước khi sửa sang backbone ⇒ sửa nguyên nhân trước khi thử lại.
- Kernel được tạo **trước** một bản sửa lỗi (cận nhỏ hơn) phải được đánh dấu trong báo cáo, không lẫn với kết quả sau sửa (D9 note).

### 7b. Mẫu xử lý lỗi trong runner GPU và cảnh báo vô hại (kiểm toán log lần 3)
Nguồn: `[QM-G] experiments/kaggle/qcal_e2e_gpu.py` (vòng `for run in job["runs"]`), các `*_progress.log` / `*_kernel_stdout.log`.
- **Bắt `torch.cuda.OutOfMemoryError` theo từng lượt**: ghi dòng `OOM <run> <lỗi 200 ký tự>`, `del model; gc.collect(); torch.cuda.empty_cache()`, rồi `continue` ⇒ một cấu hình OOM không giết cả kernel 11 giờ. Lượt OOM được chạy bổ sung ở kernel sau với cấu hình nhỏ hơn.
- Mỗi dòng kết quả ghi `peak_gb` từng GPU (`torch.cuda.max_memory_allocated`), `quant_min`, `total_min` ⇒ có số liệu thật để đặt `est_min` cho lượt sau.
- Kết quả `DONE … nan` (PPL NaN) **không phải lỗi runner**: vẫn ghi dòng, rồi chẩn đoán lỗi số (fp16) bằng `diag=true` trước khi kết luận.
- Cảnh báo **vô hại**, không cần sửa: `Token indices sequence length is longer than the specified maximum…` (tokenize toàn văn rồi cắt cửa sổ); `torch_dtype is deprecated! Use dtype` (transformers mới; đổi sang `dtype=` khi pin phiên bản mới); `SyntaxWarning: invalid escape sequence` từ thư viện của image Kaggle.
- `Warning: You are sending unauthenticated requests to the HF Hub`: tải không token bị giới hạn tốc độ. Mô hình công khai vẫn tải được. Nếu cần token HF thì dùng Kaggle Secrets, **không** nhúng vào mã hay commit.

## 8. Phân bổ tài nguyên

- **Nhiều tài khoản song song**: 4 tài khoản, mỗi kernel dài một tài khoản; 12 kernel Wave 5 rải trên 4 tài khoản. Chỉ hỏi thêm tài nguyên được phép, đúng điều khoản khi cần (quy tắc #7).
- **Khi nào dùng Kaggle** (quy tắc #24): chỉ khi giảm thời gian thực sau khi tính cả xếp hàng + tải dữ liệu. Unit test, audit, checksum, phân tích dữ liệu đã có: CPU local. Mô hình 1–7B end-to-end, đo tốc độ kernel: Kaggle GPU. Nhiều job CPU nặng RAM (≤ 30 GB): Kaggle CPU session song song.
- **Chọn GPU**: T4 đủ cho LLM 7–8B theo lớp (2×T4 cho 7B fp16). Mô hình MoE lớn (Qwen‑MoE, Mixtral) hoặc 7B fp32 toàn mô hình cần GPU lớn hơn.
- **RTX PRO 6000 (96 GB)**: cách chọn, cách lấy `machine_shape` thật, metadata `competition_sources` / `kernel_sources` / `enable_internet=false`, mẫu asset kernel: [resource-allocation.md](resource-allocation.md) §3–§4.
- **Mẫu "asset kernel" cho GPU mạnh không có internet** (quan sát từ một dự án khác của người dùng, chưa dùng ở QuantizeMath, cần xác minh quyền): một kernel CPU có internet tải trọng số mô hình thành file thật, để công khai; các kernel GPU RTX PRO 6000 (96 GB, cấp qua competition grant, **không có internet**) gắn nó qua `kernel_sources` (`HANDOFF.md` §12).
- Model/dataset tải trực tiếp trong kernel từ HF (`enable_internet=true`) thay vì upload dataset riêng, trừ khi dữ liệu nhỏ có thể nhúng trong tarball (WikiText‑2 test parquet).
- Checkpoint công khai được tải và lượng tử hoá **ngay trong phiên Kaggle** thay vì mang cache riêng ra ngoài (`[QM-R] ideas/01-minimax-rotation/real-gemv/PUBLIC.md`).

## 9. CPU local (container của phiên Claude)

- Cấu hình đã gặp: 4 vCPU, 15 GB RAM, không GPU; Python 3.13, torch CPU build.
- **Lệnh nền mặc định bị dừng sau 30 phút** — một lượt end-to-end Granite (25–55 phút) đã mất vì điều này ⇒ đặt timeout dài hoặc `run_in_background` (`HANDOFF.md` §7.3).
- Mô hình/dữ liệu trong scratchpad mất khi container bị thu hồi; ghi lệnh tải chính xác vào `download_data.sh` + `requirements.txt` với phiên bản cụ thể.
- Một job nặng một lúc; `OPENBLAS_NUM_THREADS=1` khi chạy nhiều tiến trình; `HF_HUB_OFFLINE=1` khi cache đã có.
- Hàng đợi CPU bằng script (`pgrep -f` đợi tiến trình trước, rồi chạy lần lượt cấu hình) — mẫu ở `[QM-R] experiments/cpu_queues/queue.sh`.

## 10. Colab / cloud khác

QuantizeMath không dùng Colab hay cloud trả phí; mọi GPU đều là Kaggle T4. Nếu cần, áp dụng cùng nguyên tắc: generator tái tạo được, token ngoài repo, progress log, ngân sách giờ, ghi từng lượt.

## 11. Commit sessions và phòng tái diễn
Mỗi tài khoản được phép tối đa **3 CPU Commit sessions + 1 GPU Commit session cùng lúc**; nhiều hơn dễ bị treo hàng đợi theo kinh nghiệm. Tính cả reservation và queued/starting/running/unknown; T4 ×2 vẫn là một GPU session. Kiểm quota, quyền, điều khoản và trạng thái thật trước push; dùng coordinator chung, không coi ledger local là trạng thái server. Xem [resource allocation](resource-allocation.md) §10. Tận dụng batch size theo throughput và accuracy; dùng cả hai T4 khi có lợi bằng hai worker/data parallel hoặc sharding/model parallel, không giả định 32 GB VRAM hợp nhất. Mỗi OOM, queue stall, timeout, lỗi CUDA/API/numerics phải ghi root cause hoặc giả thuyết, fix, test, bài học tổng quát và commit về Research-Experience main theo [error-learning protocol](error-learning-protocol.md). Không công bố token hoặc tên tài khoản.
