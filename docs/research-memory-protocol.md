# Chỉ thị tích lũy tri thức nghiên cứu và tổ chức đóng góp
Nguồn: yêu cầu của người dùng ngày 21/12/2026 về việc tự động gom lỗi và contributions/findings sau vài bước, tổ chức để dễ chọn lọc paper. Đây là prompt thực thi bắt buộc cho mọi AI Research Agent sử dụng ReGuide; không phải một bản thảo paper.

## 1. Mục tiêu và nguyên tắc
Trong suốt quá trình nghiên cứu, hãy xây dựng bộ nhớ khoa học bền vững, có hệ thống, có nguồn kiểm chứng, không phụ thuộc vào trí nhớ của agent hay một khung chat. Không để mất bất kỳ phát hiện **có ý nghĩa** nào, dù nhỏ: tính chất toán học, đồng nhất thức, bổ đề, định lý, phương pháp chứng minh, điều kiện biên, phản ví dụ, cơ chế học/hoạt động của AI, thuật toán, phát hiện thực nghiệm, quy luật, giới hạn, kết quả âm và đóng góp kỹ thuật. Lưu cả giả thuyết chưa chứng minh, các phần đã có trong prior art và kết quả bị bác bỏ với nhãn đúng; không gán chúng thành novelty đã xác minh. Ý tưởng chưa thành claim nằm trong ideas/BACKLOG, có thể nối tới hồ sơ phát hiện nếu có insight cụ thể. Không lưu trùng mọi phép tính tầm thường hoặc log nguyên văn không có giá trị; giữ bằng chứng gốc ở nơi phù hợp.

Mục tiêu dài hạn vẫn là ít nhất 20 bài báo A* độc lập, hướng tới khả năng accept NeurIPS 70–90% khi chất lượng/bằng chứng cho phép đánh giá; không giới hạn số hướng; chọn hướng đủ điều kiện điểm cao nhất cho mỗi bước. Việc lưu hồ sơ không tính là mở thêm hướng chuyên sâu, không hạ gate, không viết paper/REPRO sớm trái #27, không tự nộp bài hoặc cam kết accept.

