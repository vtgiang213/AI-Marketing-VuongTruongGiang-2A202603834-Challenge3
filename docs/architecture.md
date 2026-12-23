# Kiến trúc bộ đánh giá và trace lỗi

| | **v1: đã chạy và đã đo** | **v2: thiết kế, chưa đo** |
|---|---|---|
| Chấm | Một model chung (Opus 5.6) qua CLI | Sáu bộ chuyên biệt, mỗi bộ một loại model (phần 5) |
| Chạy | Mọi video như nhau | Ba gói Tiết kiệm, Tiêu chuẩn, Kỹ (phần 6) |
| Trace | Giây lỗi, số shot suy ra từ điểm cut | Thêm prompt, reference, model của từng shot từ Dream |
| Kết quả | [Kiểm chứng](validation.md) | Chưa có |

v1 dùng CLI để thử nhanh, không phải viết phần gọi model. Bản sản phẩm nên gọi API để kiểm soát chi phí, chạy song song và ghi log. Đã thử bản gọi API trên một video, số đo ở phần 6.

## 1. Luồng chính
```
ĐẦU VÀO   video + brief (có ý đồ) + brand assets + hồ sơ nền tảng + trace của agent
   |
1. KIỂM   code: thời lượng, aspect ratio, âm lượng, đứng hình, nhấp nháy
2. CHẤM   AI: hai phiên độc lập, chọn mã lỗi, nêu giây và căn cứ
3. LUẬT   code: loại phát hiện thiếu căn cứ, xếp Chặn / Cảnh báo
4. CHỐT   người: xem đoạn được chỉ, trả lời phải sửa / nên sửa / không phải lỗi
   |
   +--> KẾT LUẬN     Not ready / Needs review / Publish-ready (đề xuất)
   +--> PHIẾU LỖI    trace + mô tả + khâu gây ra + đề xuất
           |
5. THỐNG KÊ   gom phiếu theo mã lỗi và theo khâu
6. SỬA AGENT  mỗi lần một khâu
7. KIỂM LẠI   render lại cùng brief, chấm cùng phiên bản luật, so trước và sau
```
Song song: **kiểm bộ chấm** bằng benchmark công khai và người chấm blind. Đổi luật hoặc đổi model thì phải kiểm lại.

| Phần | Vì sao tách riêng | Hiện trạng |
|---|---|---|
| 1. Kiểm thông số | Con số thì không để AI đoán | Có code |
| 2. Chấm | Hai phiên không thấy nhau mới biết AI có ổn định không | Có, qua CLI; chưa tự chọn mã lỗi |
| 3. Luật | AI không được tự ra kết luận | Có code, có bài thử |
| 4. Chốt | Ý đồ và mức chấp nhận là việc của người | Có phiếu |
| 5. Thống kê, phiếu lỗi | Biến lỗi lẻ thành việc cần sửa | Có bản mẫu |
| 6–7. Sửa, kiểm lại | Chứng minh agent tốt lên | Chưa làm |

## 2. Trace lỗi: ba phần, nối bằng shot_id

| Phần | Ghi gì | Ai ghi | Hiện trạng |
|---|---|---|---|
| **A. Tạo video** | session_id, phiên bản brief; từng shot: shot_id, giây bắt đầu và kết thúc trong video, prompt, reference, model, tham số, lần render, clip gốc trước khi dựng | Agent Dream | Xem được prompt và reference từng shot trong app, chưa nối vào phiếu lỗi |
| **B. Đánh giá** | video_id, phiên bản luật, model chấm, số đo, mã lỗi, giây, frame, căn cứ, mấy phiên cùng báo | Bộ kiểm | Có, trừ mã lỗi tự động |
| **C. Xử lý** | ai chốt, mức, lý do, đã sửa gì, video sau khi sửa, lỗi còn không, có lỗi mới không | Người và bộ kiểm | Mới có phần chốt |

Bộ kiểm chỉ biết lỗi ở **giây nào**. Bảng shot của agent đổi giây đó thành **shot nào**, từ đó mở ra prompt và reference đã dùng.

## 3. Từ trace ra khâu gây ra
Hỏi lần lượt, dừng ở câu đầu tiên trả lời "có":
1. Brief thiếu hoặc sai thông tin này? -> **Brief**
2. Clip gốc đúng, bản dựng mới sai? -> **Editing, Compositing, Typography, Audio mix hoặc Export**
3. Prompt của shot thiếu hoặc sai ý trong brief? -> **Prompt**
4. Shot không được gắn reference, hoặc gắn reference khác các shot còn lại? -> **Reference**
5. Prompt và reference đều đúng mà hình vẫn sai? -> **Generation**

