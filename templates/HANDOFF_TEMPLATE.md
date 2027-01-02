# HANDOFF · <hướng nghiên cứu> · cập nhật <ngày>

Ghi trạng thái hiện hành, bằng chứng và bước tiếp theo để phiên mới tiếp quản. Cập nhật delta từ checkpoint/source cursor; dẫn link tới log, chứng minh và lịch sử thay vì chép lại hoặc đọc lại toàn bộ transcript.

## 0. Đọc nhanh (10 phút)
Bảng TL;DR: thư viện + test · tính hợp lệ · kết quả dương mạnh nhất · kết quả âm mạnh nhất · tiêu chí đã chốt và điểm · batch Kaggle · xác suất accept trung thực.

## 1. Chỉ thị hiện hành và ràng buộc
Đánh số từng yêu cầu hiện hành (trích ý chính), tham chiếu ReGuide main và commit nguồn; lịch sử thay đổi giữ trong Git. Nhánh làm việc, nguồn quy tắc vận hành và điểm dừng do người dùng giao.

## 2. Bảng trạng thái một trang
| Kết quả | Toán học | Kiểm tổng hợp | Kiểm trên mô hình thật | Ghi chú (mới / đã có) |

## 3. Quá trình nghiên cứu, quyết định và lý do
Chọn bài toán (các ứng viên), pivot do prior art, định vị bài.

## 4. Giả thuyết đã kiểm
| Giả thuyết | Kết luận (PASS/PARTIAL/NOT YET/FAIL) | Bằng chứng chính |
Suy luận rút ra nhưng chưa kiểm tách riêng (ghi rõ).

## 5. Kết quả (kể cả âm)
Bảng số + đường dẫn dữ liệu gốc. Với mỗi batch: dự đoán viết trước → kết quả → chấm từng dự đoán.

## 6. Lượt chạy còn dở và cách khôi phục
| Kernel | Nội dung | Trạng thái | Nơi lưu kết quả (tên file đích) |
Các bước nếu phiên kết thúc khi kernel đang chạy.

## 7. Hạ tầng: kinh nghiệm và lỗi
| Lỗi | Nguyên nhân | Sửa | Log gốc |

## 8. Hướng tiếp theo (xếp theo lợi ích / chi phí)
Mới nhất ở trên. Chạy task đã chọn đủ điều kiện, không giới hạn số hướng; không tự launch việc chỉ mới ghi nhận. Mục nào đã có kết quả thì đánh dấu.

## 9. Câu hỏi mở cho người đánh giá

## 10. Bản đồ file
| Đường dẫn | Nội dung |

## 11. Nhật ký prior art
Liên kết hồ sơ prior art đã có; ghi nguồn mới thực sự dùng, độ sâu đọc, kết luận và khoảng trống. Giữ truy vấn/log cần cho tái lập tại nguồn, không chép lại toàn bộ vào handoff.

## 12. Môi trường, dữ liệu và những gì cố ý không đưa vào repo (kèm lý do)

## 13. Kiểm toán tính đầy đủ (cơ học)
Đối chiếu delta từ checkpoint trước: số liệu ↔ dữ liệu thô · artifact mới ↔ repo · yêu cầu/quyết định mới ↔ trạng thái hiện hành · kiểm tra phù hợp phần vừa đổi. Chỉ truy nguyên lịch sử khi còn thiếu bằng chứng.

## 14. Bàn giao portfolio
- Candidate ID / gate G0–G6 / link portfolio và claim-evidence ledger; cập nhật số paper-ready thực tế.
- Novelty/overlap blockers, proof gaps/counterexamples, điều kiện reviewer đổi verdict, independent vs same-model checks.
- Hành động không bị chặn có information gain cao nhất, lệnh hoặc câu hỏi chứng minh, ngân sách và actual run ID nếu có.
- Venue fit và readiness hiện tại / có điều kiện; ghi thiếu calibration nếu chưa có; không biến score thành probability.
- Các kiểm toán chưa chạy được, giới hạn công cụ/quota, approval thật cần thiết; không hứa việc nền.

