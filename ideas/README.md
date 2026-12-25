# Sổ tay ý tưởng

Mẫu cho repo đề tài; kho ReGuide không chứa nghiên cứu riêng. Mỗi ý tưởng, biến thể có ý nghĩa, kết quả âm hoặc hướng chưa chạy có thư mục riêng `NN-ten-huong/`, README.md theo [IDEA template](../templates/IDEA_TEMPLATE.md), FREEZE.md theo [mẫu](../templates/FREEZE_TEMPLATE.md) trước khi chạy. Nối vào index và portfolio; chạy `python tools/ideas_check.py`. Ví dụ lịch sử: `[QM-R] ideas/` trên nhánh `research/minimax-rotation-feedback` của QuantizeMath.

## Hướng nghiên cứu
| Hồ sơ | Bài gốc / câu hỏi quyết định | Priority | ACTIVE / BACKLOG / trạng thái | F-ID / P-ID và bước tiếp |
|---|---|---|---|---|
| _(để trống trong repo kinh nghiệm)_ | | | | |

Không giới hạn số hướng. Mọi ý tưởng tiềm năng (kể cả cải tiến, mở rộng, setup mới và nhánh mới) lưu hồ sơ liên kết và điểm. Chọn hướng đủ điều kiện có điểm cao nhất ở mỗi bước; không cần chờ job độc lập. Ideas ghi câu hỏi và hướng khám phá; research/contributions/ ở repo đề tài ghi findings (kể cả known/conjecture/negative đúng nhãn), proof/evidence, I0–I4, novelty và dependency; research/paper-plans/ ghi P-ID và tổ hợp đóng góp. Không sao chép proof hoặc lẫn ý tưởng với paper-ready. Checkpoint theo [research memory](../docs/research-memory-protocol.md).

## Lệnh mở đầu duy nhất cho phiên mới
> Đọc HEAD và HANDOFF/checkpoint mới nhất của repo đề tài, rồi mở đúng mục trong [AGENTS của ReGuide](../AGENTS.md) theo việc đang làm. Khôi phục active IDs, job status và source cursor; chỉ đọc hồ sơ hoặc raw evidence cần cho bước tiếp theo. Tiếp tục đúng scope, FREEZE, ranked portfolio, tài nguyên và lịch dừng người dùng giao; ghi checkpoint delta, bằng chứng và next action. Compute qua ReImple coordinator; bài học dùng lại về ReGuide main, kết quả nghiên cứu về repo đề tài. Không lặp setup hoặc việc đã có kết quả hợp lệ.
