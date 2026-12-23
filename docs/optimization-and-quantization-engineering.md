# Kỹ thuật quantization, numerics, tối ưu tốc độ và bộ nhớ

Những gì đã học khi triển khai GPTQ/RTN/CV-damping/Stein trên LLM thật (OLMoE‑1B‑7B, Qwen2.5‑7B, Granite‑3.0‑1B‑A400M, Qwen2.5‑0.5B/1.5B, Pythia‑14M/31M) và chứng chỉ sai số cho cache trạng thái Mamba2 (130m → 1.3b). Ký hiệu nguồn ở [working-rules.md](working-rules.md).

---

## 1. PTQ kiểu GPTQ: các chi tiết triển khai quan trọng

| Chủ đề | Bài học / thiết lập đã dùng | Nguồn |
|---|---|---|
| Bản tham chiếu | Giữ một bản NumPy/torch **float64** của GPTQ (lazy batch) làm chuẩn; bản GPU batched phải khớp tham chiếu (đạt 2.7e‑7 per-channel, 7.3e‑7 g128) | `[QM-G] qcalib/torch_ops.py`, `experiments/tests/tiny_pipeline_test.py` |
| Damping | `H + rel · (tr(H)/d) · I`; mặc định GPTQ rel = 1 %. Khi n/d nhỏ (expert MoE hiếm, `down_proj` rộng, ít chuỗi calibration) **damping tối ưu lớn hơn nhiều (≈ 0.3–1.0)**; fixed 1.0 ngang hoặc tốt hơn CV ở đa số cấu hình | `[QM-G] HANDOFF.md` §5.5–5.6 |
| CV damping | K-fold **theo chuỗi** (không theo token); lưới rel ∈ {1e‑3, 1e‑2, 3e‑2, 0.1, 0.3, 1.0} × (K−1)/K ⇒ trần 0.75 — **trần quá thấp**, cần mở rộng tới 3, 10 | `qcal_e2e_gpu.py` (`RELS`), `analyze_cv_damping.py` |
| Cache damping | Damping CV chỉ phụ thuộc activation calibration, không phụ thuộc bit/trọng số ⇒ tính một lần cho (seed, ncal), lưu JSON từng ma trận (`rel`, `n`, `d`, nguồn), nạp lại qua `rel_init`; log `rel_source="cache"` | `qcal_e2e_gpu.py` docstring, `make_kernels.py::resolve` |
| Cholesky | `cholesky_inverse` **batched** trên 16 expert × 2048² gây illegal memory access trong `magma_spotrs_batched` trên T4 ⇒ hàm `upper_chol_inv` lặp từng ma trận | commit `a130d95`, `HANDOFF.md` §7.2 |
| Hàng không hữu hạn | Bỏ hàng activation không hữu hạn chỉ **tránh crash**, không sửa nguyên nhân; luôn log số hàng bị bỏ | commit `cc51cbd`, `HANDOFF.md` §5.3 |
| fp16 overflow | GPTQ‑1 % ở fp16 trên Qwen2.5‑7B @128 chuỗi: `down_proj` lớp 3 cho **toàn bộ 67 891 712 phần tử Q là NaN/inf**; ở fp32 hữu hạn (8.163). Damping ≥ 0.1 tránh được ngay cả ở fp16 | `HANDOFF.md` §5.4 |
| Activation cực lớn | Qwen2.5 có kênh activation ≈ 1.26·10⁴ từ lớp 3 trở đi ⇒ chỉ còn **biên ~5×** tới dải fp16 (65 504) | `HANDOFF.md` §5.4 |
| Chế độ fp32 theo lớp | 7B fp32 (~30 GB) không vừa 2×T4 lẫn RAM host ⇒ giữ trọng số 16 bit trên RAM, **ép từng lớp sang fp32 khi đưa lên GPU** (cả embedding, norm cuối, lm_head); lớp đã lượng tử lưu **bf16** (cùng dải fp32) | `qcal_e2e_gpu.py` (`prec="fp32"`) |
| Chế độ chẩn đoán | `diag=true` ghi từng ma trận max\|W\|, max\|Q\|, số phần tử Q không hữu hạn, số phần tử > 65 504; từng lớp max\|activation\| và số hàng không hữu hạn sau lớp | `qcal_e2e_gpu.py`, `tests/tiny_prec_test.py` |
| Thống kê K-fold cho d lớn | `down_proj` d = 18 944: thống kê K fold tốn 5.7 GB ⇒ OOM "Tried to allocate 1.34 GiB"; với d > 8192 chỉ giữ fold hiện tại trên GPU, fold xong đẩy sang RAM host | `HANDOFF.md` §7.2 |
| MoE | Rel của expert tính với n = số token được định tuyến tới expert; expert có n_e ≤ d cần chính sách fallback (fixed 1.0 nếu có dữ liệu, RTN nếu rỗng) và log tỉ lệ fallback | `HANDOFF.md` §5.5; `Research_Execution_Specification.md` §7 |
| OLMoE trên transformers 5.x | Expert hợp nhất `OlmoeExperts`: `gate_up_proj` (E, 2I, H) dạng (out, in), tách chunk gate rồi up; `down_proj` (E, H, I); router `OlmoeTopKRouter` trả (router_logits, scores, indices). Kiểm cấu trúc lớp bằng `meta` device trước khi viết code | `HANDOFF.md` §7.1; `experiments/kaggle/smoke_test.py` |
| Tìm argmin trên lưới | Argmin trên lưới bị lượng tử hoá cho các độ dốc giống hệt ⇒ nội suy parabol theo log δ (`refined_argmin`) | `HANDOFF.md` §7.2 |
| Quantizer | Bất đối xứng min-max (mặc định GPTQ), per-channel hoặc group-wise, thứ tự cột cố định (không act-order) | `qcal_e2e_gpu.py` |

