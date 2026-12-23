# Quy trình học từ lỗi và phòng tái diễn
Nguồn: yêu cầu người dùng ngày 21/12/2026. Mục tiêu: mọi phiên/agent tiếp theo có thể nhận ra, tránh và xử lý nhanh cùng một loại lỗi. Áp dụng xuyên tất cả dự án nghiên cứu được phép.

## 1. Khi nào phải ghi
Ghi **mỗi sự cố thực sự gặp**: lỗi toán/chứng minh, code/shape/dtype, số học, baseline/data leakage, cache, CPU/GPU/OOM, batch, Kaggle queue/commit/quota, API/tool, build, link, thống kê, coordination, timeout hoặc thất bại lặp lại. Ghi ngay cả khi đã sửa nhanh. Kết quả khoa học âm không tự động là bug; ghi rõ phân loại. Một incident có thể chứa nhiều lần xuất hiện cùng nguyên nhân, không mất thông tin số lần hoặc phiên.

## 2. Vòng học bắt buộc
1. CAPTURE: tạo ID, thời điểm, triệu chứng, ảnh hưởng, môi trường và bằng chứng/log đã khử thông tin nhạy cảm. Liên kết project/commit hoặc nguồn được phép.
2. DIAGNOSE: tìm minimal reproduction, phân biệt nguyên nhân thật với giả thuyết, dùng kiểm tra nhỏ nhất. Nếu chưa xác định, để OPEN hoặc SUSPECTED.
3. FIX: chọn cách khắc phục ít rủi ro, ghi diff/câu lệnh và phạm vi; không xóa bằng chứng âm, không gọi thành công nếu chưa kiểm.
4. VERIFY: chạy test tái hiện trước/sau hoặc reference, soát tác động lên kết quả cũ, độ chính xác và thời gian; ghi bằng chứng thực tế. Lỗi chưa sửa hoặc chưa test vẫn OPEN/UNVERIFIED.
5. GENERALIZE: chuyển sự cố riêng thành trigger, điều kiện áp dụng, quy tắc tránh/khắc phục tổng quát, trường hợp ngoại lệ. Thêm regression test, assertion, preflight hoặc automation guard khi khả thi; nếu chưa làm ghi lý do và việc tiếp theo.
6. WRITE BACK: tạo/cập nhật hồ sơ riêng theo [incident template](../templates/INCIDENT_TEMPLATE.md) trong lessons/ của repo **lhaochen118-ship-it/ReGuide**, index tại [lessons/README.md](../lessons/README.md). Nếu lỗi trùng, cập nhật incident cũ, tăng recurrence, nguồn mới và lý do guard chưa chặn. Nếu sinh ra quy tắc mới, cập nhật tài liệu chuyên môn đúng chủ sở hữu. Commit/push nhánh main của ReGuide; không force-push/PR ngoài yêu cầu.
7. REUSE: trước thao tác có liên quan, đọc index/diff và incident tương ứng; không đọc lại bài học đã xác minh không đổi. Ghi các guard đã áp dụng. Sau commit ghi SHA trung tâm vào decision log/handoff của dự án; chỉ đóng sau khi xác minh fix và write-back.

## 3. Nơi lưu và đồng bộ
ReGuide lưu bài học tổng quát; raw logs, dữ liệu và code của nghiên cứu nằm tại repo đề tài. Nếu không ghi được ReGuide main, lưu incident tại project với CENTRAL_SYNC_PENDING, lý do và next action; chỉ đánh dấu đồng bộ sau khi xác minh commit.

## 4. Chống tái diễn
Incident mới → index → quy tắc/preflight/test → kiểm chứng → áp dụng ở các phiên sau. Kiểm xem lỗi lặp lại có do chưa đọc, guard thiếu, điều kiện thay đổi hay giả định sai; cập nhật biện pháp thay vì chỉ ghi thêm log. Ghi thời gian/compute tránh được nếu đo được, không bịa. Tổng hợp bài học ổn định vào [lessons learned](lessons-learned.md); không thay thế hồ sơ có provenance.

## 5. Checkpoint và đồng bộ
Ghi sự cố ngay; sau tối đa 3 bước nghiên cứu có ý nghĩa hoặc ranh giới an toàn sau 30 phút, sau batch và trước gate/handoff, gom delta cùng scientific findings theo [research memory](research-memory-protocol.md). Chỉ incident/bài học tổng quát đã sanitize đi ReGuide (main, khi được phép); findings và raw proof/data ở repo đề tài. Một sự kiện có thể sinh hai hồ sơ liên kết an toàn. Giữ receipt central thật hoặc CENTRAL_SYNC_PENDING, không đợi cuối dự án, không tự nhận đã push.
