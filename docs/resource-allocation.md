# Phân bổ tài nguyên qua ReImple

Nguồn vận hành: [resource model](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/RESOURCE_MODEL.md), [WORKERS](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/WORKERS.md) và [canonical state](https://github.com/lhaochen118-ship-it/ReImple/tree/reimple-state) hiện hành. Tài liệu này giữ cách chọn compute và kinh nghiệm sử dụng; setup/token, ledger cá nhân và lệnh push/delete cũ xem [lịch sử](https://github.com/lhaochen118-ship-it/ReGuide/blob/a0237f2aa1c3011a619dd9564097d5f05e8f0432/docs/resource-allocation.md) khi cần truy nguyên.

## 0. Hợp đồng điều phối

Quy định allocation, giới hạn thực tế, reservation, trạng thái UNKNOWN và phục hồi chỉ nằm tại [ReImple RESOURCE_MODEL](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/RESOURCE_MODEL.md). Các alias cùng identity không tạo thêm tài nguyên. Chỉ coordinator quản lý compute chung, không đổi tài khoản để né giới hạn. Nghiệm thu bằng hardware thực, source hash và output/manifest.

<a id="1-thứ-tự-chọn-nơi-chạy"></a>
## 1. Chọn nơi chạy theo bằng chứng cần thiết

Xác định quy mô kiểm chứng đủ cho claim theo [master prompt §5–6](autonomous-research-agent.md#6-resource-efficient-execution-and-real-autonomy), sau đó chọn môi trường có chi phí thấp nhất đáp ứng được. Ba lựa chọn dưới đây không phải thứ tự bắt buộc; không thu nhỏ thực nghiệm để vừa local.

1. **CPU local:** unit tests, toán/Monte Carlo nhỏ, audit, tổng hợp số và mô hình tí hon. Đo RAM/CPU thực; một job nặng một lúc trên host nhỏ, `OPENBLAS_NUM_THREADS=1` khi chạy nhiều tiến trình.
2. **CPU remote qua coordinator:** job cần tài nguyên remote để đủ bằng chứng cho claim hoặc hiệu quả hơn ở cùng chất lượng; kiểm tài nguyên quan sát thực tế trước khi đặt `par` và số luồng.
3. **GPU qua coordinator:** mô hình end-to-end, PPL hoặc đo kernel cần GPU. Chọn theo `T = queue + load + run + retrieval`, không chỉ tốc độ compute.

Trong lúc remote chạy, tiếp tục việc local độc lập. Tái dùng số hợp lệ; chỉ chạy phần còn thiếu.

## 2. Số phiên và ngân sách

Giới hạn trong RESOURCE_MODEL áp dụng tổng mọi phiên và mọi alias cùng identity. Capacity khả dụng lấy từ canonical state mới, không nhân số alias với số slot. Trước batch ghi `est_min`, memory peak, dependency và ngân sách của từng job; coordinator đối chiếu quota mới cùng reservation hiện có. T4 ×2 không tạo hai slot GPU.

## 3. Chọn GPU và cách dùng hai T4

| Thiết bị | Kinh nghiệm kỹ thuật | Dữ liệu cần đo cho job |
|---|---|---|
| T4 ×2 | VRAM tách riêng; BF16 không native; workload vừa một GPU có thể chia thành hai worker | Memory peak mỗi GPU, throughput, overhead copy, kết quả compute trên cả hai |
| RTX PRO 6000 | Một vùng VRAM lớn; quyền chạy theo entitlement của provider; profile offline dùng asset đã gắn | Actual device, competition entitlement, image, latency/throughput và memory peak |

Chọn data parallel hoặc hai worker độc lập nếu mô hình vừa mỗi GPU; model/tensor/pipeline parallel hoặc sharding khi cần chia mô hình. Đo và ghi lựa chọn trong FREEZE. QuantizeMath từng gặp illegal memory access khi copy trực tiếp giữa hai T4; đường qua CPU là workaround đã dùng, cần kiểm topology/reference của môi trường hiện tại.

Pilot batch size theo throughput thực, headroom và reference equivalence. Batch lớn nhất vừa VRAM chưa chắc nhanh nhất; giữ cùng giao thức và tolerance giữa các phương pháp.

## 4. RTX metadata và asset offline

Job spec RTX chỉ gồm các trường trong [WORKERS](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/WORKERS.md) (`device: "rtx"`, `minutes`, commit, script, FREEZE, outputs, datasets). Khai `competition_sources` đúng nguồn cho RTX; provider quyết định entitlement. Không suy ra RTX từ quota T4 hoặc chuyển account để né từ chối. Trạng thái `enable_internet=false` của profile được bảo toàn.

Asset offline cần file thật (không phụ thuộc symlink cache), revision và SHA-256; pool hiện chỉ nhận dataset/competition sources được khai báo và cấp quyền, không nhận `kernel_sources`/`model_sources` từ helper lịch sử. Model weights phải có nguồn asset đã được phép, đúng revision/hash, qua dataset source hợp lệ hoặc route project riêng đã được cấp quyền; không giả định nguồn đó tồn tại, không bật internet/đưa token vào kernel. runner kiểm đúng bytes trước khi dùng `/kaggle/input/...`. Khi asset hoặc runtime còn thiếu, áp dụng [đường truy cập nguồn trong ReImple AGENTS](https://github.com/lhaochen118-ship-it/ReImple/blob/main/AGENTS.md#mandatory-research-cycle-operator-directive-29-dec-2026) và [Research-Infrastructure Operations](https://github.com/lhaochen118-ship-it/Research-Infrastructure/blob/main/docs/OPERATIONS.md#public-kaggle-and-hugging-face-metadata-access) trước khi ghi dependency cụ thể; không tự dựng/publish asset hoặc chạy probe trực tiếp từ worker. Probe hiện có được tái sử dụng nếu đúng scope, source và môi trường.

## 5. Sổ job và phục hồi

Canonical state/receipt của ReImple giữ mapping identity, job và quota. Trong checkpoint dự án ghi process/job ID, code/config hash, evidence path, status, blocker và next action. Khôi phục bằng các ID này, không yêu cầu lại token. [Ledger lịch sử](https://github.com/lhaochen118-ship-it/ReGuide/blob/59ab0f48f45005972636f1664283011dd96aca53/tools/kaggle/ledger.py) đã nghỉ, không dùng để admission. Giữ bài học về reservation nguyên tử và terminal evidence; quota và reset lấy từ provider/canonical registry, không suy từ sổ cục bộ.

## 6. Xếp batch

1. Chọn các lượt còn thiếu đủ điều kiện trong ranked portfolio; FREEZE đã chốt.
2. Gom lượt dùng chung dữ liệu/mô hình để giảm load, ước lượng thời gian và bộ nhớ.
3. Chuẩn bị job spec/dependency; Dùng LPT nếu giảm tổng thời gian trong phạm vi khoa học phù hợp. Để coordinator cấp tài nguyên và xếp identity theo [RESOURCE_MODEL](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/RESOURCE_MODEL.md); không tự mô phỏng allocator.
4. Runner kiểm ngân sách trước từng lượt (`SKIP (time budget)`), ghi kết quả ngay khi xong. Chia job dài, tái dùng kết quả trung gian hợp lệ.
5. Bắt OOM theo lượt; giữ log và source/config, sửa nguyên nhân trước khi đề xuất lượt bổ sung. Không tạo job thay thế khi job cũ chưa rõ terminal.

## 7. Theo dõi và thu kết quả

Đọc coordinator receipt/status; báo tiến độ ngắn theo mốc có bằng chứng. Khi job terminal, collect đúng manifest/output, kiểm exit codes, actual hardware và source hash rồi tổng hợp theo FREEZE. Tiến độ theo thời gian chỉ là ước lượng; không xem workflow SUCCESS là nghiệm thu GPU.

## 8. Nhiều phiên cùng lúc

Mỗi process giữ đường dẫn kết quả riêng; dùng ID ổn định để tránh collision. Trước khi ghi, đọc HEAD/status và đối chiếu thay đổi mới; merge/reconcile khi branch đã tiến, không force-push hoặc chép đè cả cây. Một topic là một branch, direction là folder và `runs/PROCESS_ID/` là nơi lưu lượt. Coordinator quản lý reservation theo job và tài nguyên; ReGuide quản lý lựa chọn hướng, không đặt trần số hướng.

## 9. Kiểm trước batch

- FREEZE, code/reference checks và các kết quả cần chạy bổ sung đã rõ.
- Coordinator áp dụng resource model hiện hành; không thêm preflight trùng lặp.
- Job spec có commit, runtime, thiết bị và output cần kiểm chứng; config hash và dependency ghi trong FREEZE/NEXT_RUNS.
- Runner ghi incremental results, exit code và peak memory; đã có kế hoạch collect/reconcile sau gián đoạn.

## 10. Preflight và UNKNOWN

Mọi experiment GPU và smoke test áp dụng [GPU queue recovery](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/RESOURCE_MODEL.md#gpu-queue-recovery); chỉ coordinator thực hiện phục hồi đã được kiểm chứng, giữ reservation khi chưa rõ, không tạo job trùng. [Incident RE-20261221-001](../lessons/RE-20261221-001-kaggle-ledger.md) giữ bằng chứng vì sao ledger local không đủ để cấp slot.

### Dual T4 và batch size

Ghi throughput, utilization, memory peak trên từng GPU, queue/load/run/retrieval và accuracy. Không giả định VRAM tự gộp; xác minh compute trên cả hai device và so với reference sau mọi thay đổi parallelism/batch.

## 11. Chuyển offline khi mất kết nối

Áp dụng duy nhất [Connectivity fallback](autonomous-research-agent.md#12-autonomous-research-loop-and-interruption-safe-continuation) ở §1.2: kiểm asset/route hợp lệ trước khi kết luận bị chặn, giữ các giới hạn thử lại, ghi dependency/DEFERRED_CONNECTIVITY trong backlog/checkpoint hiện có, reconcile job đã submit/UNKNOWN trước khi tiếp tục. Không tạo retry loop hoặc ledger thứ hai.
