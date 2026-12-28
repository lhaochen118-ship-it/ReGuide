# Quy tắc làm việc (kế thừa từ QuantizeMath, áp dụng cho mọi dự án dùng repo này)

Bộ quy tắc hiện hành, tổng hợp yêu cầu người dùng và kinh nghiệm thực tế từ QuantizeMath cùng các dự án sau. Các số quy tắc được giữ ổn định để tham chiếu. Tra mục liên quan theo [AGENTS](../AGENTS.md); giữ số quy tắc để liên kết cũ tiếp tục dùng được. Nguồn hiện hành là main; lịch sử thay đổi nằm trong Git.

Ký hiệu nguồn dùng trong toàn bộ `docs/`:

| Ký hiệu | Nhánh trong `lhaochen118-ship-it/QuantizeMath` | Nội dung |
|---|---|---|
| `[QM-G]` | `claude/gptq-calibration-minimax-free-probability` | Lý thuyết calibration GPTQ, pipeline Kaggle GPU (OLMoE, Qwen2.5‑7B) |
| `[QM-R]` | `research/minimax-rotation-feedback` | Kế thừa `[QM-G]` + minimax rotation, sổ tay `ideas/`, kernel Triton trên T4 |
| `[QM-C]` | `research/cassq-v1` | CASS-Q (chứng chỉ sai số cho cache trạng thái Mamba2), 1184 test, Kaggle CPU song song |
| `[QM-S]` | `claude/sweet-curie-uy9l4o` | Tài liệu giới hạn của phép quay (quy ước nhãn trung thực) |

Nguồn chính của file này: `[QM-R] docs/RULES.md` (bản 18/12/2026, quy tắc 1–27), `[QM-C] docs/RULES.md` (bản 17/12/2026, quy tắc 21–23 khác chữ), `[QM-R] AGENTS.md`.

---

## A. Giao tiếp với người dùng

