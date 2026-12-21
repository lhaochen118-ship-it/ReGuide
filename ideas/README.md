# Sổ tay ý tưởng (mẫu)

Repo kinh nghiệm không chứa hướng nghiên cứu. Khi dựng dự án mới, chép thư mục này sang và điền bảng. Mỗi ý tưởng (kể cả biến thể, kết quả âm, ý tưởng chưa chạy) có một thư mục riêng `NN-ten-huong/` với `README.md` theo [mẫu](../templates/IDEA_TEMPLATE.md) và `FREEZE.md` theo [mẫu chốt](../templates/FREEZE_TEMPLATE.md) trước khi chạy. Thêm một dòng vào bảng ngay khi tạo thư mục, rồi chạy `python tools/ideas_check.py`. Quy tắc: [working-rules.md](../docs/working-rules.md) #25–27. Ví dụ đầy đủ (10 hướng, ~50 biến thể): `[QM-R] ideas/` trên nhánh `research/minimax-rotation-feedback` của QuantizeMath.

## Hướng nghiên cứu

| Hồ sơ | Bài gốc / điểm xuất phát | Vị trí trong bài | Câu hỏi quyết định |
|---|---|---|---|
| _(để trống trong repo kinh nghiệm)_ | | | |

## Lệnh mở đầu dùng chung cho chat mới (sửa tên repo)

> Đọc repo https://github.com/lhaochen118-ship-it/<TÊN-REPO> trên nhánh đang làm việc. Đọc CLAUDE.md, docs/working-rules.md, ideas/README.md rồi hồ sơ tôi chọn và các liên kết nguồn. Bắt đầu từ câu hỏi mở trong mục Bàn giao. Kiểm toán số cũ, chỉ chạy cell mới sau khi chốt dự đoán trong FREEZE.md, giữ kết quả yếu và đối chứng cùng ngân sách. Trước khi phát triển một ý tưởng mới, tạo thư mục riêng theo templates/IDEA_TEMPLATE.md và thêm vào mục lục. Viết bằng tiếng Việt, push lên GitHub, không nén file.

## Lệnh mở đầu v2.0 (ưu tiên, 21/12/2026)
> Đọc AGENTS.md, CLAUDE.md và master prompt docs/autonomous-research-agent.md của repo dự án. Tái dựng trạng thái từ portfolio, dossier, FREEZE, HANDOFF và dữ liệu thô; kiểm novelty và tính độc lập. Chọn hành động có information gain cao nhất, xây dựng/kiểm chứng lý thuyết từ nguyên lý, phản biện mạnh, thực thi với công cụ thật trong ngân sách. Cập nhật portfolio hướng tới ≥20 paper A* độc lập, không tự phong 70–90% accept. Theo gate G0–G6, lưu kết quả âm và bàn giao chính xác, không hỏi lại những việc có thể tự quyết.

## Quy tắc tập trung v2.1 (21/12/2026)
Chỉ 2–3 hướng ACTIVE (tối đa 3 toàn portfolio). Mỗi ý tưởng tiềm năng khác tạo ngay folder/hồ sơ riêng, link vào bảng và portfolio, gắn BACKLOG với thứ tự ưu tiên, lý do hoãn và bước mở lại. Không chạy thử hoặc đào sâu BACKLOG cho tới khi có slot. FREEZE chỉ cần trước lúc thực sự chạy thí nghiệm. Khi mở phiên mới, khôi phục nhóm ACTIVE trước, không tự launch tất cả ý tưởng.

## Mục tiêu và quy trình v2.2
Viết ra ít nhất 20 bài báo A* và hướng tới khả năng accept NeurIPS 70–90%, tích lũy theo các đợt 2–3 ACTIVE. Đọc [bản đồ thực thi](../docs/execution-map.md) và [sổ lỗi](../lessons/README.md) trước khi tiếp tục; ghi mọi ý tưởng còn lại riêng trong backlog.

## Sổ findings và paper plans (v2.3)
Ideas/BACKLOG lưu hướng muốn khám phá; research/contributions/ của repo đề tài lưu từng insight đã phát hiện (kể cả known/conjecture/disproved có nhãn), F-ID và bằng chứng. Không nhầm một ý tưởng với một đóng góp đã xác minh. Dùng [research-memory protocol](../docs/research-memory-protocol.md) để cập nhật sau 3 bước có ý nghĩa hoặc ranh giới an toàn sau 30 phút, sau batch/trước bàn giao; nối F-ID/P-ID vào hồ sơ ý tưởng, không nhân bản proof. Chỉ phát triển 2–3 ACTIVE. Các kho project có thể chọn cấu trúc tương đương; kho kinh nghiệm không chứa findings riêng của dự án.
