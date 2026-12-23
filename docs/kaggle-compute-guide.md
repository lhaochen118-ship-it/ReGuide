# Hướng dẫn dùng Kaggle CPU/GPU (và CPU local)

Phạm vi: kinh nghiệm thực thi và các giới hạn lập lịch của hệ thống; đọc khi chuẩn bị hoặc chẩn đoán compute.


Tổng hợp từ ~30 kernel đã chạy thật trong QuantizeMath (GPTQ trên OLMoE/Qwen bằng T4, CASS-Q trên CPU session, kernel Triton/CUDA Graph trên T4). Ký hiệu nguồn ở [working-rules.md](working-rules.md).

---

**Pool ReImple:** lease/submit/poll/collect chỉ qua [coordinator](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/WORKERS.md); identity, lịch hạn chế, quota và grant theo [resource model](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/RESOURCE_MODEL.md).

## 1. Cấu hình hiện hành

Pool đã cấu hình được tiếp quản qua [ReImple HANDOFF](https://github.com/lhaochen118-ship-it/ReImple/blob/main/HANDOFF.md). Worker không nhận token và không cài lại tài khoản. Khôi phục job bằng process/job ID và receipt của coordinator.

## 2. Submit và thu kết quả

Gửi job spec qua mailbox theo [WORKERS](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/WORKERS.md); coordinator cấp lease, submit, poll và collect. Hướng dẫn token, delete/push và CLI trực tiếp cũ đã rút khỏi luồng hiện hành; [bản lịch sử](https://github.com/lhaochen118-ship-it/ReGuide/blob/a0237f2aa1c3011a619dd9564097d5f05e8f0432/docs/kaggle-compute-guide.md) giữ provenance. Công cụ cũ vẫn giữ nguyên để tham khảo adapter.

## 3. Hai mẫu generator kernel (kinh nghiệm lịch sử)

Các mẫu sau mô tả QuantizeMath và công cụ kế thừa. Pool hiện hành dùng môi trường/asset được coordinator chuẩn bị và giữ cấu hình offline; các lệnh cài gói trong mẫu không phải yêu cầu bật internet cho pool.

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

Đây là quan sát lịch sử, không thay registry/image hiện tại. Dùng evidence của probe hiện có; chỉ thêm probe qua coordinator khi môi trường đổi hoặc còn thiếu thông số thiết bị/phiên bản. [smoke_test.py](../tools/kaggle/smoke_test.py) là mẫu kỹ thuật kế thừa.

## 5. Hàng đợi, theo dõi và tiến độ

Đọc receipt/status từ coordinator. QUEUED lâu hoặc mất phản hồi không cho phép tự delete/push; giữ job ID, reservation và lease cho tới khi có kết quả xác minh. Job UNKNOWN được reconcile, không replay.

Runner ghi `progress.log` theo từng lượt (`start/exit`, `DONE`, `SKIP (time budget)`) và xuất cùng kết quả. Báo tiến độ theo trạng thái/đầu ra thực; con số theo thời gian chỉ là ước lượng.

## 6. Sống sót qua giới hạn phiên và lỗi

- **Kiểm ngân sách trước mỗi lượt**: `if elapsed + est_min > budget: log("SKIP (time budget)")` — mất 2 lượt Qwen thay vì mất cả kernel.
- **Ghi kết quả từng lượt ngay khi xong** (append `results.jsonl`, file damping/diag riêng mỗi lượt) — kernel chết giữa chừng vẫn còn phần đã xong.
- **Tái dùng tính toán đắt giữa các kernel**: damping CV (~150 phút trên Qwen) lưu ra JSON, kernel sau nạp qua `rel_init`. Chia kernel dài (> 11 h) thành nhiều kernel nhỏ ngay từ đầu.
- **Chỉ chạy phần thiếu**: `--win_start`, `--layers`; seed theo chỉ số tuyệt đối để gộp nhất quán.
- Lượt hỏng: giữ log gốc trong `results/kaggle/failed_runs/<mô_tả>/` (ví dụ `olmoe_cross_gpu_copy_crash`, `olmoe_v1_batched_cholesky_crash`, `qwen7b_v1_oom_and_cholesky_fail`).
- **Phiên bị gián đoạn:** giữ process/job ID và source/config hash trong checkpoint; phiên sau đọc coordinator status, collect output đã có và chạy tổng hợp theo FREEZE. Không xin lại token hoặc tạo job mới để thay job chưa rõ kết quả.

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
- `Warning: You are sending unauthenticated requests to the HF Hub`: tải không token bị giới hạn tốc độ. Mô hình công khai vẫn tải được. Nếu tải bị chặn, ghi dependency còn thiếu cho coordinator/operator.

## 8. Phân bổ tài nguyên

- Job song song được coordinator xếp theo identity, lease, quota và giới hạn thực tế; số tài khoản từng dùng trong QuantizeMath không phải capacity hiện hành.
- **Khi nào dùng Kaggle** (quy tắc #24): chỉ khi giảm thời gian thực sau khi tính cả xếp hàng + tải dữ liệu. Unit test, audit, checksum, phân tích dữ liệu đã có: CPU local. Mô hình 1–7B end-to-end, đo tốc độ kernel: Kaggle GPU. Nhiều job CPU nặng RAM (≤ 30 GB): Kaggle CPU session song song.
- **Chọn GPU**: T4 đủ cho LLM 7–8B theo lớp (2×T4 cho 7B fp16). Mô hình MoE lớn (Qwen‑MoE, Mixtral) hoặc 7B fp32 toàn mô hình cần GPU lớn hơn.
- **RTX PRO 6000 (96 GB)**: cách chọn, cách lấy `machine_shape` thật, metadata `competition_sources` / `kernel_sources` / `enable_internet=false`, mẫu asset kernel: [resource-allocation.md](resource-allocation.md) §3–§4.
- RTX offline có thể dùng asset đã được chuẩn bị và gắn đúng scope qua coordinator; xem [resource allocation](resource-allocation.md) §4. Không suy ra grant từ một notebook cũ.
- Quan sát lịch sử QuantizeMath: kernel có internet từng tải model/dataset từ HF. Với pool hiện hành, dùng asset đã gắn và môi trường offline do coordinator chuẩn bị.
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
Mỗi tài khoản được phép tối đa **3 CPU Commit sessions + 1 GPU Commit session cùng lúc**; nhiều hơn dễ bị treo hàng đợi theo kinh nghiệm. Tính cả reservation và queued/starting/running/unknown; T4 ×2 vẫn là một GPU session. Coordinator kiểm identity, lịch hạn chế, quota, grant và trạng thái thật trước submit; ledger local không phải trạng thái server. Xem [resource allocation](resource-allocation.md) §10. Tận dụng batch size theo throughput và accuracy; dùng cả hai T4 khi có lợi bằng hai worker/data parallel hoặc sharding/model parallel, không giả định 32 GB VRAM hợp nhất. Mỗi OOM, queue stall, timeout, lỗi CUDA/API/numerics phải ghi root cause hoặc giả thuyết, fix, test, bài học tổng quát và commit về ReGuide main theo [error-learning protocol](error-learning-protocol.md).
