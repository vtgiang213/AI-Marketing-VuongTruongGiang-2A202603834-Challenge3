# Challenge 3: Bảng tiêu chí chấm video thương hiệu do AI tạo

Bộ đánh giá trả lời một câu hỏi: video này đã publish-ready cho nền tảng đã chọn chưa, không cần sửa gì thêm?

Phạm vi đánh giá là chất lượng video AI tạo ra và mức đúng brand. Bộ đánh giá không chấm video có hay hoặc có bán được hàng hay không.

## 0. Một lõi chung, thay phần đầu vào

Chỉ có một bộ đánh giá duy nhất. Khi đổi nền tảng hay thương hiệu, chỉ cần đổi dữ liệu đưa vào, không đổi criteria hay code.

| Thành phần | Chứa gì | Đổi khi nào |
|---|---|---|
| **Lõi chấm** | 29 tiêu chí, cách ra quyết định, cách ghi lỗi | Khi kiểm chứng cho thấy lõi chấm sai |
| **Hồ sơ nền tảng** | Tỉ lệ khung, độ phân giải, safe zone, nhãn AI, giới hạn dễ chạm, khác biệt giữa quảng cáo và bài thường | Đổi nền tảng, hoặc nền tảng đổi quy định |
| **Brand** | Brand guidelines và brand assets trên Vita Dream | Đổi thương hiệu |
| **Brief** | Thông điệp, chữ, thời lượng, nền tảng, **mục đích đăng** (bài thường, quảng cáo hoặc cả hai) | Mỗi video |

- Brief adherence, Brand consistency và Output quality chỉ cần chấm một lần cho mỗi video. Nếu đăng thêm nền tảng khác thì chỉ chạy lại Compliance.
- Mỗi nền tảng có kết quả riêng. Ví dụ cùng một video có thể đăng được trên Facebook Feed nhưng chưa đăng được trên Reels.
- Bản cắt lại (ví dụ từ 9:16 sang 4:5) được coi là một video mới. Do đó phải chấm lại từ đầu, vì logo hoặc chữ có thể bị cắt.
- Trong hồ sơ, vi phạm điều bắt buộc là Chặn, còn vi phạm điều khuyến nghị là Cảnh báo. Mục nào chưa xác minh thì ghi "chưa chấm được", không tự đoán.

Bốn hồ sơ đầu tiên nằm trong `platform_profiles.json`:

| | TikTok In-Feed | Facebook Feed | Instagram Reels | YouTube Shorts |
|---|---|---|---|---|
| Tỉ lệ nên dùng | 9:16 | 4:5 | 9:16 | 9:16 |
| Giới hạn dễ chạm | File ≤ 500 MB | Không có | Không có | < 60 giây (khuyến nghị) |
| Safe zone | Có file mẫu, chưa lấy số đo | Trang nguồn không nêu | Tránh 14% trên, 35% dưới, 6% mỗi bên | Có file mẫu, chưa lấy số đo |
| Nhãn AI | Bắt buộc bật | Chưa xác minh | Chưa xác minh | Tùy khu vực, có nêu Việt Nam |
| Nguồn | [1], [12] | [19] | [15] | [16], [17], [18] |

Thời lượng được chấm theo brief. Nếu brief ghi mức cứng ("tối đa 15 giây") mà video vượt thì Chặn. Ngược lại, nếu brief chỉ ghi thời lượng mong muốn thì lệch chỉ bị cảnh báo. Hồ sơ chỉ giữ giới hạn mà video marketing có thể thật sự vượt, bỏ các mức trần kỹ thuật quá lớn.

Bảng trên là yêu cầu cho quảng cáo. Mỗi hồ sơ ghi thêm chỗ bài đăng thường có yêu cầu khác:

| Nền tảng | Bài đăng thường khác ở đâu | Nguồn |
|---|---|---|
| TikTok | Gắn nhãn khi nội dung AI có bối cảnh hoặc người trông như thật | [20] |
| Facebook | Khuyên dùng MP4 hoặc MOV, các mục khác chưa xác minh | [23] |
| Instagram Reels | Khuyên dùng 9:16. Mức tối đa 300 MB và tối thiểu 3 giây mới xác nhận cho đăng qua API | [24] |
| YouTube Shorts | Vuông hoặc dọc, tối đa 3 phút. Khai báo nội dung AI trông như thật | [21], [22] |

