# Bản đồ thực thi ReGuide
Nguồn: yêu cầu sắp xếp lại quy trình ngày 21/12/2026. Đây là bản đồ điều hướng của bộ chỉ thị hiện hành trên main, không phải một bộ quy tắc song song.

**Pool ReImple:** submit/poll/collect chỉ qua [coordinator](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/WORKERS.md); identity, quota và grant theo [resource model](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/RESOURCE_MODEL.md).

## 1. Thứ bậc và chủ sở hữu nội dung
1. Chỉ thị mới nhất của người dùng, phạm vi dự án, giao thức thực nghiệm và trạng thái vận hành hiện hành.
2. [Master prompt](autonomous-research-agent.md): nguồn chuẩn chiến lược nghiên cứu, vòng chọn hướng điểm cao nhất không giới hạn số hướng, mục tiêu ít nhất 20 bài báo A* và hướng tới khả năng accept NeurIPS 70–90% (khát vọng, không bảo đảm).
3. [Working rules](working-rules.md): registry quy tắc đánh số; [research directive](research-directive.md) tóm tắt yêu cầu hiện hành theo mã D; lịch sử nguyên văn được giữ trong Git. Không có nhiều bản chỉ thị đang áp dụng.
4. Hướng dẫn chuyên môn: [playbook](research-playbook.md) (phương pháp khoa học), [coordination](management-and-coordination.md) (điều phối), [engineering](optimization-and-quantization-engineering.md) (code/numerics), [resource allocation](resource-allocation.md) (lịch chạy, slot), [Kaggle guide](kaggle-compute-guide.md) (công cụ/môi trường), [error learning](error-learning-protocol.md) (học từ lỗi), [research memory](research-memory-protocol.md) (checkpoint, findings, paper selection).
5. Templates định dạng hồ sơ; artifacts dự án và [incident index](../lessons/README.md) lưu bằng chứng thực tế, không tự tạo quyền/điều khoản mới. [Source map](quantizemath-source-map.md) là provenance lịch sử.

**Lọc ngữ cảnh trước khi đọc:** dùng index và diff, chỉ mở phần cần cho công việc hiện tại; không thu thập quy định chung của nền tảng, không đọc lại tài liệu đã xác minh không đổi. Kiểm tối thiểu các ràng buộc thực sự ảnh hưởng tác vụ. Xem quy tắc #63.

## 2. Luồng thực thi và đầu ra
| Bước | Đọc / làm | Đầu ra bắt buộc trước bước phụ thuộc |
|---|---|---|
| 0. Khởi động | [AGENTS](../AGENTS.md), HEAD và HANDOFF/checkpoint hiện hành; mở đúng tài liệu theo tác vụ | Branch/commit thật, phạm vi, ngân sách và bước tiếp theo |
| 1. Khôi phục | Active IDs và job state từ checkpoint; đọc raw results hoặc hồ sơ cũ khi cần đối chiếu | Hướng trọng tâm, ranked portfolio, việc đã làm/chưa làm và cursor kết quả |
| 2. Khám phá | [Playbook](research-playbook.md), prior art sơ bộ, sàng lọc khoa học/khả thi | [Idea dossier](../templates/IDEA_TEMPLATE.md), [portfolio](../templates/PORTFOLIO_TEMPLATE.md), một hướng ưu tiên cho bước tiếp theo |
| 3. Lý thuyết + novelty sâu | First principles, proof ledger, phản ví dụ, claim matrix | Định lý/giả thuyết đúng nhãn, novelty và câu hỏi phân biệt |
| 4. Thiết kế | Đối chứng, data splits, thống kê, [FREEZE](../templates/FREEZE_TEMPLATE.md) | Giao thức commit trước dữ liệu, endpoint/tolerance/budget |
| 5. Preflight | Engineering, resource allocation, Kaggle, incident guard | Sửa mọi lỗi/lãng phí đã biết, kiểm reference/regression, slot, batch và dual T4 |
| 6. Chạy | Chỉ job đủ điều kiện theo phạm vi và dependency; thu log/metadata | Raw data, code hash, trạng thái và chi phí thực |
| 7. Kiểm tra & học | [Checkpoint](../templates/RESEARCH_CHECKPOINT_TEMPLATE.md), claim audit, kết quả âm, incident và finding | Incident central, contribution cards/index trong repo đề tài, paper plan, commit receipts hoặc pending |
| 8. Review & publish-ready | [Chuẩn NeurIPS](neurips-readiness-assessment.md), [Assessment](../templates/NEURIPS_ASSESSMENT_TEMPLATE.md), [Review](../templates/REVIEW_TEMPLATE.md), gate G0–G6 | Paper + REPRO sau G0–G5; G6 kiểm chính bản thảo/gói tái lập; T70 verdict và forecast riêng, human verification |
| 9. Bàn giao | [HANDOFF](../templates/HANDOFF_TEMPLATE.md), [NEXT_RUNS](../templates/NEXT_RUNS_TEMPLATE.md) | Milestone tiếp theo, ranked portfolio và job thật, incident sync, commit |