**Chi phí đo được (Kaggle T4):** đánh giá PPL ≈ 5 phút (OLMoE) và ≈ 21 phút (Qwen‑7B) mỗi lượt; quantize OLMoE ≈ 3 phút với 1 %, 14–18 phút với CV; Qwen CV lần đầu 165–203 phút (so với 13 phút GPTQ‑1 %); Stein+CV dùng damping cache 21–61 phút. Chi phí CV là điểm yếu thực tế cần nêu trong bài (`HANDOFF.md` §5.2–5.3).

## 2. Mã hữu hạn, scale, phép quay và đếm byte

- **Tối ưu trên mã hữu hạn** (`[QM-R] docs/QuantizeMath_V3.md` F1): với metric A cố định, mỗi hàng độc lập; scale tối ưu khi giữ mã z là `max(0, zAwᵀ/(zAzᵀ))`; cập nhật toạ độ `z_j ← clip(round(z_j − (eA)_j/(s·A_jj)))`, cập nhật residual ngay; refit + 4 sweep. Không nhận tính mới (QuantEase, JointQ đã có).
- **Khởi tạo quan trọng:** phép quay full khởi tạo I thua Procrustes; khởi tạo Procrustes thắng 72/72 (`QuantizeMath_V3.md` §2).
- **Không lưu Q_eff dense rồi tuyên bố tiết kiệm bộ nhớ.** Lưu codes, scale, metadata, chi phí của R riêng (`Research_Execution_Specification.md` §4).
- **Công thức byte chính xác** (V4): `B = 4 (header) + ⌈m·d·b/8⌉ (mã đóng gói) + 2·m·g (scale FP16) + B_R`. Mỗi scale thêm cho cả hàng tốn 2m byte ⇒ quy đổi phép quay sang số scale tương đương để so cùng byte (`[QM-R] ideas/04-equal-memory/README.md`).
- Chi phí lưu R dense FP16 theo khối b trên ma trận cạnh 512: `16b/512` bit mỗi trọng số (0.5 bit cho block16, 4 bit cho full).
- Tận dụng bit thừa: ID phép quay nhét vào 2 bit thấp của scale, bit dấu của scale không âm (`[QM-R] ideas/01-minimax-rotation/shared-pack`, `gpu-fused`).

