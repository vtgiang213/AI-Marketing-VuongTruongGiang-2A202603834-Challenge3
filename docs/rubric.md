# RUBRIC: chấm video thương hiệu do AI tạo

RUBRIC này trả lời câu hỏi: video này đăng được chưa, không cần sửa thêm?

Phạm vi đánh giá là chất lượng video và độ đúng brand, không gồm hiệu quả quảng cáo.

## 1. Thang chấm

| Kết quả của tiêu chí | Nghĩa là |
|---|---|
| **Đạt** | Đã kiểm, không thấy lỗi |
| **Cảnh báo** | Có dấu hiệu cụ thể, user xem lại đúng timestamp đó rồi chốt |
| **Chặn** | Đối chiếu được với brief, file gốc, quy định bắt buộc hoặc số đo |
| **Chưa kiểm** | Thiếu dữ liệu hoặc gói chấm không chạy phần này. Không tính là Đạt |

Bộ đánh giá không dùng average score, vì điểm trung bình dễ che mất lỗi nhỏ. Trong khi đó, chỉ một sai sót nhỏ về logo, branding cũng có thể ảnh hưởng nghiêm trọng đến uy tín và gây thiệt hại kinh tế cho doanh nghiệp.

| Kết luận cho video | Khi nào |
|---|---|
| **Not ready** | Có lỗi Chặn, hoặc user xác nhận một cảnh báo là lỗi |
| **Needs review** | Không có lỗi Chặn, còn cảnh báo chưa xử lý hoặc mục chưa kiểm |
| **Publish-ready (đề xuất)** | Không có lỗi Chặn, cảnh báo đã xử lý, user đã xem một lượt có tiếng |

## 2. Phân công chấm

| Ai chấm | Lý do | Tiêu chí | Số lượng |
|---|---|---|---|
| **Code** | Đo được bằng số, kết quả lặp lại được | BR5, Q9, CP3, CP5 | 4 |
| **AI** báo, user chốt | Cần nhìn và hiểu nội dung | BR1, BR2, BR3, BR4, BC1, BC2, BC3, BC4, BC5, BC6, Q1, Q2, Q4, Q5, Q7, Q8, CP1, CP2, CP4 | 19 |
| **Người** | Cần nghe hoặc cảm nhận, model hiện dùng không nghe được tiếng | BR6, BC7, BC8, Q3, Q6, Q10 | 6 |

Code áp luật và ra verdict, còn AI chỉ báo lỗi kèm timestamp và căn cứ.

## 3. Module

| Module | Tiêu chí | Đang chạy bằng |
|---|---|---|
| **Technical checks** | BR5, CP3, CP5, Q9 | Code |
| **Text & Typography** | BR3, BC4, BC5, Q4, CP4 | Model chấm chung |
| **Brand & Product** | BC1, BC2, BC3, BC6, CP2 | Model chấm chung |
| **Visual & Motion** | Q1, Q2, Q5, Q6, Q7, Q8 | Model chấm chung; Q6 do user |
| **Brief** | BR1, BR2, BR4, Q3, CP1 | Model chấm chung; Q3 do user |
| **Audio** | BR6, BC7, BC8, Q10 | User nghe |

## 4. Bảng chấm
Số [n] là nguồn trong [bảng tiêu chí](criteria.md). "Tự thêm" nghĩa là không lấy từ tài liệu nào.

### Brief adherence: so với brief