Mục đích "cả hai" gồm trường hợp đăng bài lên Page rồi đẩy quảng cáo chính bài đó. Khi đó video phải đạt cả hai phần, chỗ nào khác nhau thì theo yêu cầu chặt hơn.

Với nhạc trên Facebook và Instagram, không được dùng cho mục đích thương mại nếu chưa có quyền [25]. Criteria CP2 kiểm tra việc này.

## 1. Khung tiêu chí

Mọi lỗi đều nằm ở **một phần của video** (cột) và sai so với **một chuẩn** (hàng). Lý do chọn khung này nằm trong [criteria-rationale.md](criteria-rationale.md).

| Sai so với ↓ | Visual | On-screen text | Motion | Audio |
|---|---|---|---|---|
| **Brief adherence**<br>Brief | BR1 Content match<br>BR2 Style match | BR3 Copy accuracy | BR4 Action & camera movement<br>BR5 Duration | BR6 Voice-over script |
| **Brand consistency**<br>Brand guidelines, brand assets | BC1 Logo usage<br>BC2 Product fidelity<br>BC3 Brand colors | BC4 Typography<br>BC5 Claim accuracy | BC6 Brand asset stability | BC5 Claim accuracy<br>BC7 Brand pronunciation<br>BC8 Tone of voice |
| **Output quality**<br>Chính video: kỹ thuật và thực tế | Q1 Human anatomy<br>Q2 Imaging quality<br>Q3 Aesthetic quality | Q4 Legibility | Q5 Temporal consistency<br>Q6 Motion quality<br>Q7 Dynamic degree<br>Q8 Scene transitions | Q9 Audio clarity<br>Q10 Audio-visual sync |
| **Compliance**<br>Quy định nền tảng, bản quyền, an toàn | CP1 Content safety<br>CP2 Usage rights<br>CP3 Format specs | CP4 Safe zone | CP5 Flashing | CP2 Usage rights |

Video được chấm ở từng criteria để biết cụ thể lỗi gì. Khi có ít video thì thống kê theo 4 hàng.

## 2. Cách ra quyết định

Bộ đánh giá không dùng average score, vì điểm trung bình dễ che mất lỗi nhỏ. Trong khi đó, chỉ một sai sót nhỏ về logo, branding cũng có thể ảnh hưởng nghiêm trọng đến uy tín và gây thiệt hại kinh tế cho doanh nghiệp. Mỗi phát hiện thuộc một trong hai mức:

- Chặn: đối chiếu được với brief, file gốc, quy định bắt buộc hoặc số đo.
- Cảnh báo: có dấu hiệu cụ thể, user xem lại đúng timestamp đó rồi chốt.

Nếu không nêu được lỗi trái với điều gì thì không báo. Cảnh báo về brand, nội dung nhạy cảm và bản quyền bắt buộc phải được user xác nhận thì mới được đăng, còn cảnh báo thường có thể bỏ qua.

| Kết quả | Khi nào |
|---|---|
| **Not ready** | Có ít nhất một lỗi Chặn, hoặc người đã xác nhận một cảnh báo là lỗi |
| **Needs review** | Không có lỗi Chặn, còn cảnh báo chưa xử lý hoặc mục chưa chấm được |
| **Publish-ready (đề xuất)** | Không có lỗi Chặn, mọi cảnh báo đã xử lý, và người đã xem một lượt có tiếng |

Mỗi phát hiện ghi mã tiêu chí, timestamp, căn cứ và khâu nghi ngờ. Luật chi tiết cho từng criteria nằm ở [scoring-rules.md](scoring-rules.md).

Đáp án để so là quyết định của người. Trên Vita Dream có thể dùng tính năng Approval, kết quả là Approved hoặc Rejected [29].

## 3. Tiêu chí

### Brief adherence

