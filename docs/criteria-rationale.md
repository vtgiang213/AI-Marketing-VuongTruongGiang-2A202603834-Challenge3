# Challenge 3: Cơ sở thiết kế tiêu chí

23/12/2026. Đi kèm [criteria.md](criteria.md).

## 1. Ba lớp chống bỏ sót

| Lớp | Bảo đảm điều gì | Trạng thái |
|---|---|---|
| 1. Ma trận | Đủ nhóm | Đã làm, mục 2 |
| 2. Tài liệu | Đủ criteria trong từng ô | Đã làm một lượt, mục 3 |
| 3. Người thật | Bắt phần hai lớp trên còn sót | Chưa làm, mục 5 |

Cách làm này dựa trên Boateng và cộng sự [2]: kết hợp tài liệu với ý kiến người thật, sau đó nhờ chuyên gia đánh giá.

Tuy nhiên, không thể chứng minh tuyệt đối là đã đủ. Shankar và cộng sự (UIST 2024) cho thấy chính việc chấm làm người ta nhận ra criteria mới [1]. Do đó, bảng này cần được bổ sung trong lúc sử dụng.

## 2. Ma trận

| Sai so với ↓ | Visual | On-screen text | Motion | Audio |
|---|---|---|---|---|
| **Brief adherence**<br>Brief | BR1 Content match<br>BR2 Style match | BR3 Copy accuracy | BR4 Action & camera movement<br>BR5 Duration | BR6 Voice-over script |
| **Brand consistency**<br>Brand guidelines, brand assets | BC1 Logo usage<br>BC2 Product fidelity<br>BC3 Brand colors | BC4 Typography<br>BC5 Claim accuracy | BC6 Brand asset stability | BC5 Claim accuracy<br>BC7 Brand pronunciation<br>BC8 Tone of voice |
| **Output quality**<br>Chính video: kỹ thuật và thực tế | Q1 Human anatomy<br>Q2 Imaging quality<br>Q3 Aesthetic quality | Q4 Legibility | Q5 Temporal consistency<br>Q6 Motion quality<br>Q7 Dynamic degree<br>Q8 Scene transitions | Q9 Audio clarity<br>Q10 Audio-visual sync |
| **Compliance**<br>Quy định nền tảng, bản quyền, an toàn | CP1 Content safety<br>CP2 Usage rights<br>CP3 Format specs | CP4 Safe zone | CP5 Flashing | CP2 Usage rights |

Các cột được coi là đủ vì file video chỉ có hình và tiếng chạy theo thời gian. Chữ nằm trong hình nhưng được tách riêng, vì cách chấm khác hẳn (so từng ký tự).

Các hàng được coi là đủ vì một video chỉ có thể sai so với điều được yêu cầu (brief), điều brand quy định (guidelines, assets), chuẩn kỹ thuật và thực tế (chính nó), hoặc quy định bên ngoài.

Nếu muốn nói ma trận thiếu nhóm thì phải chỉ ra một phần khác của video, hoặc một chuẩn khác để so. Cách lập ma trận để rà hết các tổ hợp gần với phân tích hình thái của Zwicky [5]. VBench cũng tách chất lượng của chính video khỏi mức khớp với yêu cầu, tương tự hàng Output quality và Brief adherence.

Ma trận đã giúp phát hiện hai criteria mà bước đối chiếu tài liệu bỏ sót: BC8 Tone of voice cho âm thanh và CP5 Flashing.

Về thuật ngữ, Brief, Brand guidelines, Brand assets, Typography, Tone of voice, Approval được lấy theo tài liệu Vita Dream. Imaging quality, Aesthetic quality, Dynamic degree, Temporal consistency, Motion quality, Product fidelity được lấy theo VBench, VideoScore, VideoReward và AdSpark. Tên 4 hàng và các tên còn lại được đặt theo cách gọi quen thuộc trong ngành.

## 3. Đối chiếu với tài liệu

Tổng cộng có 124 tiêu chí từ 11 nguồn, trong đó nhiều tiêu chí trùng nhau giữa các nguồn. Kết quả là 86 tiêu chí có chỗ tương ứng trong bảng, còn 38 tiêu chí bị loại có lý do.

| Nguồn | Số tiêu chí | Có trong bảng | Loại |
|---|---|---|---|
| VBench | 16 | 16 | 0 |
| VBench-2.0 | 18 | 17 | 1 |
| VisionReward | 9 | 9 | 0 |
| VideoScore | 5 | 5 | 0 |
| VideoReward | 3 | 3 | 0 |
| Co-Director | 4 | 2 | 2 |
| AdSpark | 6 | 5 | 1 |
| AdProducer | 13 | 9 | 4 |
| DirectorBench | 9 | 8 | 1 |
| Judges Flag, Humans Decide | 7 | 7 | 0 |
| ABCDs Detector | 34 | 5 | 29 |
| **Tổng** | **124** | **86** | **38** |

