# Phân bổ tài nguyên qua ReImple

Nguồn vận hành: [resource model](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/RESOURCE_MODEL.md), [WORKERS](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/WORKERS.md) và [canonical state](https://github.com/lhaochen118-ship-it/ReImple/tree/reimple-state) hiện hành. Tài liệu này giữ cách chọn compute và kinh nghiệm sử dụng; setup/token, ledger cá nhân và lệnh push/delete cũ xem [lịch sử](https://github.com/lhaochen118-ship-it/ReGuide/blob/a0237f2aa1c3011a619dd9564097d5f05e8f0432/docs/resource-allocation.md) khi cần truy nguyên.

## 0. Hợp đồng điều phối đa tiến trình

- Chỉ ReImple coordinator cấp lease, submit, poll, collect và resolve. Worker dùng mailbox/heartbeat, process ID ổn định và receipt; không sửa trực tiếp canonical state hoặc cấp slot bằng ledger local.
- Alias không đồng nghĩa identity độc lập. Các alias cùng identity dùng chung quota/lease; Lease độc quyền hiện là giới hạn triển khai cũ; mục tiêu và trạng thái thực tế xem resource model. Không coi alias là account mới.
- Trần mỗi identity là **3 CPU + 1 GPU Commit**, tính cả RESERVED/QUEUED/STARTING/RUNNING/UNKNOWN. T4 ×2 tính một GPU Commit. Giới hạn/quota thực tế thấp hơn thì dùng mức thấp hơn; không đổi account để né giới hạn.
- Mục tiêu đặt reservation trước side effect; xem gap triển khai tại resource model. Mất phản hồi không có nghĩa submit thất bại; giữ job ID/lease và reconcile UNKNOWN. Lease hết hạn hoặc agent kết thúc không chứng minh job terminal. Chỉ drain/release khi có bằng chứng terminal/output phù hợp.
- RTX dùng `competition_sources` của competition có quyền truy cập thực tế; generic GPU quota không chứng minh entitlement RTX. Không dựng grant nội bộ hay Friday window.
- Nghiệm thu phần compute bằng actual hardware, source hash và output/manifest. Nếu remote bị chặn, tiếp tục công việc độc lập và lưu queue hiện có.

## 1. Thứ tự chọn nơi chạy

1. **CPU local:** unit tests, toán/Monte Carlo nhỏ, audit, tổng hợp số và mô hình tí hon. Đo RAM/CPU thực; một job nặng một lúc trên host nhỏ, `OPENBLAS_NUM_THREADS=1` khi chạy nhiều tiến trình.
2. **CPU remote qua coordinator:** job có dữ liệu/RAM/thời gian khiến remote hiệu quả hơn local; kiểm tài nguyên quan sát thực tế trước khi đặt `par` và số luồng.
3. **GPU qua coordinator:** mô hình end-to-end, PPL hoặc đo kernel cần GPU. Chọn theo `T = queue + load + run + retrieval`, không chỉ tốc độ compute.

Trong lúc remote chạy, tiếp tục việc local độc lập. Tái dùng số hợp lệ; chỉ chạy phần còn thiếu.

## 2. Số phiên và ngân sách

Giới hạn ở §0 áp dụng tổng mọi phiên và mọi alias cùng identity. Capacity khả dụng lấy từ canonical state mới, không nhân số alias với số slot. Trước batch ghi `est_min`, memory peak, dependency và ngân sách của từng job; coordinator đối chiếu quota mới cùng reservation hiện có. T4 ×2 không tạo hai slot GPU.

## 3. Chọn GPU và cách dùng hai T4

| Thiết bị | Kinh nghiệm kỹ thuật | Dữ liệu cần đo cho job |
|---|---|---|
| T4 ×2 | VRAM tách riêng; BF16 không native; workload vừa một GPU có thể chia thành hai worker | Memory peak mỗi GPU, throughput, overhead copy, kết quả compute trên cả hai |
| RTX PRO 6000 | Một vùng VRAM lớn; quyền chạy theo entitlement của provider; profile offline dùng asset đã gắn | Actual device, competition entitlement, image, latency/throughput và memory peak |

Chọn data parallel hoặc hai worker độc lập nếu mô hình vừa mỗi GPU; model/tensor/pipeline parallel hoặc sharding khi cần chia mô hình. Đo và ghi lựa chọn trong FREEZE. QuantizeMath từng gặp illegal memory access khi copy trực tiếp giữa hai T4; đường qua CPU là workaround đã dùng, cần kiểm topology/reference của môi trường hiện tại.

Pilot batch size theo throughput thực, headroom và reference equivalence. Batch lớn nhất vừa VRAM chưa chắc nhanh nhất; giữ cùng giao thức và tolerance giữa các phương pháp.

## 4. RTX metadata và asset offline

Job spec RTX chỉ gồm các trường trong [WORKERS](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/WORKERS.md) (`device: "rtx"`, `minutes`, commit, script, FREEZE, outputs, datasets). Khai `competition_sources` đúng nguồn cho RTX; provider quyết định entitlement. Không suy ra RTX từ quota T4 hoặc chuyển account để né từ chối. Trạng thái `enable_internet=false` của profile được bảo toàn.

Asset offline cần file thật (không phụ thuộc symlink cache), revision và SHA-256; runner kiểm đúng bytes trước khi dùng `/kaggle/input/...`. Khi asset hoặc runtime còn thiếu, ghi dependency cho coordinator; không dựng/publish asset hoặc chạy probe trực tiếp từ worker. Probe hiện có được tái sử dụng nếu đúng scope, source và môi trường.

## 5. Sổ job và phục hồi

Canonical state/receipt của ReImple giữ mapping identity, lease, job và quota. Trong checkpoint dự án ghi process/job ID, code/config hash, evidence path, status, blocker và next action. Khôi phục bằng các ID này, không yêu cầu lại token. Công cụ `tools/kaggle/ledger.py` được giữ như tài liệu kỹ thuật; không dùng để admission cho pool.

## 6. Xếp batch

1. Chọn các lượt còn thiếu đủ điều kiện trong ranked portfolio; FREEZE đã chốt.
2. Gom lượt dùng chung dữ liệu/mô hình để giảm load, ước lượng thời gian và bộ nhớ.
3. Chuẩn bị job spec/dependency; CPU ưu tiên ít CPU job rồi ít GPU job, GPU ưu tiên ít GPU job rồi nhiều giờ khả dụng (mục tiêu theo resource model). Dùng LPT nếu giảm tổng thời gian. Cấp tài nguyên qua coordinator hiện hành, không tự phân bổ.
4. Runner kiểm ngân sách trước từng lượt (`SKIP (time budget)`), ghi kết quả ngay khi xong. Chia job dài, tái dùng kết quả trung gian hợp lệ.
5. Bắt OOM theo lượt; giữ log và source/config, sửa nguyên nhân trước khi đề xuất lượt bổ sung. Không tạo job thay thế khi job cũ chưa rõ terminal.

## 7. Theo dõi và thu kết quả

Đọc coordinator receipt/status; báo tiến độ ngắn theo mốc có bằng chứng. Khi job terminal, collect đúng manifest/output, kiểm exit codes, actual hardware và source hash rồi tổng hợp theo FREEZE. Tiến độ theo thời gian chỉ là ước lượng; không xem workflow SUCCESS là nghiệm thu GPU.

## 8. Nhiều phiên cùng lúc

Mỗi process giữ đường dẫn kết quả riêng; dùng ID ổn định để tránh collision. Trước khi ghi, đọc HEAD/status và đối chiếu thay đổi mới; merge/reconcile khi branch đã tiến, không force-push hoặc chép đè cả cây. Một topic là một branch, direction là folder và `runs/PROCESS_ID/` là nơi lưu lượt. Coordinator quản lý lease và tài nguyên; ReGuide quản lý lựa chọn hướng, không đặt trần số hướng.

## 9. Kiểm trước batch

- FREEZE, code/reference checks và các kết quả cần chạy bổ sung đã rõ.
- Coordinator áp dụng resource model hiện hành; không thêm preflight trùng lặp.
- Job spec có commit, runtime, thiết bị và output cần kiểm chứng; config hash và dependency ghi trong FREEZE/NEXT_RUNS.
- Runner ghi incremental results, exit code và peak memory; đã có kế hoạch collect/reconcile sau gián đoạn.

## 10. Preflight và UNKNOWN

Timeout/QUEUED lâu là tín hiệu chẩn đoán, không phải lệnh cancel/retry. Coordinator reconcile provider state trước side effect tiếp theo; không replay UNKNOWN, xóa kernel có output, tạo job trùng hoặc tự giải phóng reservation. [Incident RE-20261221-001](../lessons/RE-20261221-001-kaggle-ledger.md) giữ nguyên bằng chứng vì sao ledger local không đủ để cấp slot.

### Dual T4 và batch size

Ghi throughput, utilization, memory peak trên từng GPU, queue/load/run/retrieval và accuracy. Không giả định VRAM tự gộp; xác minh compute trên cả hai device và so với reference sau mọi thay đổi parallelism/batch.

## 11. Chuyển offline khi mất kết nối

Sau 2–3 lần thử có giới hạn cho cùng sự cố, tiếp tục toán, code, CPU local và phân tích artifact hiện có. Ghi thí nghiệm remote vào hàng đợi chuẩn requests.json (hoặc NEXT_RUNS) với DEFERRED_CONNECTIVITY, ID ổn định, FREEZE, code/config hash, model/data revision, thiết bị, budget, dependency và tiêu chí evidence. Khi phục hồi, coordinator đối chiếu job đã submit/UNKNOWN và kết quả đã có trước khi gom batch còn thiếu. Checkpoint pending sync nếu GitHub cũng bị chặn; không hứa runtime nền.

## Public CI execution
Standard public GitHub-hosted CI can test public code independently of private-repository included compute. A reusable workflow called by a private repository is billed in the caller context. Keep private project source, credentials and research artifacts out of public CI logs and artifacts. Validate a new execution host with offline tests before moving any live jobs; retain a single writer and do not duplicate active work.