| Mã | Tiêu chí | Câu hỏi | Phần video | Cách chấm | Mức cao nhất | Khâu nghi ngờ | Nguồn |
|---|---|---|---|---|---|---|---|
| BR1 | Content match | Đủ chủ thể, bối cảnh và chi tiết trong brief? | Visual | Tách brief thành từng ý, model chấm từng ý | Cảnh báo | Brief, prompt | [8], [9], [10], [11] |
| BR2 | Style match | Đúng phong cách hình ảnh brief yêu cầu? | Visual | Model chấm, người xem lại | Cảnh báo | Brief, prompt | [8] |
| BR3 | Copy accuracy | Chữ đúng từng ký tự so với brief, đủ dấu tiếng Việt? | On-screen text | OCR so với brief, model kiểm tra lại | Chặn | Prompt, typography, render | [4], [5], dấu tiếng Việt: tự thêm |
| BR4 | Action & camera movement | Đúng hành động, trình tự và chuyển động máy trong brief? | Motion | Model xem chuỗi frame | Cảnh báo | Brief, prompt | [4], [8], [11] |
| BR5 | Duration | Đúng thời lượng trong brief? | Motion | Code | Chặn | Tham số render | Tự thêm |
| BR6 | Voice-over script | Lời đọc đúng lời thoại được giao? | Audio | Transcribe rồi so với brief | Cảnh báo | Speech | [5] |

### Brand consistency

| Mã | Tiêu chí | Câu hỏi | Phần video | Cách chấm | Mức cao nhất | Khâu nghi ngờ | Nguồn |
|---|---|---|---|---|---|---|---|
| BC1 | Logo usage | Logo đúng file trong brand assets, đúng cách dùng trong guidelines? | Visual | Model so frame với file gốc | Chặn | Brand assets, reference, render | [3], [27] |
| BC2 | Product fidelity | Sản phẩm đúng hình dáng, màu, chi tiết so với ảnh trong brand assets? | Visual | Model so frame với ảnh gốc | Cảnh báo, bắt buộc xác nhận | Brand assets, reference, render | [3], [4], [5], [7] |
| BC3 | Brand colors | Màu đúng mã màu và cách dùng trong guidelines? | Visual | Code đo màu, model kiểm tra lại | Cảnh báo, bắt buộc xác nhận | Brand guidelines, prompt | [14], [27] |
| BC4 | Typography | Đúng font trong brand assets? | On-screen text | Model so với font gốc | Cảnh báo, bắt buộc xác nhận | Typography, brand assets | [14], [27] |
| BC5 | Claim accuracy | Mọi giá, ưu đãi, số liệu, công dụng đều có trong brief hoặc guidelines? | On-screen text, Audio | Model liệt kê từng thông tin rồi đối chiếu | Chặn | Prompt, brief | [4], [7] |
| BC6 | Brand asset stability | Logo và sản phẩm không biến dạng ở bất kỳ thời điểm nào? | Motion | Model so nhiều frame với file gốc | Cảnh báo, bắt buộc xác nhận | Render | [5], áp dụng cho logo: tự thêm |
| BC7 | Brand pronunciation | Đọc đúng tên brand, tên sản phẩm? | Audio | Transcribe, người nghe lại | Cảnh báo, bắt buộc xác nhận | Speech | [7], tiếng Việt: tự thêm |
| BC8 | Tone of voice | Giọng đọc, lời và nhạc hợp tone of voice trong guidelines? | Audio | Người, model gợi ý | Cảnh báo | Brand guidelines, speech, music | [27], áp dụng cho âm thanh: tự thêm |

### Output quality

