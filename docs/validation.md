# Kiểm chứng bộ chấm

Bộ đánh giá có thể dùng để chỉ ra timestamp cần xem lại, nhưng chưa đủ tin cậy để tự duyệt video. Do đó, user vẫn là người chốt. Trang này trình bày cách kiểm chứng và số liệu dẫn tới kết luận trên.

## 1. Năm phép kiểm

| # | Phép kiểm | Cách làm | Số đo | Mức đạt đề xuất | Kết quả đến nay |
|---|---|---|---|---|---|
| 1 | Có bắt được lỗi không | Chấm video đã có nhãn đúng/sai do người gán | Tỉ lệ bỏ sót | ≤ 10% | Bỏ sót 2/12 scene quảng cáo [5–45%], 1/20 video lỗi AI [1–24%], 0/10 video kém [0–28%] |
| 2 | Có false positive không | Chấm scene người gán là đạt, sau đó user xét từng cảnh báo | False positive rate, tỉ lệ cảnh báo user đồng ý | User đồng ý ≥ 50% cảnh báo | False positive 3/12 scene quảng cáo [9–53%] và 10/10 video tốt ở VideoFeedback [72–100%] |
| 3 | Chấm lại có giống không | Hai phiên độc lập trên cùng video | Số sự cố trùng ÷ tổng số sự cố khác nhau | ≥ 80% | 22/36 = 61% ở 6 video |
| 4 | Có khớp quyết định đăng không | Người chấm blind: phải sửa / nên sửa / đăng được | Tỉ lệ khớp, so với mức khớp giữa người với người | Không kém mức khớp giữa hai người | Chưa làm |
| 5 | Có giúp agent tốt lên không | Sửa một khâu theo error ticket, render lại cùng brief | Lỗi đó giảm, lỗi khác không tăng | Giảm ở lượt chấm blind | Chưa làm |

Scene là một đoạn 3–4 giây trong video quảng cáo. Recall là tỉ lệ scene lỗi được bắt. False positive là scene hoặc video đạt nhưng vẫn bị báo lỗi. Số trong ngoặc vuông là confidence interval 95%. Với scene quảng cáo, chỉ lỗi logo và sản phẩm được tính. Với hai bộ còn lại, mọi lỗi AI báo đều được tính.

### Tóm tắt kết quả của Opus 5.6

| Câu hỏi | Kết quả |
|---|---|
| Có bắt được lỗi logo, sản phẩm không? | 10/12 scene lỗi [55–95%] |
| False positive bao nhiêu? | 3/12 scene đạt [9–53%] |
| Có bắt được lỗi hình của video AI không? | 19/20 video lỗi [76–99%], nhưng cũng báo lỗi ở 10/10 video tốt |
| Có phân biệt được scene lỗi và scene đạt không? | AUC 0,80. Bộ chấm của tác giả benchmark có thêm ảnh sản phẩm gốc nên đạt 0,88 |
| Có phân biệt được video kém và tốt theo số lỗi không? | AUC 0,92 trên 20 video |
| Cảnh báo trên video làm bằng Vita Dream có đúng không? | 8/12 cảnh báo đã xem lại là lỗi thật, gồm một video chưa công khai nên không đăng ở đây |
| Chấm lại có giống không? | Tìm lại 7/8 lỗi thật, nhưng chỉ trùng 61% khi tính mọi cảnh báo |

