# Bản đồ thực thi Research-Experience · v2.2
Nguồn: yêu cầu sắp xếp lại quy trình ngày 21/12/2026. Đây là bản đồ điều hướng, không phải một bộ quy tắc song song.

## 1. Thứ bậc và chủ sở hữu nội dung
1. Chỉ thị mới nhất của người dùng và ràng buộc dự án, trong giới hạn khoa học trung thực, bảo mật, quyền và điều khoản.
2. [Master prompt](autonomous-research-agent.md): nguồn chuẩn chiến lược nghiên cứu, WIP 2–3, mục tiêu ít nhất 20 bài báo A* và hướng tới khả năng accept NeurIPS 70–90% (khát vọng, không bảo đảm).
3. [Working rules](working-rules.md): registry quy tắc đánh số; [research directive](research-directive.md) giữ nguyên văn lịch sử và đính chính. Nếu có mâu thuẫn, áp dụng phần cập nhật mới hơn.
4. Hướng dẫn chuyên môn: [playbook](research-playbook.md) (phương pháp khoa học), [coordination](management-and-coordination.md) (điều phối), [engineering](optimization-and-quantization-engineering.md) (code/numerics), [resource allocation](resource-allocation.md) (lịch chạy, slot), [Kaggle guide](kaggle-compute-guide.md) (công cụ/môi trường), [error learning](error-learning-protocol.md) (học từ lỗi).
5. Templates định dạng hồ sơ; artifacts dự án và [incident index](../lessons/README.md) lưu bằng chứng thực tế, không tự tạo quyền/điều khoản mới. [Source map](quantizemath-source-map.md) là provenance lịch sử.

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
| 7. Kiểm tra & học | Claim audit, kết quả âm, root cause và [incident template](../templates/INCIDENT_TEMPLATE.md) | Quyết định, test phòng tái diễn, central commit hoặc pending |
| 8. Review & publish-ready | [Review](../templates/REVIEW_TEMPLATE.md), gate G0–G6 | Paper + REPRO chỉ khi qua gate, human verification |
| 9. Bàn giao | [HANDOFF](../templates/HANDOFF_TEMPLATE.md), [NEXT_RUNS](../templates/NEXT_RUNS_TEMPLATE.md) | Milestone tiếp theo, slot/backlog, incident sync, commit |

Không phải mọi đề tài đều cần GPU hoặc mọi dạng bằng chứng; dùng gate tương ứng dạng đóng góp. Lỗi hoặc thiếu dữ kiện quay lại bước thích hợp, không nhảy qua cổng. Khi xuất hiện ý tưởng mới, lưu riêng vào backlog rồi quay lại nhóm ACTIVE. Nếu phát hiện sai sót trong quy trình/hướng dẫn, sửa nguồn chuẩn và cập nhật liên kết/đính chính chứ không tạo bản sao mâu thuẫn.

## 3. Kiểm tra trước commit
- Mục tiêu và giới hạn WIP nhất quán; số liệu lịch sử và trích dẫn giữ nguyên.
- Link nội bộ, template, code/claim audit, secret scan và regression test phù hợp.
- Ghi rõ kiểm tra nào đã thực hiện, kiểm tra nào chưa thể thực hiện; không báo xanh khi chưa chạy.
