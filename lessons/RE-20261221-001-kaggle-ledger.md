# RE-20261221-001 · Kaggle queue admission có thể vượt slot
- Phát hiện: 21/12/2026, kiểm toán tĩnh Research-Experience, base commit 9642aaffcbb10ac147ba611159d5055b6be3779e.
- Trạng thái: OPEN (phát hiện qua code; chưa tái hiện trên Kaggle). Recurrence: 1 lần phát hiện, không phải 1 lỗi chạy GPU đo được.
- Triệu chứng tiềm năng: commit được push khi CPU/GPU đã đầy, hoặc hai coordinator cùng chọn một slot; ledger bỏ qua QUEUED.
- Bằng chứng/nguồn: [ledger.py](../tools/kaggle/ledger.py) dùng pick đọc sổ, add không kiểm capacity và không khóa file; [queue_guard.sh](../tools/kaggle/queue_guard.sh) add sau khi kernel rời hàng đợi. Đây là nhận định về base commit; không giả định mọi delay do lỗi này.
- Nguyên nhân: admission và accounting tách rời, không giữ slot trước push, không đối chiếu trạng thái server; file cục bộ không phải ledger chung giữa container.
- Khắc phục tức thời: coordinator duy nhất/ledger chia sẻ, kiểm tất cả commit không terminal, giữ slot trước push, không chạy nếu không xác minh được. Chỉ giải phóng khi terminal xác nhận. Quy định tại [resource allocation](../docs/resource-allocation.md) và [master prompt](../docs/autonomous-research-agent.md).
- Tổng quát hóa: mọi quota scheduler phải kiểm và giữ chỗ atomically trước hành động; không suy trạng thái remote từ một file stale; failure/timeout không chứng minh job chưa chạy. Áp dụng cho API jobs, GPU, distributed workers.
- Cập nhật 22/12/2026: `ledger.py add` giữ chỗ trước push, có khóa file và kiểm giới hạn (test 8 tiến trình tranh 3 slot trong `tests/test_tools.py`). Vẫn OPEN phần đối chiếu server và nhiều container; pool dùng ReImple.
- Kiểm chứng cần làm: mock 4 CPU / 2 GPU, hai process tranh slot, queued/unknown, push failure, terminal release, retry; kiểm provider khi được phép. Chưa có thử nghiệm Kaggle thật trong nhiệm vụ này.
