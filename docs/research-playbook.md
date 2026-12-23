# Research playbook: từ chọn đề tài đến bản thảo

Quy trình nghiên cứu đã dùng thật trong QuantizeMath (3 hướng lớn: lý thuyết calibration GPTQ, minimax rotation, CASS-Q cho Mamba2), kèm điều đã đúng, điều đã sai và cách sửa. Ký hiệu nguồn `[QM-G]`, `[QM-R]`, `[QM-C]`, `[QM-S]` giải thích ở [working-rules.md](working-rules.md).

---

## 1. Chọn đề tài

### 1.1 Cách đã làm
- Xét **6 ứng viên** trước khi chọn, xếp hạng *sau* khi kiểm prior art (`[QM-G] docs/RESEARCH.md` Part II.1):

  | # | Vấn đề | Prior art 2026 | Tiềm năng |
  |---|---|---|---|
  | P1 | Lý thuyết thống kê chính xác của calibration trong PTQ bậc hai (GPTQ) | có đồng nhất thức + CV, chưa có kết quả chính xác | Cao, được chọn |
  | P2 | Giới hạn phép quay cho absmax | đã làm ở nhánh trước | Trung bình |
  | P3 | FP4/MX: ghép phép quay + lưới phi đều | MR-GPTQ (ICLR 2026) | Trung bình |
  | P4 | Lan truyền sai số theo độ sâu | dày đặc (GPTAQ, Qronos, QEP) | Thấp–TB |
  | P5 | KV cache: hình học softmax | SageAttention, ZipCache | Thấp |
  | P6 | Precision scaling law | Kumar et al. (ICLR 2025) | TB, rủi ro cao |

- **Tiêu chí chọn** (`[QM-G] docs/HANDOFF.md` §3.1): (i) gần thực hành (ví dụ damping 1 %/5 %/10 % là hằng số không có lý thuyết); (ii) có chiều sâu toán; (iii) **kiểm sai được rẻ** — mọi dự đoán kiểm được ở mức một lớp trên CPU trước khi tốn GPU; (iv) tổng quát cho cả họ phương pháp.

### 1.2 Bài học
- **Prior art có thể đổi hướng giữa chừng.** Ý tưởng ban đầu "GPTQ = chuỗi hồi quy ridge + chọn damping bằng CV" hoá ra đã có trong một preprint (Zenodo 10.5281/zenodo.24281200). Quyết định: giữ bài toán, coi đồng nhất thức là bổ đề đã biết và **dời đóng góp sang các kết quả chính xác** (luật hữu hạn mẫu, minimax, S-transform, luật damping 1/n, Stein-GPTQ). (`[QM-G] HANDOFF.md` §3.2)
- **"Lĩnh vực chuyển động theo tuần"**: lặp lại tìm prior art trước khi viết bài, kiểm các bản cập nhật của bài gần nhất. (`HANDOFF.md` §3.2, §9)
- Định vị trung thực: "lý thuyết thống kê của calibration", **không** phải "phương pháp mới", khi phương pháp thực hành chính là của người khác. (`HANDOFF.md` §3.3)
- CASS-Q: mục tiêu "chứng chỉ sai số cho scan" hoá ra T1/T2 là phân tích nhiễu tích tiền tố cổ điển; quantizer R2 trùng Q-Mamba DSQ; replay trùng ReplaySSM. Đề xuất định vị lại: **"phiên bản có chứng chỉ của các scheme hiện có"** thay vì quantizer mới (`[QM-C] reports/FINAL_REPORT.md` §6).
- **Khi dự án mở rộng một bài gốc của một nhóm (ví dụ Qualcomm AI Research trong `Qualcomm-Quantization`):** chọn bài gốc theo cùng 4 tiêu chí; ngay từ đầu liệt kê các bài *sau* bài gốc đã mở rộng nó (cùng phương pháp *và* cùng hiện tượng), vì phần dễ thấy nhất thường đã có người làm.

---

## 2. Rà prior art (quy trình bắt buộc)