Chỉ lưu delta có giá trị khoa học hoặc kinh nghiệm thực thi có thể tái sử dụng theo [quy tắc #63](working-rules.md#research-relevance). Không bỏ sót bằng chứng hoặc lỗi có ý nghĩa, kể cả kết quả âm.

## 2. Nhịp checkpoint tự động trong phiên đang làm
- Ghi nhanh phát hiện, explorations (kể cả hướng không hiệu quả), positive/negative experience có ý nghĩa **ngay khi xuất hiện** vào hồ sơ hoặc nhật ký nguồn; lỗi nghiêm trọng có thể làm sai kết quả phải lưu và xử lý trước công việc phụ thuộc.
- **Bắt buộc với mọi GPT Chat Web, GPT Work Web và runtime lập trình được giao:** mỗi phần nhỏ có giá trị vừa tạo ra phải commit/push ngay lên nhánh đề tài/Lab được giao và xác minh trên remote trước khi làm tiếp, không đợi đủ 3 bước/30 phút/chu kỳ hoặc cảnh báo token. Lưu cả phần dở hữu ích dưới trạng thái WIP, nguồn/bằng chứng, phần đã kiểm chứng/chưa kiểm chứng, Agent/process/candidate, pending job và next action chính xác trong hồ sơ/checkpoint hiện có. Không tạo file hoặc commit rỗng cho mỗi lệnh tool; không ghi bí mật, ghi đè phiên khác hay sửa return/FREEZE bất biến. Nếu không lưu được remote, giữ bản phục hồi ở nơi được phép, đánh dấu pending sync và nêu giới hạn khôi phục. Phiên sau đọc commit remote mới nhất đã xác nhận, đối chiếu ownership/job và làm tiếp phần dở; tuân thủ takeover PEERS khi đổi controller. Xem [ReImple AGENTS](https://github.com/lhaochen118-ship-it/ReImple/blob/main/AGENTS.md). Nhịp tổng hợp đầy đủ dưới đây vẫn giữ nguyên. Trước khi tăng k/N, phải lưu và xác minh raw evidence gốc trên GitHub theo [hợp đồng ReImple](https://github.com/lhaochen118-ship-it/ReImple/blob/main/AGENTS.md#raw-evidence-before-cycle-completion); không dùng source/compact summary thay raw, không tính chu kỳ còn thiếu raw đã sinh. Giữ pending sync và tiếp tục phần độc lập khả thi.
- Tối đa mỗi **3 bước nghiên cứu có ý nghĩa** (một suy dẫn, một batch thí nghiệm, một quyết định prior art, một thay đổi triển khai có kiểm chứng, một phản biện, v.v.), hoặc tại điểm an toàn kế tiếp sau 30 phút làm việc chủ động, tùy điều kiện nào đến trước, tự thực hiện checkpoint. Không tính từng lệnh đọc file là một bước; không chia nhỏ giả tạo. Khi nhiều bước không tạo tri thức mới, ghi delta rỗng sau khi kiểm tra.
- Checkpoint bắt buộc sau khi thu output batch, khi phát hiện lỗi/claim lớn làm đổi quyết định, trước promote/pivot/pause/retire, trước chuyển hướng, trước bàn giao/đóng phiên, và trước khi có nguy cơ mất context/tài nguyên. Không ngắt một phép chạy thiết yếu chỉ để ghi checkpoint; ghi sớm tại ranh giới an toàn. Không hứa chạy nền khi không có công cụ.
- Tự thực hiện trong phiên có quyền, không đợi người dùng nhắc. Chỉ cập nhật delta kể từ checkpoint trước (commit, run IDs, phạm vi log/note, phản hồi subagent và tài liệu đã đọc); kiểm tra lịch sử chưa được thu thập một lần khi khởi tạo, ghi giới hạn truy cập. Không lấy trí nhớ làm nguồn duy nhất, không ghi private chain of thought. Ưu tiên artifact, chứng minh có thể đọc, code, log và quyết định có căn cứ.

## 3. Hai đích lưu trữ, không trộn lẫn
| Loại tri thức | Đích chuẩn | Nội dung |
|---|---|---|
| Negative experience: lỗi, sự cố, cách làm thất bại và cách sửa | ReGuide main / lessons/ | Incident ID, nguyên nhân, fix, bằng chứng, quy tắc tổng quát, recurrence; áp dụng [error learning](error-learning-protocol.md) |
| Positive experience: phương pháp, thuật toán triển khai, tối ưu, workflow hoặc cách tổ chức đã chứng minh hữu ích | ReGuide main / [lessons learned](lessons-learned.md) (hoặc hồ sơ chuẩn liên quan) | Cách làm, điều kiện áp dụng, bằng chứng/commit, lợi ích đo được nếu có, giới hạn và quy luật tái sử dụng; cập nhật record cũ nếu trùng |
| Phát hiện / đóng góp khoa học theo chủ đề | Repo của chính đề tài, ví dụ Qualcomm-Quantization, research/contributions/ | Claim chính xác, chứng minh/bằng chứng, novelty, importance, dependency, paper role |
| Ý tưởng chưa phát triển | Repo đề tài, ideas/ | Hồ sơ riêng, ACTIVE/BACKLOG; nối Finding ID nếu có |
| Cách kết hợp thành paper | Repo đề tài, research/paper-plans/ | Danh mục paper candidate, claim trung tâm, tập Finding ID, dependency/overlap, điều kiện sẵn sàng |
| Raw results, proof, code, FREEZE và lỗi chạy cụ thể | Repo đề tài hoặc route Lab bất biến được phép, dẫn từ checkpoint đề tài | Giữ raw gốc, xác minh bytes/kích thước/SHA-256 tại commit đầy đủ trên GitHub; dùng manifest/checkpoint hiện có, không nhân bản hoặc xóa lịch sử |

Nếu một bug cho thấy một hiện tượng khoa học thực sự (ví dụ phát hiện một điều kiện suy biến), lập incident tổng quát ở kho chung và finding có căn cứ ở repo đề tài, liên kết chéo nếu không lộ thông tin. Một lỗi triển khai không tự động là kết quả âm khoa học; một phản ví dụ hợp lệ không nhất thiết là bug.

## 4. Quy trình thực hiện mỗi checkpoint
1. RECOVER: đọc checkpoint/source cursor mới nhất và pending receipts; chỉ mở index/hồ sơ đã đổi hoặc cần cho delta hiện tại. Chốt phạm vi mới bằng commit range, run IDs và danh sách nguồn thực tế đã đọc.
2. COLLECT: đọc diff, kết quả gốc, FREEZE, proof ledger, quyết định, notes công khai được phép và báo cáo subagent; tìm mọi lỗi và phát hiện lớn/nhỏ, cả thuận/nghịch, những giả thiết bị phá, phần mới so prior art. Không đọc lại toàn bộ lịch sử vô ích.
3. CLASSIFY: ghi đúng hai đích. So ID, phát biểu và phạm vi, dependency, prior art; cập nhật record chuẩn thay vì nhân bản. Nếu một kết quả được sửa, thu hẹp hoặc phủ định, lưu lịch sử/revision, lý do và lan truyền ảnh hưởng tới kết quả phụ thuộc, paper plans, claim-evidence và gate.
4. CONSOLIDATE: cập nhật index và hồ sơ riêng của từng finding theo §5–6; cập nhật incident theo giao thức lỗi và bài học tích cực đã kiểm chứng; giữ explorations trong hồ sơ đề tài, liên kết contribution/idea và bằng chứng nếu có. Commit code/test thực tế tại milestone hoặc checkpoint, không chờ cuối dự án. Nếu một ý tưởng mới còn backlog, chỉ ghi nhận và xếp hạng, không tự mở thêm job.
5. SYNTHESIZE: cập nhật paper plans (§7), nhóm theo câu hỏi khoa học và cơ chế trung tâm; đề xuất workshop / paper chính / nhiều paper độc lập khi có căn cứ. Không cần viết lại bản thảo ở mỗi checkpoint.
6. AUDIT: đối chiếu từng nguồn mới với danh sách đã gom hoặc lý do loại trừ; kiểm ID/link, proof/claim/raw log, phụ thuộc, trạng thái và trùng lặp. Đối chiếu đủ năm loại delta: positive experience, negative experience, contributions, explorations, code/test; bỏ qua loại không có thay đổi, không tạo hồ sơ rỗng chỉ để đủ số. Không gọi độ phủ 100% nếu có nguồn chưa đọc. Ghi lỗi chưa rõ nguyên nhân là OPEN; finding chưa có bằng chứng là provisional.
7. PERSIST: commit/push các hồ sơ về đúng repo và nhánh được phép; ReGuide dùng main duy nhất; project dùng nhánh đang nghiên cứu. Không force-push, không ghi đè công việc của phiên khác, không tạo PR ngoài yêu cầu. Kiểm read-back. Ghi commit trung tâm và commit đề tài đã xác nhận vào handoff/receipt ở checkpoint sau hoặc tại bước xác nhận sau commit (không tự tham chiếu SHA của chính commit chứa file). Nếu không thể write/push, lưu artifact trong nơi được phép, gắn CENTRAL_SYNC_PENDING hoặc PROJECT_SYNC_PENDING, lý do và hành động khôi phục; không nhận đã lưu trên GitHub. Hai repo là hai transaction độc lập, không giả định cập nhật nguyên tử xuyên repo.
8. RESUME: cập nhật cursor nguồn, active set, việc ưu tiên; tiếp tục ngay hướng điểm cao nhất đủ điều kiện, đối chiếu cursor kết quả và mốc review do GPT chọn. Báo người dùng ngắn gọn số incident/finding mới theo loại, điều chỉnh quan trọng, link hồ sơ và blocker; không xả log, không dựng số.

Mẫu bắt buộc: [RESEARCH_CHECKPOINT_TEMPLATE](../templates/RESEARCH_CHECKPOINT_TEMPLATE.md). Một checkpoint không có phát hiện mới có thể chỉ ghi record delta rỗng và không tạo commit trung tâm thừa.

## 5. Kiến trúc sổ đóng góp trong repo đề tài
Khởi tạo ở **repo nghiên cứu**, không tạo các kết quả giả trong repo kinh nghiệm. Nếu dự án đã có cấu trúc tương đương, ánh xạ và giữ source of truth; không phá cấu trúc hiện có. Cấu trúc mặc định:

    research/
      PORTFOLIO.md
      contributions/
        README.md
        F-<unique-id>-<slug>.md
      checkpoints/
        README.md
        CP-<unique-id>.md
      paper-plans/
        README.md
        P-<unique-id>-<slug>.md (khi cần hồ sơ chi tiết)

Tạo ID ổn định, duy nhất trong project (dùng project namespace/ngày/owner hoặc ID đã có để tránh va chạm giữa phiên). Tên file dùng slug ngắn. Một finding = một claim hoặc insight có thể tham chiếu độc lập; không chia từng phép biến đổi tầm thường để tăng số lượng. Nhiều biến thể của cùng claim là revision hoặc ID có quan hệ rõ; không ghi đè kết quả cũ. Sổ index xếp hạng theo tầm quan trọng, có tóm tắt một dòng và đường dẫn; proof/experiment đầy đủ nằm ở file gốc.

Mẫu: [CHECKPOINTS_INDEX_TEMPLATE](../templates/CHECKPOINTS_INDEX_TEMPLATE.md), [CONTRIBUTIONS_INDEX_TEMPLATE](../templates/CONTRIBUTIONS_INDEX_TEMPLATE.md), [FINDING_TEMPLATE](../templates/FINDING_TEMPLATE.md), [PAPER_PLAN_TEMPLATE](../templates/PAPER_PLAN_TEMPLATE.md). Mỗi dự án có một index chuẩn (hoặc phân vùng rõ và roll-up chung); khi nhiều agent, phân công file/ID, đồng bộ trước commit và hợp nhất có kiểm toán.

## 6. Phân loại và xếp hạng từng finding
Ghi đủ các trục độc lập, không gộp thành một con số giả chính xác.

| Trục | Giá trị / ý nghĩa |
|---|---|
| Type | IDENTITY / LEMMA / THEOREM / PROOF_TECHNIQUE / CONJECTURE / MECHANISM / ALGORITHM / EMPIRICAL / COUNTEREXAMPLE / LIMITATION / NEGATIVE_RESULT / ENGINEERING / OTHER |
| Scientific importance | I0–I4 (bảng dưới), hoặc UNKNOWN; giải thích tại sao |
| Novelty | KNOWN (trích nguồn), UNCERTAIN (chưa kiểm), DISTINCT_RELATIVE_TO_SEARCH (đã đối chiếu tài liệu thực tế); không tuyên bố priority toàn cầu |
| Evidence | HYPOTHESIS / DERIVED_UNCHECKED / PROVED / NUMERICALLY_SUPPORTED / EMPIRICALLY_SUPPORTED / DISPROVED / SUPERSEDED / INVALIDATED / UNKNOWN; ghi independent check và giới hạn |
| Paper role | CORE / SUPPORT / APPENDIX / BACKGROUND / FUTURE_WORK; một finding có thể có vai trò khác nhau trong các paper, ghi theo P-ID |
| Dependency | IDs trực tiếp cần thiết (requires), supports, generalizes, special-case-of, contradicts, supersedes, shares-evidence-with |
| Readiness | G0–G6 của **paper candidate**, không phải của từng lemma; mỗi finding ghi việc còn thiếu và bằng chứng |

| Mức | Ý nghĩa tầm quan trọng, không phải rank hội nghị |
|---|---|
| I4 — Breakthrough potential | Có khả năng thay đổi cách hiểu/giải một vấn đề quan trọng, kết quả tổng quát hoặc insight rất sâu; cần chứng cứ mạnh |
| I3 — Major | Đóng góp cốt lõi đáng kể, có thể làm trục chính của paper nếu đủ novelty và evidence |
| I2 — Substantive | Kết quả có giá trị rõ, hỗ trợ cơ chế hoặc có phạm vi độc lập hẹp |
| I1 — Supporting | Bổ đề, tính chất, cải tiến nhỏ, chi tiết cần cho chứng minh/hiệu quả/tái lập |
| I0 — Context / archive | Kết quả đã biết, ghi chú bối cảnh hoặc kết quả không còn dùng làm đóng góp chính |
| UNKNOWN | Chưa đủ thông tin để đánh giá, không tự mặc định thấp |

Tầm quan trọng đo ý nghĩa khoa học, không đo độ khó chứng minh hay độ dài công thức. Một phản ví dụ có thể là I4; một định lý dài có thể là I1. Kết quả known vẫn có thể quan trọng cho lập luận, không được nhận là mới. Khi đổi mức, ghi lý do và evidence mới. Không dùng mức I3/I4 để suy rank A/A* hoặc xác suất accept. Duy trì bảng nhìn nhanh theo I4→I0, các bộ lọc theo loại/novelty/evidence/role, và hàng chờ xác minh. Mỗi card phải đủ để người khác đọc trong vài phút và truy nguyên bằng chứng đầy đủ.

## 7. Từ findings đến portfolio paper: đóng gói khoa học, không chia vụn
Ở mỗi checkpoint có thay đổi liên quan, cập nhật các paper candidate theo câu hỏi và central claim, không chỉ nhóm theo tên thuật toán. Lập dependency graph: nếu F3 cần F1 và F2 thì một paper dùng F3 phải bao gồm hoặc trích dẫn đủ F1/F2; không bỏ phần thiết yếu chỉ để rút paper. Với mỗi P-ID ghi danh sách ID làm CORE/SUPPORT/APPENDIX/BACKGROUND, claim closure, evidence còn thiếu, overlap với P-ID khác, novelty/impact và gate. Có thể đề xuất nhiều phương án và ghi đánh đổi.

- **Workshop / công trình phạm vi hẹp:** chọn một tập finding nhỏ nhưng hoàn chỉnh, có câu hỏi khoa học tự đứng được và bằng chứng đủ cho phạm vi đó; cân nhắc workshop phù hợp. Không coi workshop của hội nghị A/A* tự động có cùng rank; kiểm đúng năm/track/rank và mức phù hợp khoa học. Xác minh archival/non-archival khi cần xác định novelty hoặc overlap.
- **Paper rank A hoặc A* / NeurIPS main track:** ưu tiên tập hợp các finding liên quan thành đóng góp có tầm quan trọng lớn, lý thuyết tổng quát hoặc cơ chế/thuật toán rõ ràng, các kết quả phụ củng cố central claim, bằng chứng đủ mạnh theo dạng đóng góp. Không thêm finding không liên quan để làm paper có vẻ lớn.
- **Nhiều paper độc lập ngang cấp:** nếu mỗi nhóm insight có câu hỏi, central claim, novelty, evidence và giá trị riêng, đề xuất nhiều paper ngang cấp; ghi dependency/overlap và credit rõ. Nếu cùng central claim, chỉ khác dataset, hyperparameter, cách trình bày hoặc biến thể nhỏ thì hợp nhất, không salami slicing.
- **Hợp nhất hoặc tách:** lập ma trận overlap theo claim/định lý/thuật toán/data/figure, phân biệt dùng chung phương pháp nền với trùng đóng góp. Kiểm rằng từng paper vẫn có ý nghĩa nếu paper kia không tồn tại (trừ phụ thuộc được trích hợp lệ), không double-count G6. Ghi rõ nguồn và credit; không giấu overlap, đóng góp đã công bố hay gửi trùng.
- **Lựa chọn cuối:** ưu tiên khoa học và tính khả thi; báo rõ nên giữ ý nào làm core, đưa appendix, lưu cho hướng sau, hoặc không dùng. Chỉ gợi ý venue/rank sau khi kiểm rank/track, tiêu chí khoa học và mức phù hợp; không gọi một workshop chắc chắn rank A, không suy xác suất accept từ điểm importance. Không tự nộp. Khi người dùng muốn viết paper, cung cấp bản đồ lựa chọn theo P-ID và F-ID, dẫn tới chứng minh/experiment thật và rủi ro, để người dùng ra quyết định nhanh.

## 8. Khôi phục, cập nhật và kiểm tra độ phủ
Khi mở phiên mới: xác minh HEAD, đọc checkpoint mới nhất và pending receipts để tái dựng active set từ increment remote mới nhất đã xác minh, không chỉ checkpoint cuối chu kỳ; mở incident hoặc hồ sơ liên quan khi có thay đổi. Không dựa vào lời kể trong chat. Với dự án cũ, backfill có giới hạn theo repo/nhánh được phép, đi từ commit history, proof ledgers, notes, frozen experiments và raw outputs; bảo toàn nguồn, ưu tiên insight có giá trị, ghi phần chưa truy cập, không giả định đã đọc hết. Không chuyển tìm kiếm tài liệu/ý tưởng thành công việc nền vô hạn. Nếu thiếu công cụ/permission, làm phần khả thi, báo blocker và lưu trạng thái.

Checkpoint sau 3 bước hoặc ranh giới bắt buộc phải có: phạm vi nguồn thực sự đã xét, ID mới/cập nhật/hợp nhất/invalidated, incident mới và fix/guard, findings mới theo I0–I4 và evidence, thay đổi paper plans, phần chưa xét/pending, commit/receipt đã xác nhận, hành động tiếp theo. Số đếm từ index/delta, không ước lượng. Tự kiểm không sót hồ sơ, không trùng claim, không kết quả giả, không trùng task hoặc bỏ sót kết quả mới. Cơ chế này tăng khả năng truy nguyên và chọn paper, không bảo đảm mọi khám phá sẽ thành paper A*.

## 9. Tích lũy đánh giá chất lượng công trình
Tại checkpoint có thay đổi claim/evidence/prior art, cập nhật assessment của P-ID theo [chuẩn NeurIPS](neurips-readiness-assessment.md): panel, anchor, T70, forecast riêng và lý do thay đổi. Giữ snapshot cũ có provenance; không ghi assessment riêng của đề tài về ReGuide.

## 10. Checkpoint trước ngắt phiên và tiếp tục tự chủ
Ngoài checkpoint thông thường, ghi trạng thái khôi phục trước cạn token/context/budget, lưu mục tiêu, gate/forecast, bước vừa kiểm chứng, next action chính xác, job ID/hash/status, nguồn, pending sync và blocker. Khi phiên thực thi thực sự được khôi phục, đọc checkpoint rồi đối chiếu job/artifact trước khi tự chạy tiếp; không chờ prompt cho mỗi vòng, không chạy lại kết quả hợp lệ. Xem master prompt §1.2 và #64–66. Ghi N (mặc định 3) và k/N chu kỳ thực chất, tách biệt cadence 3 bước/30 phút; lưu controller/chat, ID task hourly duy nhất, phút/timezone/recurrence/next occurrence đã xác minh, portfolio/candidate ID, commit claim, evidence cursor, pending Claude/job, next action và mốc bỏ qua nếu quan sát được. Khi user yêu cầu tiếp quản, khôi phục latest checkpoint theo [ReImple AGENTS](https://github.com/lhaochen118-ship-it/ReImple/blob/main/AGENTS.md); không tạo successor, không đổi/hủy lịch do kết thúc lượt hoặc blocker. Không coi mốc dự kiến là bằng chứng thực thi.