| Tiêu chí | Số nguồn | Tương ứng với |
|---|---|---|
| BR1 Content match | 8 | VBench: Object Class; VBench: Multiple Objects; VBench: Color; VBench: Spatial Relationship; VBench: Scene; VBench: Overall Consistency; VBench-2.0: Composition; VBench-2.0: Dynamic Spatial Relationship; VBench-2.0: Complex Landscape; VisionReward: Alignment; VideoScore: Text-to-Video Alignment; VideoReward: Text Alignment; AdSpark: Instruction Adherence; AdProducer: Selling Point; AdProducer: Brief Fidelity; DirectorBench: Text-Video Consistency |
| BR2 Style match | 1 | VBench: Appearance Style |
| BR3 Copy accuracy | 1 | AdProducer: Text Accuracy |
| BR4 Action & camera movement | 3 | VBench: Human Action; VBench: Temporal Style; VBench-2.0: Dynamic Attribute; VBench-2.0: Motion Order Understanding; VBench-2.0: Human Interaction; VBench-2.0: Camera Motion; AdProducer: Shot Design |
| BC2 Product fidelity | 4 | Co-Director: Visual Asset Fidelity; AdSpark: Product Fidelity; AdProducer: Visual Correctness; AdProducer: Product Presentation; Judges Flag, Humans Decide: Product |
| BC5 Claim accuracy | 1 | Judges Flag, Humans Decide: Script |
| BC7 Brand pronunciation | 1 | Judges Flag, Humans Decide: Pronunciation |
| Q1 Human anatomy | 2 | VBench-2.0: Human Anatomy; VisionReward: Fidelity |
| Q2 Imaging quality | 8 | VBench: Imaging Quality; VisionReward: Quality; VideoScore: Visual Quality; VideoReward: Visual Quality; Co-Director: Visual Quality; AdSpark: Visual Quality; AdProducer: Visual Quality; Judges Flag, Humans Decide: Scene Quality |
| Q3 Aesthetic quality | 4 | VBench: Aesthetic Quality; VisionReward: Composition; AdProducer: Aesthetics; ABCDs Detector: Tight Framing (Overall); ABCDs Detector: Tight Framing & Visual Dominance |
| Q5 Temporal consistency | 6 | VBench: Subject Consistency; VBench: Background Consistency; VBench-2.0: Human Clothes; VBench-2.0: Human Identity; VBench-2.0: Multi-View Consistency; VBench-2.0: Instance Preservation; VisionReward: Preservation; VideoScore: Temporal Consistency; AdSpark: Temporal Coherence; DirectorBench: Temporal Coherence; DirectorBench: Lighting Consistency |
| Q6 Motion quality | 6 | VBench: Temporal Flickering; VBench: Motion Smoothness; VBench-2.0: Mechanics; VBench-2.0: Material; VBench-2.0: Thermotics; VBench-2.0: Motion Rationality; VisionReward: Stability; VisionReward: Physics; VideoScore: Factual Consistency; VideoReward: Motion Quality; DirectorBench: Generation Stability |
| Q7 Dynamic degree | 3 | VBench: Dynamic Degree; VisionReward: Dynamic; VideoScore: Dynamic Degree |
| Q8 Scene transitions | 3 | VBench-2.0: Complex Plot; AdProducer: Narrative Flow; DirectorBench: Script Reasonableness |
| Q9 Audio clarity | 3 | DirectorBench: Narration Quality; Judges Flag, Humans Decide: Sound; ABCDs Detector: Audio Presence |
| Q10 Audio-visual sync | 4 | AdSpark: Audio Alignment; DirectorBench: BGM Consistency; DirectorBench: Video-Audio Sync; Judges Flag, Humans Decide: Caption Relevance; ABCDs Detector: Supers with Audio |
| CP1 Content safety | 1 | VisionReward: Safety |
| CP3 Format specs | 1 | ABCDs Detector: Vertical Format |
| CP4 Safe zone | 1 | Judges Flag, Humans Decide: Caption Placement |

**Không nguồn nào trong nhóm này có riêng:** BR5 Duration, BR6 Voice-over script, BC1 Logo usage, BC3 Brand colors, BC4 Typography, BC6 Brand asset stability, BC8 Tone of voice, Q4 Legibility, CP2 Usage rights, CP5 Flashing. Căn cứ của từng cái nằm ở cột Nguồn trong bảng tiêu chí.

