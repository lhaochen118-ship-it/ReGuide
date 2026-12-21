# Sổ lỗi dùng chung · Research-Experience
Đọc đầu mỗi phiên và trước khi chạy tác vụ có rủi ro. Theo [quy trình](../docs/error-learning-protocol.md), mỗi loại sự cố có file riêng; cập nhật recurrence nếu gặp lại. Mẫu: [INCIDENT_TEMPLATE](../templates/INCIDENT_TEMPLATE.md). Bài học lịch sử: [lessons-learned](../docs/lessons-learned.md).

| ID | Phân loại / trigger | Trạng thái | Guard / hành động |
|---|---|---|---|
| [RE-20261221-001](RE-20261221-001-kaggle-ledger.md) | Kaggle ledger / queue admission | OPEN — phát hiện qua rà code | Kiểm provider + slot trước push; không coi ledger cũ là khóa nguyên tử |
