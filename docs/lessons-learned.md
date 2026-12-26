# Bài học rút ra (lỗi, thất bại, phát hiện khoa học)

Danh sách gom từ mọi handoff, decision log, failed_runs và commit của QuantizeMath. Mỗi dòng có nguồn để kiểm lại. Ký hiệu nguồn ở [working-rules.md](working-rules.md).

---

## 1. Lỗi quy trình và cách đã sửa

| # | Chuyện đã xảy ra | Bài học / quy tắc sinh ra | Nguồn |
|---|---|---|---|
| 1 | Người dùng hỏi "còn thiếu gì không?" nhiều lần; mỗi lần kiểm theo trí nhớ đều lộ chỗ thiếu | Kiểm toán **cơ học** (trích transcript, đối chiếu số tự động, liệt kê scratchpad) | `[QM-G] HANDOFF.md` §1 mục 7, §13; quy tắc #20 |
| 2 | Audit D8 tìm 13 lỗi, D9 thêm 13 lỗi trong chính tài liệu của mình | `verify_claims.py`: mọi số có claim; exit 1 khi lệch | `[QM-C] DECISION_LOG.md` D8–D9 |
| 3 | Viết tổng số checks (588 360 512) **trước khi tính**; con số đúng là 593 540 432 | Tính xong rồi mới viết | D9 #13 |
| 4 | Script đếm/tổng hợp glob chỉ `runs/wave*` ⇒ bỏ sót toàn bộ kết quả Kaggle (195 M vs 548 M checks) | Glob đệ quy; kiểm số file đầu vào | D8 #5, #12 |
| 5 | `cmd_cert` **âm thầm bỏ qua `--layers`**; mô tả "4 lớp" thực ra là 24 lớp | Ghi cờ vào từng dòng output; kiểm code tôn trọng cờ | D9 #1; quy tắc #18 |
| 6 | Báo T3 bound/disc chỉ từ window 0 / layer 0 | Dùng trung vị trên toàn bộ cặp; kiểm mỗi file có đúng một bản ghi/khóa | D8 #13 |
| 7 | Link tới báo cáo chưa tồn tại; HANDOFF cũ ("4 kernels running"); NEXT_RUNS còn ghi mục đã xong là open | Kiểm staleness của TL;DR, bảng trạng thái, hàng đợi trước mỗi commit | D8 #1–2, D9 #8 |
| 8 | Generator kernel đã push lên Kaggle nhưng chưa commit | Commit generator cùng lúc push | D8 #3 |
| 9 | pytest từ root không collect được test của package tải lên | `conftest.py` thêm path | D8 #4 |
| 10 | Giải thích một kết quả âm được trình bày như sự thật | Gắn nhãn "giả thuyết chưa kiểm" | D8 #9 |
| 11 | Dự đoán int5 sai lệch (+0.94 % vs +0.5 %) không được giải thích | Mọi dự đoán sai phải được phân tích (ở đây: dự đoán kém hiệu chỉnh, nội suy hình học cho ≈ +0.8 %) | D8 #11 |
| 12 | Không có hướng dẫn tái lập; lệnh wave 1–3 không ghi ở đâu | REPRODUCE với lệnh chính xác khôi phục từ log | D9 #11 |
| 13 | Prior art MaCa đọc nhưng không ghi; Q-Mamba DSQ, ReplaySSM bị sót | Ghi báo cáo subagent ngay; tìm theo hiện tượng | D8 #10, D10 #1 |
| 14 | Nhận định seed 0 "GPTQ‑1 % tệ hơn RTN" không đứng qua 3 seed | Kết luận chỉ sau nhiều seed; sửa công khai | `[QM-G]` commit `09cc276` |
| 15 | Thiếu baseline damping cố định lớn cho tới khi phân tích file damping | Đặt câu hỏi "một hằng số có làm được không?" trước khi tuyên bố phương pháp thích nghi | `[QM-G] HANDOFF.md` §5.5–5.6 |
| 16 | Lưới CV có trần 0.75, 97–98 % lựa chọn rơi vào trần | Luôn in tỉ lệ lựa chọn ở biên lưới; mở rộng lưới | `HANDOFF.md` §5.5 |
| 17 | Paper draft và REPRO cập nhật từng vòng V5→V15, tốn công và dễ lệch | Viết paper + REPRO một lần ở cuối hướng (quy tắc #27) | `[QM-R] docs/RULES.md` #27 |
| 18 | Log bước 0 dùng I thay cho R khởi tạo | Sửa hàm, giữ log cũ (`v32_initial_trace_original.json`), kiểm lại toàn bộ bằng audit riêng mà không chấm test | `[QM-R] docs/QuantizeMath_V3.md` §4 |
| 19 | Test thiết kế sai envelope (CE-01) | Giữ lỗi thiết kế test như phản ví dụ được ghi, không xoá | `[QM-C] DECISION_LOG.md` D3, `counterexamples/CE-01` |
| 20 | Người dùng gửi lại gói spec giống hệt byte | So hash trước khi làm lại | `[QM-C] HANDOFF.md` §1 mục 9 |
| 21 | Dữ liệu không liên quan (35 bộ tabular, file > 100 MB chia part) lọt vào repo nghiên cứu | Chỉ giữ dữ liệu liên quan; dữ liệu lớn để nơi khác | nhánh `claude/elegant-sagan-r990hq`, PR #1 |
| 22 | Kernel thăm dò môi trường kẹt hàng đợi > 10 phút, không cho output | Có quy tắc 10 phút; thăm dò bằng CPU session khi GPU kẹt | `[QM-R] experiments/kaggle/smoke_test.py` |
| 23 | Đẩy nhầm kernel sang tài khoản mặc định vì `KAGGLE_CONFIG_DIR` bị bỏ qua | Chọn tài khoản bằng `KAGGLE_API_TOKEN` từng lệnh; kiểm owner của kernel | `HANDOFF.md` §7.1 |
| 24 | Lượt CPU 25–55 phút bị giết bởi timeout nền 30 phút | Đặt timeout dài | `HANDOFF.md` §7.3 |
| 25 | Nhiều job mô hình song song trên host 15 GB ⇒ OOM kill | Một job nặng một lúc | `[QM-C] HANDOFF.md` §4.5 |

## 2. Lỗi kỹ thuật / numerics (tóm tắt; chi tiết ở [optimization-and-quantization-engineering.md](optimization-and-quantization-engineering.md))

- GPU↔GPU copy trên T4×2 → illegal memory access; batched Cholesky (magma) → crash; K-fold stats d = 18 944 → OOM; fp16 GPTQ‑1 % → NaN; FP8 cast bão hoà; RN bound thiếu `u|x|`; độ hạt `torch.rand`; nhận SR theo tên; fail-closed giết cả lệnh; logits fp64 32K token 13 GB; framework ép fp32; T4 không bf16 native; nhãn bảng decode sai; JSON nhúng như Python (`null`).

- Kiểm toán lần 2 (bổ sung): ngưỡng fp64 quá chặt → FAIL giả; CLARABEL lỗi → SCS; readout chưa tính làm tròn fp64 của chính nó; crash `.numpy()` do autograd; baseline bị thổi phồng bởi lưới thô; số tổng viết trước khi tính; mô tả cấu hình theo ý định thay vì log; tài liệu lỗi thời sau đợt chạy. Chi tiết: [optimization §7b](optimization-and-quantization-engineering.md), [playbook §4.3–4.5](research-playbook.md).

## 3. Điều đã hiệu quả (nên giữ)

- Dự đoán có khoảng số ghi trước, rồi chấm từng dự đoán (đúng/sai/một phần) — làm kết luận đáng tin và tạo ra phát hiện (ví dụ dự đoán sai "lợi ích Qwen nhỏ hơn OLMoE" → Qwen thực ra lợi hơn: 36 % vs 28 %).
- Phân tích lại dữ liệu đã có trước khi chạy thêm (file damping → phát hiện censoring, không tốn GPU).
- Kiểm tổng hợp rẻ trên CPU trước (S1–S8 Monte Carlo, mức một lớp), rồi mới GPU.
- Chế độ chẩn đoán (`diag`) bật trong lượt nghi vấn → chỉ đúng lớp/ma trận hỏng.
- Thang PASS/PARTIAL/NOT YET/FAIL + biến thể cho kết quả hơi âm → cứu được các hướng (R2, R3a).
- Một nguồn sự thật cho số liệu (JSON thô → script tổng hợp → markdown), không gõ tay bảng.
- Hồ sơ ý tưởng có đoạn Bàn giao dán được vào chat mới.

## 4. Bài học khoa học về quantization (dùng được cho mọi hướng quantization tiếp theo)

Đây là phát hiện của QuantizeMath; mỗi dòng giữ phạm vi đã kiểm.

1. **Damping trong GPTQ là một "cược Bayes"; với n/d nhỏ phải lớn hơn nhiều so với 1 %.** OLMoE‑1B‑7B @16 chuỗi: GPTQ‑1 % có thể kém RTN trên WikiText‑2 (trung bình 3 seed), damping lớn đảo ngược và giảm độ lệch giữa seed ~3.7×. Fixed rel = 1.0 thắng CV 8/11 cấu hình (WT2). (`[QM-G] HANDOFF.md` §5.2b, §5.6)
2. **Lợi ích giảm mạnh khi tăng dữ liệu calibration**: 128 chuỗi, 4 bit per-channel: không còn lợi ích. Không bù được thiếu dữ liệu: Stein+CV@16 (9.37) vẫn kém GPTQ‑1 %@128 (9.24).
3. **Stein shrinkage của bước bù GPTQ** (không siêu tham số, O(d)): thắng fixed tốt nhất (chọn sau) 8/11 cấu hình WT2 nhưng không ổn định trên C4. (`HANDOFF.md` §5.6)
4. **Lỗi số fp16 trong GPTQ với damping nhỏ** ở mô hình có activation cực lớn (Qwen2.5): một lập luận *thực tiễn* cho damping lớn, khác lập luận thống kê.
5. **`down_proj` rộng (d = 18 944) cần damping lớn chủ yếu vì d/n lớn**; không có hằng số chung cho rel/(d/n) giữa loại ma trận (0.7–17).
6. **Phép quay sau lượng tử hoá** (block rotation) thêm ít (+2.7 % MSE) so với tối ưu mã và scale (+18 %); **ở cùng ngân sách byte, chi byte cho thêm scale thắng phép quay**. Lợi ích PPL riêng của phép quay rất nhỏ (0.07–0.64 %). (`[QM-R] QuantizeMath_V3.md`, `ideas/04-equal-memory`)
7. **Giới hạn lý thuyết của phép quay** cho absmax dưới mô hình Gaussian: lợi ích tối đa so với Haar ≈ ln d / ln r (0.54 bit khi d = 4096, r = 64); lợi ích vượt mức đó phải đến từ tính phi-Gaussian (massive activations). (`[QM-S] docs/RESEARCH.md` TL;DR — kết quả chưa kiểm ngoài)
8. **Kernel packed tự viết chưa chắc nhanh hơn dense FP16 ở batch 1**: GEMV eager thua; CUDA Graph một bước sinh mới thắng (+8.8 %, T4, 0.5B). Mọi tuyên bố tốc độ phải so backend tối ưu.
9. **Mamba2 state cache**: outlier theo cả hai trục; scale rank‑1 hai phía + g32 giữ INT4 Δppl ≤ 0.6 % trên 130m/370m/780m (nhưng là prior art Q-Mamba DSQ); INT8 rank‑1 checkpoint mỗi 16 token −0.011 % ppl; FP8‑e4m3 thường fail range, FP8‑e5m2 +4 %. (`[QM-C] HANDOFF.md` §0)
10. **Sai số theo lớp/trạng thái không dự báo tốt sai số đầu-cuối** (cả hai hướng: CV theo lớp sai ở Granite@64; state error 1.2 % ≈ +0.026 % ppl).
11. **Đánh giá tính mới**: phần dễ thấy (đồng nhất thức, phương pháp CV, scale hai phía, replay) thường đã có preprint 2025–2026; phần còn mới là kết quả *chính xác* (minimax, luật hữu hạn mẫu) hoặc *chứng chỉ* cho scheme có sẵn.

## 5. Các câu hỏi mở còn lại trong QuantizeMath (có thể nối sang dự án này)

- Hàng đợi GPTQ (`[QM-G] HANDOFF.md` §8): CV lưới mở rộng {1, 3, 10}; `stein_fixed` (Stein + damping 1.0, bỏ chi phí CV); ablation `down_proj`; damping theo công thức rel = c·d/n hoặc θ*/n; ngân sách 32/64 chuỗi; seed 1–2 cho Qwen; luật căn bậc hai phân bổ calibration cho MoE n_e ∝ √(π_e K_e); lượt bf16; Llama‑3‑8B, MoE lớn, Hadamard (QuaRot/QuIP#) trước GPTQ, 2 bit, act-order.
- CASS-Q (`[QM-C] NEXT_RUNS.md`): so vLLM exact replay vs INT8 cache có chứng chỉ trên GPU; định lý chặt (lower-bound family); mô hình scan khác (Mamba‑1, RWKV, GLA); DSQ baseline chính xác.
- Minimax rotation (`[QM-R] HANDOFF.md` §8): phản biện cận dưới, đối chiếu tiền lệ GMD/MIMO, so cùng checkpoint với GPTQ chuẩn có clipping tốt, đường W3/W4 tối ưu cùng backend.

## 6. Bộ nhớ lỗi dùng chung
Từ 21/12/2026, mỗi sự cố mới có hồ sơ riêng trong [incident index](../lessons/README.md); ghi nguyên nhân, cách khắc phục, kiểm chứng, bài học tổng quát và guard/regression. Commit bài học đã sanitize về ReGuide và dẫn SHA trong project handoff. Tra bài học khi gặp thao tác/lỗi liên quan; tái dùng nội dung đã xác minh nếu không đổi. Xem [error-learning protocol](error-learning-protocol.md). Các bảng lịch sử ở trên giữ nguyên provenance.

## 7. Kinh nghiệm kiểm chứng state compression / memory (LatentMemoryAgent)

- **LM exact finite-state reference:** với trạng thái rời rạc nhỏ, xây dựng oracle tối ưu bằng enumeration và kiểm bằng một formulation độc lập (pairwise compatibility so với bảng transition). Sau đó so cùng ngân sách, cùng tập ứng viên và cùng oracle access, trước khi scale. LM-U06 cho thấy code đếm chỉ thắng tuyến tính trong 6/15 workload; code phi tuyến tối ưu ở n=4,B=3,q=0.1 truy xuất 19.62% thay vì 34.38% (count) và 50% (linear); đây là bằng chứng phải giữ baseline mạnh và kết quả âm. [Lab report](https://github.com/lhaochen118-ship-it/ReImple-Lab/blob/b4cb13da796556fff4201dc8c41d16b88a662329/LM-U06/runs/lm-u06-local-20261226-02/peer/1/REPORT.md). Khi có kết quả local nhỏ, kiểm hash/source/FREEZE/raw evidence, phân biệt exact technical checks với novelty và chất lượng paper; không suy ra LLM hay GPU.
- Khi cost là số lần truy xuất oracle, báo riêng persistent state, shared parameters, external storage và latency. Kết quả giảm số query với oracle giả định miễn phí không chứng minh end-to-end nhanh hơn hoặc tổng dung lượng nhỏ hơn; LM-U06 đã đo CPython với oracle in-memory và code count chậm hơn linear. Cùng nguồn trên.

## 8. Kinh nghiệm mô hình hỗ trợ lấy mẫu / giải hệ nhỏ (FlipSpan-BN)

- **Positive:** trước khi viết kernel mới, tìm đồng nhất thức rút gọn đại số. FS116 dùng một nghịch đảo có ràng buộc tổng hệ số bằng 0 và coordinate deletion để tính leave-one-out chính xác; trên 12 lịch sử C96, setup nhanh hơn naive refit 25.89–27.44×, sai khác thực tối đa 2.10e-15. Tính đúng không bảo đảm mọi metric downstream: chi phí và logits trên LFW vẫn miss. [Evidence](https://github.com/lhaochen118-ship-it/Qualcomm-Quantization/blob/2ff88c6c9bd7f5117b69409e30500d6179a17158/research/contributions/F-FS116.md).
- **Negative engineering experience:** giảm kích thước hệ đại số không tự động giảm latency; FS117 exact grouping giảm tổng kích thước solve ~80%, nhưng setup chỉ 0.649×/0.604× do grouping và allocations. So matched implementation bao gồm validation, wrapper, data preparation; giữ baseline tối ưu và paired p90, không nhân speedup thành tốc độ toàn pipeline. [Evidence](https://github.com/lhaochen118-ship-it/Qualcomm-Quantization/blob/d2634df587a53f288b372d4e7f0bb1237df16ce4/research/contributions/F-FS117.md).
- **Positive/limited:** chỉ fit đúng contrast cần dự đoán trước khi ước lượng cả covariance. FS119 restricted scalar ridge giữ variance risk trong ngưỡng đã khóa trên 32 Fashion-MNIST và 12 C96 lịch sử; setup đo trên 12 lịch sử nhanh ~1.48–1.52×, chưa đạt 2×. Không coi archive reuse là independent confirmation; shared anisotropy prior có phản ví dụ khi covariance thay đổi giữa batch. [Archive evidence](https://github.com/lhaochen118-ship-it/Qualcomm-Quantization/commit/1f975bc9bfcfc97633976080561a747aac73eec9).

- **LM sampled-state evaluation guard:** Khi mô hình memory triển khai chỉ giữ một categorical latent code, không đánh giá bằng decoder nhận toàn bộ vector xác suất rồi báo ngân sách bit của một code. Phản ví dụ có hai code nhưng N lớp: mixture MAP đạt 100%, còn một code sampled chỉ đạt tối đa 2/N với nhãn đều; 803 kiểm tra cho N=2..128 đã xác nhận. Khi marginalization dùng ngoài agent để tính kỳ vọng, phải lấy kỳ vọng loss/accuracy từng code, không đọc từ mixture; nếu thực sự triển khai vector, tính đúng precision/dung lượng của nó. [Finding và bằng chứng](https://github.com/lhaochen118-ship-it/LatentMemoryAgent/blob/09c195cd4f89eb64f87b822550f4676da290fa78/research/contributions/F-U08-soft-evaluation.md). Đây là guard đánh giá, không phải chứng minh mô hình học tốt.

- **Negative / numerical:** tiny kernel contrasts can be cancellation-sensitive and subsequent scale multiplication amplifies error. FS121 preserved the failed wide fixture, used a direct reference fallback beyond the fixed bit profile, and kept the original wide parity failure; exact real arithmetic is not a floating-point guarantee. Its exact centered-deletion formula also missed measured setup thresholds despite fewer reductions. See [RE-20261226-FS121](../lessons/RE-20261226-FS121.md).

- **LM long-horizon memory audit:** cùng one-step teacher-forced defect không chứng minh rollout stability. Khi có reference state, thử fault injection và đo thời gian quay về reference, decision loss trong excursion, reachable trap và horizon. LM-U11 với one-step decision error 0.05% cho 0.04995% vs 31.615% tại H=1000 chỉ do cơ chế phục hồi khác; [exact diagnostic](https://github.com/lhaochen118-ship-it/LatentMemoryAgent/tree/c3c4b89e1ed93264a7d906eb58d24899138c6107/research/diagnostics/lm-u11). Finite-horizon probe bound cần confidence/range thực: 100,000 probes ở ví dụ lỗi hiếm vẫn cho upper bound trung bình 5.19% dù exact bound 0.05%; [raw evidence](https://github.com/lhaochen118-ship-it/LatentMemoryAgent/blob/33fdb2bc5b3298f058af91dc83f4ba723e385cc9/research/diagnostics/lm-u11/fault_probe_results.json). Không suy chứng nhận dài hạn từ không quan sát thấy lỗi hoặc dùng finite-horizon bound như guarantee vô hạn. Giữ direct rollout reference, so chi phí thực, phân biệt mathematical model và LLM. Đã so sánh tại cùng ngân sách số bước mô phỏng (không phải thời gian): fault-probe cho UCB nhỏ hơn 121/288, direct rollout 71/288, ngang nhau 96/288. Phục hồi nhanh có lợi cho probe; trap kéo dài có lợi cho direct. [Evidence](https://github.com/lhaochen118-ship-it/LatentMemoryAgent/blob/b2809dd7fd48fae56f69fbf2d9e7f2cef834e578/research/diagnostics/lm-u11/direct_rollout_results.json).

- **LM capacity/price calibration before scaling:** first compute an exact symbolic feasible-code benchmark and constant-label control at each memory budget and query price. LM-U10 majority3 at q=.1 made constant output competitive; conditional4 K=4 could not be exact (minimum K=8), so more epochs alone cannot remove the representational barrier. [Lab report](https://github.com/lhaochen118-ship-it/ReImple-Lab/blob/1251ac62f60f8a0d6ca50635f3045b564d07b6ce/LM-U10/runs/lm-u10-local-20261226-03/peer/1/REPORT.md). Learned rollout improved conditional4 ID but lost under shift; report both. Match architecture/data/price, no uncharged oracle or soft mixture state.
- **LM synchronization vs nominal exactness:** a correct latent update rule on aligned states can still have an invariant corrupted-state error direction. Under a scoped full-support bit-overwrite model, noninjective fixed linear parity codes have such a direction; count codes can resynchronize, but expected recovery may be prohibitively large for bigger biased blocks. [Proof checks and numeric evidence](https://github.com/lhaochen118-ship-it/LatentMemoryAgent/tree/192b6b38c20eee9bd70fe47ad3d2cd7a1eac2f23/research/diagnostics/lm-u14). Test exactness AND recovery after fault, including worst valid state, persistent traps, query cost, finite horizon and repeated corruption. Do not infer recovery from clean accuracy or eventual convergence. The result is a scoped synthetic model, not LLM evidence.

- **Positive / scope:** FS120 demonstrated independently auditable native single-factor setup, 4.18–5.02× vs strongest tested NumPy, all 34 groups; preserve mutation-test corrections and compare actual total pipeline separately. See [RE-20261226-FS120](../lessons/RE-20261226-FS120.md).

- **LM repeated-fault comparisons:** match both the latent-code alphabet and corruption channel (probability, timing, valid-code vs physical-bit perturbation) before comparing recovery. Single-fault convergence does not imply low persistent error under repeated faults. In LM-U16, uniform wrong-valid-code corruption at equal B showed selective count improved 29/30 stationary cases vs parity+cache, but lost one and often used more oracle reads. Distinguish stationary from fixed-horizon error, and model-based numerical checks from real LLM evidence. [Matched evidence](https://github.com/lhaochen118-ship-it/LatentMemoryAgent/tree/0bb41da64366a9e5e98555dc6a1cb765e72a679d/research/diagnostics/lm-u16).
- **LM contradiction-audit shift guard:** optional checks can detect an otherwise impossible observation for a correct compressed state, and modify only those invalid inputs without harming nominal exactness. However, the correction target depends on workload. LM-U17 optimized 31/48 cells on their design populations, all 31 lost advantage after the specified shift; 17 ties. Do not promote population-optimal repairs as generalizing. Freeze robust scenario choices before fresh tests and charge any context-estimation state/side information. LM-U18 exhaustive 625 fixed policies on 12 design populations and 3 prices: only no-audit policy is nonworse than itself everywhere; mean/minimax-regret policy improves some cases but loses 6/12, 6/12, 8/12 fresh population cells. No universally safe fixed audit in this finite deterministic family. [Evidence](https://github.com/lhaochen118-ship-it/LatentMemoryAgent/tree/e8f7fb85502d6e00286a817f8f2295eafb0e9447/research/diagnostics/lm-u18). [Evidence](https://github.com/lhaochen118-ship-it/LatentMemoryAgent/tree/2e427dbf8d01bd9ab6f30eefd1f89e508a6759aa/research/diagnostics/lm-u17).

- **LM clean-memory prerequisite for fault-aware training:** LM-U15 confirmed scratch fault training can lower fault excess by forgetting the underlying information. On parity3 at 3000 updates B (fault) had worse clean error in all 3 seeds than A (clean); teacher-initialized C/D comparison is informative but uses extra supervised code access. Require clean task success vs strong exact/constant controls, same capacity and fault law, paired absolute and excess errors, then recovery. Do not equate 89/89 engineering checks with learned success. [Evidence](https://github.com/lhaochen118-ship-it/ReImple-Lab/blob/2ef6a0ea3aa97ff41a0797b659286c08a542da8e/LM-U15/runs/lm-u15-local-20261226-04/peer/1/REPORT.md).
- **LM natural-language benchmark storage guard:** on official LoCoMo (10 released generated conversations, 1,527 evidence-valid nonadversarial QA), BM25 Recall@10 .5721 beats simple 512-d int8 signed hash + exact cosine rerank .3948; 256/512 packed index bytes alone exceed raw text archive, and rerank needs 32 candidate reads. Count actual index + archive + metadata, report retrieval evidence separately from LLM QA. Local diagnostic shares precomputed cosine baseline scores in evaluator, so candidate-read budget is a logical interface, not measured execution latency. Use pretrained semantic embeddings and stronger sparse/dense baselines before scaling. [Evidence](https://github.com/lhaochen118-ship-it/LatentMemoryAgent/tree/ea0345efba4b770b36c0fd3fdbe60ea44eed77f2/research/diagnostics/lm-u19).
