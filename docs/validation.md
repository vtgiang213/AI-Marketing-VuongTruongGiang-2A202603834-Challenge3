# Kiểm chứng bộ chấm

**Câu hỏi:** khi bộ chấm nói một video đăng được hoặc chưa đăng được, có tin được không?

Các bước đối chiếu bằng cách đọc mô tả lỗi mới làm một lượt, chưa kiểm lại lần hai.

## 1. Năm phép kiểm

| # | Phép kiểm | Cách làm | Số đo | Mức đạt đề xuất | Kết quả đến nay |
|---|---|---|---|---|---|
| 1 | **Có bắt được lỗi không** | Chấm video đã có nhãn đúng/sai do người gán | Tỉ lệ bỏ sót | ≤ 10% | Bỏ sót 2/12 cảnh quảng cáo [5–45%], 1/20 video lỗi AI [1–24%], 0/10 video kém [0–28%] |
| 2 | **Có báo thừa không** | Chấm cảnh người gán là ổn; người xét từng cảnh báo | Tỉ lệ báo nhầm; tỉ lệ cảnh báo người đồng ý | Người đồng ý ≥ 50% cảnh báo | Báo nhầm 3/12 cảnh quảng cáo [9–53%], nhưng **10/10 video tốt** ở VideoFeedback [72–100%] |
| 3 | **Chấm lại có giống không** | Hai phiên độc lập trên cùng video | Số sự cố trùng ÷ tổng số sự cố khác nhau | ≥ 80% | 22/36 = 61% ở 6 video |
| 4 | **Có khớp quyết định đăng không** | Người chấm mù: phải sửa / nên sửa / đăng được | Tỉ lệ khớp, so với mức khớp giữa người với người | Không kém mức khớp giữa hai người | Chưa làm |
| 5 | **Có giúp agent tốt lên không** | Sửa một khâu theo phiếu lỗi, render lại cùng brief | Lỗi đó giảm, lỗi khác không tăng | Giảm ở lượt chấm mù | Chưa làm |

Ngoặc vuông là khoảng tin cậy 95%. Với cảnh quảng cáo chỉ tính lỗi logo và sản phẩm, hai bộ còn lại tính mọi lỗi AI báo.

**Kết luận hiện tại:** bộ chấm dùng được để chỉ chỗ cho người xem lại, chưa đủ tin để tự duyệt video.

### Độ lặp lại
Hai phiên độc lập trên cùng video. Mỗi ô là số chỗ hỏng cả hai cùng thấy trên tổng số chỗ hỏng khác nhau:

| Video | Trùng chỗ hỏng, bỏ qua mã | Trùng cả chỗ hỏng và mã |
|---|---|---|
| Green SM dọc | 5/9 | 5/9 |
| Green SM ngang | 5/8 | 4/9 |
| Vinhomes | 2/4 | 2/4 |
| Black Friday | 4/6 | 4/6 |
| BigPAM | 4/6 | 4/6 |
| Một video chưa công khai | 2/3 | 1/4 |
| **Tổng** | **22/36 = 61%** | **20/38 = 53%** |

- **Lỗi thật khá ổn định:** 7/8 lỗi người đã xác nhận được phiên thứ hai tìm lại. Lỗi còn lại là bánh xe không quay, chỉ một trong ba phiên qua CLI thấy; phiên thử qua API cũng thấy.
- **Phần dao động chủ yếu là chỗ khó chắc:** xi nhan bị khuất, góc máy, chữ nhỏ ở hậu cảnh.
- **Lệch mã ít hơn lệch chỗ hỏng:** gộp theo chỗ hỏng chỉ tăng từ 53% lên 61%, nên phần lớn chênh lệch là hai phiên thấy khác nhau.

Hai phiên được dùng theo hai cách: **Chặn** cần cả hai cùng báo, còn **Cảnh báo** lấy gộp của cả hai để ít bỏ sót. Chỗ hỏng được ghép bằng cách đọc mô tả và đối chiếu.

## 2. Dữ liệu