1. **Ghi delta prior art:** câu hỏi tìm kiếm, nguồn thực sự dùng, kết luận/độ sâu đọc và khoảng trống chưa kiểm chứng. Lưu truy vấn chính xác khi cần tái lập hoặc chẩn đoán kết quả tìm kiếm; dẫn link log đã có, không chép mọi truy vấn vào mỗi handoff.
2. **Đọc toàn văn bài gần nhất**, không dừng ở abstract (dùng subagent + `pdftotext`). Bài chỉ đọc abstract phải ghi "chưa đọc toàn văn"; giữ DOI/URL, version và trích dẫn đúng phần đã dùng.
   - **Ghi mức xác minh của từng nguồn** ngay trong bảng prior art: "đọc toàn văn" / "chỉ abstract" / "chỉ trang tổng hợp (không vào được trang arXiv)" / "biết từ trước, chưa kiểm lại trong phiên này". Có mục "Độ sâu đọc (nói thật)" ở đầu báo cáo (`[QM-C] research/cassq/PRIOR_ART_AUDIT.md`).
   - **Lượt tải thất bại cũng ghi lại** (ví dụ SIAM trả HTTP 403; bản PDF eScholarship hoá ra là bài khác) và giữ tiêu chí loại bỏ phụ thuộc vào nguồn đó ở trạng thái **còn mở**, không coi là đã qua (`PRIOR_ART_AUDIT.md`, mục Mathias 1995).