Chưa có trace A thì phiếu chỉ ghi "khâu nghi gây ra". Có trace A và trả lời đủ các câu trên thì ghi "khâu đã xác định". Render lại sau khi sửa mà hết lỗi thì ghi "đã kiểm chứng".

## 4. Trạng thái của một phiếu lỗi
Mới báo -> Người xác nhận -> Xác định khâu -> Đã sửa -> Kiểm lại -> Đóng, hoặc mở lại nếu lỗi còn.

## 5. Bộ chấm chuyên biệt
**v2, chưa chạy.** Số liệu trong [phần kiểm chứng](validation.md) là của v1.

### Vì sao chia theo bằng chứng
Bốn nhóm BR, BC, Q, CP trả lời câu "so với cái gì", hợp để báo cáo. Nhưng trong cùng một nhóm, BC1 cần nhìn logo, BC5 cần đọc chữ, BC7 cần nghe. Chia theo nhóm thì mỗi bộ chấm vẫn phải làm đủ mọi việc. Ma trận tiêu chí đã có sẵn chiều thứ hai (Visual, On-screen text, Motion, Audio), nên lấy chiều đó làm gốc.

Nguồn [7] cũng làm vậy: mỗi câu hỏi một bộ chấm, mỗi bộ nhận đầu vào khác nhau. Trên 120 scene blind label của họ, bộ chấm sản phẩm xem cả clip kèm ảnh gốc đạt AUC 0,84, bộ chỉ xem frame đầu 0,69, điểm chất lượng chung 0,48–0,57.

### Phân công

| Bộ chấm | Loại | Chỉ được xem | Tiêu chí phụ trách | Loại model cần thử |
|---|---|---|---|---|
| **Thông số (Code)** | Code | File video | BR5, CP3, CP5, Q9 | FFmpeg, OpenCV |
| **Chữ** | OCR + model ngôn ngữ | Chữ kèm giây hiện, vị trí; copy, font, safe zone | BR3, BC4, BC5, Q4, CP4 | OCR tiếng Việt, model ngôn ngữ nhỏ |
| **Brand và sản phẩm** | Model nhìn ảnh, nét cao | Ảnh phóng to của logo, sản phẩm; brand assets gốc | BC1, BC2, BC3, BC6, CP2 | Model mạnh về chi tiết ảnh |
| **Hình và chuyển động** | Model xem video | Chuỗi frame dày, cặp shot cạnh nhau, shot list | Q1, Q2, Q5, Q6, Q7, Q8 | Model nhận video trực tiếp |
| **Brief** | Model nhìn ảnh + ngôn ngữ | Brief tách thành từng ý, ảnh toàn video | BR1, BR2, BR4, Q3, CP1 | Model đa năng |
| **Âm thanh** | Chuyển lời thành chữ + model nghe | Audio track, kịch bản, tên brand | BR6, BC7, BC8, Q10 | Whisper cho lời đọc; người nghe phần còn lại |

Mỗi tiêu chí có đúng một bộ phụ trách. Q3 và BC8 vẫn do người quyết, bộ chấm chỉ gợi ý.

### Luồng chạy
1. **Chuẩn bị (một lần):** tách shot, cắt frame, OCR, tách audio, đọc trace của agent.
2. **Ý đồ video:** một câu nói video nhại hay bắt trend gì, người làm xác nhận. Mọi bộ chấm đọc cùng ý đồ này, để tránh false positive như với hai video GTA.
3. **Chấm song song:** các bộ không thấy kết quả của nhau.
4. **Chuyển việc:** thấy lỗi ngoài phần mình thì ghi "chuyển cho bộ X", không tự báo. Bộ X xem lại đúng giây đó rồi mới báo.
5. **Gộp bằng code:** cùng mã lỗi và cùng đoạn giây thì thành một phiếu.
6. **Luật và người chốt:** như phần 1.

Số bộ được chạy phụ thuộc gói chấm ở phần 6.

### Khi nào chạy hai phiên
Bản hiện tại chạy hai phiên cho mọi tiêu chí. Bản mới chỉ chạy phiên thứ hai khi một tiêu chí **có quyền Chặn** mà AI chấm (BR3, BC1, BC5) bị báo lỗi. Hai phiên cùng báo và cùng chắc mới Chặn.

