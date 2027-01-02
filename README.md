# ReGuide

Kho kinh nghiệm và chỉ thị nghiên cứu dùng chung cho Quantization / Efficient AI và các hướng AI có giá trị khoa học cao. **Toàn bộ quy trình hiện hành nằm trên nhánh main.** Không duy trì các bản hướng dẫn theo phiên bản; Git lưu lịch sử và nguồn kinh nghiệm. Các repo đề tài lưu kết quả khoa học của chính mình.

**Mục tiêu:** theo [master prompt §0](docs/autonomous-research-agent.md#0-mission-authority-and-invariants), phát triển đóng góp khoa học độc lập đủ chuẩn công bố. Đào sâu hướng có điểm cao nhất ở mỗi bước, lưu và chấm điểm mọi hướng tiếp nối; các job độc lập tiếp tục bất đồng bộ, không giới hạn số hướng. Không bảo đảm accept hoặc đánh đổi chất lượng để đạt số lượng.

Đọc theo tác vụ tại [AGENTS.md](AGENTS.md); dùng checkpoint, index và diff thay cho nạp lại toàn bộ hướng dẫn.

## Bắt đầu

**Pool ReImple:** submit/poll/collect chỉ qua [coordinator](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/WORKERS.md); identity, quota và grant theo [resource model](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/RESOURCE_MODEL.md).
Bắt đầu từ [AGENTS.md](AGENTS.md) và HANDOFF/checkpoint của dự án. Bảng dưới là mục lục tra cứu theo việc đang làm; không phải danh sách phải đọc hết. [Bootstrap](docs/new-project-bootstrap.md) dùng khi khởi tạo hoặc thiếu hồ sơ.

## Bản đồ tài liệu theo chức năng
| Lớp | Nội dung | Tài liệu chuẩn |
|---|---|---|
| 0 | Khởi động, quyền, thứ tự và nguồn chuẩn | [Execution map](docs/execution-map.md) · [Bootstrap](docs/new-project-bootstrap.md) |
| 1 | Mục tiêu, chiến lược và quy tắc | [Master prompt](docs/autonomous-research-agent.md) · [Working rules](docs/working-rules.md) · [Research directive](docs/research-directive.md) |
| 2 | Khám phá, chọn hướng, toán, prior art, evidence, review | [Research playbook](docs/research-playbook.md) · [Chuẩn NeurIPS](docs/neurips-readiness-assessment.md) · [Idea index](ideas/README.md) |
| 3 | Điều phối, tối ưu code, CPU/GPU, Kaggle | [Coordination](docs/management-and-coordination.md) · [Engineering](docs/optimization-and-quantization-engineering.md) · [Resource allocation](docs/resource-allocation.md) · [Kaggle guide](docs/kaggle-compute-guide.md) |
| 4 | Học từ lỗi, checkpoint, findings và paper plans | [Error learning](docs/error-learning-protocol.md) · [Research memory](docs/research-memory-protocol.md) · [Incident index](lessons/README.md) · [Lessons learned](docs/lessons-learned.md) |
| 5 | Nguồn gốc kinh nghiệm và bằng chứng | [Source map](docs/quantizemath-source-map.md) · lịch sử Git |

## Quy trình thực thi
Khôi phục → chọn hướng đủ điều kiện điểm cao nhất → đào sâu toán, prior art, phản ví dụ và kiểm nhỏ → ghi contributions/explorations → sinh/chấm điểm/lưu hướng tiếp nối → lặp. Khi cần, giao job qua requests.json và đọc results.json theo batch tại mốc do GPT chọn; giữ FREEZE, kiểm chứng, phản biện và G6. Mọi số liệu có provenance; ngang vài chỉ số baseline chỉ là mốc kỹ thuật.

Giới hạn phiên, identity, quota và reservation theo [RESOURCE_MODEL](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/RESOURCE_MODEL.md). Tối ưu từng lỗi/lãng phí đã biết, pilot batch theo throughput/accuracy, tận dụng hai T4 bằng parallelism/sharding phù hợp; không giả định VRAM tự gộp. Coordinator kiểm inventory, quota và reservations hiện hành; ledger local không cấp slot.

Sau tối đa 3 bước nghiên cứu có ý nghĩa hoặc ranh giới an toàn sau 30 phút, sau batch và trước gate/handoff: checkpoint delta. Lỗi tổng quát đã sanitize → ReGuide main; findings, proof/data và paper plans → repo đề tài. Xếp I0–I4 độc lập với novelty/evidence; kiểm dependency/overlap trước khi chọn workshop/A/A* hoặc nhiều bài độc lập. Không viết paper sớm, không tự nộp.

**Vòng lặp tự chủ:** ý tưởng → toán/prior art → code/test → local hoặc Kaggle CPU/GPU khi cần → lấy kết quả → phân tích → ý tưởng tiếp theo. Không cần prompt cho từng vòng. Mục tiêu venue/forecast theo master prompt và yêu cầu cụ thể của người dùng; không tự gán xác suất. Trước cạn context, lưu checkpoint; khi phiên thực thi khôi phục, tự tiếp tục từ công việc dang dở. Xem master prompt §1.2, #64–68; tự kích hoạt phiên mới phụ thuộc runtime.

Khi bắt đầu một đề tài, điền [prompt nghiên cứu dùng chung](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/MASTER_PROMPT_RESEARCH.txt). Lịch theo đề tài, báo cáo đầu lượt và tiếp quản theo [quy tắc vận hành ReImple](https://github.com/lhaochen118-ship-it/ReImple/blob/main/AGENTS.md).

**Mất kết nối:** áp dụng [Connectivity fallback](docs/autonomous-research-agent.md#12-autonomous-research-loop-and-interruption-safe-continuation), kiểm tra Research-Infrastructure và route được phép trước khi ghi blocker; tiếp tục việc độc lập, giữ backlog và chống trùng.

## Mẫu và công cụ
Chọn trong [13 mẫu theo bước nghiên cứu](templates/README.md), từ hồ sơ ý tưởng và FREEZE đến checkpoint, review và kế hoạch bài báo.

- `tools/kaggle/`: giữ generator đóng gói và probe môi trường để tham khảo hoặc dùng cho phạm vi độc lập được phép. Pool chỉ dùng coordinator ReImple. Ledger và bộ theo dõi trực tiếp cũ đã nghỉ; [nguồn lịch sử](https://github.com/lhaochen118-ship-it/ReGuide/tree/59ab0f48f45005972636f1664283011dd96aca53/tools/kaggle). Xem [Kaggle guide](docs/kaggle-compute-guide.md).
- `tools/audit/`: secret scan, kiểm claim từ dữ liệu thô; `tools/ideas_check.py`: kiểm cấu trúc idea và link nội bộ. Khi sửa `tools/`: `python -m unittest discover -s tests` (offline).
- `ideas/` là mẫu chỉ mục; findings riêng và raw results nằm tại repo đề tài, không công khai về kho kinh nghiệm.

Nguồn kinh nghiệm: QuantizeMath (GPTQ calibration, minimax rotation, CASS-Q, giới hạn phép quay), Qualcomm-Quantization và các bài học từ các phiên nghiên cứu. Giữ nguồn, kết quả âm và hồ sơ lỗi. Chỉ cập nhật hướng dẫn chuẩn, không tạo bản sao mâu thuẫn.
