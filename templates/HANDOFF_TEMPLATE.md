# HANDOFF · <hướng nghiên cứu> · cập nhật <ngày>

Tài liệu này gom **mọi** thông tin hữu ích để một phiên khác đọc, đánh giá và làm tiếp. Viết bằng cách đọc lại transcript, log và file kết quả, **không** từ trí nhớ. Không lặp lại chứng minh: chỉ ghi ngữ cảnh, lý do và những gì chưa có ở nơi khác.

## 0. Đọc nhanh (10 phút)
Bảng TL;DR: thư viện + test · tính hợp lệ · kết quả dương mạnh nhất · kết quả âm mạnh nhất · tiêu chí đã chốt và điểm · batch Kaggle · xác suất accept trung thực.

## 1. Chỉ thị hiện hành và ràng buộc
Đánh số từng yêu cầu hiện hành (trích ý chính), tham chiếu Research-Experience main và commit nguồn; lịch sử thay đổi giữ trong Git. Ràng buộc bảo mật (token chỉ trong container, chmod 600, không ghi tên tài khoản). Nhánh làm việc, quy tắc PR.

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
Mới nhất ở trên. Chỉ task đủ điều kiện thuộc 2–3 hướng ACTIVE được chạy; backlog không tự launch (không cần hỏi). Mục nào đã có kết quả thì đánh dấu.

## 9. Câu hỏi mở cho người đánh giá

## 10. Bản đồ file
| Đường dẫn | Nội dung |

## 11. Nhật ký prior art
Nguyên văn mọi truy vấn web theo thứ tự; tài liệu đã đọc toàn văn / chỉ abstract; lượt đọc thất bại; mối liên hệ reviewer có thể chỉ ra.

## 12. Môi trường, dữ liệu và những gì cố ý không đưa vào repo (kèm lý do)

## 13. Kiểm toán tính đầy đủ (cơ học)
Số liệu ↔ dữ liệu thô (script) · file trong git ↔ được nhắc · scratchpad ↔ repo · transcript (tin nhắn người dùng, tin nhắn của mình, truy vấn web, báo cáo subagent, loại lỗi) ↔ repo · quét token và tên tài khoản · test/compile.

## 14. Bàn giao portfolio
- Candidate ID / gate G0–G6 / link portfolio và claim-evidence ledger; cập nhật số paper-ready thực tế.
- Novelty/overlap blockers, proof gaps/counterexamples, điều kiện reviewer đổi verdict, independent vs same-model checks.
- Hành động không bị chặn có information gain cao nhất, lệnh hoặc câu hỏi chứng minh, ngân sách và actual run ID nếu có.
- Venue fit và readiness hiện tại / có điều kiện; ghi thiếu calibration nếu chưa có; không biến score thành probability.
- Các kiểm toán chưa chạy được, giới hạn công cụ/quota, approval thật cần thiết; không hứa việc nền.

## 15. Nhóm tập trung và backlog
- Active IDs (tối đa 3 trên toàn portfolio), owner/session, milestone, job còn chạy/queued:
- Ranked backlog: link từng dossier, ưu tiên, lý do hoãn, điều kiện mở lại:
- Quyết định promote/pause/retire/merge và checkpoint; xác minh slot thật sự trống:
- Lượt sau chỉ chạy task thuộc ACTIVE, không chạy đồng loạt toàn bộ backlog.

## 16. Audit kỹ thuật và bộ nhớ lỗi
- Tiến độ paper-ready G6 / 20, mục tiêu NeurIPS 70–90% là khát vọng; không tự gán xác suất.
- Commit Research-Experience main đã đọc, incident liên quan đã áp dụng, lỗi mới và root cause/fix/verification/guard.
- Central main incident path + SHA thật hoặc CENTRAL_SYNC_PENDING và lý do; không ghi secret/tên tài khoản.
- Code audit từng chi tiết, reference/regression, tối ưu batch/dual T4, peak memory và throughput; chỗ chưa đo ghi rõ.
- Slot Kaggle: mỗi tài khoản được phép tối đa 3 CPU Commit + 1 GPU Commit, tính queued/unknown; đối chiếu server/ledger, không ghi tên tài khoản.

## 17. Checkpoint bộ nhớ khoa học
- CP-ID mới nhất, phạm vi nguồn thực sự đã xét (commit/run/log/proof), nguồn chưa xét và cursor kế tiếp:
- Sổ contributions: F-ID mới, updated/merged/invalidated, importance I0–I4, novelty/evidence, dependents và proof/run links:
- Sổ paper plans: P-ID, central claim, CORE/SUPPORT/APPENDIX, dependency closure, overlap/venue caveats, quyết định và next action:
- Central incident IDs và SHA thật hoặc CENTRAL_SYNC_PENDING; topic finding/checkpoint commit SHA thật hoặc PROJECT_SYNC_PENDING; read-back/receipt:
- Kiểm source coverage, IDs, links, số liệu, privacy; delta rỗng nếu không có tri thức mới. Không đoán số, không copy raw findings sang central repo.
- Lượt sau đọc CP/indices rồi tiếp tục nhóm ACTIVE; checkpoint sau tối đa 3 bước có ý nghĩa hoặc ranh giới an toàn sau 30 phút, sau batch/trước gate/handoff.

## 18. Đánh giá giá trị khoa học và NeurIPS
- Assessment record, verified reference panel, anchors, significance/originality và evidence; T70 verdict riêng với loại/khoảng forecast hoặc NOT_ESTIMABLE; nguồn chưa đọc và giới hạn. 1–3 hành động nâng chất lượng, chi phí, trigger đánh giá lại.

## 19. Khôi phục vòng lặp tự chủ
- Goal/venue/track và target accept đã giao (NeurIPS 70–90% hoặc Q1 90% khi chỉ định); quality gate và forecast riêng.
- Loop state: RUNNING / PAUSED_CONTEXT / PAUSED_RESOURCE / BLOCKED / QUALITY_READY_TARGET_UNVERIFIED / TARGET_NOT_MET / DONE / USER_STOP; lý do thực tế, điều kiện mở lại.
- Last completed validated step, exact next unfinished action/command/proof, source cursor, branch/commit, active/backlog IDs, pending sync.
- Jobs đã submit: ID/tham chiếu không nhạy cảm, trạng thái xác minh, config hash, output/manifest, dependency, slot; không launch lại khi chưa đối chiếu.
- Khi phiên thực thi tiếp nối, tự khôi phục và chạy bước khả thi tiếp theo không hỏi thường lệ; nếu không có runtime resume, lưu trạng thái và báo giới hạn, không tuyên bố chạy nền.

- Kiểm trước khi kết thúc: mục tiêu đã đạt có căn cứ chưa? Còn việc hữu ích khả thi không? Nếu còn, tiếp tục ngay; nếu tạm dừng, ghi giới hạn thật, bằng chứng và các phương án độc lập/pivot đã xét. Không dùng báo cáo hoặc hoàn thành batch làm lý do dừng (#67).

- Nếu mất kết nối: số lần thử, lỗi đã ghi, công việc offline tiếp tục, NEXT_RUNS.md với toàn bộ DEFERRED_CONNECTIVITY jobs và UNKNOWN jobs đã submit; trigger kiểm kết nối và batch chạy sau phục hồi (#68).
