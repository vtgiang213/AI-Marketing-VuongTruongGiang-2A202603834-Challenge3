# Tìm lỗi trong video quảng cáo AI theo timestamp và gợi ý phần cần sửa

Vương Trường Giang · Challenge 3

![Cùng một xe, tem 1555 ở giây 7,0 và giây 16,8](images/garbled-text.jpg)

Trong video quảng cáo Green SM, số tổng đài 1555 sau khoảng 10 giây đã biến thành chữ vô nghĩa. Nếu như chỉ xem lướt, user rất dễ bỏ qua và có thể gặp hậu quả lớn khi launch video này.

### [▶ Mở bản demo](demo/review-tool.html)
Bản demo sử dụng 5 video được công khai trên Vita Dream. Các lỗi được phát hiện đều có timestamp và nhãn lỗi. Bản demo cũng gợi ý khoanh vùng phần có thể gặp sự cố để cải tiến agent.

[Báo cáo 7 lỗi thật](demo/error-report.html) · [RUBRIC](docs/rubric.md) · [Kiến trúc](docs/architecture.md) · [Kiểm chứng](docs/validation.md)

## Kết quả chính
Không có model nào đã thử đảm bảo cả hai tiêu chí rẻ và đáng tin cậy. Do đó, bộ đánh giá chủ yếu trích lại timestamp của lỗi để đưa cho user quyết định chính. User vẫn cần xem hết video trước khi đăng.

- Model bắt lỗi tốt thì lại quá đắt: Opus 5.6 bắt 10/12 scene lỗi, tốn từ \$0,58 mỗi video. Ngược lại, Gemini Helium tốn \$0,034, chưa tới 1% chi phí ước tính để render, nhưng chỉ bắt được 6/12 scene lỗi.
- Kể cả khi bắt đúng scene lỗi, mô tả lỗi có thể không phù hợp: Helium nhiều lần chỉ viết "có chữ LIX trên áo" mà không nói sai gì. Chỉ 3/12 scene là nêu đúng lỗi. Nếu gửi thêm 5 frame lớn hơn (1280 px thay vì 500 px) và sửa prompt thì con số này tăng lên 6/12. Do đó bước cải tiến tiếp theo là làm tốt input, thay vì đổi sang model đắt hơn.
- Lỗi tìm ra chưa chắc có ích: Opus tìm ra lỗi ở cả 10/10 video mà người chấm cho điểm tốt. Nếu cứ có lỗi là chặn thì video tốt cũng không đăng được. Do đó user cần chốt lỗi nào phải sửa, lỗi nào chỉ nên sửa.

Scene ở đây là một đoạn 3–4 giây trong video quảng cáo, không phải cả video. Số liệu đầy đủ nằm ở trang [Kiểm chứng](docs/validation.md).

## Dùng lỗi để cải tiến agent
Từng lỗi được tổng hợp kèm theo timestamp, mô tả, khâu nghi gây ra và đề xuất cách sửa. Bảng dưới đây tổng hợp lại 7 lỗi trong 4 video công khai: Green SM dọc, Green SM ngang, Black Friday và BigPAM.

| Khâu nghi gây ra | Lỗi đã gặp | Sửa video này | Đề xuất sửa agent cho các lần sau |
|---|---|---|---|
| Reference, 3 lỗi | Logo trên xe đổi kiểu (Green SM dọc), tài xế đổi giày (Green SM ngang), ba nhân vật đổi nhạc cụ (BigPAM) | Render lại shot lệch bằng reference của shot đúng | Tạo product sheet, character sheet và continuity state trước khi render. Mọi shot dùng chung `reference_id`. Keyframe lệch so với sheet thì không cho sang bước image-to-video |
| Generation, 2 lỗi | Số 1555 thành chữ vô nghĩa, bánh xe gần như không quay (Green SM dọc) | Ghép tem gốc bằng planar tracking và corner pin. Render lại shot bánh xe với nhiều seed | Logo và chữ luôn là layer composite riêng, không để model vẽ. Sau mỗi lần render, chạy OCR để kiểm chữ và optical flow để kiểm chuyển động |
| Prompt, 1 lỗi | Giày có dấu giống logo Nike (Green SM ngang) | Mask logo rồi video inpainting | Thêm sẵn ràng buộc "unbranded" vào prompt template cho trang phục, đạo cụ không thuộc brand |
| Typography, 1 lỗi | Điều khoản đứng yên dưới 1 giây (Black Friday) | Dựng lại text layer | Tính hold time bằng code: max(thời gian brief yêu cầu, số từ × 0,33 giây) |