## 15. Nhóm tập trung và backlog
- Hướng trọng tâm, ranked portfolio, owner/session, milestone, job còn chạy/queued, mốc review batch và liên kết [hồ sơ Claude đúng nhánh](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/PEERS.md#branch-claude-task-record) nếu có phân công. Ghi process, attempt và kết quả cuối đã kiểm tra, chỉ rõ phần còn chờ:
- Ranked backlog: link từng dossier, ưu tiên, lý do hoãn, điều kiện mở lại:
- Quyết định promote/pause/retire/merge và checkpoint; xác minh slot thật sự trống:
- Lượt sau chỉ chạy task thuộc ACTIVE, không chạy đồng loạt toàn bộ backlog.

## 16. Audit kỹ thuật và bộ nhớ lỗi
- Tiến độ paper-ready G6 / mục tiêu danh mục theo [master prompt §0](https://github.com/lhaochen118-ship-it/ReGuide/blob/main/docs/autonomous-research-agent.md#0-mission-authority-and-invariants); forecast có căn cứ hoặc chưa ước lượng được.
- Commit ReGuide main đã đọc, incident liên quan đã áp dụng, lỗi mới và root cause/fix/verification/guard.
- Central main incident path + SHA thật hoặc CENTRAL_SYNC_PENDING và lý do.
- Code audit từng chi tiết, reference/regression, tối ưu batch/dual T4, peak memory và throughput; chỗ chưa đo ghi rõ.
- Slot Kaggle: đối chiếu canonical state/receipt, identity và reservation theo [RESOURCE_MODEL](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/RESOURCE_MODEL.md); ghi process/job IDs.

## 17. Checkpoint bộ nhớ khoa học
- CP-ID mới nhất, phạm vi nguồn thực sự đã xét (commit/run/log/proof), nguồn chưa xét và cursor kế tiếp:
- Sổ contributions: F-ID mới, updated/merged/invalidated, importance I0–I4, novelty/evidence, dependents và proof/run links:
- Sổ paper plans: P-ID, central claim, CORE/SUPPORT/APPENDIX, dependency closure, overlap/venue caveats, quyết định và next action:
- Central incident IDs và SHA thật hoặc CENTRAL_SYNC_PENDING; topic finding/checkpoint commit SHA thật hoặc PROJECT_SYNC_PENDING; read-back/receipt:
- Raw evidence từng chu kỳ theo [ReImple](https://github.com/lhaochen118-ship-it/ReImple/blob/main/AGENTS.md#raw-evidence-before-cycle-completion): run ID, repo/branch/commit đầy đủ, path, kích thước/SHA-256 đã đối chiếu remote, raw còn thiếu và bước khôi phục (hoặc lý do N/A); dùng checkpoint/manifest hiện có, không tính chu kỳ còn thiếu raw đã sinh.
- Kiểm source coverage, IDs, links và số liệu; link verdict chất lượng từng chu kỳ trong checkpoint, evidence cursor, E2 coverage/exception và Claude/compute còn thiếu theo [§1.3](https://github.com/lhaochen118-ship-it/ReGuide/blob/main/docs/autonomous-research-agent.md#13-research-cycle-quality-operator-directive-2-jan-2027); không chép lại checklist. Delta rỗng nếu không có tri thức mới, không tính là chu kỳ đạt. Findings/raw evidence ở repo đề tài; ReGuide giữ bài học tái sử dụng.
- Lượt sau đọc checkpoint/source cursor mới nhất và pending receipts; chỉ mở index/hồ sơ đổi hoặc liên quan. Giữ cadence checkpoint 3 bước/30 phút và các mốc batch/gate/handoff; mọi GPT Chat/Work và runtime lập trình được giao phải commit/push ngay từng phần nhỏ hữu ích (kể cả WIP), xác minh remote, lưu next action theo ReImple AGENTS. Khi tiếp quản, dùng increment remote mới nhất đã xác nhận, không chỉ checkpoint cuối chu kỳ.

## 18. Đánh giá giá trị khoa học và NeurIPS
- Assessment record, verified reference panel, anchors, significance/originality và evidence; T70 verdict riêng với loại/khoảng forecast hoặc NOT_ESTIMABLE; nguồn chưa đọc và giới hạn. 1–3 hành động nâng chất lượng, chi phí, trigger đánh giá lại.

## 19. Khôi phục vòng lặp tự chủ
- Goal/venue/track và target accept đã giao hoặc mặc định từ master prompt; quality gate và forecast riêng.
- Research objective status (separate from invocation k/N and hourly schedule): RUNNING / BLOCKED / QUALITY_READY_TARGET_UNVERIFIED / TARGET_NOT_MET / DONE / USER_STOP; lý do thực tế, next action. Lượt gián đoạn trước N/N: INCOMPLETE.
- Last completed validated step, exact next unfinished action/command/proof, source cursor, branch/commit, active/backlog IDs, pending sync.
- Jobs đã submit: ID/tham chiếu không nhạy cảm, trạng thái xác minh, config hash, output/manifest, dependency, slot; không launch lại khi chưa đối chiếu.
- Nhóm N chu kỳ GPT: N (mặc định 3), k/N, checkpoint từng chu kỳ, bước dở/lý do, controller/chat, thời điểm thực chạy, SHA, ID lịch hourly duy nhất/phút/timezone/recurrence/next occurrence đã xác minh, portfolio/candidate/owner/commit claim, evidence cursor, pending Claude/job và next action. Tiếp quản theo [ReImple AGENTS](https://github.com/lhaochen118-ship-it/ReImple/blob/main/AGENTS.md); không tạo successor hoặc đổi/hủy lịch khi kết thúc lượt.

- Kiểm trước khi kết thúc: mục tiêu đã đạt có căn cứ chưa, còn bước khả thi thuộc phạm vi đang được phép không? Tiếp tục ngay nếu chưa đủ N chu kỳ và còn việc khả thi; sau N chu kỳ kết thúc lượt, lưu checkpoint, giữ nguyên lịch hourly và chat gốc; không tạo successor hoặc khởi chạy bù. Khi gián đoạn trước mốc này, ghi lý do, bằng chứng, số chu kỳ thực chất đã hoàn thành và next action. Không dùng báo cáo hoặc xong batch làm lý do dừng sớm (#67).

- Nếu mất kết nối: số lần thử, lỗi đã ghi, công việc offline tiếp tục, NEXT_RUNS.md với toàn bộ DEFERRED_CONNECTIVITY jobs và UNKNOWN jobs đã submit; trigger kiểm kết nối và batch chạy sau phục hồi (#68).