Số liệu benchmark lấy từ 64 scene và video của ba benchmark công khai: [Ad review](https://arxiv.org/abs/2611.13178), [VideoFeedback](https://arxiv.org/abs/2406.15252), [Artifact-Bench](https://arxiv.org/abs/2605.18984). Luật, code và cách tính được khóa trước khi mở nhãn. Sau đó, bài chỉ thống nhất lại thuật ngữ trong luật, prompt và lời AI chấm. Riêng 12 cảnh báo trên video Vita Dream được chọn để xem trước, nên đây chưa phải tỉ lệ chung.

### Repeatability
Hai phiên được chạy độc lập trên cùng video. Mỗi ô là số chỗ hỏng cả hai phiên cùng thấy trên tổng số chỗ hỏng khác nhau:

| Video | Trùng chỗ hỏng, bỏ qua mã | Trùng cả chỗ hỏng và mã |
|---|---|---|
| Green SM dọc | 5/9 | 5/9 |
| Green SM ngang | 5/8 | 4/9 |
| Vinhomes | 2/4 | 2/4 |
| Black Friday | 4/6 | 4/6 |
| BigPAM | 4/6 | 4/6 |
| Một video chưa công khai | 2/3 | 1/4 |
| **Tổng** | **22/36 = 61%** | **20/38 = 53%** |

- Lỗi thật khá ổn định: phiên thứ hai tìm lại được 7/8 lỗi mà user đã xác nhận. Lỗi còn lại là bánh xe không quay, chỉ một trong ba phiên qua CLI thấy, còn phiên thử qua API cũng thấy.
- Phần dao động chủ yếu nằm ở các chi tiết khó xác định như xi nhan bị khuất, góc máy, chữ nhỏ ở hậu cảnh.
- Nguyên nhân chính là hai phiên thấy lỗi khác nhau, không phải gắn mã khác nhau: khi bỏ qua mã lỗi, mức trùng chỉ tăng từ 53% lên 61%.

Do đó, hai phiên được dùng theo hai cách. Một lỗi chỉ bị Chặn khi cả hai phiên cùng báo. Ngược lại, Cảnh báo thì lấy gộp từ cả hai phiên để ít bỏ sót. Các chỗ hỏng được ghép bằng cách đọc mô tả và đối chiếu.

## 2. Dữ liệu

| Bộ | Kiểm điều gì | Cỡ mẫu | Tiến độ |
|---|---|---|---|
| [Ad review [7]](https://arxiv.org/abs/2611.13178) | Sai logo, sản phẩm trong quảng cáo | 24 scene: 12 lỗi, 12 đạt | Xong |
| [VideoFeedback [10]](https://arxiv.org/abs/2406.15252) | Chất lượng video AI nói chung | 20 video: 10 kém, 10 tốt | Xong |
| [Artifact-Bench [13]](https://arxiv.org/abs/2605.18984) | Lỗi hình ảnh AI, loại lỗi | 20 video, đều có lỗi | Xong |
| Video làm bằng Vita Dream | Cảnh báo trên video thương hiệu thật | 6 video, 34 cảnh báo | User đã chốt 12: 8 đúng, 4 không phải lỗi |

12 cảnh báo ở dòng cuối được chọn sẵn để xem, nên không suy ra được tỉ lệ đúng chung.

Artifact-Bench chỉ đo được bỏ sót vì không có video sạch. Ngoài ra, cả ba bộ công khai đều không đo chữ tiếng Việt, lời đọc, brand guidelines hay quyết định "đăng được".

### Hai benchmark về chất lượng video AI
Cách tính được ghi trước khi mở nhãn.

| | VideoFeedback | Artifact-Bench |
|---|---|---|
| Recall | 10/10 video kém [72–100%] | 19/20 video lỗi [76–99%] |
| False positive | 10/10 video tốt [72–100%] | Không đo được, bộ này không có video sạch |
| Phân biệt bằng số lỗi và mức chắc chắn | AUC 0,92 | Không áp dụng |
| Tương quan hạng với điểm người chấm | –0,61: càng nhiều lỗi, điểm người càng thấp | Không áp dụng |
| Đúng loại lỗi như nhãn | Không có nhãn loại lỗi | 13/20 rõ ràng, 3 lưỡng lự |

Phát hiện quan trọng nhất là video có lỗi chưa chắc đã không đăng được. Ở VideoFeedback, bộ đánh giá tìm ra ít nhất một lỗi ở cả 20 video, kể cả 10 video được người chấm cho điểm tốt. Nếu chỉ biết video có lỗi hay không thì không phân biệt được video tốt và video kém. Ngược lại, nếu biết số lỗi và mức chắc chắn thì phân biệt khá tốt, với AUC 0,92. Do đó, mỗi lỗi phải có thêm mức phải sửa hoặc nên sửa, và user là người chốt mức đó.

Khi đọc hai kết quả này cần lưu ý:
- 10 video kém và 10 video tốt được lấy ở hai đầu thang điểm, nên AUC 0,92 sẽ cao hơn so với khi gặp video lưng chừng. Các video dài median 2 giây và được làm bằng model đời 2024.
- Ở Artifact-Bench, 2 trong 19 video chỉ bị báo về quyền hình ảnh, không phải lỗi hình. Nếu chỉ tính lỗi hình thì bộ đánh giá bắt được 17/20.
- "Đúng loại lỗi" được xác định bằng cách đối chiếu mô tả với nhãn, sau khi mở nhãn.

## 3. So với bộ chấm khác
Các bộ chấm dưới đây được so trên cùng 24 scene của bộ Ad review. AUC càng gần 1 thì càng phân biệt tốt scene lỗi và scene đạt, còn 0,5 là đoán ngẫu nhiên:

| Bộ chấm | AUC |
|---|---|
| Bộ chấm của tác giả, có ảnh sản phẩm gốc | 0,88 |
| Bộ đánh giá này, không có ảnh gốc | **0,80** |
| Qwen3.6-27B xem video | 0,77 |
| Bộ chấm chỉ xem frame của tác giả | 0,71 |
| VideoScore2 | 0,70 |
| DOVER | 0,36 |

Bộ đánh giá này chỉ kém bộ chấm có ảnh sản phẩm gốc của tác giả. Do đó, bước cải tiến nên làm là đưa ảnh sản phẩm gốc từ brand assets vào input. Mẫu 24 scene còn nhỏ nên chưa kết luận được bộ này hơn Qwen hay VideoScore2. Bảng này cũng chỉ so AUC, còn khi chọn model thì cần xét thêm repeatability, false positive, chi phí và latency theo [bốn trục chọn model](architecture.md#chọn-hoặc-thay-model-bốn-trục).

### Model nhỏ trên cả 120 scene
Tác giả đã công bố kết quả của nhiều model trên 120 scene, trong đó có 29 scene lỗi do người gán blind label. Bảng này được tính lại từ kết quả đó, không gọi thêm model nào. Kết luận có lỗi hay không là do chính model đưa ra.

| Model | Recall | False positive | AUC |
|---|---|---|---|
| Qwen3.5-9B xem video, có suy luận | **28/29** [83–99%] | 71/91 [68–85%] | 0,69 |
| Đề bài của tác giả, 8 frame, bản model mới hơn | 25/29 [69–95%] | 35/91 [29–49%] | 0,80 |
| Qwen3.6-27B xem video, có suy luận | 21/29 [54–85%] | 48/91 [43–63%] | 0,67 |
| Qwen3.6-27B xem 8 frame, không suy luận | 17/29 [41–74%] | 19/91 [14–30%] | 0,73 |
| Qwen2.5-VL-32B xem ảnh tĩnh | 7/29 [12–42%] | 2/91 [1–8%] | 0,60 |

- Chưa model nào trong bảng vừa bắt đủ lỗi vừa ít false positive. Model nhỏ hoặc bắt được nhiều nhưng false positive cao, hoặc false positive thấp nhưng bỏ sót nhiều. Do đó, không dùng model nhỏ để lọc trước.
- Khi chạy lại lần hai, Qwen3.5-9B bắt được 26/29 và 94/120 scene có cùng kết luận.
- Tác giả cũng ưu tiên bắt đủ lỗi, vì bỏ sót gây tốn kém hơn false positive: user chỉ mất một cú nhấp để loại một cảnh báo sai.
- Các kết quả này chỉ nói về lỗi sản phẩm, không phải cả 29 criteria.

### Model rẻ hơn Opus
Các model dưới đây dùng cùng tiêu chí, luật và cách tính với Opus. Input là video gửi thẳng, kèm ảnh cắt mỗi 0,5 giây.

| Model | Recall | Trong đó nêu đúng là có lỗi | False positive | Lỗi đã xác nhận trên 5 video Vita Dream | Chi phí mỗi video Vita Dream | Thời gian |
|---|---|---|---|---|---|---|
| Opus 5.6, baseline | **10/12** | **9/12** | 3/12 | Mốc | $0,58–1,40 | 89–232 giây |
| Qwen4-Max | 7/12 | 4/12 | 3/12 | 1/7 | $0,066 | 107 giây |
| **Gemini Helium** | 6/12 | 3/12 | **1/12** | **4/7** | **$0,034** | **65 giây** |
| Gemini Helium + 5 frame nét | 8/12 | 6/12 | 0/11 | Chưa chạy | Chưa chạy, đắt hơn khoảng 60% mỗi scene | Chưa chạy |
| Qwen3.8 Omni-Flash | 5/12, cả hai lần | 1/12, lần đầu | 0/12, cả hai lần | 1/7 và 0/7 | $0,007 | 119 giây |
| Qwen4-35B-A3B | 4/12 | 2/12 | 0/12 | 0/7 | $0,002 | 69 giây |
| Gemini 4 Neon | Chưa chạy | Chưa chạy | Chưa chạy | 3/7 | $0,136 | 118 giây |

Confidence interval 95% của recall: Opus 55–95%, Qwen4-Max 32–81%, Helium 25–75%, Omni-Flash 19–68%, Qwen4-35B 14–61%. Chi phí và thời gian là median trên 5 video dài 14–59 giây, riêng Opus được ghi theo khoảng.

- Helium là model phù hợp nhất để chấm hằng ngày. Model này tìm lại được số "1555" bị méo, tem trên hông xe bị sai, chữ Black Friday hiện quá nhanh, và ba nhân vật BigPAM đổi nhạc cụ. Tuy nhiên, Helium bỏ sót bánh xe không quay, giày giống Nike và tài xế đổi giày.
- Ghép Helium với Qwen4-Max bắt được 8/12, false positive 3/12. Tuy nhiên, nếu chỉ tính scene nêu đúng lỗi thì chỉ được 4/12, nên không đáng để ghép khi chấm hằng ngày.
- Omni-Flash cho kết quả ổn định: 22/24 scene có cùng kết luận giữa hai lần chấm.
- Về phần nghe, Omni-Flash, Helium và Neon đều chép được câu "What? One million credits?" trong Black Friday, dù câu này không có trong prompt.

Bắt đúng scene chưa có nghĩa là nêu đúng lỗi. Cách tính khóa trước coi một scene là bắt được nếu model báo BC1, BC2 hoặc BC6. Tuy nhiên, nhiều lần model báo BC1 chỉ để nói "có logo trên áo". Nguyên nhân có thể là câu "Logo trên vật thể thì cảnh báo" trong tiêu chí BC1, và luật v1.1 ở mục 8 sửa đúng chỗ này. Số khóa trước được giữ nguyên, còn cột "nêu đúng là có lỗi" được đếm sau khi đã biết nhãn. Nếu đọc lại false positive theo cùng cách, Opus vẫn 3/12, Qwen4-Max còn 2/12 và Helium còn 0/12.

Ngoài ra, Helium được thử với input tốt hơn. Hiện ảnh gửi kèm là frame cắt mỗi 0,5 giây, đã thu nhỏ còn 500 px chiều ngang. Trong lần thử này, mỗi scene có thêm 5 frame cách đều nhau, cạnh dài 1280 px, và prompt có thêm câu yêu cầu so logo, chữ in, chi tiết sản phẩm. Cách tính được khóa trước khi chấm.

| | Recall | Nêu đúng là có lỗi | False positive | Chi phí mỗi scene | Thời gian |
|---|---|---|---|---|---|
| Video và ảnh nhỏ | 6/12 [25–75%] | 3/12 | 1/12 | $0,017 | 22,5 giây |
| Thêm 5 frame 1280 px và sửa prompt | 8/12 [39–86%] | 6/12 | 0/11 | $0,028 | 22,5 giây |

Kết quả là bắt thêm 3 scene và mất 1 scene (p ≈ 0,63). Do đó, đây là hướng nên thử tiếp trước khi đổi sang model đắt hơn, nhưng cần chạy trên mẫu lớn hơn thì mới kết luận được là tốt hơn. Lần thử này thiếu một scene đạt vì chạm trần chi phí. Frame và prompt được thay đổi cùng lúc, nên chưa tách được phần nào có tác dụng hơn.

Giới hạn của phép so này:
- Opus được tự phóng to từng vùng, còn năm model kia thì không. Một phần chênh lệch có thể đến từ đây.
- Bảy lỗi đã xác nhận do Opus tìm ra trước, nên cột đó có lợi cho Opus.
- Ba model có giá cao hơn được thêm vào sau khi thấy hai model rẻ nhất bỏ sót nhiều. Prompt và cách tính không đổi.
- Kết quả 4/7 của Helium đến từ một lượt chấm. Khi chấm lại video Green SM dọc qua công cụ với brief chi tiết hơn, Helium bỏ sót lỗi 1555. Do đó, user vẫn cần xem hết video kể cả khi AI không báo lỗi.
- Một lượt Helium chạy ở hạng giá rẻ, bằng nửa giá thường.
- Việc đối chiếu cảnh báo với bảy lỗi mới làm một lượt. Các bước đối chiếu khác trên trang này cũng vậy, chưa được kiểm lại lần hai.

## 4. Quy tắc để kết quả đáng tin
1. Khóa trước khi chấm: luật, code và cách tính điểm được ghi mã băm trước, sau đó kiểm lại.
2. Không mở nhãn giữa chừng: chấm xong hết một bộ thì mới mở nhãn.
3. Sửa trên bộ cũ, thử trên bộ mới: video đã dùng để chỉnh luật thì không dùng để báo kết quả.
4. Người chấm trước, sau đó mới xem kết quả của máy.
5. Nếu đổi luật hoặc model thì phải chạy lại từ đầu.

## 5. Người chấm
- Mỗi video cần 3 người chấm độc lập, không biết máy báo gì. Đáp án được lấy theo đa số.
- Mỗi người chọn một trong ba mức: phải sửa / nên sửa / đăng được, kèm timestamp và lý do.
- Mức khớp giữa người với người cần được đo trước. Nếu hai người còn không đồng ý với nhau thì không thể đòi máy khớp hơn.
- Nếu lý do không khớp với criteria nào thì ghi lại để bổ sung vào RUBRIC.

## 6. Cần bao nhiêu video
Muốn nói bộ đánh giá bỏ sót tối đa 10% với độ tin cậy 95% thì cần ít nhất 29 video có lỗi và không được sót video nào. Nếu đã sót thì cần nhiều video hơn. Hiện mới có 12 scene lỗi, nên cần thêm mẫu trước khi khẳng định.

## 7. Lỗi của chính bộ chấm

| Lỗi | Bằng chứng | Cách sửa |
|---|---|---|
| Báo cả lỗi nhỏ ở video tốt | 10/10 video tốt của VideoFeedback có ít nhất một lỗi | AI đề xuất mức phải sửa hoặc nên sửa, chỉ mức phải sửa mới giữ video lại |
| Hỏi quyền hình ảnh với mọi khuôn mặt | CP2 báo ở 9/24 scene, 5 scene trong đó là scene đạt | Chỉ báo logo, nhân vật nhận ra được |
| Không hiểu ý đồ video | False positive ở transition kiểu lướt và chi tiết theo phong cách game | Ghi sẵn ý đồ video, user xác nhận trước khi chấm |
| Một lỗi, hai mã | Hai phiên ghi cùng lỗi với mã khác nhau | Gộp theo timestamp và vật thể, đo riêng mức khớp mã |
| Không nghe được tiếng | 6 video đều cần user nghe | Module Audio |

Mỗi lỗi sửa xong đều phải thử trên video mới trước khi thay bản đang dùng.

## 8. Luật v1.1: đề xuất, chưa đo

| Chỗ sửa | v1 | v1.1 |
|---|---|---|
| Q4 Legibility | AI ước lượng từ ảnh cách nhau 0,5 giây | Code và OCR đo hold time, contrast, sau đó user chốt |
| Q6 Motion quality | Chỉ user chấm | AI được cảnh báo, user chốt |
| CP2 Usage rights | Hỏi với mọi khuôn mặt | Chỉ hỏi logo và nhân vật nhận ra được |
| BC1 Logo usage | Có logo trên vật thể cũng cảnh báo | Phải nêu logo sai ở đâu, không thì code loại |
| Mức lỗi | User xác nhận là lỗi thì Not ready | Chỉ mức phải sửa mới giữ video lại |

Để biết v1.1 có tốt hơn không, cần chấm cả hai bản luật trên cùng một nhóm scene mới và qua cùng một cách gọi model.

## 9. Đề xuất thử trong một tuần
Đây là kế hoạch, chưa được chạy.
- Cách làm: một user chấm mọi bản sắp gửi duyệt bằng gói Tiêu chuẩn. Người duyệt vẫn xem hết video.
- Ba số cần ghi: số cảnh báo được đồng ý, số lỗi máy bỏ sót, số vòng sửa trước khi đăng.
- Điều kiện dừng: dưới một nửa số cảnh báo được đồng ý.
- Điều kiện dữ liệu: chỉ dùng video được phép gửi ra dịch vụ bên ngoài.