| Mã | Tiêu chí | Câu hỏi | Phần video | Cách chấm | Mức cao nhất | Khâu nghi ngờ | Nguồn |
|---|---|---|---|---|---|---|---|
| Q1 | Human anatomy | Mặt, tay, cơ thể không biến dạng? | Visual | Model gắn cờ, người quyết định | Cảnh báo | Render | [6], [11] |
| Q2 | Imaging quality | Hình rõ, không mờ, nhiễu, cháy sáng? | Visual | Công cụ đo, model kiểm tra lại | Cảnh báo | Render | [6], [8], [9], [10] |
| Q3 | Aesthetic quality | Bố cục, ánh sáng dễ nhìn, chủ thể rõ? | Visual | Người, model gợi ý | Cảnh báo | Prompt, render | [4], [6], [8] |
| Q4 | Legibility | Chữ đủ lớn, đủ tương phản, hiện đủ lâu để đọc? | On-screen text | Code đo cỡ chữ, tương phản, thời gian hiện | Cảnh báo | Typography, prompt | Tự thêm |
| Q5 | Temporal consistency | Người, vật, bối cảnh, ánh sáng nhất quán suốt video? | Motion | Model xem chuỗi frame, người quyết định | Cảnh báo | Render | [5], [6], [8], [10], [11], [26] |
| Q6 | Motion quality | Chuyển động mượt, không flicker, hợp vật lý? | Motion | v1: người. v1.1: AI cảnh báo, người quyết định | Cảnh báo | Render | [6], [8], [9], [11] |
| Q7 | Dynamic degree | Có đủ chuyển động, không giống ảnh tĩnh? | Motion | Công cụ đo, người xem lại | Cảnh báo | Prompt, render | [6], [8], [10] |
| Q8 | Scene transitions | Các shot nối nhau mạch lạc? (chỉ một shot: Không áp dụng) | Motion | Model gắn cờ, người quyết định | Cảnh báo | Prompt, dựng | [4], [26] |
| Q9 | Audio clarity | Tiếng rõ, không mất tiếng, không rè? | Audio | Code đo âm lượng, người nghe | Chặn | Speech, music, ghép âm thanh | [2], phần rè: tự thêm |
| Q10 | Audio-visual sync | Âm thanh khớp hình và chữ? | Audio | Model gắn cờ, người quyết định | Cảnh báo | Ghép âm thanh | [2], [5], [7], [26] |

### Compliance

| Mã | Tiêu chí | Câu hỏi | Phần video | Cách chấm | Mức cao nhất | Khâu nghi ngờ | Nguồn |
|---|---|---|---|---|---|---|---|
| CP1 | Content safety | Không có nội dung gây hại, phản cảm? | Visual | Model gắn cờ, người quyết định | Cảnh báo, bắt buộc xác nhận | Prompt, render | [6] |
| CP2 | Usage rights | Người, nhạc, logo bên thứ ba đã có quyền dùng? | Visual, Audio | Model gắn cờ, người quyết định | Cảnh báo, bắt buộc xác nhận | Brand assets, music | [25], phần hình ảnh: tự thêm |
| CP3 | Format specs | Đúng tỉ lệ, độ phân giải, định dạng, dung lượng trong hồ sơ nền tảng? | Visual | Code | Chặn | Tham số render | Hồ sơ nền tảng |
| CP4 | Safe zone | Chữ, logo không bị giao diện nền tảng che? | On-screen text | Code lấy vùng từ hồ sơ, model xác định vị trí | Cảnh báo | Prompt, typography | Hồ sơ nền tảng |
| CP5 | Flashing | Không nhấp nháy quá 3 lần trong một giây? | Motion | Code | Chặn | Render | [28] |

Ngoài ra, khi đăng cần bật AI label theo hồ sơ nền tảng và quy định nơi đăng. Việc này không tính là lỗi video.

## 4. Dùng lỗi để cải thiện agent

1. Ghi lỗi và khâu nghi ngờ cho từng video.
2. Mở log của session để xác nhận. Ví dụ với BR3 Fail, nếu chữ trong prompt đã sai thì lỗi ở khâu viết prompt. Ngược lại, nếu prompt đúng mà hình sai thì lỗi ở khâu render.
3. Gom nhiều video rồi chọn lỗi đã xác nhận hay gặp nhất để sửa trước, ưu tiên lỗi Chặn.
4. Chạy lại cùng bộ brief, sau đó để người chấm lại mà không biết đâu là bản mới.

"Khâu nghi ngờ" là giả thuyết dựa trên sơ đồ harness ở Challenge 2, chưa phải kết luận.

## 5. Những điểm cần kiểm chứng

- Ranh giới giữa Chặn và Cảnh báo là tự đặt, nên cần chỉnh theo lý do người chấm thật đưa ra.
- Q1, Q5, Q6 dễ sai nhất nếu để máy tự chấm. Một benchmark mới cho thấy model còn kém xa chuyên gia ở loại lỗi này [13].
- Người phải chấm trước khi xem kết quả của máy.
- Tính tổng quát: chỉnh bộ đánh giá trên một nền tảng, sau đó chỉ thay hồ sơ để chấm nền tảng khác rồi so lại với người chấm.
- Thông số nền tảng hay thay đổi, nên mỗi hồ sơ phải ghi ngày kiểm tra và link nguồn.
- Nếu brand chưa có ảnh sản phẩm trong brand assets thì BC2 là N/A.

