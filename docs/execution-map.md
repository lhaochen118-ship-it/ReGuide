# Bản đồ thực thi Research-Experience
Nguồn: yêu cầu sắp xếp lại quy trình ngày 21/12/2026. Đây là bản đồ điều hướng của bộ chỉ thị hiện hành trên main, không phải một bộ quy tắc song song.

**Chế độ điều phối tập trung ReImple (áp dụng cho mọi tài khoản trong pool):** [ReImple](https://github.com/lhaochen118-ship-it/ReImple) là đường duy nhất cấp lease/submit/poll/collect; [ReImple-Lab](https://github.com/lhaochen118-ship-it/ReImple-Lab) lưu kết quả theo branch TOPIC / folder DIRECTION / runs/PROCESS_ID. Đọc [hướng dẫn worker](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/WORKERS.md) và [resource model](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/RESOURCE_MODEL.md). Không xin/đọc token pool trong Agent, không tự push Kaggle, không dùng ledger/queue_guard cục bộ để cấp slot hoặc đổi tài khoản. Khi hệ thống chưa nghiệm thu, làm offline/local và lưu job chờ; không bypass. Mọi hướng dẫn push trực tiếp trong tài liệu cũ chỉ là kinh nghiệm lịch sử hoặc áp dụng cho môi trường cô lập ngoài pool, có quyền riêng và được xác nhận không tranh chấp.

## 1. Thứ bậc và chủ sở hữu nội dung
1. Chỉ thị mới nhất của người dùng và ràng buộc dự án, trong giới hạn khoa học trung thực, bảo mật, quyền và điều khoản.
2. [Master prompt](autonomous-research-agent.md): nguồn chuẩn chiến lược nghiên cứu, WIP 2–3, mục tiêu ít nhất 20 bài báo A* và hướng tới khả năng accept NeurIPS 70–90% (khát vọng, không bảo đảm).
3. [Working rules](working-rules.md): registry quy tắc đánh số; [research directive](research-directive.md) tóm tắt yêu cầu hiện hành theo mã D; lịch sử nguyên văn được giữ trong Git. Không có nhiều bản chỉ thị đang áp dụng.
4. Hướng dẫn chuyên môn: [playbook](research-playbook.md) (phương pháp khoa học), [coordination](management-and-coordination.md) (điều phối), [engineering](optimization-and-quantization-engineering.md) (code/numerics), [resource allocation](resource-allocation.md) (lịch chạy, slot), [Kaggle guide](kaggle-compute-guide.md) (công cụ/môi trường), [error learning](error-learning-protocol.md) (học từ lỗi), [research memory](research-memory-protocol.md) (checkpoint, findings, paper selection).
5. Templates định dạng hồ sơ; artifacts dự án và [incident index](../lessons/README.md) lưu bằng chứng thực tế, không tự tạo quyền/điều khoản mới. [Source map](quantizemath-source-map.md) là provenance lịch sử.

**Lọc ngữ cảnh trước khi đọc:** dùng index và diff, chỉ mở phần cần cho công việc hiện tại; không thu thập quy định chung của nền tảng, không đọc lại tài liệu đã xác minh không đổi. Kiểm tối thiểu các ràng buộc thực sự ảnh hưởng tác vụ. Xem quy tắc #63.

## 2. Luồng thực thi và đầu ra
| Bước | Đọc / làm | Đầu ra bắt buộc trước bước phụ thuộc |
|---|---|---|
| 0. Khởi động | [AGENTS](../AGENTS.md), [CLAUDE](../CLAUDE.md), master prompt, [bootstrap](new-project-bootstrap.md), đồng bộ incident | Branch/commit thật, quyền và ngân sách, bài học cần áp dụng |
| 1. Khôi phục | Portfolio, [idea index](../ideas/README.md), handoff, raw results, job ledger | Active set tối đa 3, backlog đủ hồ sơ, việc đã làm/chưa làm |
| 2. Khám phá | [Playbook](research-playbook.md), prior art sơ bộ, sàng lọc khoa học/khả thi | [Idea dossier](../templates/IDEA_TEMPLATE.md), [portfolio](../templates/PORTFOLIO_TEMPLATE.md), 2–3 hướng ACTIVE |
| 3. Lý thuyết + novelty sâu | First principles, proof ledger, phản ví dụ, claim matrix | Định lý/giả thuyết đúng nhãn, novelty và câu hỏi phân biệt |
| 4. Thiết kế | Đối chứng, data splits, thống kê, [FREEZE](../templates/FREEZE_TEMPLATE.md) | Giao thức commit trước dữ liệu, endpoint/tolerance/budget |
| 5. Preflight | Engineering, resource allocation, Kaggle, incident guard | Sửa mọi lỗi/lãng phí đã biết, kiểm reference/regression, slot, batch và dual T4 |
| 6. Chạy | Chỉ job đủ điều kiện của ACTIVE; thu log/metadata | Raw data, code hash, trạng thái và chi phí thực |
| 7. Kiểm tra & học | [Checkpoint](../templates/RESEARCH_CHECKPOINT_TEMPLATE.md), claim audit, kết quả âm, incident và finding | Incident central, contribution cards/index trong repo đề tài, paper plan, commit receipts hoặc pending |
| 8. Review & publish-ready | [Chuẩn NeurIPS](neurips-readiness-assessment.md), [Assessment](../templates/NEURIPS_ASSESSMENT_TEMPLATE.md), [Review](../templates/REVIEW_TEMPLATE.md), gate G0–G6 | Paper + REPRO khi qua gate, T70 verdict và forecast riêng, human verification |
| 9. Bàn giao | [HANDOFF](../templates/HANDOFF_TEMPLATE.md), [NEXT_RUNS](../templates/NEXT_RUNS_TEMPLATE.md) | Milestone tiếp theo, slot/backlog, incident sync, commit |

Không phải mọi đề tài đều cần GPU hoặc mọi dạng bằng chứng; dùng gate tương ứng dạng đóng góp. Lỗi hoặc thiếu dữ kiện quay lại bước thích hợp, không nhảy qua cổng. Khi xuất hiện ý tưởng mới, lưu riêng vào backlog rồi quay lại nhóm ACTIVE. Nếu phát hiện sai sót trong quy trình/hướng dẫn, sửa nguồn chuẩn và cập nhật liên kết/đính chính chứ không tạo bản sao mâu thuẫn.

## 2.1 Checkpoint xuyên suốt các bước
Sau tối đa 3 bước nghiên cứu có ý nghĩa hoặc điểm an toàn sau 30 phút làm việc, sau batch và trước chuyển gate/hướng/bàn giao, tự gom delta: incident → Research-Experience; finding → repo đề tài; cập nhật dependency, importance và paper plans. Dùng [protocol](research-memory-protocol.md) và các mẫu [finding](../templates/FINDING_TEMPLATE.md), [index](../templates/CONTRIBUTIONS_INDEX_TEMPLATE.md), [paper plan](../templates/PAPER_PLAN_TEMPLATE.md). Ghi receipts và giới hạn nguồn; không tự mở hướng ACTIVE mới. Không cần đợi đến bước 7 mới lưu.

## 2.2 Vòng lặp tự chủ và khôi phục
Sau khi kiểm chứng mỗi kết quả, tự chọn và thực hiện bước tiếp theo, không chờ prompt mới. Lặp các bước 2–8 trong phạm vi ACTIVE đến khi đạt mục tiêu được giao hoặc gặp điều kiện tạm dừng thật. Chất lượng G6/T70 (hoặc journal Q1 tương ứng) và dự báo accept có căn cứ phải tách riêng. Trước cạn context/budget, lưu checkpoint/handoff cùng job ID, hash và hành động chính xác; khi phiên thực thi được khôi phục, quay lại bước 1 để đối chiếu trạng thái rồi tiếp tục. Xem master prompt §1.2, #64–67. Không giả định có tiến trình nền hoặc tự khởi động phiên nếu runtime không hỗ trợ.

**Không tự ý dừng nghiên cứu khi còn khả năng thực thi và chưa đạt chất lượng yêu cầu.** Khi mục tiêu chưa đạt, phải tự chọn và thực hiện ngay bước nghiên cứu hữu ích tiếp theo, không kết thúc chỉ vì đã hoàn thành một batch, có kết quả khả quan, đạt mốc trung gian, gửi báo cáo, lập kế hoạch hoặc cần thử hướng khác. Nếu một hướng bế tắc, chuyển sang phép chứng minh, kiểm chứng, phân tích kết quả, tối ưu, prior art hoặc hướng BACKLOG khả thi trong phạm vi được giao; không coi một job đang chờ là lý do dừng toàn bộ. Trước khi kết thúc phiên, kiểm tra còn công việc khả thi hay không; nếu còn, thực hiện tiếp. Chỉ tạm dừng khi thực sự cạn ngữ cảnh/giới hạn thực thi, người dùng yêu cầu dừng, hết nguồn lực được phép hoặc mọi hành động hữu ích trong phạm vi đều bị chặn. Ghi bằng chứng blocker, phương án đã xét và bước khôi phục; không bịa lý do dừng, không chạy lặp vô ích, không hạ chuẩn chất lượng hoặc gán xác suất accept thiếu căn cứ. Checkpoint để tiếp tục khi phiên thực sự được khôi phục.

## 3. Kiểm tra trước commit
- Mục tiêu và giới hạn WIP nhất quán; số liệu lịch sử và trích dẫn giữ nguyên.
- Link nội bộ, template, code/claim audit, secret scan và regression test phù hợp.
- Ghi rõ kiểm tra nào đã thực hiện, kiểm tra nào chưa thể thực hiện; không báo xanh khi chưa chạy.
