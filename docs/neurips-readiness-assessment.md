# Chuẩn đánh giá chất lượng khoa học và triển vọng NeurIPS

Chỉ thị thực thi hiện hành trên ReGuide main. Nguồn: yêu cầu người dùng ngày 21/12/2026 về việc định nghĩa rõ mục tiêu “xứng đáng 70% được accept tại NeurIPS”. Áp dụng cho mọi proposed method/candidate; không tạo bộ phiên bản riêng. [Master prompt](autonomous-research-agent.md) và [working rules](working-rules.md) quy định các gate; tài liệu này sở hữu quy trình đối chiếu và đánh giá.

## 1. Mục tiêu và cách hiểu đúng
Hãy phát triển công trình đến mức có đóng góp khoa học quan trọng, nguyên bản, đúng đắn và được kiểm chứng đủ mạnh để một reviewer am hiểu, khó tính nhưng công tâm có lý do thuyết phục để khuyến nghị Accept tại NeurIPS main track. Mục tiêu dài hạn và khát vọng accept được xác định tại [master prompt §0](autonomous-research-agent.md#0-mission-authority-and-invariants); phần dưới quy định cách đánh giá T70 và dự báo có căn cứ, không đặt một mục tiêu thứ hai. Không cố chấm điểm cao để đạt mục tiêu. Đánh giá trung thực cả kết quả tích cực lẫn hạn chế; không tự hạ đánh giá chỉ vì bài do AI hỗ trợ.

Phân biệt ba đại lượng:
- **Giá trị khoa học:** kết quả thay đổi điều gì trong hiểu biết hoặc khả năng giải quyết một bài toán, mức độ mới, phạm vi, độ sâu và bằng chứng.
- **T70 — chuẩn chất lượng nội bộ tham vọng:** hồ sơ đạt các điều kiện tại §5; đây là cổng phấn đấu cho một bài có triển vọng mạnh, không phải xác suất 70% hay chuẩn chính thức của NeurIPS.
- **P(accept):** dự báo quyết định thực tế của NeurIPS đúng năm, track, dạng đóng góp và bản manuscript được đánh giá. Chỉ báo số khi có cơ sở dự báo có thể kiểm toán; reviewer, AC, fit, đối thủ và biến động giữa năm vẫn tạo bất định. Không đồng nhất ba đại lượng.

## 2. Lập bộ paper đối chiếu (reference panel)
Trước chọn hướng, làm screening nhanh; sau khi hình thành central claim, lập panel đầy đủ; cập nhật khi có prior art mới và trước G5/G6. Chọn theo liên quan khoa học, không theo độ dễ thắng. Ghi tiêu chí đưa vào/loại ra và ngày tìm trước khi chấm chất lượng của mình.

Mặc định hướng tới 12–20 công trình thực sự liên quan khi đủ nguồn, ưu tiên chất lượng và độ phủ; không lấy số lượng làm gate máy móc. Panel có thể chồng nhóm, đếm mỗi paper duy nhất một lần:
- 3–5 công trình gần nhất về bài toán, cơ chế hoặc định lý; bao gồm bài gốc (nếu có), phương pháp tương đương tiềm tàng, baseline đơn giản mạnh và đối thủ trực tiếp mới nhất. Không loại bỏ preprint hoặc paper rank thấp nếu gần nhất.
- 3–5 paper NeurIPS main-track đã accept cùng dạng đóng góp và lĩnh vực, gồm bài điển hình (không chỉ spotlight/oral), bài có tầm ảnh hưởng hoặc độ sâu cao; thêm ICML/ICLR và A* khác khi liên quan.
- Công trình tiêu biểu ở hội nghị rank A, B và tạp chí Q1 liên quan, ưu tiên 1–3 mỗi nhóm nếu có; không lấp nhóm bằng paper không liên quan. Journal paper dài hơn cần so phần đóng góp tương ứng, không đếm số trang hay theorem.
- Một số bài nền tảng/đột phá có ý nghĩa với proposed method, dù cũ hay chưa có rank; 2–4 bản submission bị reject/borderline tương đồng nếu review/decision được công khai hợp lệ. Không tìm danh tính tác giả ẩn danh hay review của submission đang được bảo mật. Không bịa rejected cohort nếu không có.
- Tìm từ khóa theo hiện tượng, mục tiêu, công thức, assumptions, cơ chế, citation chain và tên thay thế; cập nhật công trình mới nhất. Nếu một nhóm thiếu, ghi rõ số có thật, lý do và ảnh hưởng tới độ tin cậy; không gán rank hoặc status đoán.

**Nguồn xác minh:** proceedings/PMLR/NeurIPS/OpenReview hoặc trang chính thức của publisher; DOI/URL, title, author, year, track và quyết định thực tế. Xác minh A*/A/B theo [ICORE conference portal](https://portal.core.edu.au/conf-ranks/) và edition/year; Q1 theo [JCR](https://clarivate.libguides.com/jcr/) hoặc nguồn quartile phù hợp được nêu rõ, năm và subject category (không trộn JIF/JCI/SJR). Rank là thuộc tính venue/journal, không phải điểm từng bài, Q1 không tương đương A*. Workshop không thừa hưởng rank hội nghị mẹ. Nếu chưa xác minh, dùng UNKNOWN. Đọc toàn văn và phần chứng minh/experiment liên quan cho đối thủ gần nhất và anchor chính; abstract-only chỉ dùng sàng lọc, không kết luận vượt paper hoặc novelty từ abstract.

## 3. Đánh giá đóng góp thực chất
Với mỗi central claim và F-ID, trả lời có bằng chứng:
1. Bài toán có tầm quan trọng gì đối với cộng đồng AI? Nếu giải được, điều gì thay đổi? Ai có thể áp dụng, xây tiếp hoặc thay đổi cách nghiên cứu? Tránh phóng đại ứng dụng chưa kiểm.
2. Khác gì với 3–5 công trình gần nhất? Nêu exact theorem, algorithm, assumption, objective, guarantee, regime, evidence; thử reduction hai chiều và special cases. Kết hợp đã biết chỉ có giá trị nếu tạo insight/lợi ích không tầm thường.
3. Độ sâu khoa học: giải thích cơ chế, định lý/cận mới có ý nghĩa, điều kiện yếu hơn, generalization, lower bound, phản ví dụ quan trọng, phương pháp mới, negative result hoặc insight thực nghiệm có sức giải thích. Không chấm theo công thức dài, số theorem hay số lượng benchmark.
4. Độ lớn và phạm vi lợi ích: đo hiệu quả thực tế, uncertainty, matched resources, trade-offs và trường hợp thất bại nếu claim thực nghiệm/kỹ thuật. Với theory, so sức mạnh định lý, miền giả thiết, sharpness, proof correctness và hệ quả; không bắt buộc SOTA hoặc GPU nếu không liên quan. Với concept/negative/use-inspired, đánh theo dạng đóng góp thực tế.
5. Chất lượng bằng chứng: claim-evidence closure, frozen confirmatory tests khi phù hợp, proof audit, strong baselines, robustness, ablation/counterexample, reproducibility, limits và ethics. Tách observed/derived/proved/unknown; không tính kế hoạch là bằng chứng đã có.
6. Counterfactual: nếu bỏ proposed method hoặc bỏ claim chính, nghiên cứu còn đóng góp gì? Reviewer có thể coi đây là incremental, known hoặc engineering-only không? Nêu lý do mạnh nhất để reject và cách kiểm chứng bác lại.
7. Kết luận theo từng anchor: stronger / comparable / weaker / incomparable / unknown, riêng từng trục và phạm vi; mỗi nhận xét dẫn trang, định lý, bảng hoặc kết quả kiểm. Không biến thắng một chỉ số thành thắng cả paper, không bắt buộc thắng mọi anchor. So chất lượng nghiên cứu tại thời điểm đánh giá và xét khác biệt thời đại/nguồn lực; citations hậu công bố chỉ là tín hiệu bổ sung, không phải novelty hay acceptance.

Dùng [assessment template](../templates/NEURIPS_ASSESSMENT_TEMPLATE.md) trong repo đề tài, lưu các references và ma trận đối chiếu có bằng chứng. Chấm theo nội dung trước khi nhìn rank/decision khi khả thi; không để danh tiếng tác giả/venue hoặc mong muốn của người dùng chi phối. Chỉ tái chạy baseline nếu cần dữ kiện quyết định và chưa có số reported tương thích.

## 4. Rubric có điểm neo
Khi cần xác minh rubric, chỉ đọc phần tiêu chí khoa học, dạng đóng góp và thang điểm liên quan trong [NeurIPS reviewer guidelines](https://neurips.cc/Conferences/2026/ReviewerGuidelines), đúng năm/track; tái dùng nguồn đã xác minh nếu không đổi theo [quy tắc #63](working-rules.md#research-relevance). Nguồn đã kiểm tra ngày 21/12/2026. Bốn trục dưới đây theo form 2026; các mô tả neo là hướng dẫn nội bộ, không phải điểm chính thức của venue.

| Trục | 1 — Poor | 2 — Fair | 3 — Good | 4 — Excellent |
|---|---|---|---|---|
| Quality | Sai trọng yếu/không có bằng chứng | Có phần đúng nhưng thiếu kiểm chứng chính | Claim đúng và có bằng chứng đủ phạm vi | Kiểm chứng đặc biệt mạnh, robust, không còn điểm yếu trọng yếu |
| Clarity | Không hiểu hoặc không tái lập được | Thiếu định nghĩa/giao thức chính | Lập luận rõ, tái lập được | Chính xác, dễ kiểm tra, artifacts và giới hạn xuất sắc |
| Significance | Tầm ảnh hưởng không rõ hoặc không đáng kể | Lợi ích hẹp, incremental chưa thuyết phục | Đóng góp có giá trị đáng kể cho một vấn đề quan trọng | Có insight sâu/giá trị cao, mở khả năng mới hoặc thay đổi hiểu biết rõ rệt |
| Originality | Known hoặc tương đương đã có | Thay đổi nhỏ, novelty thiếu căn cứ | Đóng góp mới thực chất so closest work | Insight đặc biệt mới, cơ chế hoặc kết quả khó quy về prior art |

UNKNOWN khi không đủ bằng chứng. Không bù Quality/Originality yếu bằng Clarity hay significance kỳ vọng. Điểm significance và originality phải có paper anchor cụ thể; điểm 4 không đòi mọi loại đóng góp đều có định lý hoặc đều thắng benchmark. Theo contribution types chính thức, đánh Theory, General, Use-Inspired, Concept & Feasibility, Negative Results bằng tiêu chí phù hợp. Chấm overall 1–6 (năm 2026: 6 Strong Accept, 5 Accept, 4 Borderline Accept, 3 Borderline Reject, 2 Reject, 1 Strong Reject), confidence 1–5 có lý do; cập nhật thang nếu venue đổi. Không quy điểm thành phần trăm.

## 5. Cổng chất lượng T70 (nội bộ, không phải xác suất)
Ở giai đoạn trước bản thảo, đánh giá hồ sơ bằng chứng, không giả định clarity của manuscript chưa viết. Có thể đạt PROVISIONAL_T70 trên nội dung kỹ thuật; T70_PASS chỉ sau audit manuscript ở G6. Thực hiện ít nhất ba góc phản biện độc lập về toán/novelty, thực nghiệm hoặc evidence, significance/clarity/ethics; một tổng hợp AC-style. Nếu chỉ cùng model, ghi phụ thuộc và không gọi là reviewer độc lập thực sự. Review packet không kèm target điểm/xác suất, author self-score hoặc kết luận trước; đánh anchor bằng cùng rubric khi khả thi. Không thao túng review thật.

T70_PASS đòi tất cả:
- Central claim quan trọng và mới thực chất, significance ít nhất 3 với đối chiếu cụ thể chứng minh giá trị đáng kể, originality ít nhất 3; ít nhất một trong hai trục đạt 4, hoặc cả hai đạt 3 vững và hội đồng mô phỏng giải thích bằng anchor vì sao kết hợp này vượt ngưỡng accept thuyết phục. Không coi số 4 là điều kiện chính thức của NeurIPS.
- Quality và Clarity ít nhất 3, không còn fatal/major unresolved concern làm suy yếu claim chính, không có UNKNOWN trọng yếu. Tất cả claim chính đủ evidence theo dạng đóng góp, phù hợp scope và reproducible.
- So với các bài NeurIPS/A* điển hình gần nhất: ít nhất tương xứng về giá trị và mức chặt chẽ ở các trục thiết yếu; có lợi thế khoa học riêng được chứng minh hoặc đóng góp khác đủ ý nghĩa. Đối chiếu A/B/Q1 không được chọn yếu để dễ thắng. Mọi điểm yếu thực chất phải được giải thích hoặc sửa; không cần thắng từng paper/metric.
- Review mô phỏng median overall >=5, không có reject-level (1–3) chưa giải quyết có căn cứ; mọi borderline 4 và bất đồng trọng yếu được tổng hợp, giải quyết hoặc ghi residual risk. Chỉ cùng model thì ghi giới hạn độc lập. Đánh giá human review nếu có quyền và thực tế.
- Hoàn tất novelty/overlap, evidence, limitations và G6, gồm kiểm bản thảo và gói tái lập; không chỉ dựa vào so sánh paper gốc hoặc paper rank B. Nếu panel chưa đủ anchor chính thì T70_INSUFFICIENT_EVIDENCE.

Nhãn: T70_NOT_MET / T70_INSUFFICIENT_EVIDENCE / PROVISIONAL_T70 / T70_PASS. T70_PASS chỉ nói chuẩn chất lượng tham vọng đã đạt, không chứng minh P(accept)>=0.70. Khi chưa đạt, chỉ ra bottleneck và 1–3 việc có khả năng nâng chất lượng cao nhất, expected information gain và điều kiện dừng. Không thêm thí nghiệm/phức tạp toán vô ích để mua điểm. Cập nhật điểm và hướng tiếp theo trong ranked portfolio.

## 6. Dự báo khả năng accept: định lượng có kiểm toán
Định nghĩa outcome là được nhận main track tại năm mục tiêu của **bản manuscript hiện tại**, không phải workshop hoặc phiên bản giả định. Báo separately dự báo hiện tại vs conditional sau các sửa đổi; không gộp probability giữa các paper.

A. **CALIBRATED:** nếu đủ dữ liệu công khai hợp lệ, lập tập comparable NeurIPS submissions gồm accepted và rejected, phân theo năm/track/topic/contribution type; tránh publication/survivorship bias (rejected opted-in có thể không đại diện), trùng revised submissions, leakage của quyết định/reviewer scores. Đánh giá manuscript bằng thông tin có trước quyết định; nếu dùng score review thật để mô hình hóa thì không dùng kết quả đó thay cho score mô phỏng nếu chưa validate tương ứng. Freeze sampling và features, train/validation/test độc lập theo paper/year, kiểm calibration bằng reliability, Brier/log loss, uncertainty và base-rate sensitivity; báo N, số accept/reject, split, sai số, hạn chế. Không dùng chỉ accepted panel để tính probability. Không xây mô hình giả nếu dữ liệu không đủ.
B. **EXPERT_JUDGMENT:** khi không có calibration đáng tin, có thể đưa một khoảng ước lượng thô và lý do nếu thực sự đủ căn cứ từ panel, independent review, scope, evidence và venue fit. Ghi rõ “phán đoán chủ quan, chưa hiệu chuẩn”; dùng khoảng rộng, sensitivity đối với yếu tố không biết, không giả precision. Không dựa vào rank, đếm số paper thắng, tự chấm điểm hay số reviewer đồng ý để chuyển trực tiếp thành phần trăm. Nếu chưa có expert đủ độc lập hoặc nguồn chính chưa đọc, ưu tiên C.
C. **NOT_ESTIMABLE:** thiếu manuscript/evidence/anchor hoặc không có căn cứ cho số; báo verdict định tính và bằng chứng còn thiếu. Không dùng 70% làm số mặc định, không giả ước lượng để làm hài lòng người dùng.

Mục tiêu 70–90%: báo rõ đã đạt **chuẩn chất lượng T70** chưa và riêng liệu **dự báo có căn cứ hỗ trợ >=70%** hay không. Nếu khoảng dự báo giao 70% hoặc đánh giá rất nhạy, ghi chưa đủ chắc để khẳng định đạt ngưỡng. Nếu chỉ expert judgment, nói rõ chủ quan kể cả khi khoảng trên 70%; không tuyên bố xác suất đã xác thực. Dự báo hiệu chuẩn với point estimate >=70% nhưng uncertainty lớn không được gọi là chắc chắn >=70%. Mục tiêu 90% là stretch, không phải điểm tự cấp. Không giả guarantee cho bất cứ manuscript nào.

## 7. Báo cáo bắt buộc và tích lũy
Tại G1/G2 cập nhật screening và novelty; G4 cập nhật panel/evidence, G5 phản biện, G6 audit cuối. Mỗi assessment lưu snapshot commit, ngày, paper ID/F-IDs, references thật, rank source, claim matrix, significance/novelty anchor, bốn trục, overall/confidence, disagreements, verdict T70, forecast type/range/limitations (hoặc NOT_ESTIMABLE), việc cải thiện và quyết định. Ghi chênh lệch từ assessment trước theo checkpoint. Dùng [review](../templates/REVIEW_TEMPLATE.md), [paper plan](../templates/PAPER_PLAN_TEMPLATE.md) và [portfolio](../templates/PORTFOLIO_TEMPLATE.md). Không cập nhật repo kinh nghiệm với nội dung nghiên cứu riêng. Mục đích là phát triển đóng góp có giá trị thực, không chạy theo rubric hoặc điểm số.

## 8. Mục tiêu journal Q1 khi được chỉ định
Nếu người dùng yêu cầu Q1 90% accept, chuyển mục tiêu đánh giá của công trình đó sang journal cụ thể, xác minh Q1 theo năm/category, scope, dạng article và tiêu chí review liên quan. Đối chiếu paper journal tiêu biểu và closest work, audit proof/evidence/reproducibility, phản biện và đánh giá mức phù hợp. T70 chỉ áp dụng cho NeurIPS, không quy score sang xác suất journal. Dự báo 90% phải có căn cứ riêng hoặc ghi NOT_ESTIMABLE; không coi Q1 hay G6 là bảo đảm accept. Tiếp tục cải tiến có giá trị trong phạm vi đã giao, hoặc ghi blocker/mục tiêu chưa xác minh theo master prompt §1.2.
