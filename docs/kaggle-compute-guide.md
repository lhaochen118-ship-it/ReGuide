# Hướng dẫn dùng Kaggle CPU/GPU (và CPU local)

Phạm vi: kinh nghiệm thực thi và các giới hạn lập lịch của hệ thống; đọc khi chuẩn bị hoặc chẩn đoán compute.


Tổng hợp từ ~30 kernel đã chạy thật trong QuantizeMath (GPTQ trên OLMoE/Qwen bằng T4, CASS-Q trên CPU session, kernel Triton/CUDA Graph trên T4). Ký hiệu nguồn ở [working-rules.md](working-rules.md).

---

**Pool ReImple:** submit/poll/collect chỉ qua [coordinator](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/WORKERS.md); identity, quota và trạng thái admission thực tế theo [resource model](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/RESOURCE_MODEL.md).

## 1. Cấu hình hiện hành

Pool đã cấu hình được tiếp quản qua [ReImple HANDOFF](https://github.com/lhaochen118-ship-it/ReImple/blob/main/HANDOFF.md). Worker không nhận token và không cài lại tài khoản. Khôi phục job bằng process/job ID và receipt của coordinator.

## 2. Submit và thu kết quả

Đường triển khai hiện tại là peer schema 2 qua [PEERS](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/PEERS.md); [WORKERS](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/WORKERS.md) giữ schema 1 cho independent compute khi có consumer được xác minh, general mailbox hiện staged. Coordinator phân bổ theo job, submit, poll và collect; không gửi request mới vào mailbox chưa có consumer. Hướng dẫn token, delete/push và CLI trực tiếp cũ đã rút khỏi luồng hiện hành; [bản lịch sử](https://github.com/lhaochen118-ship-it/ReGuide/blob/a0237f2aa1c3011a619dd9564097d5f05e8f0432/docs/kaggle-compute-guide.md) giữ provenance. Ledger, queue_guard và các script theo dõi trực tiếp đã nghỉ khỏi main; [mã nguồn lịch sử](https://github.com/lhaochen118-ship-it/ReGuide/tree/59ab0f48f45005972636f1664283011dd96aca53/tools/kaggle) vẫn giữ trong Git. Trạng thái thật, không ước lượng thời gian, là nguồn chuẩn.

## 3. Kinh nghiệm từ generator lịch sử

Các mẫu đóng gói, cài gói và dọn output của QuantizeMath nằm trong [bản lịch sử](https://github.com/lhaochen118-ship-it/ReGuide/blob/d40a59509b1e03f0657b41cc59c2327546a64326/docs/kaggle-compute-guide.md). `tools/kaggle/make_kernels.py` là helper đóng gói cho project runner riêng được cấp quyền; không cấp slot, không submit/poll/collect và không dùng thư mục nó sinh ra làm shared-pool request. `model_sources`, `kernel_sources`, `internet` của helper không mở rộng hợp đồng pool. Worker pool dùng đúng §2, WORKERS/PEERS, asset đã xác minh và offline. Job table của helper là Python được thực thi bằng `runpy`, và command chạy bằng shell trong project runner; chỉ dùng cấu hình/mã của project được tin cậy, không dùng request hoặc dữ liệu tùy ý làm job table.

Bài học còn áp dụng: parse JSON thành dữ liệu thay vì chép literal JSON vào Python; mỗi lượt có `est_min`, job có ngân sách; lưu exit code từng lệnh và kiểm số luồng khi chạy song song. Công cụ generator kế thừa được giữ để tham khảo adapter, không phải entrypoint submit.

## 4. Môi trường Kaggle đã quan sát (12/2026)

| Mục | Giá trị quan sát | Nguồn |
|---|---|---|
| Image GPU | torch 2.11.0+cu130, transformers 5.20.2, Python 3.13 | `[QM-G] HANDOFF.md` §7.1 |
| GPU | 2× Tesla T4, ≈ 14.56 GiB mỗi GPU | như trên |
| CPU session | 4 lõi, ~30 GB RAM | `[QM-C] make_cassq_kernels.py`, D12 |
| Hạn mức GPU | ~30 giờ/tuần/tài khoản | `HANDOFF.md` §7.1 |
| Ngân sách thời gian đặt trong code | 11.3 h mỗi kernel (chừa biên dưới giới hạn phiên); kernel dài nhất chạy 10.8 h | `make_kernels.py`, `HANDOFF.md` §6 |
| `mamba_ssm`, `causal_conv1d` | không có trên CPU/Kaggle image ⇒ fallback PyTorch (đúng nhưng chậm) | `[QM-C] REPRODUCE.md` §11 |

Đây là quan sát lịch sử, không thay registry/image hiện tại. Dùng evidence của probe hiện có; chỉ thêm probe qua coordinator khi môi trường đổi hoặc còn thiếu thông số thiết bị/phiên bản. [smoke_test.py](../tools/kaggle/smoke_test.py) là mẫu kỹ thuật kế thừa: file này tải dữ liệu qua mạng và chỉ in ra màn hình, nên muốn chạy qua coordinator phải bỏ phần tải và ghi kết quả vào một file khai báo trong `outputs`.

## 5. Hàng đợi, theo dõi và tiến độ

Đọc receipt/status từ coordinator; áp dụng [GPU queue recovery](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/RESOURCE_MODEL.md#gpu-queue-recovery) cho mọi experiment GPU và smoke test. Giữ job ID và reservation khi chưa rõ; không tự delete/push hoặc replay UNKNOWN.

Runner ghi `progress.log` theo từng lượt (`start/exit`, `DONE`, `SKIP (time budget)`) và xuất cùng kết quả. Báo tiến độ theo trạng thái/đầu ra thực; con số theo thời gian chỉ là ước lượng.

## 6. Sống sót qua giới hạn phiên và lỗi

- **Kiểm ngân sách trước mỗi lượt**: `if elapsed + est_min > budget: log("SKIP (time budget)")` — mất 2 lượt Qwen thay vì mất cả kernel.
- **Ghi kết quả từng lượt ngay khi xong** (append `results.jsonl`, file damping/diag riêng mỗi lượt) — để giữ được phần đã xong. Qua coordinator, chỉ job COMPLETE có **đủ mọi** file trong `outputs` mới được thu (1–8 file phẳng trong `/kaggle/working/`, UTF-8, ≤ 500 KB mỗi file); kernel ERROR hoặc hết `minutes` không trả file nào. Vì vậy dự kiến đầy đủ output trước OPEN, ghi từng lượt, giữ lỗi và phần chưa chạy trong output, đặt ranh giới dừng an toàn trước `minutes`. Chỉ kết thúc bình thường khi chương trình thật sự hoàn tất ghi nhận đúng trạng thái của các lượt theo FREEZE; không che lỗi kỹ thuật hoặc biến thiếu kết quả thành PASS để thu được file. Kết quả âm hợp lệ khác với lỗi thực thi; GPT nghiệm thu theo master prompt §1.3.
- **Tái dùng tính toán đắt giữa các kernel**: damping CV (~150 phút trên Qwen) lưu ra JSON, kernel sau nạp qua `rel_init`. Chia kernel dài (> 11 h) thành nhiều kernel nhỏ ngay từ đầu.
- **Chỉ chạy phần thiếu**: `--win_start`, `--layers`; seed theo chỉ số tuyệt đối để gộp nhất quán.
- Lượt hỏng: giữ log gốc trong route Lab của process/job và dẫn output/manifest tương ứng; không thay bằng bảng tóm tắt.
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
- Log HF Hub trong các lượt lịch sử có lỗi tải/rate limit. Với pool offline hiện hành, xử lý asset theo [resource allocation](resource-allocation.md) §4/§11 (bao gồm Research-Infrastructure khi phù hợp); không thử tải trực tiếp từ kernel.

## 8. Phân bổ tài nguyên

- Job song song được coordinator xếp theo identity, reservation, quota và giới hạn thực tế; số tài khoản từng dùng trong QuantizeMath không phải capacity hiện hành.
- **Khi nào dùng Kaggle** (quy tắc #24): theo quy mô bằng chứng cần thiết và chi phí thực (§6 master prompt); không loại bỏ remote chỉ vì queue dài khi local không đáp ứng claim. Unit test, audit, checksum, phân tích dữ liệu đã có: CPU local khi phù hợp. Mô hình 1–7B end-to-end, đo tốc độ kernel: Kaggle GPU. Nhiều job CPU nặng RAM (≤ 30 GB): Kaggle CPU session song song.
- **Chọn GPU**: T4 đủ cho LLM 7–8B theo lớp (2×T4 cho 7B fp16). Mô hình MoE lớn (Qwen‑MoE, Mixtral) hoặc 7B fp32 toàn mô hình cần GPU lớn hơn.
- **RTX PRO 6000 (96 GB)**: thiết bị, scoped grant, metadata và asset offline: [resource-allocation.md](resource-allocation.md) §3–§4.
- RTX offline chỉ dùng asset thực có thể khai báo trong schema WORKERS/PEERS hiện hành, xác minh revision/bytes/entitlement trước OPEN; không giả định kernel_sources/model_sources của helper đóng gói cũ được pool hỗ trợ; xem [resource allocation](resource-allocation.md) §4. Không suy ra grant từ một notebook cũ.

## 9. CPU local — kinh nghiệm lịch sử của phiên Claude

- Cấu hình đã gặp: 4 vCPU, 15 GB RAM, không GPU; Python 3.13, torch CPU build.
- Phiên QuantizeMath từng mất lượt Granite 25–55 phút vì giới hạn tiến trình nền. Kiểm timeout/runtime của phiên hiện tại, chia lượt và checkpoint; không suy ra khả năng chạy nền từ môi trường cũ (`HANDOFF.md` §7.3).
- Mô hình/dữ liệu trong scratchpad mất khi container bị thu hồi; ghi lệnh tải chính xác vào `download_data.sh` + `requirements.txt` với phiên bản cụ thể.
- Một job nặng một lúc; `OPENBLAS_NUM_THREADS=1` khi chạy nhiều tiến trình; `HF_HUB_OFFLINE=1` khi cache đã có.
- Hàng đợi CPU bằng script (`pgrep -f` đợi tiến trình trước, rồi chạy lần lượt cấu hình) — mẫu ở `[QM-R] experiments/cpu_queues/queue.sh`.

## 11. Commit sessions và phòng tái diễn
Giới hạn phiên, identity, quota, grant, reservation và phục hồi thuộc [RESOURCE_MODEL](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/RESOURCE_MODEL.md); ledger local không cấp slot. Xem [resource allocation](resource-allocation.md) §10. Tận dụng batch size theo throughput và accuracy; dùng cả hai T4 khi có lợi bằng hai worker/data parallel hoặc sharding/model parallel, không giả định 32 GB VRAM hợp nhất. Mỗi OOM, queue stall, timeout, lỗi CUDA/API/numerics phải ghi root cause hoặc giả thuyết, fix, test, bài học tổng quát và commit về ReGuide main theo [error-learning protocol](error-learning-protocol.md).
