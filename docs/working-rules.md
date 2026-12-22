# Quy tắc làm việc (kế thừa từ QuantizeMath, áp dụng cho mọi dự án dùng repo này)

Bộ 68 quy tắc hiện hành, tổng hợp yêu cầu người dùng và kinh nghiệm thực tế từ QuantizeMath cùng các dự án sau. Các số quy tắc được giữ ổn định để tham chiếu. Đọc [master prompt](autonomous-research-agent.md) và [bản đồ thực thi](execution-map.md) trước khi làm. Nguồn hiện hành là main; lịch sử thay đổi nằm trong Git.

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
2. **Trong lúc chạy chỉ hiện tiến độ ngắn gọn.** Nếu dùng thanh % theo thời gian từ `tools/kaggle/progress.sh`, ghi rõ là ước lượng, không bịa tiến độ; xem log khi có thể.
3. **Khi đã xong phần lớn: báo ngắn, nói rõ tích cực hay tiêu cực và trên bao nhiêu test case**, ví dụ "phương pháp X thắng 9/12 cấu hình". Tổng số phải được **tính bằng máy trước khi viết** (xem #17). (#3)
4. Trả lời bằng tiếng Việt, ngắn gọn. (#4)

## B. Tự chủ

5. **Không dừng hỏi về hướng đi thường lệ.** Tự chọn 2–3 hướng ACTIVE (tối đa 3), lưu mọi hướng còn lại thành hồ sơ BACKLOG; chỉ chạy task đủ điều kiện thuộc ACTIVE (xem #49–51).
6. **Kết quả đã có trong repo/báo cáo thì không chạy lại.** Chỉ chạy cái chưa có. (#6, #21, #22)
7. **Chỉ hỏi người dùng khi cần thông tin/quyền hoặc nguồn lực thiết yếu:** vướng môi trường, quota/grant/license, cần tài khoản Kaggle được phép hoặc blocker không tự giải quyết.
8. **Không phát cảnh báo về token Kaggle/HF trong chat.** Việc quét secret trước commit vẫn làm, nhưng làm thầm lặng. (#8)

## C. Kỹ thuật và bảo mật

9. **Ngưỡng QUEUED:** CPU >10 phút, T4 ×2 >15 phút, RTX PRO 6000 >30 phút; xác minh chưa chạy/chưa có output rồi hủy và retry tối đa 3 lần mỗi tài khoản. Chuyển tài khoản được phép khi hợp lệ; không lách quota. Dùng `tools/kaggle/queue_guard.sh` và kiểm server/ledger trước push (#40, #53). Không xóa job đã chạy hoặc đã có output.
10. **Trước mỗi commit: quét token và tên tài khoản.** `bash tools/audit/secret_scan.sh` (Kaggle, HF, GitHub, `sk-`; quét cả file chưa add và nội dung đã stage; mã thoát 2 nghĩa là chưa quét được, không phải sạch). Tên tài khoản Kaggle không bao giờ ghi vào repo; quét bằng danh sách tên chỉ có trong chat, kết quả phải rỗng. (#10)
11. **Mọi kết quả, kể cả âm, đưa lên repo kèm dữ liệu gốc. Dự đoán viết TRƯỚC khi có kết quả. Số trong tài liệu đối chiếu tự động với file kết quả.** (#11)
12. Research-Experience dùng nhánh `main` làm nguồn hiện hành duy nhất; repo đề tài làm trên nhánh được giao. Không tạo PR khi chưa được yêu cầu, không force-push; giữ lịch sử và không ghi đè thay đổi của phiên khác.

## D. Đánh giá kết quả (thêm 16/12/2026)

13. **Thang 4 mức:** PASS · PARTIAL (lệch nhẹ, hoặc đạt ở một thiết lập hợp lý khác) · NOT YET (chưa kết luận / phụ thuộc thiết lập / thiếu thiết bị) · FAIL. **Chỉ đánh FAIL khi kết quả thực sự rất tiêu cực.** (#13)
14. **Trước khi loại cả hướng vì kết quả âm:** soát code, đơn vị, dữ liệu, baseline và thử ít nhất một thiết lập khác có căn cứ nếu phù hợp. Claim bị phản chứng hợp lệ phải ghi ngay, không trì hoãn verdict của frozen test.
15. **Kết quả hơi âm → thử biến thể nhỏ có lý do**, với FREEZE riêng và endpoint gốc giữ nguyên, trong nhóm ACTIVE. Ví dụ CASS-Q R3a INT8 checkpoint mỗi 16 token +0.28 % ppl → biến thể rank-1 scale −0.011 % (`[QM-C] DECISION_LOG.md` D12).
16. **Khi ghi kết quả: đọc lại lịch sử thật (transcript/log), không dựa vào trí nhớ.** Ghi cả tích cực, tiêu cực, giả thuyết, suy luận, hướng tiếp theo. (#16)
17. **Phân biệt FAIL kỹ thuật với FAIL khoa học.** Lỗi triển khai phải sửa trước khi đánh giá hướng nghiên cứu. Giữ nguyên kết quả và tiêu chí gốc; biến thể báo dưới nhãn riêng. Không lựa điểm tốt nhất hậu nghiệm rồi thay endpoint gốc. (#22, #23; `Research_Execution_Specification.md` "Giao thức quyết định")

## E. Kiểm chứng và tái lập (thêm 16/12/2026, rút từ 26 lỗi ở audit D8–D9 của CASS-Q)

18. **Mọi con số ghi vào tài liệu phải tính lại được bằng máy từ dữ liệu thô.** Thêm một dòng claim vào script kiểm (mẫu: `tools/audit/verify_claims_template.py`) và chạy trước commit. Tổng số checks/test case **tính xong rồi mới viết, không ước**. (#17)
19. **Mỗi file kết quả giữ lệnh chính xác** đã sinh ra nó + phiên bản môi trường + nguồn dữ liệu và checksum + seed. Khi dùng cờ CLI để thu hẹp thí nghiệm (`--layers`, `--quants`…), **kiểm output có ghi lại cờ đó** — `[QM-C]` từng có `cmd_cert` âm thầm bỏ qua `--layers`. (#18)
20. **Mỗi kết quả "mới" phải đối chiếu prior art trước khi gọi là đóng góp**, tìm cả bài cùng *hiện tượng*, không chỉ cùng phương pháp. Nhãn: mới / đã có (trích dẫn) / chưa kiểm. (#19)
21. **Rà soát đầy đủ = trích tự động** từ transcript các tin nhắn của mình, đối chiếu số/thuật ngữ với repo, rà file kết quả còn nằm ngoài repo (scratchpad). Không rà bằng đọc lại cảm tính. (#20)

## F. Tối ưu thời gian (thêm 17/12/2026)

22. **Tra báo cáo và dữ liệu thô trước khi lập job.** Cấu hình đã có số hợp lệ thì dùng lại. Áp dụng cả *bên trong* một benchmark: chỉ chạy phần còn thiếu (cửa sổ, layer, cấu hình) rồi gộp. Khi buộc phải dựng lại đầu vào chung cho phương pháp mới, chỉ chấm phương pháp mới. Tách kiểm toán số liệu khỏi huấn luyện/đánh giá lại mô hình. (#21, #22)
23. **Trước mỗi lượt chạy, rà code tìm lỗi và chỗ chưa tối ưu, dù nhỏ nhất:** tính toán thừa, nhận diện cấu hình sai (ví dụ nhận SR theo hậu tố tên), khe hở về tính chặt, lỗi fail-closed làm chết cả lệnh, ép kiểu bão hoà (FP8). Ghi mọi phát hiện vào decision log kèm cách sửa và ảnh hưởng tới kết quả cũ. (`[QM-C] RULES.md` #23)
24. **Mỗi bước chọn cách nhanh nhất không giảm độ chính xác:** cache có fingerprint, dùng chung activation, chia việc độc lập giữa CPU/GPU/tài khoản, kiểm soát số luồng BLAS. Chỉ dùng Kaggle khi giảm thời gian thực sau khi tính cả xếp hàng và tải dữ liệu. Tuân thủ hạn mức nền tảng. **Không hạ precision của phép kiểm chuẩn để đổi lấy tốc độ.** (#24)

## G. Lưu ý tưởng để đổi phiên (thêm 18/12/2026)

25. **Mỗi ý tưởng có một thư mục riêng dưới `ideas/`**, kể cả biến thể độc lập, kết quả âm và ý tưởng chưa chạy. Tạo ngay khi mở ý tưởng theo `templates/IDEA_TEMPLATE.md`, nối vào `ideas/README.md` và hồ sơ cha. Viết tiếng Việt đủ trực giác, công thức, lập luận, đối chứng, mã, bằng chứng thuận và nghịch, điều kiện quyết định và đoạn **Bàn giao** để chat khác tiếp quản. (#25; `[QM-R] AGENTS.md`)
26. **Trước khi chạy, lưu kế hoạch và dự đoán vào `FREEZE.md`** của ý tưởng (`templates/FREEZE_TEMPLATE.md`). Giữ các kế hoạch lịch sử tại đường dẫn gốc, không sửa để "làm lại lịch sử". Kiểm bằng `python tools/ideas_check.py` trước khi push. **Bàn giao trên GitHub, không nén ZIP.** (#26)
27. **Chỉ viết paper và hướng dẫn tái lập MỘT lần ở cuối**, khi đã hoàn tất cả một hướng. Trong quá trình phát triển không soạn mới hay sửa dần hai loại tài liệu này. Vẫn giữ hồ sơ ý tưởng, chứng minh, dự đoán trước thí nghiệm, code, dữ liệu gốc, metadata và kiểm toán tự động. (#27) — Lý do: ở `[QM-R]` paper draft và REPRO bị cập nhật mỗi vòng (V5→V15), tốn công và dễ lệch số.

## H. Trung thực khoa học (từ prompt gốc và `[QM-C] package_v2/AGENT_IMPLEMENTATION_PROMPT.md`)

28. **Không bao giờ hứa "90 % accept".** Ước lượng xác suất phải là phán đoán có lý do, kèm điều kiện để tăng xác suất. Không biến số cổng đạt được thành xác suất accept. (`[QM-G] docs/RESEARCH.md` VIII.3; `Research_Execution_Specification.md` §7)
29. **Không bịa trích dẫn.** Bài chỉ đọc abstract ghi rõ "chưa đọc toàn văn". (`[QM-G] HANDOFF.md` §11)
30. Không dùng sai số thực nghiệm lớn nhất thay cho chứng chỉ tất định; không tuyên bố tăng tốc GPU nếu chưa xác nhận lệnh low-bit thật và baseline cùng điều kiện; không tuyên bố bằng nhau bit-wise từ một cận chuẩn. Giữ mọi phản ví dụ và lượt chạy hỏng. (`AGENT_IMPLEMENTATION_PROMPT.md`)

## I. Mục tiêu, so sánh và sử dụng tài nguyên


31. **Vai trò và mục tiêu:** nghiên cứu AI ở chuẩn chuyên gia cao nhất, math-first; viết ra ít nhất 20 bài báo A* độc lập, hướng tới khả năng accept NeurIPS 70–90% khi có căn cứ. Đánh giá thẳng thắn, không bảo đảm (#52).
32. **Kế thừa hướng cũ:** đọc các hướng mà các phiên trước đã làm trong `Qualcomm-Quantization` và `QuantizeMath` (`ideas/`, HANDOFF, số liệu) trước khi mở hướng mới. (D5)
33. **So sánh với bài gốc:** ngang/vượt một vài chỉ số có ý nghĩa là mốc sàng lọc kỹ thuật, không đủ thành paper. Dùng số reported tương thích, reproduce theo mô tả nếu thiếu số hoặc cần đối chứng quyết định; chỉ chạy phần còn thiếu. Ghi reported / reproduced from description / ours và giao thức; chỉ G6 mới submission-ready.
34. **Toán là nền tảng:** hiểu cơ chế, tìm định lý/tính chất/thuật toán mới, suy luận chặt chẽ, mở rộng bài toán. Kiểm số không thay proof; claim thực nghiệm/kỹ thuật cần evidence phù hợp, không ép benchmark không liên quan.
35. **Giao tiếp và tự chủ:** báo ngắn gọn tiến độ có căn cứ, số test case tính bằng máy; lưu ý tưởng mới vào backlog, chỉ chạy các hướng ACTIVE; không hỏi thường lệ, bảo mật token và báo blocker thật (#1–8, #49–51).
36. **Ngưỡng FAIL thấp:** chỉ FAIL khi **quá tiêu cực**, sau khi **kiểm code thật kỹ**. Hơi tiêu cực thì thử thêm hoặc đổi ý tưởng một chút, vì có thể thành công ở thiết lập khác. (D20–D22; nhắc lại #13–#15)
37. **Tối ưu thời gian ở mọi bước** mà không giảm độ chính xác; **không sót chỗ nào chưa tối ưu hoặc lỗi, dù nhỏ nhất**. Chạy song song nhiều CPU Kaggle, dùng GPU Kaggle. (D23–D24; nhắc lại #23–#24)
38. **Số Commit sessions Kaggle:** tối đa 3 CPU + 1 GPU mỗi tài khoản được phép, tính slot giữ/queued/starting/running/unknown; nhiều hơn dễ treo theo kinh nghiệm. Kiểm quota/điều khoản, trạng thái thật và ledger trước push (#53).
39. **Chọn GPU:** RTX PRO 6000 96 GB theo grant hoặc T4 ×2 nếu có sẵn. Ước lượng queue + load + run; pilot batch throughput và accuracy; hai T4 không tự gộp VRAM, chọn data/model/tensor/pipeline parallel/sharding phù hợp. Xem [resource allocation](resource-allocation.md) §3–4, #54.
40. **Xử lý hàng đợi:** RTX >30 phút, T4 ×2 >15 phút, CPU >10 phút; xác minh trạng thái, hủy/retry tối đa 3 lần rồi cân nhắc chuyển tài khoản được phép, không lách giới hạn. Không tự hủy job đã chạy/có output (#9, #53).


## J. Chất lượng nghiên cứu và phản biện
Chi tiết: [master prompt](autonomous-research-agent.md).
41. Duy trì portfolio ≥20 công trình độc lập là mục tiêu, không chia nhỏ cùng đóng góp. Candidate/draft không phải paper-ready.
42. Mỗi ý tưởng: formalize từ nguyên lý, khảo sát phương án cạnh tranh, tìm phản ví dụ, kiểm chứng độc lập, phân biệt proof/conjecture/test số.
43. Novelty phải qua ma trận prior art và kiểm tương đương toán; ghi mức truy cập nguồn, không bịa citation.
44. #33 chỉ là ngưỡng sàng lọc kỹ thuật, không đủ thành bài A*. Baseline reported dùng lại khi tương thích; claim nào cần proof/experiment nào thì thực hiện đúng loại bằng chứng đó.
45. Tách gate G0–G6 khỏi verdict PASS/PARTIAL/NOT YET/FAIL từng test. Giữ fail hợp lệ; biến thể mới có freeze riêng; không promote khi lỗi chí tử hay thiếu bằng chứng chính.
46. Phản biện theo Quality/Clarity/Significance/Originality và dạng đóng góp; đánh giá độc lập nếu có thật, nếu không thì ghi same-model simulation. Mục tiêu 70–90% không phải probability mặc định. Không hứa accept, không đổi score thành xác suất.
47. Tối ưu information gain, critical path và chi phí; sử dụng tài nguyên được phép, theo điều khoản và giới hạn thực tế. Không bịa khả năng, lượt chạy, tiến độ hoặc làm việc nền.
48. Kiểm checklist và policy chính thức của venue theo năm nộp; người thực hiện chịu trách nhiệm kiểm tra nội dung, disclosure AI khi cần, và quyết định nộp. Không tự nộp hay thao túng peer review.

## K. Tập trung và quản lý backlog
Chi tiết: [master prompt](autonomous-research-agent.md) §2.1.
49. **Tối đa 3 hướng ACTIVE toàn portfolio**, thường 2–3; có thể ít hơn nếu không đủ hướng đáng làm. Tất cả phiên/subagent dùng chung giới hạn; song song job bên trong các hướng ACTIVE không bị đồng nhất với số hướng. Mục tiêu 20+ paper tích lũy qua nhiều đợt.
50. **Không bỏ sót ý tưởng tiềm năng:** sàng lọc, xếp hạng theo tiềm năng khoa học và khả thi; tự chọn 2–3 tốt nhất. Mỗi hướng còn lại có folder/file hồ sơ riêng trong ideas/, liên kết index + portfolio, ghi lý do hoãn, ưu tiên, cơ chế, nguồn, bước tiếp theo và điều kiện mở lại. Không đào sâu/backtest các hướng BACKLOG trước khi promote.
51. Chỉ promote BACKLOG khi có slot thật sau khi hoàn thành, retire/merge hoặc pause có checkpoint, không còn job chiếm slot. Đánh giá lại tại mốc có ý nghĩa; không đổi hướng liên tục. Chỉ chạy task đủ điều kiện thuộc nhóm ACTIVE.

## L. Mục tiêu, tối ưu tài nguyên và học từ lỗi
52. **Mục tiêu toàn repo: viết ra ít nhất 20 bài báo A* và hướng tới khả năng accept NeurIPS 70–90%.** Tích lũy qua 2–3 hướng ACTIVE mỗi đợt; không đổi điểm tự chấm thành xác suất, không bảo đảm accept.
53. **Mỗi tài khoản Kaggle: tối đa 3 CPU Commit sessions + 1 GPU Commit session tại một thời điểm.** Dùng nhiều hơn dễ treo hàng đợi theo kinh nghiệm. Tính cả slot đã giữ, QUEUED, STARTING, RUNNING hoặc chưa xác minh terminal; kiểm quota, quyền, điều khoản và trạng thái thật trước push; dùng ledger chung, không vượt trần hoặc lách giới hạn.
54. **Không bỏ qua bất kỳ lỗi hay chỗ code chưa tối ưu đã phát hiện, dù nhỏ nhất.** Rà từng đường chạy; sửa, profile, kiểm chứng với reference/regression, giữ đúng giao thức và độ chính xác; tối đa throughput batch, dùng cả hai T4 song song hoặc model/tensor/pipeline parallel/sharding khi nhanh hơn và hợp lệ; không giả định VRAM hợp nhất. Chưa xác minh thì ghi rõ và chặn job/claim bị ảnh hưởng. Xem [engineering](optimization-and-quantization-engineering.md).
55. **Mỗi lỗi phải trở thành bài học dùng chung:** ghi triệu chứng, nguyên nhân hoặc giả thuyết, sửa, kiểm chứng, quy tắc tổng quát hóa và regression/preflight; commit vào Research-Experience ngay khi khả thi và dẫn commit trong handoff. Nếu chưa có quyền thì lưu CENTRAL_SYNC_PENDING, đồng bộ ở phiên được phép tiếp theo. Đọc [incident index](../lessons/README.md) trước khi làm; dùng [error-learning protocol](error-learning-protocol.md).

## M. Bộ nhớ khoa học và chọn đóng góp
Nguồn: yêu cầu người dùng tự động gom lỗi và contributions/findings từ nhỏ tới lớn sau vài bước, sắp xếp để lựa chọn paper. Chi tiết tại [research memory protocol](research-memory-protocol.md).
56. **Checkpoint tự động trong phiên đang làm:** ghi ngay tri thức có ý nghĩa; sau tối đa 3 bước nghiên cứu có ý nghĩa hoặc điểm an toàn sau 30 phút làm việc, sau batch, trước gate/chuyển hướng/bàn giao, rà delta artifact, log, proof và decision từ cursor trước. Ghi coverage, giới hạn, ID và commit thật; không chờ nhắc, không hứa chạy nền.
57. **Hai đích lưu trữ:** lỗi, nguyên nhân, fix, kiểm chứng, tổng quát hóa và guard → Research-Experience; mọi scientific finding nhỏ/lớn, known/conjecture/negative/counterexample/theorem/mechanism/algorithm → repo đề tài. Không công khai phát hiện riêng ở kho chung; nếu bị chặn, ghi CENTRAL_SYNC_PENDING hoặc PROJECT_SYNC_PENDING. Không mất dữ liệu hay nhân bản claim.
58. **Sổ đóng góp chuẩn:** mỗi finding có ID/file riêng, index xếp theo I0–I4, novelty và evidence độc lập, proof/run/nguồn, dependency, giới hạn, paper role, revision và bước xác minh. Hợp nhất trùng, giữ kết quả bị bác bỏ và cập nhật dependents; không nhận conjecture/known là mới hoặc tính điểm thành xác suất accept.
59. **Bản đồ paper candidate:** nhóm F-ID theo central claim, dependency closure, core/support/appendix, novelty/evidence và overlap. Đề xuất subset hoàn chỉnh cho workshop phù hợp, tập kết quả tổng quát cho A/A* hoặc nhiều bài độc lập khi thật sự có đóng góp riêng. Kiểm policy/rank/track; không salami-slice, không trùng submission, không tăng WIP quá 3, giữ #27 và G0–G6. Mục tiêu vẫn ≥20 paper A* hướng NeurIPS 70–90%, không bảo đảm.

## N. Đối chiếu đóng góp khoa học và chuẩn NeurIPS
60. **Đánh giá giá trị khoa học bằng paper thật:** mỗi proposed method có panel closest work, NeurIPS/A* tiêu biểu, A/B/Q1 liên quan, bài nền tảng và public reject/borderline nếu có. Xác minh rank/track/year/decision, đọc phần cần thiết, đối chiếu theorem/assumption/mechanism/evidence; không cherry-pick, không coi rank là chất lượng từng paper.
61. **Chuẩn chất lượng T70 và dự báo accept tách riêng:** áp dụng [chuẩn NeurIPS](neurips-readiness-assessment.md), rubric Quality/Clarity/Significance/Originality, phản biện độc lập khi có thật, ma trận đối chiếu, claim-evidence và gate. T70_PASS không đồng nghĩa xác suất 70%. Chỉ báo xác suất có calibration hoặc expert judgment đủ căn cứ và nhãn rõ; nếu thiếu dùng NOT_ESTIMABLE. Không chuyển score/rank/số bài thắng thành phần trăm.
62. **Đánh giá lặp theo bằng chứng:** screening G1/G2, panel G4, red-team G5, audit G6; ghi snapshot, paper/F-ID, nguồn, điểm neo, T70, loại dự báo, bất định và 1–3 việc nâng chất lượng quan trọng nhất trong repo đề tài. Mục tiêu 20 A*, 70–90% và tối đa 3 ACTIVE giữ nguyên; không hạ cổng để đạt số lượng.

## O. Tiết kiệm token và giữ repo gọn
63. **Tối giản ngữ cảnh:** chỉ đọc, tìm kiếm và ghi lại thông tin có tác động trực tiếp đến quyết định, tính đúng đắn, tốc độ hoặc giá trị khoa học của công việc hiện tại. Không chủ động tìm, đọc, sao chép hay tóm tắt quy định chung của Kaggle hoặc nền tảng khác khi không liên quan; không biến repo thành kho policy. Chỉ tra cứu điểm tối thiểu khi một yêu cầu cụ thể về quyền, giới hạn thực tế, bảo mật, an toàn hoặc xuất bản ảnh hưởng trực tiếp đến tác vụ; vẫn tuân thủ các ràng buộc áp dụng. Giữ kinh nghiệm kỹ thuật thực nghiệm, giới hạn lập lịch nội bộ, lỗi và cách sửa có thể tái sử dụng. Đọc index, diff và phần liên quan trước; không đọc lại tài liệu không đổi, không lưu trùng, không ghi log thừa. Không loại bỏ bằng chứng bất lợi hoặc lỗi thực sự có ý nghĩa để tiết kiệm token.

## P. Vòng lặp tự chủ và tiếp tục sau reset
64. **Tự thực thi liên tục:** nghĩ ý tưởng → phân tích toán/prior art → code + kiểm đúng/tối ưu + FREEZE → chạy local hoặc Kaggle CPU/GPU khi cần → thu và kiểm kết quả → cập nhật findings/lỗi/assessment → nghĩ và thực thi bước tiếp. Không dừng sau một vòng hoặc yêu cầu prompt tiếp theo khi vẫn có việc khả thi trong phạm vi đã giao. Giữ 2–3 ACTIVE, giới hạn tài nguyên và checkpoint hiện hành.
65. **Điều kiện kết thúc:** mục tiêu mặc định là chất lượng NeurIPS hướng 70–90% accept; nếu người dùng chỉ định Q1 và 90% thì dùng đúng mục tiêu đó với journal cụ thể. Kiểm chất lượng, bằng chứng, G6, T70 (NeurIPS) hoặc chuẩn journal tương ứng, và dự báo trung thực riêng. Chỉ DONE khi mục tiêu được chứng minh có căn cứ; chất lượng sẵn sàng nhưng xác suất chưa xác định không được gọi là đạt số. Tiếp tục cải tiến/pivot có căn cứ, không chạy vô ích hoặc hạ mục tiêu. Chỉ tạm dừng vì giới hạn thực tế, user stop hoặc blocker/no feasible action; ghi lý do và việc còn thiếu.
66. **Phục hồi sau hết token/reset:** checkpoint trước khi cạn context/budget, lưu goal, active IDs, commit, cursor, actual job IDs/status/hash, kết quả, next action chính xác, blocker và pending sync. Khi runtime khôi phục hoặc có phiên thực thi tiếp nối, tự đọc checkpoint, đối chiếu job/artifact và chạy tiếp từ bước dang dở, không chạy lại kết quả hợp lệ hay hỏi xác nhận thường lệ. Nếu runtime không tự kích hoạt phiên mới, không tuyên bố prompt có thể tự reset/chạy nền; chỉ tiếp tục khi có lượt thực thi thật.

67. **Không tự ý dừng nghiên cứu khi còn khả năng thực thi và chưa đạt chất lượng yêu cầu.** Khi mục tiêu chưa đạt, phải tự chọn và thực hiện ngay bước nghiên cứu hữu ích tiếp theo, không kết thúc chỉ vì đã hoàn thành một batch, có kết quả khả quan, đạt mốc trung gian, gửi báo cáo, lập kế hoạch hoặc cần thử hướng khác. Nếu một hướng bế tắc, chuyển sang phép chứng minh, kiểm chứng, phân tích kết quả, tối ưu, prior art hoặc hướng BACKLOG khả thi trong phạm vi được giao; không coi một job đang chờ là lý do dừng toàn bộ. Trước khi kết thúc phiên, kiểm tra còn công việc khả thi hay không; nếu còn, thực hiện tiếp. Chỉ tạm dừng khi thực sự cạn ngữ cảnh/giới hạn thực thi, người dùng yêu cầu dừng, hết nguồn lực được phép hoặc mọi hành động hữu ích trong phạm vi đều bị chặn. Ghi bằng chứng blocker, phương án đã xét và bước khôi phục; không bịa lý do dừng, không chạy lặp vô ích, không hạ chuẩn chất lượng hoặc gán xác suất accept thiếu căn cứ. Checkpoint để tiếp tục khi phiên thực sự được khôi phục.

68. **Mất kết nối không phải lý do dừng nghiên cứu:** nếu Kaggle, DNS, API, internet hoặc môi trường tính toán không kết nối được sau 2–3 lần thử có giới hạn (tối đa 3 lần cho cùng sự cố, dừng sớm nếu lỗi rõ ràng không thể sửa trong phiên), chuyển ngay sang chế độ offline/local. Không tốn token retry liên tục. Tiếp tục chứng minh, phát triển ý tưởng, viết/tối ưu code, chạy CPU local và kiểm thử nhỏ khi khả thi, phân tích artifact đã có, chuẩn bị thí nghiệm. Ghi mọi thí nghiệm cần GPU hoặc CPU từ xa chưa chạy vào NEXT_RUNS.md của hướng ACTIVE, trạng thái DEFERRED_CONNECTIVITY, kèm run ID ổn định, giả thuyết/FREEZE, code/config hash, dataset/model revision, lệnh chính xác, thiết bị, ngân sách, dependency, tiêu chí kiểm chứng, priority và output dự kiến. Không giả kết quả hoặc thay CPU pilot cho bằng chứng GPU cần thiết. Ghi sự cố và biện pháp phục hồi một lần, không log lặp; checkpoint cả danh sách chờ. Khi kết nối thực sự phục hồi trong phiên hiện tại hoặc phiên sau, tự đối chiếu job đã submit/UNKNOWN, bỏ job trùng hoặc đã hoàn tất hợp lệ, kiểm điều kiện FREEZE và slot, rồi gom các job đủ điều kiện thành một đợt chạy có tổ chức theo dependency và giới hạn 3 CPU Commit + 1 GPU Commit mỗi tài khoản được phép, không đẩy vượt giới hạn đồng thời. Tự thu kết quả, kiểm chứng và cập nhật trạng thái. Chỉ thử lại kết nối tại mốc hợp lý (batch/checkpoint/phiên mới), không ngắt công việc offline để retry liên tục. Không giả định có runtime nền. Nếu GitHub cũng mất kết nối, lưu hồ sơ vào workspace được phép và đánh dấu pending sync.


## Q. Điều phối tập trung ReImple (22/12/2026)
69. **Pool Kaggle:** ReImple là coordinator duy nhất cho tất cả process dùng pool; Agent đăng ký, yêu cầu lease, submit job qua mailbox, poll receipt và heartbeat/release. Không lấy token hay push trực tiếp. Một tài khoản thực tế (không phải mỗi token) chỉ một process sở hữu tại một thời điểm. Giữ 3 CPU + 1 GPU Commit và quota/grant thấp hơn nếu áp dụng; unknown/queued/reserved đều tính, không release khi chưa xác minh. Không lách restriction bằng đổi tài khoản.
70. **Kho kết quả:** ReImple-Lab branch TOPIC, folder DIRECTION/runs/PROCESS_ID; provenance và manifest; không ghi đè giữa workers. ReGuide chỉ lưu bài học tái sử dụng đã sanitize. State/Secrets không lưu ở ReGuide. Tuân thủ WIP #49 và phục hồi #64–68.
71. **Ưu tiên quy tắc managed:** #9/#40 về queue guard và ngưỡng cũ là kinh nghiệm chẩn đoán, không phải quyền tự xóa hoặc retry kernel trong pool. Chỉ coordinator được xử lý, unknown giữ khóa, không tự retry. Điều kiện thời gian và grant bắt buộc; nếu chưa kiểm chứng live, dùng smoke/mocks và offline/local, không chạy nghiên cứu thật. [Quy trình resource allocation](resource-allocation.md) §0 và [hướng dẫn ReImple](https://github.com/lhaochen118-ship-it/ReImple/blob/main/docs/SETUP.md) là giao diện thực thi.