Sau khi chấm, `agent_loop.py` trả về một trong 3 việc để agent biết phải làm gì tiếp.

| Trả về | Khi nào | Ai làm tiếp |
|---|---|---|
| `fix` | Có lỗi Block, hoặc user đã xác nhận là lỗi | Agent sửa đúng shot, render lại rồi chấm lại |
| `ask_human` | Còn Warning chưa chốt, hoặc agent đã tự sửa 2 vòng mà vẫn còn lỗi Block | User trả lời từng câu |
| `final_review` | Agent không còn gì để sửa | User xem hết video và quyết định đăng |

Hiện bộ đánh giá chưa cho agent tự sửa theo các cảnh báo, vì bộ đánh giá chưa ổn định. Khi chạy thử 5 video với cả 3 gói model, 14/15 lượt vẫn cần user feedback.

Phần này cũng chưa nối với Dream. Để nối được, Dream cần tự gọi bộ đánh giá sau mỗi lần render và gửi kèm `shot_id`, prompt, reference của từng shot. Xem thêm [cách tích hợp](docs/architecture.md#7-tích-hợp-vào-dream) và [cách chạy thử](evaluator/README.md#nối-với-agent).

## Ba gói theo chi phí

| Gói | Model | Bắt scene lỗi | False positive | Chi phí mỗi video | Dùng khi |
|---|---|---|---|---|---|
| Tiết kiệm | Code + Qwen3.8 Omni-Flash | 5/12 | 0/12 | \$0,007 | Bản nháp. Rẻ nhất nhưng không nhanh hơn, median 119 giây |
| Tiêu chuẩn | Code + Gemini Helium | 6/12 | 1/12 | \$0,034 | Bản đưa người duyệt |
| Kỹ | Code + Helium + Qwen4-Max, lấy mọi cảnh báo | 8/12 | 3/12 | \$0,10 | Bản sắp đăng, khi sót lỗi tốn hơn tiền chấm |
| Baseline | Code + Opus 5.6 | 10/12 | 3/12 | \$0,58–1,40 | Chỉ để so sánh |

Note: Opus 5.6 chỉ là baseline, không đề xuất sử dụng do chi phí cao.

Từ kết quả trên có 3 quyết định:

- Dùng gói Tiêu chuẩn làm mặc định. Gemini Helium rẻ hơn Opus ít nhất 17 lần và nằm trong mức chi phí tối đa là 5% tiền render, khoảng \$0,20 cho video 15–20 giây.
- Không ghép thêm model để chấm hằng ngày. Gói Kỹ đắt gấp 3 lần nhưng số scene nêu đúng lỗi chỉ tăng từ 3/12 lên 4/12.
- Cải tiến input trước khi đổi model. Hiện Helium nhận video kèm các frame cắt mỗi 0,5 giây, nhưng các frame này đã bị thu nhỏ còn 500 px chiều ngang nên logo và chữ nhỏ dễ bị mờ. Khi gửi thêm 5 frame lớn 1280 px và thêm vào prompt yêu cầu so kỹ logo, chữ, chi tiết sản phẩm, số scene nêu đúng lỗi tăng từ 3/12 lên 6/12. Bước tiếp theo là dùng OCR và object detection để tìm vùng có chữ, logo, sau đó crop vùng này ở độ phân giải gốc rồi mới gửi cho model.

Xem thêm [kết quả thử sáu model](docs/validation.md#model-rẻ-hơn-opus), [lý do chọn model](docs/architecture.md#chọn-model) và [lý do chọn mức 5%](docs/architecture.md#chi-phí-chấm-so-với-chi-phí-làm-video).

## Cách hoạt động
![Evaluation pipeline: technical checks, AI judge, rule engine, human review, error ticket, error analysis](images/architecture.svg)

Bộ đánh giá có 29 criteria, chia thành 4 nhóm: Brief adherence, Brand consistency, Output quality và Compliance. Trong đó:

- Technical checks: code chấm 4 criteria đo được bằng số.
- AI judge: VLM báo lỗi ở 19 criteria cần nhìn, mỗi lỗi có timestamp và evidence.
- Human review: người chấm 6 criteria cần nghe hoặc cảm nhận.

Một số nguyên tắc khi thiết kế:

- AI judge không được tự ra verdict. Rule engine chỉ gán severity Block (Chặn) khi lỗi đối chiếu được với brief, brand assets, quy định hoặc số đo. Còn lại là Warning (Cảnh báo) để người chốt.
- Bộ đánh giá không dùng average score, vì điểm trung bình dễ che mất lỗi nhỏ. Trong khi đó, chỉ một sai sót nhỏ về logo, branding cũng có thể ảnh hưởng nghiêm trọng đến uy tín và gây thiệt hại kinh tế cho doanh nghiệp.
- AI không biết chi tiết nào là cố ý. Ví dụ nhiều model báo dòng "Pick up Kimo at the Outrigger Canoe Club" là sai, nhưng đây là chi tiết cố ý. Xem thêm [vì sao người phải chốt](docs/architecture.md#8-vì-sao-người-phải-chốt).

## Những phần chưa chứng minh được
- Kết quả chấm có khớp với quyết định duyệt của user hay không. Benchmark công khai chỉ giúp tìm ra lỗi của video, không quyết định được video đã publish-ready hay chưa.
- Các lỗi tìm ra có giúp cải tiến agent không: cần thực nghiệm cụ thể, sửa agent rồi render lại cùng brief để so trước và sau.
- User có tiết kiệm được thời gian không: cần thực nghiệm cụ thể.
- Kết quả so sánh model có ổn định trên mẫu lớn không: hiện mới thử trên 12 scene lỗi và 12 scene đạt. Riêng cách thêm frame 1280 px và sửa prompt mới chạy một lượt.
- Bộ đánh giá có bỏ sót dưới 10% lỗi không: chưa đạt. Model tốt nhất vẫn sót 2/12 scene lỗi, tức khoảng 17%.
- Bộ đánh giá có bắt được lỗi âm thanh và chữ tiếng Việt không: chưa đo, vì các benchmark đã dùng không đo hai phần này.
- Bộ đánh giá có bắt lỗi ổn định không: chưa. Khi chấm lại video Green SM dọc với brief chi tiết hơn, Helium bỏ sót lỗi 1555 đã bắt được ở lần trước.

## Các hướng cải tiến bộ đánh giá chưa kịp thử
Điểm yếu lớn nhất hiện tại là phần tìm lỗi hình ảnh phụ thuộc vào model. Do đó, 3 hướng đầu tập trung cải tiến bộ đánh giá, còn hướng thứ 4 kiểm tra xem kết quả chấm có giúp agent tốt lên không. Các ngưỡng chỉ là giả định ban đầu.

| Hướng | Vấn đề cần sửa | Cách làm | Khi nào coi là đạt |
|---|---|---|---|
| 1. So chữ bằng OCR | Model lúc thấy, lúc không thấy lỗi 1555 | OCR 4 frame mỗi giây, tracking từng vùng chữ, so chuỗi ký tự giữa các timestamp. Chữ lệch thì code tự tạo Warning. [Chi tiết](docs/architecture.md#9-so-chữ-giữa-các-timestamp-bằng-ocr) | Bắt được lỗi 1555 ở 5/5 lần chạy, không tăng false positive trên 12 scene đạt |
| 2. So với brand assets | Chưa có ảnh gốc nên không chấm được logo, sản phẩm, font | Dream gửi logo và ảnh sản phẩm. Object detection crop vật thể trong video, sau đó gửi cặp ảnh gốc và ảnh crop cho VLM so | AUC trên 24 scene Ad review cao hơn 0,80, là mức của Opus khi không có ảnh gốc. Mốc tham khảo là 0,88 của bộ chấm có ảnh gốc |
| 3. Chấm hai lượt | Hai lần chấm có thể ra kết quả khác nhau | Chạy Helium hai lượt độc lập rồi gộp cảnh báo. Chi phí khoảng \$0,07 mỗi video, vẫn dưới mức \$0,20 | Recall cao hơn 6/12 và false positive không quá 3/12 |
| 4. A/B test agent | Chưa biết sửa agent theo lỗi có làm video tốt hơn không | Sửa một khâu, bắt đầu từ Reference. Render 10 brief bằng agent cũ và mới, user chấm blind. Chi phí render khoảng \$94 theo giá Vingroup | Số lỗi Reference giảm, các lỗi khác không tăng |

---
Chi tiết: [45 mã lỗi](docs/error-codes.md) · [Nguồn của tiêu chí](docs/criteria.md) · [Cơ sở chọn tiêu chí](docs/criteria-rationale.md) · [Luật chấm](docs/scoring-rules.md)
