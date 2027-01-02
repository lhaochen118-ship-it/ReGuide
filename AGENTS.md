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

- Bắt đầu đề tài bằng [prompt nghiên cứu](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/MASTER_PROMPT_RESEARCH.txt). Lịch, khởi chạy, quyền sở hữu hướng và bàn giao agent theo [quy tắc vận hành ReImple](https://github.com/lhaochen118-ship-it/ReImple/blob/main/AGENTS.md). Mỗi lượt chạy theo lịch phải trả lời trực tiếp trong khung chat gốc nơi người dùng đặt lịch (`existing_chat`). Không mở chat mới để chạy hoặc đăng kết quả. Phương pháp nghiên cứu và [chất lượng chu kỳ](docs/autonomous-research-agent.md#13-research-cycle-quality-operator-directive-2-jan-2027) theo master prompt, dùng E0–E3 tại §5.
- FREEZE trước thực nghiệm; tái dùng kết quả hợp lệ, giữ cả kết quả âm và provenance. Khi FAIL, thử nhiều thiết lập khác nhau có căn cứ trước khi loại hướng theo [master prompt §5](docs/autonomous-research-agent.md#5-evidence-architecture--strongest-criticism-first). Checkpoint sau tối đa 3 bước có ý nghĩa hoặc ranh giới an toàn sau 30 phút, sau batch và trước handoff. Mọi GPT runtime commit/push và xác minh ngay từng increment theo [ReImple AGENTS](https://github.com/lhaochen118-ship-it/ReImple/blob/main/AGENTS.md); commit/push delta positive/negative experience, contributions, explorations và code/test theo [research memory](docs/research-memory-protocol.md), ghi bước tiếp theo cụ thể. Trước khi tính hoàn thành mỗi chu kỳ, đồng bộ và xác minh raw evidence gốc trên GitHub theo [ReImple](https://github.com/lhaochen118-ship-it/ReImple/blob/main/AGENTS.md#raw-evidence-before-cycle-completion); chỉ source hoặc compact summary không đủ.
- Pool Kaggle chỉ qua ReImple coordinator. Dùng đúng tài nguyên được phép, identity/alias, quota và trạng thái job theo [resource model](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/RESOURCE_MODEL.md); Không replay UNKNOWN, tạo job trùng hoặc tự bật production. Khi remote hoặc nguồn dữ liệu bị chặn, áp dụng Connectivity fallback tại [master prompt §1.2](docs/autonomous-research-agent.md); ưu tiên route nguồn đã được phép, giữ backlog hiện có.
- ReGuide lưu bài học dùng lại; ReImple-Lab lưu nghiên cứu, raw evidence và checkpoint. Credential nằm trong runtime của coordinator. Giữ lịch sử Git, kiểm HEAD trước ghi và không ghi đè công việc phiên khác.
- [PEERS](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/PEERS.md) điều phối hai vai trò. GPT Chat Web và GPT Work Web đều được phụ trách IDEA/REVIEW theo phân công đã ghim. GPT thực hiện các kiểm chứng CPU local nhỏ, độc lập, chưa giao cho Claude theo §6 của master prompt; Claude Code Web sở hữu CODE đã giao, triển khai, tối ưu, kiểm thử, ghi return.json trực tiếp vào Lab; GPT xác minh và chuyển tiếp theo batch, coordinator gửi thí nghiệm từ xa. Claude chỉ đọc ReImple, không ghi ReImple. Không thực hiện trùng task. IDEA phải đủ chi tiết để viết code: công thức, pseudocode, baseline, metric, ngưỡng và kiểm thử; code phải đúng trước, rồi mới tối ưu theo số đo. [Hợp đồng trao đổi IDEA/CODE/REVIEW](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/PEERS.md#what-each-answer-must-contain) nằm ở PEERS; chất lượng khoa học ở master prompt. Đọc vai trò được ghim trên từng process. Không tự chuyển model khi hết quota.

Hồ sơ Claude của từng nhánh và bằng chứng trả về theo [PEERS](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/PEERS.md#branch-claude-task-record).