## 3. Numerics và chứng chỉ sai số (CASS-Q)

| Phát hiện | Hệ quả / cách làm | Nguồn |
|---|---|---|
| Đường SSD chunked của framework ép fp32 kể cả khi model fp64 (lệch 1.2e‑6) | Tự viết scan fp64 làm tham chiếu ("lean capture") | `[QM-C] HANDOFF.md` §4.5 |
| Cận làm tròn RN với `y = fl(x/s)` là `s/2 + u\|x\|`, không phải `s/2` | Thêm hạng `u‖x‖` và hệ số `(1+γ_{n+4})`; khe hở tồn tại từ wave 1, ảnh hưởng ≤ 3e‑14 nhưng phải khai báo | `DECISION_LOG.md` D8 #6 |
| `torch.rand` fp64 có độ hạt 2⁻⁵³ | Đưa vào mean/variance/range của SR (Lemma SR-grain) | D12 #1 |
| **Ép FP8 trong torch bão hoà** (e4m3fn: 500 → 448, không ra inf) | `isfinite` không đủ ⇒ kiểm dải tường minh cho mọi format, fail-closed | D12 #8 |
| Nhận dạng SR bằng `endswith("_sr")` sai với `int4_sr_r1_g32` | Dùng thuộc tính `mode` của quantizer, không dùng tên | D12 #2 |
| Một `CertificateFailure` giết cả lệnh nhiều quantizer | Đếm fail-closed theo từng quantizer (`failed_closed_layer_windows`), ppl = null | D12 #5 |
| T4 không có bf16 native | bf16 chậm hơn fp32 trên T4 (0.092 vs 0.067 ms/bước) | D8 (P7) |
| Sai số trạng thái tương đối không phải proxy chất lượng | INT8 sai số 1.2 % chỉ +0.026 % ppl | `HANDOFF.md` §3 |
| Outlier theo cả hai trục (6.8× theo P, 10.4× theo N) | Scale rank‑1 hai phía `c_n = sqrt(col absmax)` + g32: INT4 Δppl +0.26–0.58 % (per-row +1.9–3.2 %) — nhưng là prior art (Q-Mamba DSQ) | D7–D9 |
| Scale nhóm nhỏ hơn chỉ giảm chậm | gain ~g^0.3 vì absmax ~ sqrt(2 ln g) | `HANDOFF.md` §3 (A2) |

Nguyên tắc: **fail closed** khi clipping, overflow, topology không hỗ trợ hoặc thiếu cận; không dùng sai số quan sát lớn nhất làm chứng chỉ tất định (`AGENT_IMPLEMENTATION_PROMPT.md`).

## 4. Bộ nhớ