3. **Tìm theo hiện tượng, không chỉ theo phương pháp** (quy tắc #20). Hai lần bỏ sót có thật:
   - MaCa (arXiv 2602.07465) được subagent đọc ngày 14/12 nhưng **không được ghi lại**, chỉ phát hiện ở lượt rà 16/12 (`[QM-G]` commit `d84d8ab`).
   - Q-Mamba DSQ (Findings ACL 2025) và ReplaySSM (arXiv 2610.13778) bị sót cho đến audit D8 → R2 không còn là quantizer mới (`[QM-C] DECISION_LOG.md` D8 #10).
4. **So sánh theo cột**: decision set, loss, luật mẫu, điều kiện, chuẩn hoá, định thức, thứ tự inf/sup, hằng số (`[QM-R] docs/Research_Execution_Specification.md` §2). Nếu cùng bài toán qua đổi biến/đổi cơ sở thì trích định lý gốc và hạ xuống hệ quả.
5. **Nhãn cho từng kết quả**: mới / đã có (trích) / chưa kiểm. Quy ước nhãn trong tài liệu khoa học (`[QM-S] docs/RESEARCH.md`): **[Đã chứng minh]**, **[Đã biết]**, **[Mới, cần kiểm tra prior art]**, **[Conjecture]**, **[Đã kiểm số]**; mỗi mục tham khảo ghi *published* / *venue chưa đối chiếu* / *preprint*.
6. **Nếu prior art đã có kết quả chính: dừng và viết pivot memo** (`[QM-C] package_v2/AGENT_IMPLEMENTATION_PROMPT.md`).
7. Ghi các mối liên hệ reviewer có thể chỉ ra (ví dụ hệ số (n−1)/(n−1−p) cùng họ với phương sai ngoài mẫu của danh mục minimum-variance Kan–Zhou) để trích dẫn sớm (`[QM-G] HANDOFF.md` §11).

---

### 2b. Công cụ tra cứu đã dùng được (học từ phiên lập danh sách bài Qualcomm, 12/2026)
- **Mạng qua proxy:** `urllib` của Python có lúc treo ⇒ dùng `curl` (đặt timeout). Không bao giờ vượt Cloudflare/bot check (SJR, dblp.org, Semantic Scholar 429): thử bỏ qua bằng trình duyệt đã bị chặn vì là truy cập trái phép ⇒ thay bằng nguồn khác hoặc danh sách thủ công có ghi rõ.
- **OpenAlex** (không cần key): lọc `raw_affiliation_strings.search:<tổ chức>`; phân trang bằng `page=` (cursor cần key). Dùng tìm bài theo affiliation và mở rộng theo danh sách tác giả.
- **arXiv API:** gọi `id_list` theo lô 100 id để lấy ngày, `comment`, `journal_ref`; truy vấn tìm kiếm dễ bị rate-limit.
- **OpenReview** `api2.openreview.net/notes/search?term=…&source=forum`: cho venue thật (kể cả bản ghi dblp), phân biệt accepted / under review / withdrawn. Chạy song song vài luồng, chỉ cho tập bài cần.
- **Trang JS-rendered** (ví dụ trang papers của Qualcomm): tìm API phía sau (GraphQL) thay vì cào HTML.
- **Xác minh affiliation bằng PDF** (`pdftotext` trang 1–2): loại bài chỉ cảm ơn tài trợ, "now with …", đơn vị trùng tên (Qualcomm Institute UCSD, phòng lab liên kết).
- **Xếp hạng venue:** CORE/ICORE (export CSV ở portal.core.edu.au). Regex venue phải chặn nhầm lẫn: ICMLA≠ICML, ASP-DAC≠DAC, AAAI Spring Symposium≠AAAI, workshop/Findings/"work-in-progress"/"under review" không tính là bài chính. Khi đếm "A*" bằng COUNTIFS phải thoát ký tự (`"A~*"`).
- Kiểm danh sách bằng **diff tiêu đề bị thêm/bớt** sau mỗi lần sửa bộ lọc, không chỉ nhìn tổng số.

## 3. Đi theo cổng (gated waves) — không nhảy cóc

Hai dạng đã dùng:

| `[QM-C]` Waves (spec CASS-Q) | `[QM-R]` Cổng G0–G5 |
|---|---|
| W0: prior art + chứng minh độc lập định lý chính | G0: tái lập số cũ từ JSON (không chạy lại Kaggle) |
| W1: test toán CPU/FP64 (M01–M14), tìm phản ví dụ | G1: chứng minh (bảng ledger) |
| W2: thí nghiệm tổng hợp | G2: mã CPU + audit |
| W3: mô hình thật nhỏ (Mamba2-130m) + baseline | G3: dự đoán cơ chế (32/32 phép so) |
| W4: phần cứng — chỉ khi mọi cổng trước đạt | G4: thay GPTQ thực tế, so baseline mạnh |
| | G5: paper |

- Một cổng chỉ PASS khi **mọi tiêu chí nêu rõ** đều đạt. Nếu một định lý hay smoke test fail: dừng việc phụ thuộc, giữ phản ví dụ, chỉ ra giả thiết bị vi phạm. **Không âm thầm làm yếu định lý hay đổi metric sau khi thấy kết quả.**
- Ví dụ thật: rotation v1 **không qua G4** (0/18 so baseline mạnh) → dừng nhánh triển khai, không mở GPU (`Research_Execution_Specification.md` §0). Chỉ mở lại khi có nguyên lý mới và pilot mới đóng băng trên dữ liệu chưa dùng.
- **Điều kiện chuyển sang bản thảo NeurIPS** (`Research_Execution_Specification.md` §7): G1 xong, G2 tái lập độc lập, G3, một stress test phụ thuộc, rà novelty không trùng. Bài lý thuyết phải có bảng thất bại G4, phần đuôi nặng, phạm vi giả thiết, chi phí. Bài phương pháp phải thêm G4 + đo bộ nhớ, latency, PPL có đối chứng. "Nếu chỉ có giả định đẹp và pilot yếu, giữ là research draft."

---

## 4. Vòng giả thuyết → thí nghiệm

### 4.1 Đóng băng trước (pre-registration)
- Trước mỗi lượt chạy viết `FREEZE.md` (mẫu: [templates/FREEZE_TEMPLATE.md](../templates/FREEZE_TEMPLATE.md)): thiết kế, đối chứng, seed, split, tiêu chí PASS/PARTIAL/NOT YET, **dự đoán có khoảng số cụ thể** và **điều gì sẽ thay đổi quyết định nghiên cứu**.
- Ví dụ mẫu mực (`[QM-G] HANDOFF.md` §5.4): trước khi chạy lại Qwen2.5‑7B ở fp32, viết 4 dự đoán (fp32 hữu hạn trong 8.0–8.6; nếu fp32 cũng phân kỳ thì là lỗi thuật toán; fp32 @16 lệch < 1 % so với fp16; 4 bit trong 7.9–8.2). Sau đó chấm từng dự đoán: đúng / sai / sai một phần, kể cả khi sai (Stein+CV đúng trên WT2 nhưng sai trên C4).
- `[QM-C]` ghi các dự đoán P1–P17 trong `NEXT_RUNS.md`/`DECISION_LOG.md` **commit trước khi có kết quả**; ngoại lệ (đã thấy một cấu hình smoke) được khai báo (`HANDOFF.md` §11).
- Mọi thay đổi sau khi đã đóng băng được **khai báo riêng** (`[QM-C] DECISION_LOG.md` D5 "Changes made after the D4 pre-registration (disclosed)"). Kiểm tra sau khi nhìn dữ liệu (V3.1, V3.2) được gắn nhãn thăm dò, không thay endpoint chính (`[QM-R] docs/QuantizeMath_V3.md` §1).

### 4.2 Thiết kế đối chứng (điều reviewer chắc chắn hỏi)
- **Baseline mạnh, không chỉ baseline mặc định.** Bài học lớn nhất của hướng GPTQ: CV damping thắng GPTQ‑1 % rất rõ, nhưng khi thêm baseline **damping cố định lớn** thì fixed rel=1.0 thắng CV 8/11 cấu hình (WT2), 6/11 (C4) → lợi ích chủ yếu đến từ "damping lớn hơn nhiều so với 1 %", không phải từ tính thích nghi của CV (`[QM-G] HANDOFF.md` §5.6, 41 test case). Câu hỏi này lẽ ra phải đặt ra ngay từ đầu.
- **Kiểm lưới tham số có bị chặn trần (censoring).** CV chọn đúng trần lưới 0.75 cho 97–98 % ma trận OLMoE @16 chuỗi → "Stein+CV" thực chất là damping cố định 0.75 + Stein (`HANDOFF.md` §5.5). Luôn in tỉ lệ lựa chọn rơi vào biên lưới.
- **So cùng ngân sách byte (matched memory).** V4: phép quay khối 16 giảm MSE khi giữ một scale/hàng, nhưng nếu chi cùng số byte cho thêm scale thì **cả ba cách lưu phép quay đều thua** (`[QM-R] ideas/04-equal-memory/README.md`). Luôn đếm byte chính xác (header + mã đóng gói + scale FP16 + metadata phép quay) và so với đối chứng tiêu cùng byte.
- **Tách nguồn lợi ích bằng ablation.** V3: "GPTQ + tối ưu mã và scale" đã giải thích phần lớn lợi ích (+18.3 %), phép quay khối chỉ thêm +2.7 % (`QuantizeMath_V3.md` §2). Ablation còn nợ ở `[QM-G]`: chỉ đổi damping của `down_proj`.
- **"Tốt nhất chọn sau khi xem test" là đối chứng không công bằng**: được báo nhưng gắn nhãn (`HANDOFF.md` §5.6).
- **Nhiều seed thay đổi kết luận.** Seed 0 cho "GPTQ‑1 % tệ hơn RTN"; qua 3 seed chỉ đúng 1/3 (3 bit) và 2/3 (4 bit) → phải sửa nhận định, nhấn mạnh "thắng ở mọi seed" và "ổn định theo seed" (std giảm ~3.7×) thay vì "thua RTN" (`HANDOFF.md` §5.2b, commit `09cc276`).
- **Proxy theo lớp ≠ end-to-end.** CV tối ưu sai số tái tạo từng lớp thua 1 % ở Granite 3 bit/64 chuỗi (CPU); sai số trạng thái tương đối 1.2 % chỉ tốn +0.026 % ppl (`[QM-C] HANDOFF.md` §3 "C-ppl"). Luôn có ít nhất một chỉ số đầu-cuối.
- **Fold CV theo đơn vị độc lập (chuỗi), không theo token**: fold theo token cho damping quá nhỏ (105.1 vs 208.9 ppl ở Granite 3 bit/8 chuỗi) (`HANDOFF.md` §5.1).
- **Giao thức chuẩn GPTQ cho LLM**: calibration C4 train, chuỗi 2048, tập nhỏ lồng trong tập lớn (16 ⊂ 128), đánh giá WikiText‑2 test và C4 validation 256×2048; quantizer bất đối xứng min-max, per-channel hoặc group 128 (`[QM-R] experiments/kaggle/qcal_e2e_gpu.py` docstring).

### 4.3 Thống kê và cách báo
- Báo **"thắng x/y cấu hình"** với dấu `<` nghiêm (hoà không tính thắng) + **trung vị gain ghép cặp** `100(1 − L_A/L_B)`. Không cộng trung vị để phân bổ nguyên nhân (`QuantizeMath_V3.md` §2).
- **Không coi các cặp là độc lập** khi chúng lồng nhau (cùng model, offset lồng theo n) và **không cộng hai đơn vị mẫu khác nhau** (tài liệu vs cửa sổ) (`[QM-R] HANDOFF.md` §8 "Sau V15"; `Research_Execution_Specification.md` §6).
- Bootstrap ghép cặp (ví dụ 10 000 lần, seed 321) chỉ là thăm dò khi các đoạn lân cận phụ thuộc; không thay độ bất định theo calibration/seed/model.
- PPL báo **từng seed, cả WT2 và C4**, kèm paired log-PPL; không dùng 3 seed để khẳng định độ tin cậy 90 % (`Research_Execution_Specification.md` §7).
- Phân biệt **lỗi số với lỗi thuật toán trước khi kết luận**: GPTQ‑1 % ra NaN ở Qwen2.5‑7B @128 chuỗi; chẩn đoán fp32 cho thấy là lỗi số fp16 ở `down_proj` lớp 3, không phải bùng nổ trọng số → không được viết "GPTQ‑1 % luôn phân kỳ" (`HANDOFF.md` §5.3–5.4).
- Giữ mọi nhận định **trong miền đã kiểm** (ví dụ "lợi thế chỉ xác nhận với mã này, cache ngắn và T4; không suy rộng sang vLLM") (`[QM-R] ideas/01-minimax-rotation/decode-graph/README.md`).

- **Baseline chặt nhất quyết định verdict.** Smoke test cho thấy baseline đăng ký trước ("độ rộng đồng nhất rẻ nhất", lưới {4,5,6,8,10,12,16}, max theo head) bị thổi phồng bởi lưới thô; thêm (b) theo head trên lưới cũ và (c) theo head trên mọi số nguyên 4..16 **trước** lượt chính; báo cả ba, verdict theo (c) (`[QM-C] DECISION_LOG.md` D5 #2).
- **Tách lượt vì RAM nhưng giữ đúng thiết lập đã đăng ký** (MAIN chunk 256 / TOPO chunk 64 khớp tiêu chí 1–3 và 4) (D5 #3).
- **Hậu kiểm sau khi thấy bất ngờ** (ví dụ nửa sau WikiText‑2 tăng PPL, 6/32 tài liệu tăng PPL): vẫn chốt dự đoán trước khi tính; chia đoạn liên tiếp (128 đích, giữ ngữ cảnh 1024) hoặc đầu/cuối từng tài liệu; báo **leave-one-out** (bỏ từng đoạn/tài liệu); **không đổi endpoint chính, không chọn lại offset/cửa sổ, không coi các đoạn là độc lập** (`[QM-R] ideas/01-minimax-rotation/long-ppl/SEGMENT.md`, `paired-docs/TAIL.md`).
- **Holdout mới khi kết quả sát ngưỡng:** giữ nguyên payload và tham số, chuyển sang văn bản **chưa dùng** (ví dụ Project Gutenberg `https://www.gutenberg.org/cache/epub/ID/pgID.txt`, ghi SHA‑256 của đúng byte tải về), cửa sổ token cố định theo từng tokenizer (ví dụ [16384,18432), 8 chuỗi, không BOS), ghi loss từng chuỗi, báo số chuỗi thắng + leave-one-sequence-out. Đây là kiểm bổ sung: **không gộp vào để đổi ngưỡng chính** (`[QM-R] ideas/01-minimax-rotation/shared-control/HOLDOUT.md`).
- Khi tái dùng mẫu cũ thì ghi rõ "**không xem là holdout mới**" và chỉ kết luận lợi ích riêng của thành phần mới khi thắng từng đối chứng (`[QM-R] docs/BOUNDED_GRID_FREEZE.md`).

### 4.4 Chấm kết quả
- Thang PASS / PARTIAL / NOT YET / FAIL; điều kiện FAIL theo [working-rules.md](working-rules.md) #13–17.
- Kết quả hơi âm → biến thể có lý do, chạy ngay lượt sau (ví dụ A2' column scales hơi âm → R2 rank‑1 two-sided scales PASS trên 3 kích thước mô hình; `[QM-C] DECISION_LOG.md` D7–D9).
- Kết quả rõ ràng xấu sau khi đã soát code → FAIL và **thu hẹp phạm vi** (CASS-Q: chứng chỉ cho truy hồi ma trận/non-normal cert/obs 3e7 → giới hạn phạm vi về decay vô hướng/đường chéo).

---

### 4.5 Báo cáo đợt và tính nhất quán của tài liệu
- Mỗi đợt có một báo cáo riêng (`WAVE1_REPORT`, `KAGGLE_BATCH_REPORT`, `WAVE5_REPORT`) gồm: bảng **dự đoán P1…Pn so với kết quả** (PASS / MOSTLY PASS / MISS / MIXED), bảng lỗi + phản ví dụ phát hiện được, tổng số kiểm theo file (`count_checks.py`) (`[QM-C] reports/`).
- **Không viết số trước khi tính:** từng ghi tổng kiểm 588 360 512 trước khi chạy `count_checks.py` (đúng là 593 540 432) → mọi tổng phải đi qua script và thành claim trong `verify_claims.py` (`DECISION_LOG.md` D9 #13).
- Mô tả cấu hình phải lấy từ **output/log thật**, không từ ý định: lượt "layers 0/6/12/18" thực ra chạy cả 24 lớp vì cờ `--layers` bị bỏ qua; mô tả "3-layer" thực ra là ba vòng lặp khác nhau (D9 #1, #3). Ghi cấu hình vào từng dòng output.
- Sau mỗi đợt cập nhật **mọi** tài liệu cũ bị lỗi thời (NEXT_RUNS còn liệt kê việc đã xong → bảng trạng thái ở đầu; báo cáo còn ghi "không GPU" → phụ lục) và làm tròn phát biểu theo số thật ("trong 3 %" → "trong 6 %" khi 8.56 vs 9.05) (D9 #4, #8, #9).

## 5. Lý thuyết: chứng minh và phản biện

- **Proof ledger** dạng bảng `id | status | independent derivation | break case | citation | reviewer note` (`Research_Execution_Specification.md` §2; `[QM-C] research/cassq/PROOF_LEDGER.md`). PASS toán chỉ khi đủ chuỗi suy luận; **test số không thay chứng minh**.
- Mỗi định lý ghi: giả thiết, kiểm kích thước, loại kỳ vọng, từng bước, **trường hợp biên**, cách tìm phản ví dụ, chỗ cần phản biện.
- **Giữ phản ví dụ thành file riêng** (`[QM-C] counterexamples/CE-01..03`): CE-01 test dùng sai envelope; CE-02/CE-03 chứng chỉ SR với cap nổ lên 1e67 và 1e138 → dẫn tới T7 v3b (Bernstein, ≤ 11.2× quan sát). Cần **4 phiên bản** mới có chứng chỉ dùng được.
- **Phản biện bằng AI độc lập** (`[QM-R] ideas/01-minimax-rotation/AI_REVIEW.md`): một lượt đọc chỉ để tìm phản ví dụ, độc lập với lập luận gốc. Ghi rõ "chưa có xác nhận bên ngoài". Hai chứng minh do cùng tác giả không phải kiểm độc lập (`QuantizeMath_V3.md`).
- **Kiểm số**: Monte Carlo với dung sai `6·SE + 1e-10`; dung sai tất định chốt trước theo quy ước `abs(x−y) <= atol + rtol*abs(y)`; sai ngưỡng là FAIL kỹ thuật, **không đổi epsilon sau khi thấy lỗi** (`Research_Execution_Specification.md` §5, ma trận smoke S01–S20).
- Viết rõ biên: "Số mũ tiệm cận tự nó chưa bảo đảm lợi ích ở ngân sách cụ thể"; "không suy từ định lý trên cầu sang W3 affine".

---

## 6. Tự phản biện kiểu reviewer

Làm trước khi viết, ghi vào tài liệu đánh giá (`[QM-G] docs/RESEARCH.md` Part VIII; `[QM-C] reports/FINAL_REPORT.md` §4–5):
1. Bảng "cái gì đứng vững, cái gì chưa" theo 3 cột: toán / kiểm tổng hợp / mô hình thật.
2. **Phản biện dễ đoán + câu trả lời**, ví dụ: "Định lý 1 chỉ là mô men inverse‑Wishart của OLS", "giả thiết Gaussian i.i.d. không thực tế", "thực nghiệm nhỏ (1 mô hình 1B, CPU, 1 bộ dữ liệu)", "cải thiện so với prior art là bao nhiêu?".
3. **Ước lượng xác suất accept trung thực + việc làm tăng xác suất**:
   - GPTQ calibration: 20–30 % như hiện tại → 35–45 % nếu chứng minh Conjecture 1 + Định lý 4(d) → 50–60 % nếu thêm mở rộng elliptic/phụ thuộc + thực nghiệm lớn.
   - CASS-Q: top venue ~5–10 %, workshop ~40–60 %; cần A3 (vLLM/kernel GPU) + C2 (định lý chặt) cho main track.
   - Nhận xét chung: lý thuyết đẹp mà **không có kernel/tốc độ thật, một họ mô hình, CPU** → khó main track.
4. Danh sách "thực nghiệm chưa làm (khai báo trung thực)" (`RESEARCH.md` VII).

---

## 7. Viết bài

- Theo quy tắc #27: paper + REPRODUCE **viết một lần ở cuối**. Trong lúc nghiên cứu chỉ giữ hồ sơ ý tưởng, chứng minh, FREEZE, code, dữ liệu gốc, metadata, audit.
- Mục **"Điều đã có từ trước và không được nhận là của tôi"** ngay trong tài liệu nghiên cứu/bài: liệt kê rõ phần thuộc về prior art (ví dụ đồng nhất thức ridge và chọn damping bằng CV thuộc [ChenYeh]; ba preprint 2026 đi trước ở phần dễ thấy nhất) và nói thẳng reviewer sẽ đánh giá phần nào là đóng góp (`[QM-G] docs/RESEARCH.md`).
- Khi đặc tả được chốt **sau khi đã thấy một phần số liệu** (ví dụ V4.1 chốt sau khi thấy MSE Alice của V4), ghi điều đó ở dòng đầu đặc tả và không coi lượt đó là xác nhận độc lập (`[QM-R] docs/BUDGET_SIGN_FREEZE.md`).
- Khung bài mẫu (`[QM-C] FINAL_REPORT.md` §6): Problem (có động lực thực tế, ví dụ vLLM RFC) → Background (ghi công prior art) → Đóng góp → Experiments → Limitations đầy đủ.
- **Bắt buộc báo kết quả âm** (Granite@64, giới hạn down_proj, P5 miss…) — reviewer sẽ hỏi (`[QM-G] HANDOFF.md` §8.C).
- Nếu không đạt các điều kiện lý thuyết then chốt → cân nhắc TMLR/JMLR/workshop thay vì main track.
- REPRODUCE.md mẫu (`[QM-C] research/cassq/REPRODUCE.md`): bảng phiên bản môi trường; URL dữ liệu + SHA‑256; **lệnh chính xác cho từng file kết quả** (khôi phục từ log, không viết từ trí nhớ); quy tắc bộ nhớ; seed; non-determinism đã biết; ghi chú API thư viện học được khi chạy; cái gì không thể chạy lại.

---

## 8. Checklist trước khi gọi một kết quả là "đóng góp"

- [ ] Đã rà prior art theo cả phương pháp và hiện tượng; có log truy vấn; đã đọc toàn văn bài gần nhất.
- [ ] Có FREEZE với dự đoán ghi trước; mọi thay đổi sau đó được khai báo.
- [ ] So với baseline mạnh (kể cả hằng số tốt "chọn sau"), cùng ngân sách byte/FLOP, nhiều seed.
- [ ] Có chỉ số đầu-cuối (PPL WT2 + C4, hoặc accuracy) chứ không chỉ proxy theo lớp.
- [ ] Đã soát lỗi số (fp16/bf16 overflow, NaN) trước khi diễn giải.
- [ ] Mọi số trong tài liệu có claim trong script kiểm và khớp dữ liệu thô.
- [ ] Phạm vi tuyên bố khớp miền đã kiểm; giới hạn ghi rõ.

## 9. Chiến lược đa công trình
Nguồn: yêu cầu nâng cấp prompt của người dùng. Dùng [master prompt](autonomous-research-agent.md) cho pipeline portfolio → math discovery → prior-art tribunal → claim-evidence → G0–G6 → adversarial review. Các gate chi tiết trong playbook vẫn hữu ích cho từng hướng nhưng không thay gate manuscript. Dùng [portfolio template](../templates/PORTFOLIO_TEMPLATE.md) và [review template](../templates/REVIEW_TEMPLATE.md). Điểm tự đánh giá không phải xác suất accept; chỉ giữ số ước lượng cũ dưới dạng lịch sử, không dùng như calibration. Đánh giá theory/negative/concept theo tiêu chí phù hợp. Không benchmark lại toàn bộ bài gốc nếu không cần, nhưng bổ sung đối chứng quyết định khi thiếu hoặc không tương thích.

## 10. Tập trung theo đợt
Nguồn: yêu cầu cập nhật người dùng. Sàng lọc rộng, phát triển sâu chỉ 2–3 hướng đồng thời (tối đa 3 toàn portfolio); lưu mọi ý tưởng tiềm năng còn lại trong folder/hồ sơ riêng và backlog xếp hạng. Chỉ promote khi có slot và có căn cứ. Các wave/gate và tài nguyên song song phục vụ nhóm ACTIVE. Xem [master prompt](autonomous-research-agent.md) §2.1.

## 11. Trình tự thực thi và kiểm toán
Mục tiêu ít nhất 20 bài báo A* và hướng tới khả năng accept NeurIPS 70–90%, theo nhóm 2–3 ACTIVE. Trình tự bắt buộc: đọc bài học → sàng lọc → prior art ban đầu → toán + đối chiếu sâu → FREEZE → kiểm code/tài nguyên → chạy → đối chiếu → học từ lỗi → gate review. Dùng [execution map](execution-map.md), [engineering](optimization-and-quantization-engineering.md) và [error learning](error-learning-protocol.md). Không dùng mục tiêu xác suất thay cho bằng chứng.

## 12. Research memory và đóng gói đóng góp
Nguồn: yêu cầu người dùng ngày 21/12/2026. Sau tối đa 3 bước nghiên cứu có ý nghĩa hoặc ranh giới an toàn sau 30 phút, sau batch và trước gate/handoff, áp dụng [research-memory protocol](research-memory-protocol.md). Phát hiện toán học, cơ chế, thuật toán, kết quả thực nghiệm/âm, counterexample, known fact và conjecture được lưu ở repo đề tài theo F-ID, importance I0–I4, novelty/evidence, proof/run, dependency và role. Incident đã sanitize về ReGuide main. Chọn paper theo P-ID, central claim, dependency closure, evidence và overlap; workshop subset phải tự đứng được, A/A* ưu tiên kết quả có significance đủ mạnh, nhiều paper chỉ khi đóng góp thực sự độc lập. Đây là inventory/planning, không thay #27 hoặc gate G0–G6. Xem [finding](../templates/FINDING_TEMPLATE.md), [paper plan](../templates/PAPER_PLAN_TEMPLATE.md) và [checkpoint](../templates/RESEARCH_CHECKPOINT_TEMPLATE.md).

## 13. Đối chiếu chất lượng paper và triển vọng NeurIPS
Dùng [chuẩn đánh giá](neurips-readiness-assessment.md) và [assessment template](../templates/NEURIPS_ASSESSMENT_TEMPLATE.md) để xây panel đối chiếu không cherry-pick, đánh giá từng đóng góp theo theorem/mechanism/assumptions/evidence và bốn trục chính thức. Ghi T70 riêng dự báo accept; review score không phải probability. Lưu kết quả tại repo đề tài, cập nhật theo gate và checkpoint.