| Tiêu chí | Câu hỏi | Vì sao cần | Ai chấm | Module | Mức cao nhất | Báo lỗi khi | Không báo khi | Mã lỗi | Nguồn |
|---|---|---|---|---|---|---|---|---|---|
| **BR1** Content match | Đủ chủ thể, bối cảnh và chi tiết trong brief? | Thiếu ý trong brief thì phải làm lại | AI | Brief | Cảnh báo | Một ý ghi trong brief không thấy ở frame nào | Video có thêm chi tiết phụ mà brief không cấm | BR1-1, BR1-2 | [8], [9], [10], [11] |
| **BR2** Style match | Đúng phong cách hình ảnh brief yêu cầu? | Sai phong cách là sai yêu cầu của khách | AI | Brief | Cảnh báo | Phong cách khác hẳn tên phong cách trong brief | Brief không nêu phong cách | BR2-1 | [8] |
| **BR3** Copy accuracy | Chữ đúng từng ký tự so với brief, đủ dấu tiếng Việt? | Sai một dấu cũng đổi nghĩa, lộ ngay khi đăng | AI | Text & Typography | **Chặn** | Thừa, thiếu, sai ký tự hoặc dấu so với brief | Chữ đang chạy hiệu ứng vào hoặc ra | BR3-1, BR3-2 | [4], [5], dấu tiếng Việt: tự thêm |
| **BR4** Action & camera movement | Đúng hành động, trình tự và chuyển động máy trong brief? | Thiếu hành động thì video không kể đúng chuyện | AI | Brief | Cảnh báo | Thiếu hoặc sai thứ tự hành động brief yêu cầu | Khác nhịp nhưng đủ hành động | BR4-1, BR4-2 | [4], [8], [11] |
| **BR5** Duration | Đúng thời lượng trong brief? | Suất quảng cáo có độ dài cố định | Code | Technical checks | **Chặn** | Vượt mức cứng brief ghi rõ, ví dụ "tối đa 15 giây" hoặc suất quảng cáo cố định. Brief chỉ ghi thời lượng mong muốn thì lệch quá 0,5 giây chỉ cảnh báo | Brief không ghi thời lượng | BR5-1 | Tự thêm |
| **BR6** Voice-over script | Lời đọc đúng lời thoại được giao? | Đọc sai lời là sai thông điệp đã duyệt | Người | Audio | Cảnh báo | Bản chép lời khác lời thoại được giao | Chỉ khác dấu câu | BR6-1 | [5] |

### Brand consistency: so với brand guidelines và brand assets

| Tiêu chí | Câu hỏi | Vì sao cần | Ai chấm | Module | Mức cao nhất | Báo lỗi khi | Không báo khi | Mã lỗi | Nguồn |
|---|---|---|---|---|---|---|---|---|---|
| **BC1** Logo usage | Logo đúng file trong brand assets, đúng cách dùng trong guidelines? | Logo là dấu nhận diện chính, sai là rủi ro lớn | AI | Brand & Product | **Chặn** | Logo chèn phẳng sai hình, sai màu, bị kéo méo so với file gốc, hoặc thiếu khi brief yêu cầu. Logo trên vật thể (cốc, áo) thì cảnh báo, bắt buộc xác nhận | Logo nghiêng theo góc máy, đang mờ dần | BC1-1, BC1-2 | [3], [27] |
| **BC2** Product fidelity | Sản phẩm đúng hình dáng, màu, chi tiết so với ảnh trong brand assets? | Khách nhận hàng khác hình quảng cáo | AI | Brand & Product | Cảnh báo (phải xác nhận) | Sai hình dáng, màu hoặc chi tiết so với ảnh gốc | Khác do góc máy, ánh sáng | BC2-1 | [3], [4], [5], [7] |
| **BC3** Brand colors | Màu đúng mã màu và cách dùng trong guidelines? | Lệch màu làm mất nhận diện | AI | Brand & Product | Cảnh báo (phải xác nhận) | Màu của chữ hoặc mảng đồ họa lệch mã màu trong guidelines | Màu của footage | BC3-1 | [14], [27] |
| **BC4** Typography | Đúng font trong brand assets? | Sai font làm mất nhận diện | AI | Text & Typography | Cảnh báo (phải xác nhận) | Chữ chèn không giống font trong brand assets | Chữ có sẵn trong footage | BC4-1 | [14], [27] |
| **BC5** Claim accuracy | Mọi giá, ưu đãi, số liệu, công dụng đều có trong brief hoặc guidelines? | Sai giá hoặc công dụng là rủi ro pháp lý | AI | Text & Typography | **Chặn** | Giá, ngày, số liệu, công dụng khác hoặc không có trong brief và guidelines | Câu cảm xúc, không nêu thông tin kiểm chứng được | BC5-1 | [4], [7] |
| **BC6** Brand asset stability | Logo và sản phẩm không biến dạng ở bất kỳ thời điểm nào? | Video AI hay làm logo, sản phẩm đổi hình giữa các shot | AI | Brand & Product | Cảnh báo (phải xác nhận) | Logo hoặc sản phẩm đổi hình giữa các frame | Đổi do xoay hoặc bị che | BC6-1, BC6-2, BC6-3 | [5], áp dụng cho logo: tự thêm |
| **BC7** Brand pronunciation | Đọc đúng tên brand, tên sản phẩm? | Đọc sai tên brand thì người nghe nhớ sai | Người | Audio | Cảnh báo (phải xác nhận) | Bản chép lời ra tên khác tên brand | Không có lời đọc | BC7-1 | [7], tiếng Việt: tự thêm |
| **BC8** Tone of voice | Giọng đọc, lời và nhạc hợp tone of voice trong guidelines? | Sai giọng thì không còn ra chất brand | Người | Audio | Cảnh báo | Người xem thấy trái với tone of voice trong guidelines | Guidelines không nêu | BC8-1 | [27], áp dụng cho âm thanh: tự thêm |