1. **Hạn chế in ra màn hình.** Không dán log dài, bảng thô, không thuật lại từng bước. (`RULES.md` #1)
2. **Trong lúc chạy chỉ hiện tiến độ ngắn gọn.** Lấy trạng thái từ status/receipt; tỷ lệ milestone = số đầu việc đã xác minh / tổng đầu việc đã định, ghi mẫu số và thay đổi phạm vi. Ước lượng thời gian phải ghi rõ là ước lượng, không bịa tiến độ.
3. **Khi đã xong phần lớn: báo ngắn, nói rõ tích cực hay tiêu cực và trên bao nhiêu test case**, ví dụ "phương pháp X thắng 9/12 cấu hình". Tổng số phải được **tính bằng máy trước khi viết** (xem #17). (#3)
4. Trả lời bằng tiếng Việt, ngắn gọn. (#4)

## B. Tự chủ

5. **Không dừng hỏi về hướng đi thường lệ.** Tự chọn một hướng đủ điều kiện có điểm cao nhất cho bước tiếp theo từ danh sách chung; ghi đóng góp, khám phá và các hướng tiếp nối, không giới hạn số hướng (xem #49–51).
6. **Kết quả đã có trong repo/báo cáo thì không chạy lại.** Chỉ chạy cái chưa có. (#6, #21, #22)
7. **Chỉ hỏi người dùng khi cần thông tin/quyền hoặc nguồn lực thiết yếu:** vướng môi trường, quota/grant/license, cần tài khoản Kaggle được phép hoặc blocker không tự giải quyết.
8. **Báo blocker có hành động cụ thể; không lặp cảnh báo hoặc yêu cầu setup đã hoàn tất.** (#8)

## C. Thực thi và lưu kết quả

9. **Job QUEUED/UNKNOWN:** đọc trạng thái qua coordinator; timeout không chứng minh job chưa chạy. Giữ reservation/lease cho tới khi xác minh terminal; không tự hủy, đẩy lại hoặc đổi account. Quy trình tại [resource allocation](resource-allocation.md) (§0, §10).
10. **Kiểm trước commit theo phần vừa đổi.** Kiểm link/claim hoặc test phù hợp; credential của pool do coordinator giữ. Các công cụ audit được giữ tại `tools/audit/` để dùng khi tác vụ cần. (#10)

11. **Mọi kết quả, kể cả âm, đưa lên repo kèm dữ liệu gốc. Dự đoán viết TRƯỚC khi có kết quả. Số trong tài liệu đối chiếu tự động với file kết quả.** (#11)
12. ReGuide dùng nhánh `main` làm nguồn hiện hành duy nhất; repo đề tài làm trên nhánh được giao. Không tạo PR khi chưa được yêu cầu, không force-push; giữ lịch sử và không ghi đè thay đổi của phiên khác.

## D. Đánh giá kết quả (thêm 16/12/2026)

13. **Thang 4 mức cho test/giả thuyết:** PASS · PARTIAL · NOT YET · FAIL theo tiêu chí frozen và bằng chứng. Đánh giá cả hướng theo [master prompt §7](autonomous-research-agent.md#7-stage-gates-do-not-promote-on-ambition); không nhầm FAIL một test với Failed một hướng. (#13)
14. **Khi fail, chưa loại cả hướng:** tìm nguyên nhân và thử nhiều thiết lập khác nhau có căn cứ, nếu khả thi. Claim bị phản chứng hợp lệ phải ghi nhận ngay.
15. **Thực nghiệm thay thế:** theo [master prompt §5](autonomous-research-agent.md#5-evidence-architecture--strongest-criticism-first), giữ verdict gốc, FREEZE riêng, tránh thử dò vô hạn.
16. **Khi ghi kết quả:** đối chiếu artifact/log cần dùng từ source cursor gần nhất; chỉ mở transcript liên quan. Giữ cả kết quả thuận/nghịch, giả thuyết, suy luận và bước tiếp theo. (#16)
17. **Phân biệt FAIL kỹ thuật với FAIL khoa học.** Lỗi triển khai phải sửa trước khi đánh giá hướng nghiên cứu. Giữ nguyên kết quả và tiêu chí gốc; biến thể báo dưới nhãn riêng. Không lựa điểm tốt nhất hậu nghiệm rồi thay endpoint gốc. (#22, #23; `Research_Execution_Specification.md` "Giao thức quyết định")

## E. Kiểm chứng và tái lập (thêm 16/12/2026, rút từ 26 lỗi ở audit D8–D9 của CASS-Q)

18. **Mọi con số ghi vào tài liệu phải tính lại được bằng máy từ dữ liệu thô.** Khai báo và kiểm claim số liệu thực nghiệm vừa thêm/sửa trước commit (mẫu: `tools/audit/verify_claims_template.py`). Tổng số checks/test case **tính xong rồi mới viết, không ước**. (#17)
19. **Mỗi file kết quả giữ lệnh chính xác** đã sinh ra nó + phiên bản môi trường + nguồn dữ liệu và checksum + seed. Khi dùng cờ CLI để thu hẹp thí nghiệm (`--layers`, `--quants`…), **kiểm output có ghi lại cờ đó** — `[QM-C]` từng có `cmd_cert` âm thầm bỏ qua `--layers`. (#18)
20. **Mỗi kết quả "mới" phải đối chiếu prior art trước khi gọi là đóng góp**, tìm cả bài cùng *hiện tượng*, không chỉ cùng phương pháp. Nhãn: mới / đã có (trích dẫn) / chưa kiểm. (#19)
21. **Rà soát theo phạm vi đã giao:** đối chiếu delta artifact, commit/run IDs và kết quả chưa đồng bộ với checkpoint. Trích xuất transcript/log liên quan khi cần; ghi phần chưa kiểm. (#20)

## F. Tối ưu thời gian (thêm 17/12/2026)

22. **Tra báo cáo và dữ liệu thô trước khi lập job.** Cấu hình đã có số hợp lệ thì dùng lại. Áp dụng cả *bên trong* một benchmark: chỉ chạy phần còn thiếu (cửa sổ, layer, cấu hình) rồi gộp. Khi buộc phải dựng lại đầu vào chung cho phương pháp mới, chỉ chấm phương pháp mới. Tách kiểm toán số liệu khỏi huấn luyện/đánh giá lại mô hình. (#21, #22)
23. **Trước mỗi lượt chạy, rà code tìm lỗi và chỗ chưa tối ưu, dù nhỏ nhất:** tính toán thừa, nhận diện cấu hình sai (ví dụ nhận SR theo hậu tố tên), khe hở về tính chặt, lỗi fail-closed làm chết cả lệnh, ép kiểu bão hoà (FP8). Ghi mọi phát hiện vào decision log kèm cách sửa và ảnh hưởng tới kết quả cũ. (`[QM-C] RULES.md` #23)
24. **Mỗi bước chọn cách nhanh nhất không giảm độ chính xác:** cache có fingerprint, dùng chung activation, chia việc độc lập giữa CPU/GPU/tài khoản, kiểm soát số luồng BLAS. Chỉ dùng Kaggle khi giảm thời gian thực sau khi tính cả xếp hàng và tải dữ liệu. Tuân thủ hạn mức nền tảng. **Không hạ precision của phép kiểm chuẩn để đổi lấy tốc độ.** (#24)

## G. Lưu ý tưởng để đổi phiên (thêm 18/12/2026)

25. **Mỗi ý tưởng có một thư mục riêng dưới `ideas/`**, kể cả biến thể độc lập, kết quả âm và ý tưởng chưa chạy. Tạo ngay khi mở ý tưởng theo `templates/IDEA_TEMPLATE.md`, nối vào `ideas/README.md` và hồ sơ cha. Viết tiếng Việt đủ trực giác, công thức, lập luận, đối chứng, mã, bằng chứng thuận và nghịch, điều kiện quyết định và đoạn **Bàn giao** để chat khác tiếp quản. (#25; `[QM-R] AGENTS.md`)
26. **Trước khi chạy, lưu kế hoạch và dự đoán vào `FREEZE.md`** của ý tưởng (`templates/FREEZE_TEMPLATE.md`). Giữ các kế hoạch lịch sử tại đường dẫn gốc, không sửa để "làm lại lịch sử". Chạy `python tools/ideas_check.py` khi sửa idea/FREEZE/index hoặc liên kết phụ thuộc. **Bàn giao trên GitHub, không nén ZIP.** (#26)
27. **Chỉ viết paper và hướng dẫn tái lập MỘT lần ở cuối**, khi đã hoàn tất cả một hướng. Trong quá trình phát triển không soạn mới hay sửa dần hai loại tài liệu này. Vẫn giữ hồ sơ ý tưởng, chứng minh, dự đoán trước thí nghiệm, code, dữ liệu gốc, metadata và kiểm toán tự động. (#27) — Lý do: ở `[QM-R]` paper draft và REPRO bị cập nhật mỗi vòng (V5→V15), tốn công và dễ lệch số.

## H. Trung thực khoa học (từ prompt gốc và `[QM-C] package_v2/AGENT_IMPLEMENTATION_PROMPT.md`)

28. **Không bao giờ hứa "90 % accept".** Ước lượng xác suất phải là phán đoán có lý do, kèm điều kiện để tăng xác suất. Không biến số cổng đạt được thành xác suất accept. (`[QM-G] docs/RESEARCH.md` VIII.3; `Research_Execution_Specification.md` §7)
29. **Không bịa trích dẫn.** Bài chỉ đọc abstract ghi rõ "chưa đọc toàn văn". (`[QM-G] HANDOFF.md` §11)
30. Không dùng sai số thực nghiệm lớn nhất thay cho chứng chỉ tất định; không tuyên bố tăng tốc GPU nếu chưa xác nhận lệnh low-bit thật và baseline cùng điều kiện; không tuyên bố bằng nhau bit-wise từ một cận chuẩn. Giữ mọi phản ví dụ và lượt chạy hỏng. (`AGENT_IMPLEMENTATION_PROMPT.md`)

## I. Mục tiêu, so sánh và sử dụng tài nguyên


31. **Vai trò và mục tiêu:** nghiên cứu AI ở chuẩn chuyên gia cao nhất, math-first; viết ra ít nhất 20 bài báo A* độc lập, hướng tới khả năng accept NeurIPS 70–90% khi có căn cứ. Đánh giá thẳng thắn, không bảo đảm (#52).
32. **Kế thừa hướng cũ:** theo D5, khôi phục checkpoint/source cursor của nhiệm vụ đang làm và mở các hồ sơ liên quan đến quyết định tiếp theo.
33. **So sánh với bài gốc:** ngang/vượt một vài chỉ số có ý nghĩa là mốc sàng lọc kỹ thuật, không đủ thành paper. Dùng số reported tương thích, reproduce theo mô tả nếu thiếu số hoặc cần đối chứng quyết định; chỉ chạy phần còn thiếu. Ghi reported / reproduced from description / ours và giao thức; chỉ G6 mới submission-ready.
34. **Toán là nền tảng:** hiểu cơ chế, tìm định lý/tính chất/thuật toán mới, suy luận chặt chẽ, mở rộng bài toán. Kiểm số không thay proof; claim thực nghiệm/kỹ thuật cần evidence phù hợp, không ép benchmark không liên quan.
35. **Giao tiếp và tự chủ:** báo ngắn gọn tiến độ có căn cứ, số test case tính bằng máy; lưu ý tưởng mới vào backlog, chỉ chạy các hướng ACTIVE; không hỏi thường lệ và chỉ báo blocker có hành động cụ thể (#1–8, #49–51).
36. **Không loại cả hướng quá sớm:** áp dụng #13–17 và đánh giá hướng ở master prompt §7; giữ nguyên verdict frozen kể cả khi thử biến thể hợp lý. (D20–D22)
37. **Tối ưu thời gian ở mọi bước** mà không giảm độ chính xác; **không sót chỗ nào chưa tối ưu hoặc lỗi, dù nhỏ nhất**. Chạy song song nhiều CPU Kaggle, dùng GPU Kaggle. (D23–D24; nhắc lại #23–#24)
38. **Số Commit sessions Kaggle:** tối đa 3 CPU + 1 GPU mỗi tài khoản được phép, tính slot giữ/queued/starting/running/unknown; nhiều hơn dễ treo theo kinh nghiệm. Coordinator kiểm quota, trạng thái thật và reservation trước submit (#53).
39. **Chọn GPU:** RTX PRO 6000 96 GB theo grant hoặc T4 ×2 nếu có sẵn. Ước lượng queue + load + run; pilot batch throughput và accuracy; hai T4 không tự gộp VRAM, chọn data/model/tensor/pipeline parallel/sharding phù hợp. Xem [resource allocation](resource-allocation.md) §3–4, #54.
40. **Xử lý hàng đợi:** theo #9 và coordinator receipt. Các ngưỡng RTX 30 phút, T4 ×2 15 phút, CPU 10 phút là mốc chẩn đoán lịch sử, không cấp quyền tự hủy/retry hoặc chuyển account.


## J. Chất lượng nghiên cứu và phản biện
Chi tiết: [master prompt](autonomous-research-agent.md).
41. Duy trì portfolio ≥20 công trình độc lập là mục tiêu, không chia nhỏ cùng đóng góp. Candidate/draft không phải paper-ready.
42. Mỗi ý tưởng: formalize từ nguyên lý, khảo sát phương án cạnh tranh, tìm phản ví dụ, kiểm chứng độc lập, phân biệt proof/conjecture/test số.
43. Novelty phải qua ma trận prior art và kiểm tương đương toán; ghi mức truy cập nguồn, không bịa citation.
44. #33 chỉ là ngưỡng sàng lọc kỹ thuật, không đủ thành bài A*. Baseline reported dùng lại khi tương thích; claim nào cần proof/experiment nào thì thực hiện đúng loại bằng chứng đó.
45. Tách gate G0–G6 khỏi verdict PASS/PARTIAL/NOT YET/FAIL từng test. Giữ fail hợp lệ; biến thể mới có freeze riêng; không promote khi lỗi chí tử hay thiếu bằng chứng chính.
46. Phản biện theo Quality/Clarity/Significance/Originality và dạng đóng góp; đánh giá độc lập nếu có thật, nếu không thì ghi same-model simulation. Mục tiêu 70–90% không phải probability mặc định. Không hứa accept, không đổi score thành xác suất.
47. Tối ưu information gain, critical path và chi phí; sử dụng tài nguyên theo admission và giới hạn thực tế của coordinator. Không bịa khả năng, lượt chạy, tiến độ hoặc làm việc nền.
48. Kiểm nội dung khoa học, bằng chứng và nguồn của bản thảo; chỉ tra yêu cầu chuẩn bị bản thảo trực tiếp cần cho tác vụ đã giao theo [#63](#research-relevance). Người thực hiện xác minh nội dung và quyết định nộp; không tự nộp hay thao túng peer review.

## K. Tập trung và quản lý backlog
Chi tiết: [master prompt](autonomous-research-agent.md) §2.1.
49. **Không giới hạn số hướng nghiên cứu.** Mỗi bước của mô hình sinh ý tưởng tập trung một hướng đủ điều kiện có điểm cao nhất trong portfolio; các job của hướng khác vẫn có thể chạy độc lập theo tài nguyên thực tế. ACTIVE là trạng thái mô tả, không phải slot.
50. **Không bỏ sót ý tưởng tiềm năng:** sau mỗi bước có ý nghĩa, ghi contributions/explorations; phát triển ứng viên tiếp nối (cải tiến, mở rộng, dataset/setup mới hoặc nhánh mới), gộp trùng, chấm điểm và lưu ngay theo [master prompt §2.1](autonomous-research-agent.md#21-ranked-opportunity-loop). Một portfolio chuẩn; không tạo hàng đợi cạnh tranh.
51. Chọn hướng có điểm cao nhất đủ điều kiện ngay khi cần bước tiếp theo; không chờ giải phóng slot. Đối chiếu ownership, job thật, dependency và scope trước dispatch; không hủy job hoặc mở trùng chỉ vì đổi trọng tâm.

## L. Mục tiêu, tối ưu tài nguyên và học từ lỗi
52. **Mục tiêu toàn repo: viết ra ít nhất 20 bài báo A* và hướng tới khả năng accept NeurIPS 70–90%.** Tích lũy qua các bước khám phá có bằng chứng; không đổi điểm tự chấm thành xác suất, không bảo đảm accept.
53. **Mỗi tài khoản Kaggle: tối đa 3 CPU Commit sessions + 1 GPU Commit session tại một thời điểm.** Dùng nhiều hơn dễ treo hàng đợi theo kinh nghiệm. Tính cả slot đã giữ, QUEUED, STARTING, RUNNING hoặc chưa xác minh terminal; coordinator kiểm quota, identity, lịch hạn chế, grant và trạng thái thật trước submit; không vượt trần hoặc lách giới hạn.
54. **Không bỏ qua bất kỳ lỗi hay chỗ code chưa tối ưu đã phát hiện, dù nhỏ nhất.** Rà từng đường chạy; sửa, profile, kiểm chứng với reference/regression, giữ đúng giao thức và độ chính xác; tối đa throughput batch, dùng cả hai T4 song song hoặc model/tensor/pipeline parallel/sharding khi nhanh hơn và hợp lệ; không giả định VRAM hợp nhất. Chưa xác minh thì ghi rõ và chặn job/claim bị ảnh hưởng. Xem [engineering](optimization-and-quantization-engineering.md).
55. **Mỗi lỗi phải trở thành bài học dùng chung:** ghi triệu chứng, nguyên nhân hoặc giả thuyết, sửa, kiểm chứng, quy tắc tổng quát hóa và regression/preflight; commit vào ReGuide ngay khi khả thi và dẫn commit trong handoff. Nếu chưa có quyền thì lưu CENTRAL_SYNC_PENDING, đồng bộ ở phiên được phép tiếp theo. Tra [incident index](../lessons/README.md) khi xử lý thao tác/lỗi liên quan; dùng [error-learning protocol](error-learning-protocol.md).

## M. Bộ nhớ khoa học và chọn đóng góp
Nguồn: yêu cầu người dùng tự động gom lỗi và contributions/findings từ nhỏ tới lớn sau vài bước, sắp xếp để lựa chọn paper. Chi tiết tại [research memory protocol](research-memory-protocol.md).
56. **Checkpoint tự động trong phiên đang làm:** ghi ngay tri thức có ý nghĩa; sau tối đa 3 bước nghiên cứu có ý nghĩa hoặc điểm an toàn sau 30 phút làm việc, sau batch, trước gate/chuyển hướng/bàn giao, rà delta artifact, log, proof và decision từ cursor trước. Ghi coverage, giới hạn, ID và commit thật; không chờ nhắc, không hứa chạy nền.
57. **Hai đích lưu trữ:** lỗi, nguyên nhân, fix, kiểm chứng, tổng quát hóa và guard → ReGuide; mọi scientific finding nhỏ/lớn, known/conjecture/negative/counterexample/theorem/mechanism/algorithm → repo đề tài. Không công khai phát hiện riêng ở kho chung; nếu bị chặn, ghi CENTRAL_SYNC_PENDING hoặc PROJECT_SYNC_PENDING. Không mất dữ liệu hay nhân bản claim.
58. **Sổ đóng góp chuẩn:** mỗi finding có ID/file riêng, index xếp theo I0–I4, novelty và evidence độc lập, proof/run/nguồn, dependency, giới hạn, paper role, revision và bước xác minh. Hợp nhất trùng, giữ kết quả bị bác bỏ và cập nhật dependents; không nhận conjecture/known là mới hoặc tính điểm thành xác suất accept.
59. **Bản đồ paper candidate:** nhóm F-ID theo central claim, dependency closure, core/support/appendix, novelty/evidence và overlap. Đề xuất subset hoàn chỉnh cho workshop phù hợp, tập kết quả tổng quát cho A/A* hoặc nhiều bài độc lập khi thật sự có đóng góp riêng. Kiểm rank/track và mức phù hợp khoa học; không salami-slice, không trùng submission, giữ #27 và G0–G6. Mục tiêu vẫn ≥20 paper A* hướng NeurIPS 70–90%, không bảo đảm.

## N. Đối chiếu đóng góp khoa học và chuẩn NeurIPS
60. **Đánh giá giá trị khoa học bằng paper thật:** mỗi proposed method có panel closest work, NeurIPS/A* tiêu biểu, A/B/Q1 liên quan, bài nền tảng và public reject/borderline nếu có. Xác minh rank/track/year/decision, đọc phần cần thiết, đối chiếu theorem/assumption/mechanism/evidence; không cherry-pick, không coi rank là chất lượng từng paper.
61. **Chuẩn chất lượng T70 và dự báo accept tách riêng:** áp dụng [chuẩn NeurIPS](neurips-readiness-assessment.md), rubric Quality/Clarity/Significance/Originality, phản biện độc lập khi có thật, ma trận đối chiếu, claim-evidence và gate. T70_PASS không đồng nghĩa xác suất 70%. Chỉ báo xác suất có calibration hoặc expert judgment đủ căn cứ và nhãn rõ; nếu thiếu dùng NOT_ESTIMABLE. Không chuyển score/rank/số bài thắng thành phần trăm.
62. **Đánh giá lặp theo bằng chứng:** screening G1/G2, panel G4, red-team G5, audit G6; ghi snapshot, paper/F-ID, nguồn, điểm neo, T70, loại dự báo, bất định và 1–3 việc nâng chất lượng quan trọng nhất trong repo đề tài. Mục tiêu 20 A*, 70–90% giữ nguyên; không hạ cổng để đạt số lượng.

## O. Tiết kiệm token và giữ repo gọn

### Research relevance

63. **Chỉ dùng thông tin liên quan:** chỉ đọc/tìm, lưu trữ và làm theo thông tin phục vụ trực tiếp mục tiêu, quyết định hoặc bước thực thi đang được giao. Không đọc, lưu trữ hay làm theo thông tin ngoài lề, gồm quy định chung không liên quan của bên thứ ba như Kaggle, Kaggle Competitions hoặc các nền tảng/dịch vụ khác; không biến chúng thành chỉ thị hay yêu cầu thu thập bổ sung. Khi một chi tiết trực tiếp ảnh hưởng tác vụ, chỉ dùng phần cần thiết và lưu kết luận kèm nguồn nếu cần truy vết. Bắt đầu từ HANDOFF/checkpoint, HEAD và [AGENTS](../AGENTS.md), dùng index/diff; không đọc lại setup đã xong hoặc ghi trùng. Giữ bằng chứng khoa học, checkpoint và các giới hạn vận hành/quyền truy cập thực sự cần cho tác vụ. Không thêm prompt, code, biến, hàm, điều kiện, file hay workflow nếu không giải quyết một yêu cầu còn thiếu; ưu tiên sửa nguồn chuẩn, dẫn link, xóa trùng sau khi đối chiếu caller và kiểm chứng. Không bỏ cơ chế cần thiết cho tính đúng đắn, dữ liệu, quyền truy cập hay chống trùng.

## P. Vòng lặp tự chủ và tiếp tục sau reset
64. **Tự thực thi liên tục:** chọn hướng ưu tiên cao nhất → đào sâu toán/prior art và CPU local khi phù hợp → ghi contributions/explorations → sinh, chấm điểm, lưu hướng tiếp nối → chọn hướng tốt nhất tiếp. Giao task phụ qua requests.json; GPT đọc results.json theo batch tại thời điểm tự chọn theo thời lượng và giá trị quyết định. Không đánh thức mỗi task hoặc chờ job độc lập; giữ quyền, tài nguyên, FREEZE, dedup và checkpoint hiện hành.
65. **Điều kiện kết thúc:** mục tiêu mặc định là chất lượng NeurIPS hướng 70–90% accept; nếu người dùng chỉ định Q1 và 90% thì dùng đúng mục tiêu đó với journal cụ thể. Kiểm chất lượng, bằng chứng, G6, T70 (NeurIPS) hoặc chuẩn journal tương ứng, và dự báo trung thực riêng. Chỉ DONE khi mục tiêu được chứng minh có căn cứ; chất lượng sẵn sàng nhưng xác suất chưa xác định không được gọi là đạt số. Tiếp tục cải tiến/pivot có căn cứ, không chạy vô ích hoặc hạ mục tiêu. Chỉ tạm dừng vì giới hạn thực tế, user stop hoặc blocker/no feasible action; ghi lý do và việc còn thiếu.
66. **Phục hồi sau hết token/reset:** checkpoint trước khi cạn context/budget, lưu goal, active IDs, commit, cursor, actual job IDs/status/hash, kết quả, next action chính xác, blocker và pending sync. Khi runtime khôi phục hoặc có phiên thực thi tiếp nối, tự đọc checkpoint, đối chiếu job/artifact và chạy tiếp từ bước dang dở, không chạy lại kết quả hợp lệ hay hỏi xác nhận thường lệ. Bắt buộc theo master prompt §1.2: sau mỗi chu kỳ IDEA/REVIEW thực chất và checkpoint, mô hình được giao tự tính ngày, giờ HH:MM và múi giờ cụ thể từ thời điểm checkpoint hoàn thành + khoảng 15 phút (hoặc khoảng thời gian người dùng yêu cầu cho phạm vi đó), tự đặt một lần kích hoạt thật bằng cơ chế prompt-based được runtime hỗ trợ và ghi mốc đã hẹn vào checkpoint/báo cáo; tự tính lại sau mỗi vòng, không dùng mốc cũ; không bấm workflow thủ công, không lịch trùng, không giả lập chạy nền. Nếu runtime chưa hỗ trợ, ghi blocker và chưa nghiệm thu tự động hóa.

67. **Không tự ý dừng nghiên cứu khi còn khả năng thực thi và chưa đạt chất lượng yêu cầu.** Khi mục tiêu chưa đạt, phải tự chọn và thực hiện ngay bước nghiên cứu hữu ích tiếp theo, không kết thúc chỉ vì đã hoàn thành một batch, có kết quả khả quan, đạt mốc trung gian, gửi báo cáo, lập kế hoạch hoặc cần thử hướng khác. Nếu một hướng bế tắc, chuyển sang phép chứng minh, kiểm chứng, phân tích kết quả, tối ưu, prior art hoặc hướng BACKLOG khả thi trong phạm vi được giao; không coi một job đang chờ là lý do dừng toàn bộ. Trước khi kết thúc phiên, kiểm tra còn công việc khả thi hay không; nếu còn, thực hiện tiếp. Chỉ tạm dừng khi thực sự cạn ngữ cảnh/giới hạn thực thi, người dùng yêu cầu dừng, hết nguồn lực được phép hoặc mọi hành động hữu ích trong phạm vi đều bị chặn. Ghi bằng chứng blocker, phương án đã xét và bước khôi phục; không bịa lý do dừng, không chạy lặp vô ích, không hạ chuẩn chất lượng hoặc gán xác suất accept thiếu căn cứ. Checkpoint để tiếp tục khi phiên thực sự được khôi phục.

68. **Mất kết nối không phải lý do dừng nghiên cứu:** nếu Kaggle, DNS, API, internet hoặc môi trường tính toán không kết nối được sau 2–3 lần thử có giới hạn (tối đa 3 lần cho cùng sự cố, dừng sớm nếu lỗi rõ ràng không thể sửa trong phiên), chuyển ngay sang chế độ offline/local. Không tốn token retry liên tục. Tiếp tục chứng minh, phát triển ý tưởng, viết/tối ưu code, chạy CPU local và kiểm thử nhỏ khi khả thi, phân tích artifact đã có, chuẩn bị thí nghiệm. Ghi mọi thí nghiệm cần GPU hoặc CPU từ xa chưa chạy vào requests.json hoặc hàng đợi chuẩn hiện có, trạng thái DEFERRED_CONNECTIVITY, kèm run ID ổn định, giả thuyết/FREEZE, code/config hash, dataset/model revision, lệnh chính xác, thiết bị, ngân sách, dependency, tiêu chí kiểm chứng, priority và output dự kiến. Không giả kết quả hoặc thay CPU pilot cho bằng chứng GPU cần thiết. Ghi sự cố và biện pháp phục hồi một lần, không log lặp; checkpoint cả danh sách chờ. Khi kết nối thực sự phục hồi trong phiên hiện tại hoặc phiên sau, tự đối chiếu job đã submit/UNKNOWN, bỏ job trùng hoặc đã hoàn tất hợp lệ, kiểm điều kiện FREEZE và slot, rồi gom các job đủ điều kiện thành một đợt chạy có tổ chức theo dependency và giới hạn 3 CPU Commit + 1 GPU Commit mỗi tài khoản được phép, không đẩy vượt giới hạn đồng thời. Tự thu kết quả, kiểm chứng và cập nhật trạng thái. Chỉ thử lại kết nối tại mốc hợp lý (batch/checkpoint/phiên mới), không ngắt công việc offline để retry liên tục. Không giả định có runtime nền. Nếu GitHub cũng mất kết nối, lưu hồ sơ vào workspace được phép và đánh dấu pending sync.


## Q. Điều phối tập trung ReImple (22/12/2026)
69. **Pool Kaggle:** ReImple là coordinator duy nhất cho pool; worker dùng mailbox/receipt theo [WORKERS](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/WORKERS.md). Quyền, quota, phân bổ, reservation và recovery do [RESOURCE_MODEL](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/RESOURCE_MODEL.md) quản lý; giữ giới hạn #53 và trạng thái chưa rõ, không dùng token trực tiếp hay lách hạn chế. Không coi yêu cầu thiết kế chưa tích hợp là hành vi runtime.
70. **Kho kết quả:** ReImple-Lab branch TOPIC, folder DIRECTION/runs/PROCESS_ID; provenance và manifest; không ghi đè giữa workers. ReGuide chỉ lưu bài học tái sử dụng đã sanitize. State/Secrets không lưu ở ReGuide. Tuân thủ vòng nghiên cứu #49–51 và phục hồi #64–68.
71. **Ưu tiên quy tắc managed:** #9/#40 về queue guard và ngưỡng cũ là kinh nghiệm chẩn đoán, không phải quyền tự xóa hoặc retry kernel trong pool. Chỉ coordinator được xử lý, unknown giữ khóa, không tự retry. Điều kiện thời gian và grant bắt buộc; nếu chưa kiểm chứng live, dùng smoke/mocks và offline/local, không chạy nghiên cứu thật. [Quy trình resource allocation](resource-allocation.md) §0 và [hợp đồng worker ReImple](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/WORKERS.md) là giao diện thực thi.
