# Sổ tay ý tưởng

Mẫu cho repo đề tài; kho Research-Experience không chứa nghiên cứu riêng. Mỗi ý tưởng, biến thể có ý nghĩa, kết quả âm hoặc hướng chưa chạy có thư mục riêng `NN-ten-huong/`, README.md theo [IDEA template](../templates/IDEA_TEMPLATE.md), FREEZE.md theo [mẫu](../templates/FREEZE_TEMPLATE.md) trước khi chạy. Nối vào index và portfolio; chạy `python tools/ideas_check.py`. Ví dụ lịch sử: `[QM-R] ideas/` trên nhánh `research/minimax-rotation-feedback` của QuantizeMath.

## Hướng nghiên cứu
| Hồ sơ | Bài gốc / câu hỏi quyết định | Priority | ACTIVE / BACKLOG / trạng thái | F-ID / P-ID và bước tiếp |
|---|---|---|---|---|
| _(để trống trong repo kinh nghiệm)_ | | | | |

Chỉ 2–3 hướng ACTIVE, tối đa 3 toàn portfolio. Mọi ý tưởng tiềm năng khác lưu hồ sơ riêng, BACKLOG, mức ưu tiên, lý do hoãn và điều kiện mở lại. Không chạy trước khi có slot. Ideas ghi câu hỏi và hướng khám phá; research/contributions/ ở repo đề tài ghi findings (kể cả known/conjecture/negative đúng nhãn), proof/evidence, I0–I4, novelty và dependency; research/paper-plans/ ghi P-ID và tổ hợp đóng góp. Không sao chép proof hoặc lẫn ý tưởng với paper-ready. Checkpoint theo [research memory](../docs/research-memory-protocol.md).

## Lệnh mở đầu duy nhất cho phiên mới
> Đọc Research-Experience trên main tại https://github.com/lhaochen118-ship-it/Research-Experience và repo đề tài trên nhánh được giao. Đọc AGENTS.md, CLAUDE.md, master prompt, [quy tắc](../docs/working-rules.md), [bản đồ thực thi](../docs/execution-map.md) và [sổ lỗi](../lessons/README.md). Tái dựng trạng thái từ portfolio, idea dossier, contributions, checkpoints, paper plans, FREEZE, HANDOFF và dữ liệu thô. Chỉ 2–3 ACTIVE; ghi mọi ý tưởng khác riêng vào backlog. Chọn hành động có information gain cao nhất, suy luận từ nguyên lý, kiểm novelty và bằng chứng, khóa dự đoán trước khi chạy phần còn thiếu, giữ kết quả âm. Tối ưu từng chi tiết code, kiểm tài nguyên và accuracy; sau tối đa 3 bước hoặc ranh giới an toàn sau 30 phút, gom delta, commit lỗi tổng quát về Research-Experience main và findings vào repo đề tài. Hướng tới ít nhất 20 paper A* độc lập và NeurIPS 70–90% khi có căn cứ; chỉ G6 mới paper-ready. Tiếp tục tự chủ, giao tiếp tiếng Việt ngắn gọn, bàn giao trên GitHub, không nén file, không bịa kết quả hoặc tiến độ.
