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
- Tiến độ paper-ready G6 / 20, mục tiêu NeurIPS 70–90% là khát vọng; không tự gán xác suất.
- Commit ReGuide main đã đọc, incident liên quan đã áp dụng, lỗi mới và root cause/fix/verification/guard.
- Central main incident path + SHA thật hoặc CENTRAL_SYNC_PENDING và lý do.
- Code audit từng chi tiết, reference/regression, tối ưu batch/dual T4, peak memory và throughput; chỗ chưa đo ghi rõ.
- Slot Kaggle: tối đa 3 CPU Commit + 1 GPU Commit mỗi identity, tính cả reserved/queued/unknown; đối chiếu canonical state/receipt của coordinator, ghi process/job IDs.

## 17. Checkpoint bộ nhớ khoa học
- CP-ID mới nhất, phạm vi nguồn thực sự đã xét (commit/run/log/proof), nguồn chưa xét và cursor kế tiếp:
- Sổ contributions: F-ID mới, updated/merged/invalidated, importance I0–I4, novelty/evidence, dependents và proof/run links:
- Sổ paper plans: P-ID, central claim, CORE/SUPPORT/APPENDIX, dependency closure, overlap/venue caveats, quyết định và next action:
- Central incident IDs và SHA thật hoặc CENTRAL_SYNC_PENDING; topic finding/checkpoint commit SHA thật hoặc PROJECT_SYNC_PENDING; read-back/receipt:
- Kiểm source coverage, IDs, links và số liệu; delta rỗng nếu không có tri thức mới. Findings/raw evidence ở repo đề tài; ReGuide giữ bài học tái sử dụng.
- Lượt sau đọc checkpoint/source cursor mới nhất và pending receipts; chỉ mở index/hồ sơ đổi hoặc liên quan. Giữ cadence checkpoint 3 bước/30 phút và các mốc batch/gate/handoff; riêng GPT Work Web commit/push ngay từng phần nhỏ hữu ích (kể cả WIP), xác minh remote, lưu next action theo ReImple AGENTS. Khi tiếp quản, dùng increment remote mới nhất đã xác nhận, không chỉ checkpoint cuối chu kỳ.

## 18. Đánh giá giá trị khoa học và NeurIPS
- Assessment record, verified reference panel, anchors, significance/originality và evidence; T70 verdict riêng với loại/khoảng forecast hoặc NOT_ESTIMABLE; nguồn chưa đọc và giới hạn. 1–3 hành động nâng chất lượng, chi phí, trigger đánh giá lại.

## 19. Khôi phục vòng lặp tự chủ
- Goal/venue/track và target accept đã giao (NeurIPS 70–90% hoặc Q1 90% khi chỉ định); quality gate và forecast riêng.
- Loop state: RUNNING / PAUSED_CONTEXT / PAUSED_RESOURCE / BLOCKED / QUALITY_READY_TARGET_UNVERIFIED / TARGET_NOT_MET / DONE / USER_STOP; lý do thực tế, điều kiện mở lại.
- Last completed validated step, exact next unfinished action/command/proof, source cursor, branch/commit, active/backlog IDs, pending sync.
- Jobs đã submit: ID/tham chiếu không nhạy cảm, trạng thái xác minh, config hash, output/manifest, dependency, slot; không launch lại khi chưa đối chiếu.
- Nhóm 3 chu kỳ GPT hiện tại: số chu kỳ thực chất đã hoàn thành, checkpoint từng chu kỳ, bước dở và lý do gián đoạn nếu có; luồng A/B, lượt gốc, thế hệ, thời điểm thực chạy, SHA và trạng thái bàn giao, chat/controller và ID tác vụ theo giờ riêng nếu runtime cho phép; portfolio chung, candidate ID/owner/commit claim, hướng và checkpoint riêng của Agent còn lại, bằng chứng khởi chạy/bỏ qua do giới hạn runtime/quota thực tế hoặc không có hướng độc lập khi có. Khôi phục và tiếp nối theo [ReImple AGENTS](https://github.com/lhaochen118-ship-it/ReImple/blob/main/AGENTS.md#mandatory-research-cycle-operator-directive-28-dec-2026); giữ điều kiện dừng riêng nếu người dùng đã chỉ định.

- Kiểm trước khi kết thúc: mục tiêu đã đạt có căn cứ chưa, còn bước khả thi thuộc phạm vi đang được phép không? Tiếp tục ngay nếu chưa đủ 3 chu kỳ và chưa đạt điểm dừng người dùng giao; sau chu kỳ thứ ba kết thúc lượt, bàn giao theo quy tắc tiếp quản; không khởi chạy bù. Khi gián đoạn trước mốc này, ghi lý do, bằng chứng, số chu kỳ thực chất đã hoàn thành và next action. Không dùng báo cáo hoặc xong batch làm lý do dừng sớm (#67).

- Nếu mất kết nối: số lần thử, lỗi đã ghi, công việc offline tiếp tục, NEXT_RUNS.md với toàn bộ DEFERRED_CONNECTIVITY jobs và UNKNOWN jobs đã submit; trigger kiểm kết nối và batch chạy sau phục hồi (#68).