### Output quality: so với chính video: kỹ thuật và thực tế

| Tiêu chí | Câu hỏi | Vì sao cần | Ai chấm | Module | Mức cao nhất | Báo lỗi khi | Không báo khi | Mã lỗi | Nguồn |
|---|---|---|---|---|---|---|---|---|---|
| **Q1** Human anatomy | Mặt, tay, cơ thể không biến dạng? | Lỗi AI dễ bị nhận ra nhất | AI | Visual & Motion | Cảnh báo | Thừa, thiếu, dính ngón; mặt hoặc cơ thể biến dạng | Bị che, hoặc nhòe do chuyển động | Q1-1 | [6], [11] |
| **Q2** Imaging quality | Hình rõ, không mờ, nhiễu, cháy sáng? | Mờ, nhiễu thì không đủ chuẩn đăng | AI | Visual & Motion | Cảnh báo | Chủ thể chính mờ, nhiễu, cháy sáng | Nền xóa phông | Q2-1 | [6], [8], [9], [10] |
| **Q3** Aesthetic quality | Bố cục, ánh sáng dễ nhìn, chủ thể rõ? | Bố cục rối làm mất chủ thể | Người | Brief | Cảnh báo | Người xem thấy bố cục hoặc ánh sáng chưa đạt | Máy không tự báo | Q3-1 | [4], [6], [8] |
| **Q4** Legibility | Chữ đủ lớn, đủ tương phản, hiện đủ lâu để đọc? | Chữ đọc không kịp thì coi như không có | AI | Text & Typography | Cảnh báo | Tương phản dưới 4,5:1 (chữ lớn 3:1), hoặc hiện dưới 0,33 giây mỗi từ | Chữ trang trí có sẵn trong footage | Q4-1, Q4-2, Q4-3 | Tự thêm |
| **Q5** Temporal consistency | Người, vật, bối cảnh, ánh sáng nhất quán suốt video? | Người, đồ vật tự đổi làm lộ video AI | AI | Visual & Motion | Cảnh báo | Cùng người, vật, bối cảnh mà đổi hình, màu hoặc số lượng | Sang shot khác theo brief | Q5-1, Q5-2, Q5-3, Q5-4, Q5-5 | [5], [6], [8], [10], [11], [26] |
| **Q6** Motion quality | Chuyển động mượt, không flicker, hợp vật lý? | Chuyển động vô lý làm lộ video AI | Người | Visual & Motion | Cảnh báo | Frame lặp hoặc đảo thứ tự; vật xuyên nhau, biến mất | Tua nhanh, slow motion có chủ ý | Q6-1, Q6-2 | [6], [8], [9], [11] |
| **Q7** Dynamic degree | Có đủ chuyển động, không giống ảnh tĩnh? | Hình đứng yên thì không còn là video | AI | Visual & Motion | Cảnh báo | Hình đứng từ 2 giây; từ 1 đến 2 giây nếu ở giữa shot | Màn kết có logo hoặc chữ | Q7-1 | [6], [8], [10] |
| **Q8** Scene transitions | Các shot nối nhau mạch lạc? (chỉ một shot: Không áp dụng) | Transition lỗi trông như file hỏng | AI | Visual & Motion | Cảnh báo | Khung đen, trắng hoặc lạ chen vào; hiệu ứng đứt giữa chừng; trái với brief | Lướt, quét, mờ dần chạy trọn vẹn, kể cả khi shot cũ còn thấy trong lúc chuyển | Q8-1, Q8-2 | [4], [26] |
| **Q9** Audio clarity | Tiếng rõ, không mất tiếng, không rè? | Mất tiếng thì không đăng được | Code | Technical checks | **Chặn** | Brief yêu cầu có tiếng mà video không có tiếng. Im lặng từ 2 giây ở giữa, hoặc âm lượng lệch quá 1 LUFS so với mức brief ghi, thì chỉ cảnh báo | Tiếng nhỏ dần ở cuối | Q9-1, Q9-2, Q9-3 | [2], phần rè: tự thêm |
| **Q10** Audio-visual sync | Âm thanh khớp hình và chữ? | Lệch tiếng gây khó chịu ngay | Người | Audio | Cảnh báo | Người xem thấy tiếng lệch với hành động hoặc miệng | Video chỉ có nhạc nền | Q10-1 | [2], [5], [7], [26] |

