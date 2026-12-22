# Research-Experience

Kho kinh nghiệm và chỉ thị nghiên cứu dùng chung cho Quantization / Efficient AI và các hướng AI có giá trị khoa học cao. **Toàn bộ quy trình hiện hành nằm trên nhánh main.** Không duy trì các bản hướng dẫn theo phiên bản; Git lưu lịch sử và nguồn kinh nghiệm. Các repo đề tài lưu kết quả khoa học của chính mình.

**Mục tiêu:** viết ra ít nhất 20 bài báo A* độc lập và hướng tới khả năng accept NeurIPS 70–90% khi có căn cứ. Phát triển chuyên sâu 2–3 hướng đồng thời (tối đa 3), lưu mọi hướng tiềm năng còn lại. Không bảo đảm accept hoặc đánh đổi chất lượng để đạt số lượng.

**Tối giản ngữ cảnh:** chỉ đọc, tìm kiếm và ghi lại thông tin có tác động trực tiếp đến quyết định, tính đúng đắn, tốc độ hoặc giá trị khoa học của công việc hiện tại. Không chủ động tìm, đọc, sao chép hay tóm tắt quy định chung của Kaggle hoặc nền tảng khác khi không liên quan; không biến repo thành kho policy. Chỉ tra cứu điểm tối thiểu khi một yêu cầu cụ thể về quyền, giới hạn thực tế, bảo mật, an toàn hoặc xuất bản ảnh hưởng trực tiếp đến tác vụ; vẫn tuân thủ các ràng buộc áp dụng. Giữ kinh nghiệm kỹ thuật thực nghiệm, giới hạn lập lịch nội bộ, lỗi và cách sửa có thể tái sử dụng. Đọc index, diff và phần liên quan trước; không đọc lại tài liệu không đổi, không lưu trùng, không ghi log thừa.

## Bắt đầu