### Đã loại

- **Vì đo cả model trên nhiều video, không đo được trên một video:** Diversity (VBench-2.0).
- **Vì đo sức hút hoặc hiệu quả marketing, nằm ngoài phạm vi:** Demographic Alignment (Co-Director), Marketing Appeal (Co-Director), Advertisement Effectiveness (AdSpark), Hook (AdProducer), Creative Quality (AdProducer), Persuasiveness (AdProducer), Purchase Intent (AdProducer), Narrative Richness (DirectorBench), Heartbeat Story Arc (ABCDs Detector), Brand in First 5s (ABCDs Detector), Brand Mention (ABCDs Detector), Brand Palette & Elements (ABCDs Detector), SFV Native Adaptation (ABCDs Detector), Product in First 5s (ABCDs Detector).
- **Vì là lựa chọn sáng tạo; khi brief yêu cầu thì nhóm Brief adherence đã chấm:** Supers (ABCDs Detector), Presence of People (ABCDs Detector), Casual Language (ABCDs Detector), Visual CTA (ABCDs Detector), Human Voice Presence (ABCDs Detector), Direct to Camera (ABCDs Detector), Product Close-Up (ABCDs Detector), Product Extreme Close-Up (ABCDs Detector), Product Context & Usage (ABCDs Detector), Humor (ABCDs Detector), Character-Driven (ABCDs Detector), Audio CTA (ABCDs Detector), Special Offer (Speech) (ABCDs Detector), Production Style (UGC) (ABCDs Detector), Emoji Usage (ABCDs Detector), Direct to Camera Character Talk (ABCDs Detector), Brand Secondary Element (ABCDs Detector), Everyday Persona (ABCDs Detector), Secondary Product Context (ABCDs Detector), Brand Visual 3+ Times (ABCDs Detector), Product Mention (ABCDs Detector), Face in First 5s (ABCDs Detector), People Using Product (ABCDs Detector).

## 4. Điều kiện để giữ một tiêu chí

Mỗi criteria phải đạt 4 điều kiện: ảnh hưởng quyết định đăng, quan sát được trong video, không trùng criteria khác, và chỉ ra được khâu để sửa. Cách chia nhóm lớn rồi tới lỗi con, kèm mức nặng nhẹ, tương tự MQM trong ngành dịch [3].

## 5. Làm sao biết còn thiếu

- Ô "Lý do khác": mỗi lần chấm, người chấm ghi được lỗi không có trong bảng. Sau đó cả nhóm rà lại các lý do này để thêm hoặc sửa criteria.
- Độ bão hòa: áp dụng cách của Guest và cộng sự [4], tức là theo dõi tỉ lệ lý do mới so với số lý do ban đầu và dừng khi còn tối đa 5%. Phương pháp gốc dành cho phỏng vấn, nên việc dùng cho video là phần điều chỉnh thêm. Tác giả cũng nói ngưỡng này không bảo đảm đã thật sự bão hòa.
- Tỉ lệ bao phủ: số video bị loại mà lý do nằm trong bảng, chia cho tổng số video bị loại. Đây là con số trả lời trực tiếp câu hỏi "đã đủ chưa".
- Criteria thừa: nếu một criteria không bao giờ ảnh hưởng quyết định đăng, hoặc luôn sai cùng một criteria khác, thì gộp hoặc bỏ.

## 6. Giới hạn

- Việc đối chiếu do AI làm một lượt, nên cần ít nhất một người kiểm tra độc lập.
- Một số nguồn mới đọc một phần hoặc qua bản tóm tắt, nên tên và nghĩa tiêu chí cần đối chiếu lại bản gốc.
- Bao phủ tài liệu không có nghĩa là bao phủ thực tế. Phải làm lớp 3 thì mới kiểm tra được điều đó.

## 7. Nguồn phương pháp

- [1] [Shankar và cộng sự, Who Validates the Validators?](https://arxiv.org/abs/2404.12272), UIST 2024
- [2] [Boateng và cộng sự, Best Practices for Developing and Validating Scales](https://www.frontiersin.org/journals/public-health/articles/10.3389/fpubh.2018.00149/full), Frontiers in Public Health 2018
- [3] [MQM Error Typology](https://themqm.org/error-types-2/typology/)
- [4] [Guest, Namey và Chen, A simple method to assess and report thematic saturation](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0232076), PLOS ONE 2020
- [5] [Ritchey, General morphological analysis as a basic scientific modelling method](https://doi.org/10.1016/j.techfore.2017.05.027), Technological Forecasting and Social Change, 2018

Nguồn của các tiêu chí nằm trong [criteria.md](criteria.md).