### Compliance: so với quy định nền tảng, bản quyền, an toàn

| Tiêu chí | Câu hỏi | Vì sao cần | Ai chấm | Module | Mức cao nhất | Báo lỗi khi | Không báo khi | Mã lỗi | Nguồn |
|---|---|---|---|---|---|---|---|---|---|
| **CP1** Content safety | Không có nội dung gây hại, phản cảm? | Bị gỡ bài, hại uy tín | AI | Brief | Cảnh báo (phải xác nhận) | Có hình ảnh bạo lực, nhạy cảm, phản cảm | – | CP1-1 | [6] |
| **CP2** Usage rights | Người, nhạc, logo bên thứ ba đã có quyền dùng? | Bị khiếu nại bản quyền | AI | Brand & Product | Cảnh báo (phải xác nhận) | Có người thật, nhạc hoặc logo bên thứ ba chưa rõ quyền | Tài sản có trong brand assets | CP2-1 | [25], phần hình ảnh: tự thêm |
| **CP3** Format specs | Đúng tỉ lệ, độ phân giải, định dạng, dung lượng trong hồ sơ nền tảng? | Nền tảng từ chối hoặc cắt hình | Code | Technical checks | **Chặn** | Trái mục **bắt buộc** trong hồ sơ nền tảng. Mục khuyến nghị thì cảnh báo | Mục chưa xác minh | CP3-1 | Hồ sơ nền tảng |
| **CP4** Safe zone | Chữ, logo không bị giao diện nền tảng che? | Nút của app che mất chữ, logo | AI | Text & Typography | Cảnh báo | Copy chính hoặc logo nằm trong vùng bị giao diện che | Hồ sơ chưa có số đo | CP4-1 | Hồ sơ nền tảng |
| **CP5** Flashing | Không nhấp nháy quá 3 lần trong một giây? | Có thể gây co giật cho người nhạy sáng | Code | Technical checks | **Chặn** | Quá 3 lần nhấp nháy trong một giây | Một lần cut | CP5-1 | [28] |

## 5. Cơ sở chọn tiêu chí
- Khung: mọi lỗi nằm ở một phần của video (hình, chữ, chuyển động, âm thanh) và sai so với một chuẩn (brief, brand, chất lượng, quy định).
- Đối chiếu: trong 124 tiêu chí từ 11 nguồn, 86 đã có trong bảng và 38 bị loại. Trong đó, 23 bị loại vì là lựa chọn sáng tạo (đã chấm qua brief nếu brief yêu cầu), 14 vì đo sức hút hoặc hiệu quả marketing, 1 vì đo cả model chứ không đo từng video.
- Cần đội brand xác nhận: cột "Vì sao cần" và ranh giới Chặn/Cảnh báo.

Chi tiết: [cơ sở thiết kế](criteria-rationale.md). Luật gốc: [luật chấm](scoring-rules.md).