### Rủi ro

| Rủi ro | Cách giữ |
|---|---|
| Mỗi bộ cố tìm lỗi nên tổng false positive tăng | Đo false positive riêng từng bộ; bộ nào dưới một nửa cảnh báo được người đồng ý thì sửa luật hoặc tắt |
| Lỗi nằm giữa hai bộ bị bỏ sót | Bước chuyển việc; đếm riêng số lỗi bị sót kiểu này |
| Nhiều model, khó bảo trì | Bắt đầu cùng một model, khác đề bài và đầu vào; chỉ đổi model khi số liệu cho thấy tốt hơn |
| Đổi model làm kết quả lệch | Ghi phiên bản từng bộ vào trace, chạy lại benchmark khi đổi |

### Chứng minh là tốt hơn
So hai cấu hình trên **cùng video, cùng luật**: (A) một model chấm chung, (B) các bộ chuyên biệt, cùng model để chỉ khác cách chia. Đo bỏ sót, false positive, repeatability và số token.
- Chỉnh đề bài trên 24 scene đã mở nhãn của nguồn [7], rồi thử trên 24 scene **mới** bốc từ phần còn lại (12 lỗi, 12 đạt).
- Chọn B nếu bỏ sót giảm mà false positive không tăng. Không hơn thì giữ A, vì A đơn giản hơn.
- Sau đó mới thử model khác nhau cho từng bộ. Mẫu 24 scene chỉ thấy được khác biệt lớn.

### Giao việc cho model

| Việc | Loại model | Lý do |
|---|---|---|
| Chuyển động, transition | Model nhận video trực tiếp | Ảnh cách nhau 0,5 giây dễ bỏ sót lỗi ngắn |
| Chữ | OCR và code, model ngôn ngữ so nghĩa | Thời gian hiện và tương phản phải đo |
| Lời đọc | Chuyển lời thành chữ, người nghe lại | So được với kịch bản |
| Logo, sản phẩm | Model nhìn ảnh mạnh và `zoom.py` | Lỗi nằm ở chi tiết nhỏ |