Không phải mọi đề tài đều cần GPU hoặc mọi dạng bằng chứng; dùng gate tương ứng dạng đóng góp. Lỗi hoặc thiếu dữ kiện quay lại bước thích hợp, không nhảy qua cổng. Khi xuất hiện ý tưởng mới, lưu riêng vào backlog rồi chọn hướng đủ điều kiện tiếp theo. Nếu phát hiện sai sót trong quy trình/hướng dẫn, sửa nguồn chuẩn và cập nhật liên kết/đính chính chứ không tạo bản sao mâu thuẫn.

## 2.1 Checkpoint xuyên suốt các bước
Sau tối đa 3 bước nghiên cứu có ý nghĩa hoặc điểm an toàn sau 30 phút làm việc, sau batch và trước chuyển gate/hướng/bàn giao, tự gom delta: incident → ReGuide; finding → repo đề tài; cập nhật dependency, importance và paper plans. Dùng [protocol](research-memory-protocol.md) và các mẫu [finding](../templates/FINDING_TEMPLATE.md), [index](../templates/CONTRIBUTIONS_INDEX_TEMPLATE.md), [paper plan](../templates/PAPER_PLAN_TEMPLATE.md). Ghi receipts và giới hạn nguồn; chọn và ghi hướng tiếp nối theo ranked portfolio. Không cần đợi đến bước 7 mới lưu. Với GPT Work Web, áp dụng commit/push và xác minh remote ngay từng phần nhỏ hữu ích, kể cả WIP có next action, theo [ReImple AGENTS](https://github.com/lhaochen118-ship-it/ReImple/blob/main/AGENTS.md); không đợi mốc tổng hợp này.

## 2.2 Vòng lặp tự chủ và khôi phục
Sau khi kiểm chứng mỗi kết quả, tự chọn và thực hiện bước tiếp theo, không chờ prompt mới. Lặp các bước 2–8 trong phạm vi được phân công; mỗi lượt kết thúc sau 3 chu kỳ thực chất, tiếp tục tại giờ riêng của Agent, đến khi đạt mục tiêu hoặc có điều kiện tạm dừng thật. Chất lượng G6/T70 (hoặc journal Q1 tương ứng) và dự báo accept có căn cứ phải tách riêng. Trước cạn context/budget, lưu checkpoint/handoff cùng job ID, hash và hành động chính xác; khi phiên thực thi được khôi phục, quay lại bước 1 để đối chiếu trạng thái rồi tiếp tục. Xem master prompt §1.2, #64–67. Không giả định có tiến trình nền hoặc tự khởi động phiên nếu runtime không hỗ trợ.

Chạy 3 chu kỳ nghiên cứu thực chất liên tiếp trong một lượt; checkpoint từng chu kỳ rồi kết thúc lượt. Agent A chạy :00, B :30 mỗi giờ, mỗi Agent một tác vụ theo giờ, chat/controller/checkpoint riêng, cùng portfolio nếu runtime cho phép. Trước mỗi lượt chọn, xác nhận qua HEAD/CAS hướng đủ điều kiện điểm cao nhất chưa thuộc phiên khác; chạy đúng mốc dù tiến trình khác đang chạy nếu còn quota/token và có hướng độc lập hợp lệ; không chạy bù, theo [ReImple AGENTS](https://github.com/lhaochen118-ship-it/ReImple/blob/main/AGENTS.md#mandatory-research-cycle-operator-directive-28-dec-2026); điều kiện khoa học và phục hồi theo [master prompt](autonomous-research-agent.md) §1.2.

## 3. Kiểm tra trước commit
- Mục tiêu và vòng nghiên cứu nhất quán; số liệu lịch sử và trích dẫn giữ nguyên.
- Link nội bộ và kiểm tra code/claim/template phù hợp với phần vừa đổi.
- Ghi rõ kiểm tra nào đã thực hiện, kiểm tra nào chưa thể thực hiện; không báo xanh khi chưa chạy.