| Bộ | Kiểm điều gì | Cỡ mẫu | Tiến độ |
|---|---|---|---|
| [Ad review [7]](https://arxiv.org/abs/2611.13178) | Sai logo, sản phẩm trong quảng cáo | 24 cảnh: 12 sai, 12 ổn | Xong |
| [VideoFeedback [10]](https://arxiv.org/abs/2406.15252) | Chất lượng video AI nói chung | 20 video: 10 kém, 10 tốt | Xong |
| [Artifact-Bench [13]](https://arxiv.org/abs/2605.18984) | Lỗi hình ảnh AI, loại lỗi | 20 video, đều có lỗi | Xong |
| Video làm bằng Vita Dream | Cảnh báo trên video thương hiệu thật | 6 video, 34 cảnh báo | Người chốt 12: 8 đúng, 4 không phải lỗi |

12 cảnh báo ở dòng cuối được chọn sẵn để xem, nên không suy ra tỉ lệ đúng chung.

Artifact-Bench chỉ đo được bỏ sót vì không có video sạch. Cả ba bộ công khai đều không đo chữ tiếng Việt, lời đọc, brand guidelines hay quyết định "đăng được".

### Hai benchmark về chất lượng video AI
Cách tính được ghi trước khi mở nhãn.

| | VideoFeedback | Artifact-Bench |
|---|---|---|
| Bắt được | 10/10 video kém [72–100%] | 19/20 video lỗi [76–99%] |
| Báo nhầm | **10/10 video tốt** [72–100%] | Không đo được, bộ này không có video sạch |
| Phân biệt bằng số lỗi và mức chắc chắn | AUC **0,92** | Không áp dụng |
| Tương quan hạng với điểm người chấm | –0,61: càng nhiều lỗi, điểm người càng thấp | Không áp dụng |
| Đúng loại lỗi như nhãn | Không có nhãn loại lỗi | 13/20 rõ ràng, 3 lưỡng lự |

**Phát hiện quan trọng nhất: có lỗi chưa có nghĩa là không đăng được.** Ở VideoFeedback, bộ chấm tìm ra ít nhất một lỗi ở cả 20 video, kể cả 10 video người chấm cho điểm tốt. Biết "có lỗi" thì không phân biệt được gì, còn biết **lỗi nhiều và chắc đến đâu** thì phân biệt khá tốt. Vì vậy mỗi lỗi phải có mức phải sửa hoặc nên sửa, và người chốt mức đó.

Các điểm cần lưu ý:
- 10 video kém và 10 video tốt được lấy ở hai đầu thang điểm, nên AUC 0,92 cao hơn khi gặp video lưng chừng. Video dài trung vị 2 giây, làm bằng model đời 2024.
- Ở Artifact-Bench, 2 trong 19 video chỉ bị báo về quyền hình ảnh, không phải lỗi hình. Chỉ tính lỗi hình thì bắt được 17/20.
- "Đúng loại lỗi" được xác định bằng cách đối chiếu mô tả với nhãn, sau khi mở nhãn.

## 3. So với bộ chấm khác
Cùng 24 cảnh của bộ Ad review, số càng gần 1 càng phân biệt tốt cảnh sai và cảnh ổn, 0,5 là đoán mò:

| Bộ chấm | AUC |
|---|---|
| Bộ chấm của tác giả, có ảnh sản phẩm gốc | 0,88 |
| **Bộ chấm này, không có ảnh gốc** | **0,80** |
| Qwen3.6-27B xem video | 0,77 |
| Bộ chấm chỉ xem frame của tác giả | 0,71 |
| VideoScore2 | 0,70 |
| DOVER | 0,36 |

Mẫu nhỏ, nên chưa kết luận được bộ này hơn Qwen hay VideoScore2. Bảng này cũng mới so một trục. Muốn chọn hoặc thay model thì cần thêm độ lặp lại, báo nhầm, chi phí và độ trễ, theo [bốn trục chọn model](architecture.md#chọn-hoặc-thay-model-bốn-trục).

### Model nhỏ trên cả 120 cảnh
Tác giả công bố sẵn kết quả của nhiều model trên 120 cảnh, gồm 29 cảnh sai do người chấm mù xác định. Bảng này tính lại từ kết quả đó, không gọi model nào. Cờ báo lỗi là do chính model đưa ra.

| Model | Bắt cảnh sai | Báo nhầm cảnh ổn | AUC |
|---|---|---|---|
| Qwen3.5-9B xem video, có suy luận | **28/29** [83–99%] | 71/91 [68–85%] | 0,69 |
| Đề bài của tác giả, 8 frame, bản model mới hơn | 25/29 [69–95%] | 35/91 [29–49%] | 0,80 |
| Qwen3.6-27B xem video, có suy luận | 21/29 [54–85%] | 48/91 [43–63%] | 0,67 |
| Qwen3.6-27B xem 8 frame, không suy luận | 17/29 [41–74%] | 19/91 [14–30%] | 0,73 |
| Qwen2.5-VL-32B xem ảnh tĩnh | 7/29 [12–42%] | 2/91 [1–8%] | 0,60 |

- **Model nhỏ hoặc bắt được nhiều nhưng báo nhầm nhiều, hoặc báo nhầm ít nhưng bỏ sót nhiều.** Chưa model nào trong bảng đạt cả hai.
- **Qwen3.5-9B chạy lại lần hai** bắt 26/29, và 94/120 cảnh có cùng kết luận.
- Tác giả cũng ưu tiên bắt đủ lỗi, vì bỏ sót tốn hơn báo nhầm: một cảnh báo sai chỉ mất một cú nhấp để loại.
- Các cờ này chỉ nói về lỗi sản phẩm, không phải cả 29 tiêu chí.

### Model rẻ hơn Opus
Cùng tiêu chí, luật và cách tính với Opus, gửi thẳng video cùng ảnh cắt mỗi 0,5 giây.

| Model | Bắt cảnh sai | Trong đó nêu đúng là có lỗi | Báo nhầm | Lỗi đã xác nhận trên 5 video Vita Dream | Chi phí mỗi video Vita Dream | Thời gian |
|---|---|---|---|---|---|---|
| Opus 5.6, mốc để so | **10/12** | **9/12** | 3/12 | Mốc | $0,58–1,40 | 89–232 giây |
| Qwen4-Max | 7/12 | 4/12 | 3/12 | 1/7 | $0,066 | 107 giây |
| **Gemini Helium** | 6/12 | 3/12 | **1/12** | **4/7** | **$0,034** | **65 giây** |
| Gemini Helium + 5 ảnh nét | 8/12 | 6/12 | 0/11 | Chưa chạy | Chưa chạy, đắt hơn khoảng 60% mỗi cảnh | Chưa chạy |
| Qwen3.8 Omni-Flash | 5/12, cả hai lần | 1/12, lần đầu | 0/12, cả hai lần | 1/7 và 0/7 | $0,007 | 119 giây |
| Qwen4-35B-A3B | 4/12 | 2/12 | 0/12 | 0/7 | $0,002 | 69 giây |
| Gemini 4 Neon | Chưa chạy | Chưa chạy | Chưa chạy | 3/7 | $0,136 | 118 giây |

Khoảng tin cậy 95% của tỉ lệ bắt cảnh sai: Opus 55–95%, Qwen4-Max 32–81%, Helium 25–75%, Omni-Flash 19–68%, Qwen4-35B 14–61%. Chi phí và thời gian là trung vị trên 5 video dài 14–59 giây, riêng Opus là khoảng.

- **Helium tìm lại** số "1555" bị méo, tem trên hông xe bị sai, chữ Black Friday hiện quá nhanh, và ba nhân vật BigPAM đổi nhạc cụ. **Sót** bánh xe không quay, giày giống Nike, tài xế đổi giày.
- **Ghép Helium với Qwen4-Max** bắt 8/12, báo nhầm 3/12. Tính riêng cảnh nêu đúng lỗi thì chỉ 4/12.
- **Omni-Flash ổn định:** 22/24 cảnh có cùng kết luận giữa hai lần chấm.
- **Phần nghe:** Omni-Flash, Helium và Neon đều chép được câu "What? One million credits?" trong Black Friday, câu này không có trong đề bài.

**Đọc lại từng cảnh được tính là bắt đúng.** Cách tính khóa trước coi một cảnh là bắt được nếu model báo BC1, BC2 hoặc BC6. Nhiều lần model báo BC1 chỉ để nói "có logo trên áo". Nguyên nhân có thể là câu trong tiêu chí BC1: "Logo trên vật thể thì cảnh báo". Số khóa trước được giữ nguyên; cột "nêu đúng là có lỗi" được đếm sau khi biết nhãn. Đọc báo nhầm theo cùng cách: Opus vẫn 3/12, Qwen4-Max còn 2/12, Helium còn 0/12.

**Thử thêm ảnh nét cho Helium.** Mỗi cảnh thêm 5 frame nét và một câu nhắc so logo, chữ in, chi tiết sản phẩm. Cách tính được khóa trước khi chấm.

| | Bắt cảnh sai | Nêu đúng là có lỗi | Báo nhầm | Chi phí mỗi cảnh | Thời gian |
|---|---|---|---|---|---|
| Video và ảnh nhỏ | 6/12 [25–75%] | 3/12 | 1/12 | $0,017 | 22,5 giây |
| Thêm 5 ảnh nét | 8/12 [39–86%] | 6/12 | 0/11 | $0,028 | 22,5 giây |

Bắt thêm 3 cảnh, mất 1 cảnh (p ≈ 0,63), nên chưa kết luận được là tốt hơn. Thiếu một cảnh ổn vì chạm trần chi phí. Ảnh và câu nhắc được thêm cùng lúc, nên chưa biết phần nào có tác dụng.

**Giới hạn của phép so:**
- Opus được tự phóng to từng vùng, năm model kia thì không. Một phần chênh lệch có thể đến từ đây.
- Bảy lỗi đã xác nhận do Opus tìm ra trước, nên cột đó có lợi cho Opus.
- Ba model tầm giá cao hơn được thêm vào sau khi thấy hai model rẻ nhất sót nhiều. Đề bài và cách tính không đổi.
- Một lượt Helium chạy ở hạng giá rẻ bằng nửa giá thường.
- Việc đối chiếu cảnh báo với bảy lỗi mới làm một lượt.

## 4. Quy tắc để kết quả đáng tin
1. **Khóa trước khi chấm:** luật, code và cách tính điểm được ghi mã băm trước, kiểm lại sau.
2. **Không mở nhãn giữa chừng.** Chấm xong hết một bộ mới mở.
3. **Sửa trên bộ cũ, thử trên bộ mới.** Video đã dùng để chỉnh luật không dùng để báo kết quả.
4. **Người chấm trước, xem kết quả máy sau.**
5. **Đổi luật hoặc model thì chạy lại từ đầu.**

## 5. Người chấm
- Mỗi video có 3 người chấm độc lập, không biết máy báo gì. Đáp án theo đa số.
- Mỗi người chọn: phải sửa / nên sửa / đăng được, kèm giây và lý do.
- Đo mức khớp giữa người với người trước. Hai người còn không đồng ý thì không thể đòi máy khớp hơn.
- Lý do nào không khớp tiêu chí nào thì ghi lại, dùng để bổ sung RUBRIC.

## 6. Cần bao nhiêu video
Muốn nói bỏ sót tối đa 10% với độ tin cậy 95% thì cần ít nhất **29 video có lỗi và không sót video nào**; đã sót thì cần nhiều hơn. 12 cảnh sai hiện có chưa đủ để khẳng định, dù kết quả tốt.

## 7. Lỗi của chính bộ chấm

| Lỗi | Bằng chứng | Cách sửa |
|---|---|---|
| Báo cả lỗi nhỏ ở video tốt | 10/10 video tốt của VideoFeedback có ít nhất một lỗi | AI đề xuất mức phải sửa hoặc nên sửa, chỉ mức phải sửa mới giữ video lại |
| Hỏi quyền hình ảnh với mọi khuôn mặt | CP2 báo ở 9/24 cảnh, 5 cảnh trong đó là cảnh ổn | Chỉ báo logo, nhân vật nhận ra được |
| Không hiểu ý đồ video | Báo nhầm kiểu lướt cảnh và chi tiết theo phong cách game | Ghi sẵn ý đồ video, người làm xác nhận trước khi chấm |
| Một lỗi, hai mã | Hai phiên ghi cùng lỗi với mã khác nhau | Gộp theo đoạn giây và vật thể, đo riêng mức khớp mã |
| Không nghe được tiếng | 6 video đều cần người nghe | Module Âm thanh |

Mỗi lỗi sửa xong phải thử trên video mới trước khi thay bản đang dùng.

## 8. Luật v1.1: đề xuất, chưa đo

| Chỗ sửa | v1 | v1.1 |
|---|---|---|
| Q4 Legibility | AI ước lượng từ ảnh cách nhau 0,5 giây | Code và OCR đo thời gian hiện, tương phản; người chốt |
| Q6 Motion quality | Chỉ người chấm | AI được cảnh báo, người chốt |
| CP2 Usage rights | Hỏi với mọi khuôn mặt | Chỉ hỏi logo và nhân vật nhận ra được |
| BC1 Logo usage | Có logo trên vật thể cũng cảnh báo | Phải nêu logo sai ở đâu, không thì code loại |
| Mức lỗi | Người xác nhận là lỗi thì Not ready | Chỉ mức phải sửa mới giữ video lại |

Để biết v1.1 có tốt hơn không, cần chấm cả hai bản luật trên cùng một nhóm cảnh mới, qua cùng một cách gọi model.