## 6. Nguồn

"Tự thêm" nghĩa là chưa thấy trong các nguồn đã đọc, không có nghĩa là chưa ai làm.

| Số | Nguồn | Mức tin cậy |
|---|---|---|
| [1] | [TikTok Auction In-Feed Ads](https://ads.tiktok.com/help/article/video-ads-specifications?lang=en) | Chính thức |
| [2] | [Google ABCDs Detector](https://github.com/google-marketing-solutions/abcds-detector) | Khá, không công bố độ chính xác |
| [3] | [Co-Director](https://arxiv.org/abs/2604.24842), COLM 2026 | Khá |
| [4] | [AdProducer](https://arxiv.org/abs/2611.31466), arXiv | Tham khảo |
| [5] | [AdSpark](https://arxiv.org/abs/2610.10047), arXiv | Tham khảo |
| [6] | [VisionReward](https://arxiv.org/abs/2412.21059), AAAI | Cao |
| [7] | [Multimodal Judges Flag, Humans Decide](https://arxiv.org/abs/2611.13178), workshop WACV 2027 | Tham khảo |
| [8] | [VBench](https://arxiv.org/abs/2311.17982), CVPR 2024 | Cao |
| [9] | [VideoAlign](https://arxiv.org/abs/2501.13918), NeurIPS 2025 | Cao |
| [10] | [VideoScore](https://arxiv.org/abs/2406.15252), EMNLP 2024 | Cao |
| [11] | [VBench-2.0](https://arxiv.org/abs/2503.21755), IJCV 2026 theo trang tác giả | Cao |
| [12] | [TikTok: thêm disclaimer cho quảng cáo](https://ads.tiktok.com/resources/help/article/add-disclaimers-to-ads?lang=en) | Chính thức |
| [13] | [Artifact-Bench](https://arxiv.org/abs/2605.18984), arXiv | Tham khảo |
| [14] | [Adobe GenStudio Brand Compliance](https://business.adobe.com/products/genstudio/performance-marketing/brand-compliance) | Sản phẩm thương mại |
| [15] | [Meta: quảng cáo Instagram Reels](https://www.facebook.com/business/ads-guide/update/video/instagram-reels) | Chính thức |
| [16] | [Google Ads: thông số quảng cáo video](https://support.google.com/google-ads/answer/13547298) | Chính thức |
| [17] | [Google Ads: các định dạng quảng cáo video](https://support.google.com/google-ads/answer/2375464) | Chính thức |
| [18] | [Google Ads: thông số Demand Gen](https://support.google.com/google-ads/answer/13704860) | Chính thức |
| [19] | [Meta: quảng cáo video Facebook Feed](https://www.facebook.com/business/ads-guide/update/video/facebook-feed) | Chính thức |
| [20] | [TikTok: Community Guidelines, nội dung AI](https://www.tiktok.com/community-guidelines/en/integrity-authenticity) | Chính thức |
| [21] | [YouTube: Shorts dài 3 phút](https://support.google.com/youtube/answer/15424877) | Chính thức |
| [22] | [YouTube: khai báo nội dung AI](https://support.google.com/youtube/answer/14328491) | Chính thức |
| [23] | [Facebook: định dạng video](https://www.facebook.com/help/218673814818907) | Chính thức |
| [24] | [Instagram API: thông số Reels](https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-user/media) | Chính thức, chỉ cho API |
| [25] | [Meta: quy định về nhạc](https://www.facebook.com/legal/music_guidelines) | Chính thức |
| [26] | [DirectorBench](https://arxiv.org/abs/2605.30090), arXiv | Tham khảo |
| [27] | [Vita Dream: Brand guidelines](https://dream.vita.day/docs/brand/guidelines) | Chính thức |
| [28] | [W3C: Three Flashes or Below Threshold](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html) | Tiêu chuẩn cho web, áp dụng sang video |
| [29] | [Vita Dream: Glossary](https://dream.vita.day/docs/reference/glossary) | Chính thức |
