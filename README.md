# ReGuide

Kho kinh nghiệm và chỉ thị nghiên cứu dùng chung cho Quantization / Efficient AI và các hướng AI có giá trị khoa học cao. **Toàn bộ quy trình hiện hành nằm trên nhánh main.** Không duy trì các bản hướng dẫn theo phiên bản; Git lưu lịch sử và nguồn kinh nghiệm. Các repo đề tài lưu kết quả khoa học của chính mình.

**Mục tiêu:** viết ra ít nhất 20 bài báo A* độc lập và hướng tới khả năng accept NeurIPS 70–90% khi có căn cứ. Đào sâu hướng có điểm cao nhất ở mỗi bước, lưu và chấm điểm mọi hướng tiếp nối; các job độc lập tiếp tục bất đồng bộ, không giới hạn số hướng. Không bảo đảm accept hoặc đánh đổi chất lượng để đạt số lượng.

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

Mỗi tài khoản Kaggle được phép dùng tối đa 3 CPU Commit sessions và 1 GPU Commit session đồng thời, kể cả slot giữ/đang chờ/chưa rõ terminal; nhiều hơn dễ treo theo kinh nghiệm. Tối ưu từng lỗi/lãng phí đã biết, pilot batch theo throughput/accuracy, tận dụng hai T4 bằng parallelism/sharding phù hợp; không giả định VRAM tự gộp. Coordinator kiểm inventory, quota và reservations hiện hành; ledger local không cấp slot.

Sau tối đa 3 bước nghiên cứu có ý nghĩa hoặc ranh giới an toàn sau 30 phút, sau batch và trước gate/handoff: checkpoint delta. Lỗi tổng quát đã sanitize → ReGuide main; findings, proof/data và paper plans → repo đề tài. Xếp I0–I4 độc lập với novelty/evidence; kiểm dependency/overlap trước khi chọn workshop/A/A* hoặc nhiều bài độc lập. Không viết paper sớm, không tự nộp.

**Vòng lặp tự chủ:** ý tưởng → toán/prior art → code/test → local hoặc Kaggle CPU/GPU khi cần → lấy kết quả → phân tích → ý tưởng tiếp theo. Không cần prompt cho từng vòng. Mục tiêu NeurIPS 70–90%, hoặc Q1 90% khi người dùng chỉ định; đánh giá có căn cứ, không tự gán xác suất. Trước cạn context, lưu checkpoint; khi phiên thực thi khôi phục, tự tiếp tục từ công việc dang dở. Xem master prompt §1.2, #64–68; tự kích hoạt phiên mới phụ thuộc runtime.

Mỗi lượt GPT thực hiện 3 chu kỳ liên tiếp, không đợi giữa các chu kỳ; Agent A chạy :00, Agent B :30 mỗi giờ, mỗi Agent một tác vụ và chat/checkpoint riêng, cùng portfolio nếu runtime cho phép. Chọn hướng điểm cao nhất chưa có Agent/phiên khác sở hữu, xác nhận ownership trên portfolio bằng HEAD/CAS; khởi chạy đúng mốc dù tiến trình khác đang chạy; bỏ qua nếu hết quota hoặc không có hướng độc lập, không chạy bù. Chu kỳ và tự tiếp nối: [ReImple AGENTS](https://github.com/lhaochen118-ship-it/ReImple/blob/main/AGENTS.md#mandatory-research-cycle-operator-directive-28-dec-2026).

**Mất kết nối:** thử 2–3 lần rồi tiếp tục offline/local; lưu các thí nghiệm cần GPU/remote trong NEXT_RUNS.md để tự gom chạy khi kết nối phục hồi, theo dependency và slot (#68).

## Mẫu và công cụ
Chọn trong [13 mẫu theo bước nghiên cứu](templates/README.md), từ hồ sơ ý tưởng và FREEZE đến checkpoint, review và kế hoạch bài báo.

- `tools/kaggle/`: giữ các công cụ kỹ thuật kế thừa để tham khảo/phát triển adapter; mọi thao tác với pool thực hiện qua ReImple. Xem [Kaggle guide](docs/kaggle-compute-guide.md).
- `tools/audit/`: secret scan, kiểm claim từ dữ liệu thô; `tools/ideas_check.py`: kiểm cấu trúc idea và link nội bộ. Khi sửa `tools/`: `python -m unittest discover -s tests` (offline).
- `ideas/` là mẫu chỉ mục; findings riêng và raw results nằm tại repo đề tài, không công khai về kho kinh nghiệm.

Nguồn kinh nghiệm: QuantizeMath (GPTQ calibration, minimax rotation, CASS-Q, giới hạn phép quay), Qualcomm-Quantization và các bài học từ các phiên nghiên cứu. Giữ nguồn, kết quả âm và hồ sơ lỗi. Chỉ cập nhật hướng dẫn chuẩn, không tạo bản sao mâu thuẫn.
