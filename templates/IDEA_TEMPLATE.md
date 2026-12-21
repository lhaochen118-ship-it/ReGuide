# Tên ý tưởng và vị trí trong bài

Ghi ngày, người đọc dự kiến, nhánh hoặc commit cơ sở, bài gốc được mở rộng (nếu có), câu hỏi có thể bị bác bỏ và quyết định hiện tại. Mở thư mục này **trước khi** bắt đầu. Ý tưởng con có giả thuyết riêng → thư mục con riêng, nối vào `ideas/README.md` và hồ sơ cha.

Theo quy tắc #27 (`docs/working-rules.md`), đây là ghi chú nghiên cứu. Chỉ viết paper và hướng dẫn tái lập một lần sau khi hoàn tất hướng.

## Định vị portfolio và novelty (v2.0)
- Candidate ID / contribution type / gate G0–G6 / liên kết portfolio:
- Central claim độc lập; lý do đáng thành một paper; bài gần nhất + ma trận so sánh; rủi ro trùng hướng khác:
- Hai cơ chế/giải pháp cạnh tranh (nếu phù hợp), phản ví dụ mạnh nhất, phép kiểm phân biệt rẻ nhất, chi phí:
- Điều kiện promote, pivot, retire; readiness không phải xác suất accept.

## Trực giác

Một ví dụ đơn giản, điểm yếu của phương pháp gần nhất, vì sao thay đổi có thể giúp, và một tình huống nó có thể hại. Ghi nguồn đối chiếu tính mới (nhãn: mới / đã có (trích) / chưa kiểm).

## So với bài gốc

Chỉ số bài gốc đã khai báo (bảng/trang) và giao thức của nó. Chỉ số nào ta nhắm **≥** (chỉ cần một vài chỉ số, chỉ thị D6). Số nào phải reproduce theo mô tả (D8). Hội nghị A\* nhắm tới và ước lượng accept thẳng thắn, có lý do (D3–D4).

## Công thức

**Toán là nền tảng (D11–D13):** cơ chế của mô hình giải thích hiện tượng thế nào, định lý hay tính chất mới nào. Định nghĩa kích thước, biến ngẫu nhiên, miền, lượng từ, hàm mất mát, đơn vị. Tách: mệnh đề đã chứng minh · giả thuyết · bằng chứng thực nghiệm. Mỗi định lý: các bước chứng minh, trường hợp biên/suy biến, cách tìm phản ví dụ, chỗ cần phản biện.

## Bằng chứng

Dẫn tới mã, bảng thô, thiết lập, commit hoặc hash. Báo mẫu số ("x/y cấu hình"), độ biến thiên (seed), ngoại lệ và **kết quả âm**. Nếu chưa thử, ghi rõ. Không cộng endpoint phụ thuộc như các lần lặp độc lập.

## Thực thi

Pseudocode, module, interface input/output, seed, split, đối chứng (kể cả baseline mạnh và đối chứng cùng ngân sách byte), smoke test, vị trí metadata và script kiểm toán. Trước khi chạy, lưu dự đoán và tiêu chí vào `FREEZE.md` cùng thư mục. Sau khi mở test, giữ nguyên kế hoạch; mọi thay đổi tách ra biến thể có nhãn riêng.

## Điều kiện quyết định

Tiêu chí định lượng cho PASS, PARTIAL, NOT YET và khi nào kết quả bị vô hiệu do lỗi kỹ thuật. Chỉ kết luận FAIL khi đáp ứng quy tắc #13–17. Giữ mọi nhận định trong miền đã kiểm.

## Claim-evidence audit (v2.0)
- Claim ID → giả thiết/phạm vi → proof hoặc frozen run → independent check → status → limitations. Ghi rõ KNOWN/CONJECTURE/PROVED/DISPROVED/CONDITIONAL; test số không phải proof.
- Ngang vài chỉ số bài gốc chỉ là milestone kỹ thuật. Điều kiện G6 theo [master prompt](../docs/autonomous-research-agent.md); không tự chấm probability từ score.

## Sổ phát hiện và tổ hợp paper (v2.3)
- Finding IDs: link tới các card chuẩn ở research/contributions/ của repo đề tài; không copy proof hoặc số liệu. Mỗi insight nhỏ/lớn có status, importance, novelty, evidence, dependencies.
- P-ID dự kiến và vai trò CORE/SUPPORT/APPENDIX/BACKGROUND/FUTURE_WORK; xem dependency closure và overlap, không coi idea là paper-ready.
- Checkpoint delta và incident liên quan (sanitized cross-reference nếu được phép); cập nhật trước chuyển hướng/handoff theo docs/research-memory-protocol.md.

## Bàn giao

> Câu lệnh dán được vào chat mới: repo của dự án, nhánh, thư mục này, thứ tự đọc, điều đã biết, việc chưa làm, cách kiểm chứng, hành động tiếp theo.

## Trạng thái điều phối v2.1
- ACTIVE / BACKLOG / PAUSED / BLOCKED / READY / RETIRED / MERGED (tách khỏi G0–G6):
- Priority, lý do chọn/hoãn, chi phí, điều kiện mở lại và bước đầu tiên:
- Owner, slot ACTIVE (nếu có), job còn dở:
- Nếu BACKLOG: ghi đủ các mục dưới dạng ghi chú ban đầu, đánh dấu phần chưa biết UNKNOWN; không đào sâu hoặc chạy test trước khi được promote. Không cần FREEZE cho việc ghi nhận ý tưởng chưa chạy.

> Bàn giao: mở hồ sơ này và portfolio, kiểm tra slot ACTIVE trước khi tiếp tục; thực hiện bước khôi phục đã ghi khi được chọn.
