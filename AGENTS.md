# ReGuide · Điểm vào cho agent

ReGuide `main` là nguồn chuẩn về phương pháp và kinh nghiệm nghiên cứu. Tiếp quản từ HANDOFF/checkpoint mới nhất của dự án, HEAD và trạng thái hiện hành; chỉ mở phần tài liệu liên quan hoặc đã đổi. Áp dụng [quy tắc chỉ dùng thông tin liên quan](docs/working-rules.md#research-relevance) khi quyết định đọc, lưu trữ hoặc làm theo nội dung nào.

## Điều phối tối giản
Không chờ receipt để nghiên cứu, review, commit hoặc chạy experiment độc lập đã được cấp quyền. ReImple chỉ điều phối tài nguyên chung, chuyển giao việc và chống trùng. Xem [PEERS](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/PEERS.md#minimal-coordinator-scope); chỉ thao tác phụ thuộc trực tiếp vào trạng thái canonical mới cần xác nhận. Không gửi trùng hoặc chạy lại job đang chờ/đang chạy.

## Đọc theo công việc

| Việc đang làm | Nguồn cần mở |
|---|---|
| Chọn hướng, lý thuyết, prior art | [Master prompt](docs/autonomous-research-agent.md), [playbook](docs/research-playbook.md), hồ sơ hướng liên quan |
| Viết/sửa code | [Engineering](docs/optimization-and-quantization-engineering.md); [sổ lỗi](lessons/README.md) theo lỗi đang xử lý |
| Chuẩn bị compute | [Resource allocation](docs/resource-allocation.md), [ReImple worker](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/WORKERS.md) |
| Lưu tiến độ, bàn giao | [Research memory](docs/research-memory-protocol.md), template tương ứng |
| Đánh giá paper | [NeurIPS readiness](docs/neurips-readiness-assessment.md) hoặc tiêu chí venue đã giao |

Tra [bản đồ thực thi](docs/execution-map.md) và [quy tắc đánh số](docs/working-rules.md) khi cần chi tiết. [Bootstrap](docs/new-project-bootstrap.md) chỉ dùng khi khởi tạo hoặc thiếu hồ sơ cần khôi phục.

## Hợp đồng làm việc

- Mỗi lượt GPT chạy 3 chu kỳ nghiên cứu thực chất liên tiếp, checkpoint từng chu kỳ rồi kết thúc lượt; hai Agent A (:00) và B (:30), mỗi Agent một tác vụ theo giờ, chat/controller/checkpoint riêng, cùng portfolio của đề tài nếu runtime cho phép. Mỗi Agent chọn hướng đủ điều kiện điểm cao nhất chưa thuộc Agent/phiên khác, xác nhận ownership bằng HEAD/CAS trên portfolio chung trước khi làm; khởi chạy đúng mốc dù tiến trình khác đang chạy; bỏ qua lượt nếu hết quota/token hoặc không có hướng độc lập hợp lệ, không chạy bù. Chu kỳ, lịch, báo cáo và vai trò thực thi: [ReImple AGENTS](https://github.com/lhaochen118-ship-it/ReImple/blob/main/AGENTS.md#mandatory-research-cycle-operator-directive-28-dec-2026). Phương pháp và mục tiêu: [master prompt](docs/autonomous-research-agent.md).
- FREEZE trước thực nghiệm; tái dùng kết quả hợp lệ, giữ cả kết quả âm và provenance. Khi FAIL, thử nhiều thiết lập khác nhau có căn cứ trước khi loại hướng theo [master prompt §5](docs/autonomous-research-agent.md#5-evidence-architecture--strongest-criticism-first). Checkpoint sau tối đa 3 bước có ý nghĩa hoặc ranh giới an toàn sau 30 phút, sau batch và trước handoff. Riêng GPT Work Web (`gpt-work-web`), commit/push ngay từng phần nhỏ có giá trị (kể cả phần đang dở có thể phục hồi), kèm next action và xác minh commit trên remote trước khi tiếp tục; không chờ hết chu kỳ hoặc cảnh báo cạn token. Xem quy tắc incremental persistence trong [ReImple AGENTS](https://github.com/lhaochen118-ship-it/ReImple/blob/main/AGENTS.md); commit/push delta positive/negative experience, contributions, explorations và code/test theo [research memory](docs/research-memory-protocol.md), ghi bước tiếp theo cụ thể.
- Pool Kaggle chỉ qua ReImple coordinator. Dùng đúng tài nguyên được phép, identity/alias, quota và trạng thái job theo [resource model](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/RESOURCE_MODEL.md); Không replay UNKNOWN, tạo job trùng hoặc tự bật production. Khi remote bị chặn, tiếp tục offline và ghi vào hàng đợi nghiên cứu chuẩn hiện có.
- ReGuide lưu bài học dùng lại; ReImple-Lab lưu nghiên cứu, raw evidence và checkpoint. Credential nằm trong runtime của coordinator. Giữ lịch sử Git, kiểm HEAD trước ghi và không ghi đè công việc phiên khác.
- [PEERS](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/PEERS.md) điều phối hai vai trò. GPT Chat Web mặc định đề xuất ý tưởng, phân tích và đánh giá; GPT Work Web chỉ khi được chọn rõ ràng. GPT thực hiện các kiểm chứng CPU local nhỏ, độc lập, chưa giao cho Claude theo §6 của master prompt; Claude Code Web sở hữu CODE đã giao, triển khai, tối ưu, kiểm thử, ghi return.json trực tiếp vào Lab; GPT xác minh và chuyển tiếp theo batch, coordinator gửi thí nghiệm từ xa. Claude chỉ đọc ReImple, không ghi ReImple. Không thực hiện trùng task. IDEA phải đủ chi tiết để viết code: công thức, pseudocode, baseline, metric, ngưỡng và kiểm thử; code phải đúng trước, rồi mới tối ưu theo số đo. [Hợp đồng chất lượng](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/PEERS.md#what-each-answer-must-contain) chỉ nằm ở PEERS. Đọc vai trò được ghim trên từng process. Không tự chuyển model khi hết quota.

Mỗi lượt giữ báo cáo hiện có và thêm mục **Task đã giao Claude** của đúng repo/nhánh, lấy trạng thái từ [PEERS](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/PEERS.md#branch-claude-task-record). Hiển thị ID, hướng, attempt và kết quả hoặc link bằng chứng nếu có. Hai lịch :00/:30 tiếp tục theo ReImple AGENTS.