**Chế độ điều phối tập trung ReImple (áp dụng cho mọi tài khoản trong pool):** [ReImple](https://github.com/lhaochen118-ship-it/ReImple) là đường duy nhất cấp lease/submit/poll/collect; [ReImple-Lab](https://github.com/lhaochen118-ship-it/ReImple-Lab) lưu kết quả theo branch TOPIC / folder DIRECTION / runs/PROCESS_ID. Đọc [hướng dẫn worker](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/WORKERS.md) và [resource model](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/RESOURCE_MODEL.md). Không xin/đọc token pool trong Agent, không tự push Kaggle, không dùng ledger/queue_guard cục bộ để cấp slot hoặc đổi tài khoản. Khi hệ thống chưa nghiệm thu, làm offline/local và lưu job chờ; không bypass. Mọi hướng dẫn push trực tiếp trong tài liệu cũ chỉ là kinh nghiệm lịch sử hoặc áp dụng cho môi trường cô lập ngoài pool, có quyền riêng và được xác nhận không tranh chấp.
Đọc [AGENTS.md](AGENTS.md) hoặc [CLAUDE.md](CLAUDE.md), rồi [Master prompt](docs/autonomous-research-agent.md), [bản đồ thực thi](docs/execution-map.md), [68 quy tắc](docs/working-rules.md) và [sổ lỗi](lessons/README.md). Khi dựng hoặc tiếp quản một repo nghiên cứu, theo [bootstrap](docs/new-project-bootstrap.md).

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
Khôi phục trạng thái → xếp hạng và chọn 2–3 ACTIVE → formalize, tìm prior art và phản ví dụ → FREEZE → kiểm code/tài nguyên → thực nghiệm → kiểm toán → phản biện → G6 paper-ready. Mọi số liệu có provenance; ngang vài chỉ số baseline chỉ là mốc kỹ thuật.

Mỗi tài khoản Kaggle được phép dùng tối đa 3 CPU Commit sessions và 1 GPU Commit session đồng thời, kể cả slot giữ/đang chờ/chưa rõ terminal; nhiều hơn dễ treo theo kinh nghiệm. Tối ưu từng lỗi/lãng phí đã biết, pilot batch theo throughput/accuracy, tận dụng hai T4 bằng parallelism/sharding phù hợp; không giả định VRAM tự gộp. Kiểm quyền/quota thực và trạng thái server, không lách giới hạn. Ledger hiện tại chưa là khóa admission toàn hệ thống.

Sau tối đa 3 bước nghiên cứu có ý nghĩa hoặc ranh giới an toàn sau 30 phút, sau batch và trước gate/handoff: checkpoint delta. Lỗi tổng quát đã sanitize → Research-Experience main; findings, proof/data và paper plans → repo đề tài. Xếp I0–I4 độc lập với novelty/evidence; kiểm dependency/overlap trước khi chọn workshop/A/A* hoặc nhiều bài độc lập. Không viết paper sớm, không tự nộp.

**Vòng lặp tự chủ:** ý tưởng → toán/prior art → code/test → local hoặc Kaggle CPU/GPU khi cần → lấy kết quả → phân tích → ý tưởng tiếp theo. Không cần prompt cho từng vòng. Mục tiêu NeurIPS 70–90%, hoặc Q1 90% khi người dùng chỉ định; đánh giá có căn cứ, không tự gán xác suất. Trước cạn context, lưu checkpoint; khi phiên thực thi khôi phục, tự tiếp tục từ công việc dang dở. Xem master prompt §1.2, #64–68; tự kích hoạt phiên mới phụ thuộc runtime.

**Không tự ý dừng:** nếu chưa đạt mục tiêu và còn việc hữu ích khả thi, Agent phải thực thi vòng tiếp theo; báo cáo và mốc trung gian không phải điều kiện dừng. Xem #67.

**Mất kết nối:** thử 2–3 lần rồi tiếp tục offline/local; lưu các thí nghiệm cần GPU/remote trong NEXT_RUNS.md để tự gom chạy khi kết nối phục hồi, theo dependency và slot (#68).

## Mẫu và công cụ
| Nhiệm vụ | Biểu mẫu |
|---|---|
| Chọn hướng, quản lý portfolio | [IDEA](templates/IDEA_TEMPLATE.md) · [PORTFOLIO](templates/PORTFOLIO_TEMPLATE.md) |
| Khóa thí nghiệm, lập lịch | [FREEZE](templates/FREEZE_TEMPLATE.md) · [NEXT_RUNS](templates/NEXT_RUNS_TEMPLATE.md) |
| Sổ phát hiện và paper plans | [FINDING](templates/FINDING_TEMPLATE.md) · [CONTRIBUTIONS_INDEX](templates/CONTRIBUTIONS_INDEX_TEMPLATE.md) · [PAPER_PLAN](templates/PAPER_PLAN_TEMPLATE.md) |
| Checkpoint, lỗi, bàn giao | [RESEARCH_CHECKPOINT](templates/RESEARCH_CHECKPOINT_TEMPLATE.md) · [CHECKPOINTS_INDEX](templates/CHECKPOINTS_INDEX_TEMPLATE.md) · [INCIDENT](templates/INCIDENT_TEMPLATE.md) · [HANDOFF](templates/HANDOFF_TEMPLATE.md) |
| Phản biện | [REVIEW](templates/REVIEW_TEMPLATE.md) · [NEURIPS_ASSESSMENT](templates/NEURIPS_ASSESSMENT_TEMPLATE.md) |

- `tools/kaggle/`: sinh kernel, thăm dò môi trường, ledger, queue guard, watch, wait, progress. Xem [Kaggle guide](docs/kaggle-compute-guide.md) và [resource allocation](docs/resource-allocation.md).
- `tools/audit/`: secret scan, kiểm claim từ dữ liệu thô; `tools/ideas_check.py`: kiểm cấu trúc idea và link nội bộ. Khi sửa `tools/`: `python -m unittest discover -s tests` (offline).
- `ideas/` là mẫu chỉ mục; findings riêng và raw results nằm tại repo đề tài, không công khai về kho kinh nghiệm.

Nguồn kinh nghiệm: QuantizeMath (GPTQ calibration, minimax rotation, CASS-Q, giới hạn phép quay), Qualcomm-Quantization và các bài học từ các phiên nghiên cứu. Giữ nguồn, kết quả âm và hồ sơ lỗi. Chỉ cập nhật hướng dẫn chuẩn, không tạo bản sao mâu thuẫn.
