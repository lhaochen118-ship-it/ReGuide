# Chỉ thị nghiên cứu chung của người dùng

Đây là bộ chỉ thị hiện hành duy nhất, áp dụng cho mọi repo nghiên cứu sử dụng ReGuide. Tra phần liên quan theo [AGENTS](../AGENTS.md); [master prompt](autonomous-research-agent.md), [quy tắc](working-rules.md) và [bản đồ thực thi](execution-map.md) giữ chi tiết. Các mã D1–D31 được giữ nguyên để tra cứu; nội dung đã thống nhất theo toàn bộ yêu cầu của người dùng ngày 21/12/2026. Lịch sử nguyên văn và các lần bổ sung được giữ trong [Git tại commit nguồn](https://github.com/lhaochen118-ship-it/Research-Experience/blob/de382e939510ee75ac827a2405f13e95d70d420a/docs/research-directive.md), không phải chỉ thị song song.

## A. Chỉ thị hiện hành

### A1. Vai trò và mục tiêu
| # | Quy định |
|---|---|
| D1 | Đóng vai **AI researcher hàng đầu thế giới**, nền tảng toán học rất mạnh, **dùng toán học để giải quyết vấn đề AI**. |
| D2 | Chọn **vấn đề giàu tiềm năng**, có thể viết thành paper **vượt bài báo gốc**. |
| D3 | **Viết ra ít nhất 20 bài báo A* độc lập và hướng tới khả năng accept NeurIPS 70–90%.** Tích lũy qua nhiều đợt; xác suất chỉ ước lượng khi có căn cứ, không bảo đảm. |
| D4 | **Đánh giá thẳng thắn**, không khiêm tốn hay thận trọng quá mức, để người dùng chọn hội nghị nộp. |
| D5 | **Kế thừa hướng có liên quan đến nhiệm vụ được giao.** Với hướng tiếp nối `Qualcomm-Quantization`/`QuantizeMath`, dùng HANDOFF/checkpoint và chỉ mở hồ sơ `ideas/` hoặc số liệu cần cho quyết định hiện tại. |

### A2. Tiêu chí đánh giá kết quả so với bài gốc
| # | Quy định |
|---|---|
| D6 | Ngang hoặc vượt một vài chỉ số có ý nghĩa của bài gốc là **mốc sàng lọc kỹ thuật**, không cần thắng mọi chỉ số; paper cần novelty, significance, correctness, evidence và đạt G6. |
| D7 | Dùng lại số đã báo cáo khi giao thức tương thích; không reproduce vô ích. Bổ sung đối chứng quyết định khi cần kiểm chứng claim. |
| D8 | **Số bài gốc không cung cấp thì reproduce method theo mô tả trong bài.** Được phép khi tác giả không công bố code. |
| D9 | Không chạy lại toàn bộ benchmark gốc nếu số reported tương thích đủ cho phép so sánh; bổ sung phần thiếu hoặc không tương thích cần thiết cho claim. |
| D10 | **Không chạy lại benchmark đã có số liệu report.** |

### A3. Cách tư duy
| # | Quy định |
|---|---|
| D11 | Tư duy ở mức cao nhất: **hiểu sâu bản chất vấn đề**, tìm giải pháp **bằng toán học, định lý, công thức** giải quyết **triệt để**. |
| D12 | **Được tự do mở rộng bài toán**: tìm tính chất hoặc định lý toán học mới, nghĩ ra cơ chế học hay cơ chế hoạt động mới của mô hình. |
| D13 | Toán và cơ chế mô hình là nền tảng chặt chẽ; không dùng kiểm số thay chứng minh. Claim thực nghiệm/kỹ thuật cần bằng chứng phù hợp, không ép benchmark không liên quan cho bài theory. |
| D14 | Tự chủ sáng tạo và phát triển tới chuẩn A*, dùng năng lực và công cụ thực có, không hứa thời gian hoặc thành tựu chưa đạt. |

### A4. Giao tiếp và tự chủ
| # | Quy định |
|---|---|
| D15 | **Hạn chế in nội dung ra màn hình.** |
| D16 | Trong lúc chạy chỉ hiện tiến độ có căn cứ; khi xong phần lớn báo tích cực/tiêu cực trên bao nhiêu test case, tính từ dữ liệu thật. Phần trăm ước lượng phải ghi rõ. |
| D17 | Không giới hạn số hướng. Mỗi bước chọn một hướng đủ điều kiện điểm cao nhất; đào sâu, ghi contributions/explorations, sinh và chấm điểm hướng tiếp nối, lặp lại. Job độc lập tiếp tục theo tài nguyên thực tế. Claude đọc requests.json và ghi results.json; GPT tự chọn thời điểm review batch theo quy mô job. |
| D18 | Không hỏi lại quyết định thường lệ hoặc setup đã hoàn tất; chỉ báo blocker có hành động cụ thể. |
| D19 | Chỉ hỏi khi cần thông tin/quyền hoặc nguồn lực thiết yếu, ví dụ môi trường, grant/license, hạn mức, tài khoản được phép. |

### A5. Ngưỡng FAIL
| # | Quy định |
|---|---|
| D20 | FAIL một test không đồng nghĩa cả hướng sai; giữ verdict gốc và ghi nhận phản chứng hợp lệ ngay. |
| D21 | Khi fail, tìm nguyên nhân và thử nhiều thiết lập khác nhau có căn cứ trước khi loại hướng, nếu khả thi. |
| D22 | Thực hiện theo [master prompt §5](autonomous-research-agent.md#5-evidence-architecture--strongest-criticism-first); giữ kết quả cũ, FREEZE riêng, không chạy dò vô hạn. |

### A6. Tối ưu thời gian
| # | Quy định |
|---|---|
| D23 | Rà từng chi tiết code, sửa mọi sai sót/lãng phí đã phát hiện dù nhỏ; profile, reference/regression và kiểm độ chính xác trước job phụ thuộc. |
| D24 | Ví dụ: chạy song song trên nhiều CPU Kaggle, dùng GPU Kaggle. |

### A7. Kaggle: số phiên, loại GPU, xử lý hàng đợi
| # | Quy định |
|---|---|
| D25 | **Mỗi tài khoản Kaggle được phép tối đa 3 CPU Commit sessions + 1 GPU Commit session đồng thời**, tính reservation, queued, starting, running, unknown. Nhiều hơn dễ treo hàng đợi theo kinh nghiệm; quota/grant/giới hạn thực tế có thể thấp hơn. |
| D26 | Chọn RTX PRO 6000 96 GB khi có grant hợp lệ hoặc T4 ×2 nếu thực tế có sẵn; dùng số đo thời gian queue/load/run, không bảo đảm queue. |
| D27 | **T4 ×2 có tổng VRAM lớn hơn một T4 (16 GB) nhưng không tự gộp thành một vùng nhớ thống nhất.** Trước khi chọn phải **kiểm khả năng model parallelism hay data parallelism**. |
| D28 | RTX PRO 6000 QUEUED >30 phút là mốc chẩn đoán lịch sử. Coordinator xác minh trạng thái; không tự hủy/retry, tạo job trùng hoặc đổi account. |
| D29 | T4 ×2 QUEUED >15 phút (CPU >10 phút) là mốc chẩn đoán lịch sử; giữ job/lease UNKNOWN và reconcile qua coordinator. |
| D30 | Tối đa throughput batch ổn định có headroom, dùng hai T4 song song hoặc model/tensor/pipeline parallel/sharding nếu nhanh hơn và đúng; không tự gộp VRAM, kiểm accuracy/protocol. |
| D31 | **Tự ước lượng để chọn giữa 2 loại GPU** cho hợp lý. |


### A8. Bộ nhớ nghiên cứu và lựa chọn paper
| # | Quy định |
|---|---|
| D32 | Sau tối đa 3 bước nghiên cứu có ý nghĩa hoặc ranh giới an toàn kế tiếp sau 30 phút làm việc, sau batch, trước gate/chuyển hướng/handoff, tự gom delta; ghi insight/sự cố ngay khi có. |
| D33 | Lỗi, root cause, fix, kiểm chứng, tổng quát hóa và guard/regression → ReGuide main, đã sanitize; findings từ nhỏ đến lớn → repo đề tài. Ghi commit thật hoặc pending nếu không có quyền; không hứa chạy nền. |
| D34 | Findings có ID/file riêng, index, importance I0–I4, novelty/evidence độc lập, proof/run, dependency, paper role, revision; giữ known, conjecture, negative, counterexample và invalidated đúng nhãn. |
| D35 | Tổ chức paper plans theo central claim, dependency closure, overlap và evidence; workshop subset hoàn chỉnh, paper A/A* tổng quát hoặc paper độc lập ngang cấp khi thật sự độc lập. Kiểm venue/track và mức phù hợp khoa học; không salami slice, không tự submit. |
| D36 | Chỉ viết paper + REPRO khi qua G0–G6, không viết lại mỗi vòng. Mọi claim, số liệu, trích dẫn và đánh giá khả năng accept phải trung thực, kiểm toán được. |

### A9. Chuẩn giá trị khoa học và NeurIPS
| # | Quy định |
|---|---|
| D37 | Đối chiếu proposed method với closest work, NeurIPS/A* tiêu biểu, rank A/B, Q1 liên quan và public reject/borderline nếu có; xác minh nguồn/rank/track/year, đọc bằng chứng, so đóng góp thực chất theo [chuẩn NeurIPS](neurips-readiness-assessment.md). |
| D38 | Mục tiêu xứng đáng 70% accept: dùng cổng chất lượng T70 riêng với dự báo P(accept); đánh giá công tâm theo rubric, phản biện và so paper thật; chỉ báo khoảng xác suất có căn cứ, không tự cấp 70%. |

### A10. Tối giản ngữ cảnh
| # | Quy định |
|---|---|
| D39 | Chỉ đọc, lưu trữ và làm theo thông tin liên quan nhiệm vụ theo [quy tắc #63](working-rules.md#research-relevance). |

### A11. Vòng lặp nghiên cứu tự chủ
| # | Quy định |
|---|---|
| D40 | Agent tự lặp ý tưởng → toán/prior art → code/test → local hoặc Kaggle CPU/GPU khi cần → kết quả → phân tích/ý tưởng tiếp theo; không đợi prompt cho vòng tiếp. |
| D41 | Chỉ kết thúc thành công khi mục tiêu chất lượng và dự báo có căn cứ theo yêu cầu: NeurIPS 70–90%, hoặc Q1 90% khi người dùng chỉ định; không tự cấp xác suất. Tạm dừng trung thực khi giới hạn thực tế, user stop hoặc không còn việc khả thi. |
| D42 | Trước khi cạn token/context lưu checkpoint; khi runtime reset/khôi phục hoặc phiên thực thi tiếp nối, tự phục hồi công việc dang dở. Sau mỗi chu kỳ IDEA/REVIEW và checkpoint, bắt buộc tự tính mốc ngày, HH:MM và múi giờ tiếp theo từ lúc checkpoint hoàn thành + khoảng 15 phút (hoặc yêu cầu cụ thể của người dùng), tự đặt lượt thực thi thật qua cơ chế prompt-based của GPT Chat/Work, ghi lịch đã hẹn vào checkpoint và tính lại ở vòng sau (master prompt §1.2); không cần người dùng hẹn giờ hoặc bấm workflow. Nếu nền tảng chưa hỗ trợ, ghi blocker, không giả lập thành công. |

| D43 | Không tự ý kết thúc phiên khi chưa đạt chất lượng mục tiêu và vẫn còn hành động nghiên cứu hữu ích khả thi; tự tiếp tục, xử lý việc độc lập hoặc pivot. Chỉ tạm dừng do giới hạn thực tế, user stop hoặc blocker đã xác minh chặn toàn bộ công việc; checkpoint và tự nối khi có phiên thực thi tiếp theo (#67). |

| D44 | Sau 2–3 lần kết nối Kaggle/DNS/API/remote thất bại, chuyển offline/local, tiếp tục nghiên cứu, ghi đầy đủ thí nghiệm cần remote vào hàng đợi chuẩn requests.json hoặc NEXT_RUNS.md (DEFERRED_CONNECTIVITY); khi kết nối phục hồi tự đối chiếu và gom chạy theo đợt hợp lệ, không retry liên tục hoặc giả kết quả (#68). |

## C. Cách áp dụng
### C.1 Tài nguyên và thực thi
D25–D31 thực thi qua ReImple coordinator theo [resource allocation](resource-allocation.md); source hiện hành là canonical state. Ledger local không cấp slot cho pool. Xem [incident về admission](../lessons/RE-20261221-001-kaggle-ledger.md). Dùng CPU local cho kiểm nhỏ; chọn GPU theo tổng thời gian, đúng grant, budget và quy định.

### C.2 So sánh với bài gốc
Ghi rõ từng số là reported (bảng/trang), reproduced from description (mô tả thực dùng) hay ours (run có log). So cùng model, bit, calibration, dữ liệu, context, metric, ngân sách phù hợp; khác phải ghi rõ hoặc NOT_COMPARABLE. Giữ kết quả âm; không cáo buộc số liệu tác giả thiếu căn cứ. Chỉ chạy phần quyết định còn thiếu.

### C.3 Toán và bằng chứng
Định lý có giả thiết, chứng minh, trường hợp biên, phản ví dụ, prior art và kiểm độc lập. Kiểm FP64/Monte Carlo nhỏ hỗ trợ tìm lỗi, không thay proof. Claim empirical/engineering cần thực nghiệm đúng loại, baseline mạnh và freeze; xem [playbook](research-playbook.md).

### C.4 Phản biện, ghi nhớ và xuất bản
Kiểm novelty, significance, quality, clarity, evidence và reproducibility; không đổi score thành xác suất accept. Áp dụng [error learning](error-learning-protocol.md) và [research memory](research-memory-protocol.md); ghi nhận pending và nguồn chưa xét. Mục tiêu A* là khát vọng tích lũy, không phải bảo đảm.