- **Một job mô hình nặng một lúc trên host 15 GB**; chạy song song từng gây OOM kill (`[QM-C] HANDOFF.md` §4.5; OOM ×6 trong phiên).
- Dùng view `expand` stride‑0 thay cho `repeat_interleave` (B/C nhân theo head ~170 MB/lớp); peak giảm từ 9–14 GB xuống 4–7 GB.
- Chỉ capture **những lớp được yêu cầu** (`capture_layers(keep=…)`) và chạy **backbone không có LM head**: logits fp64 trên 32K token ≈ 13 GB là thủ phạm OOM ở Kaggle (exit 137) (`DECISION_LOG.md` D9 #2). Đo peak bằng `free -m` lấy mẫu mỗi 10 s.
- **Capture theo từng lớp (streamed)**: forward tới lớp l, lấy input lớp đó, giải phóng, rồi sang lớp sau, thay vì giữ input fp64 của mọi lớp. Ước tính giảm peak RAM ~24× (24 lớp); bản "lean capture" thực tế (view stride‑0 + scan fp64 tự viết) đưa 130m/2048 token từ ~9 GB xuống ~4.4 GB, là điều kiện để chạy 32K và mô hình 1.3b trên CPU (`[QM-C] research/cassq/NEXT_RUNS.md` B1–B2).
- Chia job theo layer/quantizer để peak < 30 GB RAM của Kaggle; decode 8K tất cả lớp: mỗi quantizer một kernel (D12 #6).
- GPU: `torch.cuda.empty_cache()` sau mỗi lớp; mô hình MoE chạy `single_gpu` trên 1×T4; nạp lại mô hình mỗi lượt để tránh trạng thái bẩn.

## 5. Tốc độ

- **Kiểm soát luồng BLAS/torch:** `OPENBLAS_NUM_THREADS=1`, `CASSQ_THREADS=1` cho pytest: 381 s → 30 s (oversubscription) (`[QM-C] REPRODUCE.md` §1).
- Trên Kaggle CPU 4 lõi, tensor nhỏ: **k tiến trình, mỗi tiến trình `cpu // k` luồng** cho throughput cao hơn k lần luồng (`make_cassq_kernels.py`, tham số `par`). Tái hiện trong [tools/kaggle/make_kernels.py](../tools/kaggle/make_kernels.py).
- **Cache có fingerprint**: chỉ tái dùng khi hash của calibration, input lớp, model, lưới, thứ tự, dtype, version trùng (`Research_Execution_Specification.md` §7). Dùng chung activation giữa các phương pháp.
- **Chỉ tính phần còn thiếu**: `--win_start` để mở rộng sang cửa sổ mới, seed gắn với chỉ số tuyệt đối của cửa sổ nên kết quả gộp nhất quán (D12 #4). Xoá tính toán không dùng (`exact_values` cho mọi topology, D12 #3).
- CPU song song cố định một luồng BLAS mỗi tiến trình (`QuantizeMath_V3.md` §4).

## 6. Kernel GPU và đo tốc độ (T4)

- Kernel GEMV packed viết bằng **Triton** (2 warp khi d ≤ 1024, 4 warp khi lớn hơn), đo trên Kaggle T4 (`[QM-R] experiments/kaggle/qm13_*.py … qm15_*.py`).
- Kết quả thật: GEMV packed eager **thua dense** (Graph thắng 1/6 hình dạng; ca dương chỉ +1.6 %); khi capture **một bước sinh bằng CUDA Graph** ở batch 1, Qwen2.5‑0.5B: packed 114.5 tok/s vs FP16 105.2 vs FP32 86.8 (`ideas/01-minimax-rotation/gpu-gemv`, `decode-graph`). Tile và ghép projection chưa thắng dense.
- CUDA Graph cho decode: giữ vị trí bước hiện tại trong một tensor trên GPU (không ghi cứng bước thời gian), KV có mask theo vị trí, argmax và tăng vị trí ngay trên GPU, cập nhật state tại chỗ (`decode-graph/README.md`).
- Phương pháp đo: đo xen kẽ, xoay thứ tự các đường tính; 31 mẫu × 50 replay (hoặc 15 lượt × 32 replay), báo **trung vị**; không tính nạp mô hình/nén/capture/prefill; **tách prefill**, nêu layout, dtype, độ dài KV; kiểm chuỗi greedy packed trùng eager; so với backend W3/W4 tối ưu trước khi tuyên bố.
- Overhead chứng chỉ chưa fuse trên T4: +39–55 % (`[QM-C]` P7). Không tuyên bố tăng tốc khi chưa có lệnh low-bit thật và baseline cùng điều kiện.
- Ghi hash mã **lúc gửi** kernel và lúc lưu vào repo riêng (sắp xếp import sau khi chạy làm đổi hash) (`[QM-R] HANDOFF.md` §8 "Sau V13"; `experiments/results/angular/schur/manifest15.json`).

### 6b. Đo kernel CPU (AVX2 / AVX‑512 VBMI)
- So hai biến thể CPU với **cùng gói dữ liệu, cùng input, cùng core (pin), cùng warmup**; báo **p50**. Giữ kiểm sai số so với dense (ví dụ ≤ 1e‑5) trong mọi lượt đo tốc độ (`[QM-R] ideas/01-minimax-rotation/packed-gemv/VBMI.md`).
- **Không chạy lại đối chứng** (dense, AVX2) đã có số: so với số đã lưu, nhưng ghi rõ **khác đợt đo ⇒ không coi tốc độ tương đối là đo ghép đồng thời**. Nếu phần cứng khác (GPU khác) thì tách bảng riêng (`gpu-gemv/WORD.md`).
- Thay đổi một yếu tố mỗi lượt (cách lập chỉ mục, gói metadata), giữ nguyên bit/nhóm, graph, seed, shape và phép kiểm; ghi dự đoán "thắng ≥ k/6 shape" trước khi đo, và nêu trước "nếu vẫn chậm thì không nhận lợi thế" (`gpu-gemv/GRAPH.md`, `WORD.md`). Thêm đồ thị đo riêng kernel chỉ để tìm nút thắt, không coi là tốc độ chính.
- **Giao thức đo CPU đã dùng** (`[QM-R] ideas/01-minimax-rotation/` V12 CPU README): Xeon Platinum 8573C **một luồng, batch 1**, cùng activation và gói trọng số; **31 lần đo sau 3 lượt làm nóng**; tốc độ tương đối = **trung vị các tỷ số p50 theo lớp**; mọi biến đổi input, đọc scale/ID, cấp vùng tạm nằm **trong** vòng đo, chuyển gói offline và kiểm dữ liệu nằm **ngoài**. Báo cả dao động p90. Ghi rõ đối chứng là gì (vòng C++ do compiler vector hoá ≠ BLAS tối ưu, ≠ GPU, ≠ kernel W3 khác) và **không suy ra tốc độ sinh token** từ GEMV.
- Đo end-to-end token/s trên CPU một luồng (cùng ngân sách byte, ví dụ 598 802 064 byte phần chiếu): phương án ít byte hơn vẫn có thể chậm hơn ở mọi prompt; đo R rồi J tuần tự, một lần mỗi prompt ⇒ chênh nhỏ có thể là nhiễu, không coi là kết luận tốc độ. Phân biệt "cùng kích thước triển khai" với "cùng ngân sách khi đã tối ưu riêng từng phương án" (ví dụ nén ID dùng chung) (`[QM-R] ideas/01-minimax-rotation/` tài liệu đo SB09/RC93).
- **Bộ nhớ/byte tính giải tích chỉ là điều kiện cần**, không phải bằng chứng tăng tốc; Wave 4 của CASS‑Q đặt cổng "không tuyên bố tốc độ khi chưa có kernel fuse + đo thật" (`[QM-C] reports/WAVE3_4_STATUS.md`, `runs/wave3/analytic_memory.json`).

## 7. Tái lập và seed

- Mỗi file kết quả: lệnh chính xác, phiên bản môi trường, nguồn dữ liệu + **SHA‑256**, seed, code SHA, wall time, peak VRAM.
- Kiểm hash đầu vào trước khi đọc; nếu upstream đổi, tìm revision có cùng hash, **không bỏ kiểm hash** (`Research_Execution_Specification.md` §6). Ví dụ SHA‑256 WikiText‑2 test parquet: `5f1bea067869d04849c0f975a2b29c4ff47d867f484f5010ea5e861eab246d91` (`[QM-C] REPRODUCE.md` §2).
- Seed theo vị trí: `manual_seed(1000·w + l)` (cert), `7 + 100·w + l` (decode), seed calibration riêng theo lượt (`[QM-G]` commit `79f148b`).
- Không chạy `python -O` (tắt assert). GMD/SVD không duy nhất, đổi LAPACK có thể đổi mã hữu hạn ⇒ kiểm lại smoke thay vì ép trùng bit.
- Kiểm thử trên **mô hình tí hon** (config Qwen2/OLMoE nhỏ, CPU) cho toàn pipeline, fp16 vs fp32, `diag`, `rel_init` (`tiny_pipeline_test.py`, `tiny_prec_test.py`).
- Forward tự viết (ví dụ NumPy FP64 cho Pythia) phải được kiểm nhân quả bằng cách so prefix với chuỗi đầy đủ; ghi rõ nếu chưa đối chiếu logit với Transformers (`QuantizeMath_V3.md` §1).
- Kiểm định dạng dữ liệu khi nạp (WikiText‑2 test parquet: một cột `text`, 4 358 hàng; cách nối dòng `"\n\n"` và vị trí cửa sổ ghi rõ vì hai script khác nhau từng dùng cách nối khác nhau) (`[QM-C] REPRODUCE.md` §2).
- Script tổng hợp bảng được thử trước với **dữ liệu giả**; NaN không bao giờ được in đậm là "tốt nhất" (`[QM-G] HANDOFF.md` §6).
- Biến môi trường dữ liệu bắt buộc (`CASSQ_DATA`) thay vì đường dẫn scratchpad mặc định (đường dẫn của phiên cũ sẽ không tồn tại).
- Ghi chú API học được khi chạy (ví dụ transformers 5.27.1: Mamba2 `use_cache=True` trả `DynamicCache`, đọc state bằng `cache.get_recurrent_state(layer_idx)`; `cache.ssm_states` không còn) (`REPRODUCE.md` §11). Pin phiên bản transformers trong kernel.

### 7b. Lỗi số/công cụ đã gặp ở Wave 1 CASS‑Q (`[QM-C] reports/WAVE1_REPORT.md` §3)
| Lỗi | Hệ quả | Sửa |
|---|---|---|
| Ngưỡng kiểm M04 quá chặt (triệt tiêu fp64) | báo FAIL giả | nhiễu 1e‑3, dung sai `1e-9·‖pred‖ + 1e-13·‖base‖` |
| cvxpy CLARABEL lỗi trên một instance | solver error | scale ràng buộc theo ε; fallback SCS |
| "Vi phạm" readout ở mức 1e‑16 (70/294 912) | chưa chặn sai số làm tròn fp64 của chính phép readout | ε_readout = γ_K(‖abs_q‖ + ‖abs_ex‖), K = chunk + N + 8 → 0 vi phạm |
| `.numpy()` trên tensor có grad làm crash `alloc` | lỗi runtime trước khi chạy | `torch.set_grad_enabled(False)` |
- So sánh "thắng/hoà" giữa hai số fp64: đặt **ngưỡng hoà tường minh** (ví dụ |Δ| ≤ 1e‑13 tính là hoà) trước khi chạy (`[QM-R] ideas/01-minimax-rotation/plane-code/FREEZE.md`).
- Ghi mục "**non-determinism đã biết**" trong REPRODUCE: seed SR theo (window, layer); chênh BLAS Kaggle vs local **chưa đo** thì ghi là chưa đo; thay đổi cận sau khi sửa lỗi lớn tối đa bao nhiêu (`[QM-C] REPRODUCE.md` §10).

## 8. Vòng rà code trước mỗi batch (quy tắc #23)

Danh sách kiểm, rút từ D8/D9/D12:
- [ ] Cờ CLI thu hẹp thí nghiệm có thật sự được tôn trọng và ghi vào output?
- [ ] Glob của script tổng hợp/đếm có đệ quy, có bỏ sót thư mục kết quả mới (Kaggle) không?
- [ ] Nhãn cột/bảng theo đúng vị trí đã ghi (decode 8K từng bị in nhãn @256…2048 thay vì @1024…8192)?
- [ ] Tính toán thừa, lặp lại cửa sổ đã có?
- [ ] Nhận dạng cấu hình theo thuộc tính thay vì tên chuỗi?
- [ ] Ép kiểu bão hoà / overflow được kiểm tường minh?
- [ ] Một lỗi fail-closed có giết cả lệnh không?
- [ ] Output kernel có chứa thư mục mã (làm chậm tải về)?
- [ ] Cận/chứng chỉ có khe hở làm tròn chưa tính?
- [ ] Phép so sánh dùng dung sai hợp lý với fp64 (tương đối + tuyệt đối), có ngưỡng hoà?
- [ ] Solver có fallback (CLARABEL → SCS) và ghi solver thật đã dùng?
- [ ] Đã tắt autograd (`torch.set_grad_enabled(False)` / `inference_mode`) ở đường đánh giá?
- [ ] Xoá file rác/đánh dấu hàng đợi (ví dụ `*.state` chứa "done") khỏi thư mục kết quả trước commit (`[QM-C] DECISION_LOG.md` D9 #12)?

## 9. Gate tối ưu từng chi tiết, không giảm độ chính xác
Nguồn: yêu cầu người dùng ngày 21/12/2026. Rà từng dòng code/nhánh/loop/shape/dtype/IO/cờ CLI, cả đường lỗi và script tổng hợp. **Không bỏ qua bất kỳ lỗi hoặc phần lãng phí đã phát hiện dù nhỏ nhất.** Sửa mọi vấn đề trước job phụ thuộc, hoặc đánh dấu blocker và không dùng kết quả bị ảnh hưởng. Không tuyên bố đã đạt tối ưu toàn cục hay hết bug chưa biết.

| Lớp kiểm | Hành động bắt buộc | Bằng chứng |
|---|---|---|
| Correctness | Check tensor shape, indexing, precision, overflow, metric, baseline, split, seed, boundary; reference FP64/exact khi phù hợp | Unit/property/regression, tolerance đã khóa |
| Algorithm | Phân tích complexity, bỏ phép tính trùng, vectorize, cache fingerprint, chỉ tính phần thiếu | Profile + before/after |
| CPU/IO | Tránh oversubscription, batch/vectorization, reuse buffer, streaming/prefetch, tránh load/copy thừa | Wall time + peak RAM |
| GPU | Pilot batch throughput, warmup, utilization, memory headroom, fuse/compile khi có lợi | End-to-end throughput + peak VRAM từng GPU |
| Dual T4 | Hai worker/data parallel nếu vừa một GPU, sharding/model/tensor/pipeline parallel nếu cần, đo overhead | Output equivalence, scaling thật, không lặp sample |
| Scientific integrity | Giữ protocol/effective batch/loss reduction/seed/dtype; nếu thay đổi vượt tolerance thì variant mới | Frozen protocol, reference checks |
| Failure paths | Fail closed với kết quả không hợp lệ, cô lập lỗi từng job, checkpoint, kiểm hồi phục và cache | Negative/regression tests |

Tối ưu theo profile từ critical path, sau đó rà cả chi tiết nhỏ. Không chọn batch chỉ vì đầy VRAM: chọn batch ổn định đạt throughput tốt nhất, đủ headroom cho input xấu nhất. Hai T4 không có vùng VRAM thống nhất tự động; đo topology, P2P/communication, không tự ép copy đã biết lỗi. Kiểm độ chính xác sau mỗi tối ưu, không thay đổi metric hoặc baseline ngầm. Ghi mọi phát hiện/cách sửa/ảnh hưởng tới dữ liệu cũ, cả khi sửa xong nhanh, theo [error-learning protocol](error-learning-protocol.md). Với code/thí nghiệm đổi, áp dụng mục liên quan trong §8, bảng trên và bài học bị ảnh hưởng; audit toàn bộ theo inventory khi được giao. Coordinator kiểm admission/slot trước submit. Không báo PASS nếu chưa có kiểm chứng.
