# Sổ lỗi dùng chung · ReGuide
Nguồn chuẩn: ReGuide main. Dùng index để tìm incident liên quan trước thao tác bị ảnh hưởng; tái dùng bài học đã xác minh nếu không đổi. Mỗi loại sự cố có file riêng theo [quy trình](../docs/error-learning-protocol.md), cập nhật recurrence khi gặp lại. Mẫu: [INCIDENT_TEMPLATE](../templates/INCIDENT_TEMPLATE.md); bài học lịch sử: [lessons-learned](../docs/lessons-learned.md).

| ID | Phân loại / trigger | Trạng thái | Guard / hành động |
|---|---|---|---|
| [RE-20261228-ITR01](RE-20261228-ITR01.md) | Hai OPEN đồng thời cùng task | Queue đã khôi phục, lỗi Actions còn OPEN | Đối chiếu receipt và intent trước khi phát marker. |
| [RE-20261221-001](RE-20261221-001-kaggle-ledger.md) | Kaggle ledger / queue admission | OPEN — phát hiện qua rà code | Kiểm provider + slot trước push; không coi ledger cũ là khóa nguyên tử |
| [RE-20261221-PS01](RE-20261221-PS01.md) | Timeout/EOF tải checkpoint lớn | Theo hồ sơ nguồn: đã xác minh SHA sau phục hồi, EOF tại nguồn chưa rõ nguyên nhân | Range có hỗ trợ, kiểm hash/length, khóa revision, atomic publish |
| [RE-20261221-PS02](RE-20261221-PS02.md) | Consumer đọc kết quả trước producer hoàn tất | Theo hồ sơ nguồn: đã khôi phục, kiểm manifest | Exit code producer, manifest ghi cuối, kiểm hash/cardinality trước consumer |
| [RE-20261221-FS01](RE-20261221-FS01.md) | SDP trên mặt suy biến | VERIFIED | Luôn kiểm status, nghiệm chéo và hạng. Không đặt lại tolerance sau khi thấy lỗi. Không giảm mặt bằng điều kiện gần 0 tùy ý. |
| [RE-20261221-FS02](RE-20261221-FS02.md) | Giá trị mặc định trong cascade | VERIFIED | Kiểm cả bộ sinh dữ liệu trước solver và trường hợp không tầng nào dừng sớm. |
| [RE-20261221-FS03](RE-20261221-FS03.md) | Hai lược đồ provenance | VERIFIED | Ghi schema version và kiểm cả resume lẫn chạy mới trước khi bàn giao. |
| [RE-20261221-FS04](RE-20261221-FS04.md) | Cấu hình SDK trong môi trường có proxy | VERIFIED | Kiểm import, kế thừa CA của runtime, không tắt xác minh TLS. Không log thông tin xác thực. |
| [RE-20261221-FS05](RE-20261221-FS05.md) | Trạng thái phiên API không đọc được | OPEN | Khi kiểm tra quota, giữ chỗ đến khi có trạng thái kết thúc xác nhận. Kiểm tra metadata và server lại trước khi mở phiên mới. |
| [RE-20261221-FS06](RE-20261221-FS06.md) | Tải tệp lớn vượt hạn tổng | VERIFIED | Phân biệt timeout toàn yêu cầu và timeout khi không nhận dữ liệu. Giới hạn retry và không tiêu thụ bản tải dở. |
| [RE-20261221-OR01](RE-20261221-OR01.md) | Khả thi, dịch chuyển chi phí và đối chứng | Theo hồ sơ nguồn, chuyển miền còn mở | Kiểm chi phí tối thiểu, đặc trưng trước quyết định và tốc độ cập nhật |
| [RE-20261221-OR02](RE-20261221-OR02.md) | Phạm vi kiểm toán | Có phương án thay thế, quota thực chưa biết | Kiểm mount, tập phụ thuộc và phiên bản nguồn thay thế |
| [RE-20261221-FS07](RE-20261221-FS07.md) | Kiểm tra hàng đợi và phiên bản | OPEN | Không dùng cờ mặc định của danh sách để giải phóng GPU. Không xóa phiên đang chạy, có đầu ra hoặc chứa phiên bản khác. |
| [RE-20261221-FS08](RE-20261221-FS08.md) | Đối chứng vô hướng và chiều dữ liệu | VERIFIED | Kiểm ndim trước phép giảm chiều, chạy cả baseline hằng số trong test. |
| [RE-20261221-FS09](RE-20261221-FS09.md) | Thư mục đóng gói bị giữ từ job trước | VERIFIED | Dùng một biến thư mục cho cả sinh và gửi. Đối chiếu slug, phiên bản và hash mã khi thu output. |

| [RE-20261222-001](RE-20261222-001-kaggle-cli-dependency.md) | Kaggle CLI import failure after successful pip install | VERIFIED — dependency fix and CLI help regression | Pin missing dependency and isolated Python; test actual CLI imports/options before live use |
| [RE-20261222-002](RE-20261222-002-coordinator-recovery.md) | Coordinator success vs external execution; ambiguous state writes and independent planning | VERIFIED guard/recovery; hardware not inferred | Independent stages, exact read-back, reason codes, immutable receipts; no blind retry |
| [RE-20261222-003](RE-20261222-003-fail-open-checks.md) | Check, scan, or wrapper reports success when it did not run or could not tell | VERIFIED by offline regression; live provider behaviour not inferred | Three outcomes (yes / no / unknown); test the check itself with input it must reject |
| [RE-20261226-LM01](RE-20261226-LM01.md) | Giả định chi phí đơn điệu khi gộp trạng thái | VERIFIED | Kiểm cả thay đổi source/successor; chỉ prune khi chứng minh được, giữ phản ví dụ và chạy lại. |

| [RE-20261226-FS115](RE-20261226-FS115.md) | Degenerate counterexample under actual pair law | VERIFIED | Require material separation and recompute actual support; preserve unaffected evidence. |

| [RE-20261226-FS121](RE-20261226-FS121.md) | Near-parallel directional kernel cancellation | VERIFIED narrow fallback; original wide parity FAIL | Use explicit contrast reference, scope and preserve failed attempt. |
| [RE-20261226-LM02](RE-20261226-LM02.md) | Nhầm phạm vi trạng thái khi chứng nhận phục hồi | VERIFIED | Tách mọi trạng thái và trạng thái reachable; chỉ loại khi chứng minh support, kiểm lại khi model/regime đổi. |
| [RE-20261226-LM03](RE-20261226-LM03.md) | Nghiệm đồng điểm trong tối ưu robust / đánh giá shift | VERIFIED | Freeze tie-break, giữ cả kết quả cũ; test đã xem trở thành exploratory nếu đổi thiết kế. |

| [RE-20261226-FS120](RE-20261226-FS120.md) | Independently audited native setup parity and speed | VERIFIED setup only | Reaggregate paired timings and guard against component-to-pipeline extrapolation. |

| [RE-20261227-FS135-136](RE-20261227-FS135-136.md) | Secant compatibility vs unseen-direction reliability | VERIFIED conditional counterexamples; frozen gates FAIL | Separate feasibility from prediction, include weak excitation and off-model tests; preserve all gates. |