**Lỗi hình chỉ cần một model chấm chính:** model nhỏ có quá nhiều false positive nên không lọc trước được. Model và số liệu ở [phần chọn model](#chọn-model).

## 6. Chi phí, thời gian và ba gói chấm
Cách chia ba gói là đề xuất cho v2. Chi phí và thời gian trong bảng ba gói được đo riêng từng model, với luật v1; bảng ở cuối phần là số đo của Opus.

**Nguyên tắc:** việc rẻ làm trước, việc đắt chỉ làm khi cần. Luật chấm và mã lỗi giống nhau ở cả ba gói; chỉ khác số bộ chấm được chạy. Tiêu chí chưa chạy phải ghi "chưa kiểm", không ghi "đạt".

### Ba gói

| | **Tiết kiệm** | **Tiêu chuẩn** | **Kỹ** |
|---|---|---|---|
| Dùng khi | Agent đang thử nhiều bản nháp | Bản định đưa cho người duyệt | Bản sắp đăng, có claim, giá, người nổi tiếng, hoặc ngân sách lớn |
| Code | Đo thông số, OCR chữ | Đo thông số, OCR chữ | Đo thông số, OCR chữ |
| Model | **Qwen3.8 Omni-Flash** xem và nghe cả video | **Gemini Helium** xem và nghe cả video | **Helium + Qwen4-Max** chạy cùng lúc, lấy mọi cảnh báo |
| Chi phí đã đo, median 5 video | $0,007 | $0,034 | $0,10 |
| Recall / false positive, 24 scene | 5/12, 0/12 | 6/12, 1/12 | 8/12, 3/12 |
| Scene nêu đúng là có lỗi, đọc lại sau | 1/12 | 3/12 | 4/12 |
| Thời gian đã đo, median | 119 giây | 65 giây | 107 giây |
| Thời gian mục tiêu | 30 giây | 90 giây | 3 phút |
| Kết luận cao nhất | Chỗ cần xem, không kết luận đăng được | Publish-ready (đề xuất) | Publish-ready (đề xuất) |
| Bỏ sót cho phép | Không đặt | ≤ 10% | ≤ 10%, lỗi Chặn được xem hai lần |
| Đánh đổi | Sót nhiều, chậm hơn mục tiêu | Sót ít nhất một nửa số scene lỗi | Đắt gấp ba, nhiều false positive hơn |
| Hiện trạng | Model đã chạy, OCR chưa nối | Model đã chạy, bước soi lại frame nét chưa | Kết quả ghép từ hai lượt chạy riêng |

Chưa gói nào đạt mức bỏ sót 10%. Mốc mặc định là **Tiêu chuẩn**; code tự nâng lên Kỹ khi brief có claim, giá, khuyến mãi hoặc nhân vật có thật.

Opus 5.6 không nằm trong gói nào. Nó là **baseline**: bắt 10/12 scene lỗi, nhưng tốn $0,58 mỗi video 19 giây.

### Chi phí chấm so với chi phí làm video
Giá lấy từ [trang giá Vita Dream](https://dream.vita.day/pricing) ngày 23/12/2026: gói Starter $1.500 cho 500.000 credits, công ty Vingroup giảm 67%, khoảng 250 credits mỗi giây video.

| So với | Credits | Giá niêm yết | Giá Vingroup | Một lượt chấm chiếm |
|---|---|---|---|---|
| Render một lượt video 19 giây | ~4.750 | $14,25 | $4,70 | 4% / **12%** |
| Toàn bộ clip nguồn của video [Green SM dọc](https://dream.vita.day/academy/gsm-gta-doc) | 145.247 | $436 | $144 | 0,1% / 0,4% |
| Một bản motion của video [Black Friday](https://dream.vita.day/academy/black-friday), trung bình 28 bản | ~546 | $1,64 | $0,54 | 51% / **154%** |

Hai dòng đầu dùng $0,58 đo qua API. Dòng cuối dùng $0,83 đo qua CLI trên video đó.

**Rút ra:**
- **Mức đề xuất: mỗi lượt chấm ≤ 5% tiền render phần được chấm**, tính theo giá Vingroup. Video 15–20 giây được khoảng $0,19–0,25.
- **Video render bằng model:** chấm rẻ hơn render nhiều, nên đáng chấm mỗi bản định đưa người duyệt.
- **Bản motion hoặc chỉnh sửa nhỏ:** chấm đầy đủ còn đắt hơn làm ra nó. Chỉ chạy code và gói Tiết kiệm, để gói Tiêu chuẩn cho bản cuối.
- Phần trăm phải tính theo **số lần chấm**. Chấm năm lần, mỗi lần 5%, là 25%.

Credits là giá bán, không phải chi phí vận hành thật của Vita Dream. Có số nội bộ thì cần tính lại.

### Quy trình tiết kiệm token
Thiết kế, chưa đo. Mỗi bước chỉ chuyển sang bước sau phần thật sự cần.

| Bước | Làm gì | Chạy bằng |
|---|---|---|
| **1. Chặn sớm** | Sai thời lượng, aspect ratio, mất tiếng, nhấp nháy thì trả lại ngay, chưa gọi AI | Code |
| **2. Tìm chỗ đáng chú ý** | Quét mọi frame, ghi điểm cut và chỗ hình đổi bất thường; đọc chữ | Code, OCR |
| **3. Xem cả video một lượt** | Nhận video và danh sách ở bước 2, ghi giây và vùng đáng nghi | Gemini Helium |
| **4. Soi lại chỗ nghi** | Cắt vùng nét gốc quanh vật thể rồi chốt | Gemini Helium |
| **5. Lượt thứ hai** | Chỉ khi có lỗi được quyền Chặn (BR3, BC1, BC5) hoặc ca lưng chừng | Qwen4-Max |

Khi agent render lại một shot, chỉ chấm shot đó và hai chỗ nối.

**Không dùng model nhỏ để lọc trước:** trong [benchmark 120 scene](validation.md#3-so-với-bộ-chấm-khác), Qwen3.5-9B chỉ cho qua 21 scene. Lọc như vậy bớt được 18% số scene, nhưng 1 trong 21 scene đó là scene lỗi.

**Ba chỗ dễ bỏ sót, phải giữ:**
- **Lỗi ngắn giữa shot.** Gậy golf đứt ở giây 3,3 của video Vinhomes chỉ kéo dài khoảng 0,1 giây. Model xem video thường lấy 1–2 frame mỗi giây nên có thể bỏ qua. Vì vậy bước 2 phải quét mọi frame rồi gửi kèm ảnh chỗ bất thường.
- **Logo và sản phẩm.** Lỗi nhỏ dễ mất khi video bị thu nhỏ. Mỗi shot có logo hoặc sản phẩm luôn gửi kèm một ảnh cắt nét và ảnh gốc để so, kể cả khi bước 3 không báo gì.
- **Chữ đọc bằng OCR.** OCR có thể đọc sai dấu tiếng Việt hoặc chữ cách điệu. OCR thấy lệch thì chuyển AI đọc lại, không tự trả video về.

**Giảm phần chữ trong prompt:** đặt luật và brand guidelines lên đầu để dùng cache, bỏ tiêu chí không áp dụng, ví dụ video không có lời đọc thì bỏ nhóm âm thanh. Phần này tiết kiệm ít hơn giảm ảnh. Trong phiên API đã đo, 73% tiền là đưa ảnh và prompt vào lần đầu.

**Điều kiện để dùng quy trình này:** chạy lại trên các scene đã có nhãn. Tỉ lệ bỏ sót không tăng so với v1 thì mới thay.

### Chọn model
Danh sách và giá lấy từ OpenRouter ngày 23/12/2026, khi có 87 model nhận video. Giá tính cho 1M token vào / ra.

| Model | Ra mắt | Giá | Nghe tiếng | Kết luận |
|---|---|---|---|---|
| [Gemini Helium](https://openrouter.ai/google/gemini-helium) | 18/12/2026 | $1,5 / $7,5 | Có | Chấm chính: tìm lại nhiều lỗi thật nhất, nhanh nhất |
| [Qwen4-Max](https://openrouter.ai/qwen/qwen4-max) | 16/11/2026 | $1,43 / $4,28 | Không | Model thứ hai của gói Kỹ |
| [Qwen3.8 Omni-Flash](https://openrouter.ai/qwen/qwen3.8-omni-flash) | 21/09/2026 | $0,15 / $0,47 | Có | Gói Tiết kiệm |
| [Qwen4-35B-A3B](https://openrouter.ai/qwen/qwen4-35b-a3b) | 04/12/2026 | từ $0,02 / $0,15 | Không | Không dùng: sót nhiều nhất, và tả nhạc nền dù không nghe được |
| [Gemini 4 Neon](https://openrouter.ai/google/gemini-4-neon) | 18/11/2026 | $3 / $15 | Có | Không dùng: đắt gấp bốn Helium mà tìm lại ít lỗi hơn |
| Opus 5.6 | 21/12/2026 | $4 / $20 | Không | Baseline |

**Nghiên cứu tháng 12/2026 dẫn tới cách chọn này:**
- [Benchmarking Video Reward Models](https://arxiv.org/abs/2612.24019): trên 3.915 video, model đa phương thức lớn khớp với người hơn 15 model chuyên chấm. Gemini 4 Neon đạt 0,84, Qwen4-Max 0,72.
- [Logo Is All You Need?](https://arxiv.org/abs/2612.33148): gắn watermark Sora làm VideoScore v1.1 tăng điểm. Vì vậy không dùng họ model này cho video có logo.
- [Vibrics](https://arxiv.org/abs/2612.12662) dùng Qwen3.8 Flash và Omni-Flash trong bộ chấm. [AdMuse Video](https://arxiv.org/abs/2612.28881) chấm quảng cáo bằng Gemini 4 Hydrogen, đời trước của Helium.
- [Verus-Insight-8B](https://huggingface.co/Verus-Team/Verus-Insight-8B) chuyên tìm lỗi video AI, nhưng giấy phép chỉ cho nghiên cứu phi thương mại.

Model thay đổi hằng tháng, nên phần cố định là bài thử: cùng 24 scene, cùng luật, cùng cách tính. Có model mới thì chạy lại, tốn khoảng $0,4 với model cỡ Helium.

### Số đo thật của v1
Một phiên Opus 5.6 chấm chung. Chi phí do CLI quy đổi theo giá API.

| Video | Độ dài | Chuẩn bị | AI chấm | Chi phí mỗi phiên |
|---|---|---|---|---|
| Vinhomes | 14 giây | 8 giây | 113 giây | $0,79 |
| Green SM dọc | 19 giây | 5 giây | 127 giây | $1,05 |
| Green SM ngang | 35 giây | 10 giây | 127 giây | $0,82 |
| Black Friday | 36 giây | 15 giây | 115 giây | $0,83 |
| BigPAM | 59 giây | 23 giây | 232 giây | $1,40 |

**Một video khoảng 15 giây mất chừng 2 phút và $0,8 mỗi phiên.** Chạy hai phiên thì chi phí gấp đôi. Năm phiên trên chạy cùng lúc; một video 16 giây chạy riêng hai phiên mất 44 và 48 giây, nên thời gian còn phụ thuộc số phiên chạy song song.

Độ dài không quyết định chi phí: video 14 giây tốn gần bằng video 36 giây, vì AI phóng to nhiều hay ít tùy số chỗ đáng ngờ.

Với benchmark, video ngắn hơn nên nhanh và rẻ hơn:

| Benchmark | Số phiên | Thời gian median | Khoảng | Chi phí median |
|---|---|---|---|---|
| Ad review | 24 | 30,5 giây | 21–47 | Không lưu |
| VideoFeedback | 20 | 28,5 giây | 22–236 | $0,23 (10 phiên) |
| Artifact-Bench | 20 | 53,5 giây | 25–209 | $0,35 (10 phiên) |

**Thử gọi thẳng API** trên video Green SM dọc, cùng model và cùng đề bài, một phiên mỗi cách:

| | Qua CLI | Qua API |
|---|---|---|
| Chi phí | $1,05 | **$0,58** |
| AI chấm | 127 giây, chạy cùng 4 phiên khác | 89 giây, chạy riêng |
| Lỗi người đã xác nhận | 2/3 | 3/3 |

Bản API gửi hết ảnh ngay lượt đầu, gọi nhiều lần phóng to cùng lúc và giới hạn 20 ảnh. Mới thử một video, nên chưa kết luận được API chấm tốt hơn.

**Tiền nằm ở đâu:** trong $0,58, khoảng $0,42 (73%) là tiền đưa ảnh và prompt vào lần đầu, $0,14 (25%) là phần AI viết ra, còn lại là đọc lại cache. Hai cách giảm lớn nhất là đổi sang model nhận thẳng video, và chỉ chấm lại shot đã sửa.

**So với mục tiêu:** v1 chậm hơn mức 90 giây của gói Tiêu chuẩn. Hai chỗ cắt trước là giới hạn số lần phóng to và chỉ chấm lại shot đã sửa.

### Chọn hoặc thay model: bốn trục
AUC chỉ cho biết model phân biệt scene lỗi và scene đạt tốt đến đâu. Mỗi model hoặc gói chấm được đo đủ bốn trục trên cùng video, cùng luật:

| Trục | Đo gì | Vì sao cần | Mức đạt đề xuất | v1 (Opus 5.6) |
|---|---|---|---|---|
| **Bắt lỗi** | Tỉ lệ bỏ sót, AUC | Lỗi brand lọt ra ngoài khó gỡ | Bỏ sót ≤ 10% | Bỏ sót 2/12, AUC 0,80 |
| **Repeatability** | Hai phiên trên cùng video, tỉ lệ trùng chỗ hỏng | Kết quả tự dao động thì không biết agent tốt lên hay do may rủi | ≥ 80% | 22/36 chỗ hỏng ở 6 video (61%) |
| **False positive** | Tỉ lệ scene đạt bị báo lỗi | False positive nhiều thì người duyệt sẽ bỏ qua cảnh báo | Người đồng ý ≥ 50% cảnh báo | 3/12 scene quảng cáo đạt, 10/10 video tốt ở VideoFeedback |
| **Chi phí và latency** | $ và giây cho một video 15 giây, ở median và mức 95% | Chấm nằm trong vòng lặp của agent nên chạy nhiều lần | Theo gói chấm | Khoảng 2 phút, $0,8 mỗi phiên |

**Thứ tự chọn:**
1. Loại cách chấm không đạt mức bỏ sót. Rẻ hay nhanh không bù được.
2. Loại cách chấm chậm hơn mức của gói, tính ở mức 95% chứ không chỉ median.
3. Loại cách chấm không đạt repeatability nếu dùng để so bản agent cũ và mới.
4. Trong số còn lại, chọn tổng chi phí thấp nhất: tiền chấm + phút người xem cảnh báo + tiền render lại do false positive.

Không cách nào qua được bước 1 và 2 thì giữ cách đang dùng, không hạ mức bỏ sót.

Repeatability cao chưa đủ: model có thể sai giống nhau ở mọi lần chạy. Vì vậy trục này luôn đọc cùng trục bắt lỗi.

**Dùng làm regression test cho agent:** giữ một bộ brief cố định, chấm bản agent cũ và mới bằng cùng model, cùng luật, mỗi video hai phiên. Chỉ coi là thay đổi thật khi chênh lệch giữa hai bản lớn hơn chênh lệch giữa hai phiên của cùng một video.
