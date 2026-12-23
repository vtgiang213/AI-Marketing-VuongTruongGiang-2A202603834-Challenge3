# Kiến trúc bộ đánh giá và trace lỗi

| | v1: đã chạy và đã đo | v2: thiết kế, chưa đo |
|---|---|---|
| Chấm | Một model chung (Opus 5.6) qua CLI | Sáu module chuyên biệt, mỗi module một loại model (phần 5) |
| Chạy | Mọi video như nhau | Ba gói Tiết kiệm, Tiêu chuẩn, Kỹ (phần 6) |
| Trace | Timestamp lỗi, số shot suy ra từ điểm cut | Thêm prompt, reference, model của từng shot từ Dream |
| Kết quả | [Kiểm chứng](validation.md) | Chưa có |

v1 dùng CLI để thử nhanh mà không phải viết phần gọi model. Tuy nhiên, bản sản phẩm nên gọi API để kiểm soát chi phí, chạy song song và ghi log. Bản gọi API đã được thử trên một video, số đo nằm ở phần 6.

## 1. Luồng chính
```
INPUT   video + brief (có ý đồ) + brand assets + hồ sơ nền tảng + trace của agent
   |
1. TECHNICAL CHECKS     code: thời lượng, aspect ratio, âm lượng, đứng hình, nhấp nháy
2. AI JUDGE             VLM: hai phiên độc lập, chọn mã lỗi, nêu timestamp và căn cứ
3. RULE ENGINE          code: loại phát hiện thiếu căn cứ, xếp Chặn / Cảnh báo
4. HUMAN REVIEW         người: xem đoạn được chỉ, trả lời phải sửa / nên sửa / không phải lỗi
   |
   +--> VERDICT         Not ready / Needs review / Publish-ready (đề xuất)
   +--> ERROR TICKET    trace + mô tả + khâu gây ra + đề xuất
           |
5. ERROR ANALYSIS       gom phiếu theo mã lỗi và theo khâu
6. AGENT IMPROVEMENT    mỗi lần một khâu
7. REGRESSION CHECK     render lại cùng brief, chấm cùng phiên bản luật, so trước và sau
```
Song song với luồng này, chính bộ đánh giá cũng được kiểm bằng benchmark công khai và người chấm blind. Nếu đổi luật hoặc đổi model thì phải kiểm lại.

| Module | Vì sao tách riêng | Hiện trạng |
|---|---|---|
| 1. Technical checks | Những gì đo được bằng số thì không để AI đoán | Có code |
| 2. AI judge | Hai phiên không thấy kết quả của nhau thì mới biết AI có ổn định không | Có, qua CLI; chưa tự chọn mã lỗi |
| 3. Rule engine | AI không được tự ra verdict | Có code, có test |
| 4. Human review | Ý đồ và mức chấp nhận là việc của user | Có phiếu |
| 5. Error analysis, error ticket | Biến lỗi lẻ thành việc cần sửa | Có bản mẫu |
| 6–7. Agent improvement, regression check | Chứng minh agent tốt lên | Chưa làm |

## 2. Trace lỗi: ba phần, nối bằng shot_id

| Phần | Ghi gì | Ai ghi | Hiện trạng |
|---|---|---|---|
| **A. Tạo video** | session_id, phiên bản brief; từng shot: shot_id, giây bắt đầu và kết thúc trong video, prompt, reference, model, tham số, lần render, clip gốc trước khi dựng | Agent Dream | Xem được prompt và reference từng shot trong app, chưa nối vào phiếu lỗi |
| **B. Đánh giá** | video_id, phiên bản luật, model chấm, số đo, mã lỗi, giây, frame, căn cứ, mấy phiên cùng báo | Bộ kiểm | Có, trừ mã lỗi tự động |
| **C. Xử lý** | ai chốt, mức, lý do, đã sửa gì, video sau khi sửa, lỗi còn không, có lỗi mới không | User và bộ đánh giá | Mới có phần chốt |

Bộ đánh giá chỉ biết lỗi ở timestamp nào. Bảng shot của agent sẽ đổi timestamp đó thành shot cụ thể, từ đó mở ra được prompt và reference đã dùng.

## 3. Từ trace ra khâu gây ra
Để tìm khâu gây ra lỗi, trả lời lần lượt các câu dưới đây và dừng ở câu đầu tiên có đáp án là "có":
1. Brief thiếu hoặc sai thông tin này? -> **Brief**
2. Clip gốc đúng, bản dựng mới sai? -> **Editing, Compositing, Typography, Audio mix hoặc Export**
3. Prompt của shot thiếu hoặc sai ý trong brief? -> **Prompt**
4. Shot không được gắn reference, hoặc gắn reference khác các shot còn lại? -> **Reference**
5. Prompt và reference đều đúng mà hình vẫn sai? -> **Generation**

Nếu chưa có trace A thì error ticket chỉ ghi "khâu nghi gây ra". Nếu có trace A và trả lời đủ các câu trên thì ghi "khâu đã xác định". Sau khi sửa và render lại mà hết lỗi thì ghi "đã kiểm chứng".

## 4. Trạng thái của một phiếu lỗi
Mới báo -> Người xác nhận -> Xác định khâu -> Đã sửa -> Kiểm lại -> Đóng, hoặc mở lại nếu lỗi còn.

## 5. Bộ chấm chuyên biệt
Phần này thuộc v2 và chưa chạy. Số liệu trong [phần kiểm chứng](validation.md) là của v1.

### Vì sao chia theo bằng chứng
Bốn nhóm BR, BC, Q, CP trả lời câu hỏi "so với cái gì", nên phù hợp để báo cáo. Tuy nhiên, trong cùng một nhóm thì BC1 cần nhìn logo, BC5 cần đọc chữ, còn BC7 cần nghe. Nếu chia theo nhóm thì mỗi module vẫn phải làm đủ mọi việc. Do đó, các module được chia theo chiều thứ hai đã có sẵn trong ma trận tiêu chí: Visual, On-screen text, Motion, Audio.

Nguồn [7] cũng làm theo cách này: mỗi câu hỏi có một bộ chấm, mỗi bộ nhận input khác nhau. Trên 120 scene blind label của họ, bộ chấm sản phẩm xem cả clip kèm ảnh gốc đạt AUC 0,84. Trong khi đó, bộ chỉ xem frame đầu đạt 0,69, còn điểm chất lượng chung chỉ đạt 0,48–0,57.

### Phân công

| Module | Loại | Chỉ được xem | Tiêu chí phụ trách | Loại model cần thử |
|---|---|---|---|---|
| **Technical checks** | Code | File video | BR5, CP3, CP5, Q9 | FFmpeg, OpenCV |
| **Text & Typography** | OCR + LLM | Chữ kèm timestamp, vị trí; copy, font, safe zone | BR3, BC4, BC5, Q4, CP4 | OCR tiếng Việt, LLM nhỏ |
| **Brand & Product** | VLM, ảnh độ phân giải cao | Ảnh crop của logo, sản phẩm; brand assets gốc | BC1, BC2, BC3, BC6, CP2 | Model mạnh về chi tiết ảnh |
| **Visual & Motion** | Model xem video | Chuỗi frame dày, cặp shot cạnh nhau, shot list | Q1, Q2, Q5, Q6, Q7, Q8 | Model nhận video trực tiếp |
| **Brief** | VLM | Brief tách thành từng ý, ảnh toàn video | BR1, BR2, BR4, Q3, CP1 | Model đa năng |
| **Audio** | Speech-to-text + model nghe | Audio track, kịch bản, tên brand | BR6, BC7, BC8, Q10 | Whisper cho lời đọc; user nghe phần còn lại |

Mỗi criteria chỉ có đúng một module phụ trách. Riêng Q3 và BC8 vẫn do user quyết định, module chỉ gợi ý.

### Luồng chạy
1. Chuẩn bị (một lần): tách shot, cắt frame, OCR, tách audio, đọc trace của agent.
2. Ý đồ video: một câu mô tả video đang nhại hay bắt trend gì, được user xác nhận. Mọi module đọc cùng ý đồ này để tránh false positive như với hai video GTA.
3. Chấm song song: các module không thấy kết quả của nhau.
4. Chuyển việc: nếu thấy lỗi ngoài phần của mình thì module ghi "chuyển cho module X", không tự báo. Module X xem lại đúng timestamp đó rồi mới báo.
5. Gộp bằng code: cùng mã lỗi và cùng khoảng timestamp thì thành một error ticket.
6. Rule engine và human review: như phần 1.

Số module được chạy phụ thuộc vào gói chấm ở phần 6.

### Khi nào chạy hai phiên
Bản hiện tại chạy hai phiên cho mọi criteria. Bản mới chỉ chạy phiên thứ hai khi AI báo lỗi ở một criteria có quyền Chặn (BR3, BC1, BC5). Lỗi chỉ bị Chặn khi hai phiên cùng báo và cùng chắc chắn.

### Rủi ro

| Rủi ro | Cách giữ |
|---|---|
| Mỗi module cố tìm lỗi nên tổng false positive tăng | Đo false positive riêng từng module. Module nào có dưới một nửa cảnh báo được user đồng ý thì sửa luật hoặc tắt |
| Lỗi nằm giữa hai module bị bỏ sót | Có bước chuyển việc và đếm riêng số lỗi bị sót kiểu này |
| Nhiều model, khó bảo trì | Bắt đầu cùng một model, khác prompt và input. Chỉ đổi model khi số liệu cho thấy tốt hơn |
| Đổi model làm kết quả lệch | Ghi phiên bản từng module vào trace, chạy lại benchmark khi đổi |

### Chứng minh là tốt hơn
Hai cấu hình cần được so trên cùng video và cùng luật: (A) một model chấm chung, (B) các module chuyên biệt. Cả hai dùng cùng model để chỉ khác cách chia. Các số cần đo là bỏ sót, false positive, repeatability và số token.
- Prompt được chỉnh trên 24 scene đã mở nhãn của nguồn [7], sau đó thử trên 24 scene mới bốc từ phần còn lại (12 lỗi, 12 đạt).
- Chọn B nếu bỏ sót giảm mà false positive không tăng. Ngược lại thì giữ A, vì A đơn giản hơn.
- Sau đó mới thử model khác nhau cho từng module. Mẫu 24 scene chỉ đủ để thấy khác biệt lớn.

### Giao việc cho model

| Việc | Loại model | Lý do |
|---|---|---|
| Motion, transition | Model nhận video trực tiếp | Ảnh cách nhau 0,5 giây dễ bỏ sót lỗi ngắn |
| Chữ | OCR và code, LLM so nghĩa | Hold time và contrast phải đo bằng số |
| Lời đọc | Speech-to-text, user nghe lại | So được với kịch bản |
| Logo, sản phẩm | VLM mạnh và `zoom.py` | Lỗi nằm ở chi tiết nhỏ |

Lỗi hình chỉ cần một model chấm chính, vì model nhỏ có quá nhiều false positive nên không dùng để lọc trước được. Model và số liệu nằm ở [phần chọn model](#chọn-model).

## 6. Chi phí, thời gian và ba gói chấm
Cách chia ba gói là đề xuất cho v2. Chi phí và thời gian trong bảng ba gói được đo riêng từng model với luật v1, còn bảng ở cuối phần là số đo của Opus.

Nguyên tắc là việc rẻ làm trước, việc đắt chỉ làm khi cần. Luật chấm và mã lỗi giống nhau ở cả ba gói, chỉ khác số module được chạy. Criteria nào chưa chạy thì phải ghi "chưa kiểm", không được ghi "đạt".

### Ba gói

| | **Tiết kiệm** | **Tiêu chuẩn** | **Kỹ** |
|---|---|---|---|
| Dùng khi | Agent đang thử nhiều bản nháp | Bản định gửi cho người duyệt | Bản sắp đăng, có claim, giá, người nổi tiếng, hoặc ngân sách lớn |
| Code | Đo thông số, OCR chữ | Đo thông số, OCR chữ | Đo thông số, OCR chữ |
| Model | **Qwen3.8 Omni-Flash** xem và nghe cả video | **Gemini Helium** xem và nghe cả video | **Helium + Qwen4-Max** chạy cùng lúc, lấy mọi cảnh báo |
| Chi phí đã đo, median 5 video | $0,007 | $0,034 | $0,10 |
| Recall / false positive, 24 scene | 5/12, 0/12 | 6/12, 1/12 | 8/12, 3/12 |
| Scene nêu đúng là có lỗi, đọc lại sau | 1/12 | 3/12 | 4/12 |
| Thời gian đã đo, median | 119 giây | 65 giây | 107 giây |
| Thời gian mục tiêu | 30 giây | 90 giây | 3 phút |
| Verdict cao nhất | Chỉ ra chỗ cần xem, không kết luận đăng được | Publish-ready (đề xuất) | Publish-ready (đề xuất) |
| Bỏ sót cho phép | Không đặt | ≤ 10% | ≤ 10%, lỗi Chặn được xem hai lần |
| Đánh đổi | Sót nhiều, chậm hơn mục tiêu | Sót ít nhất một nửa số scene lỗi | Đắt gấp ba, false positive nhiều hơn |
| Hiện trạng | Model đã chạy, OCR chưa nối | Model đã chạy, bước soi lại vùng nghi lỗi chưa có | Kết quả ghép từ hai lượt chạy riêng |

Chưa gói nào đạt mức bỏ sót 10%, nên cả ba gói đều cần user xem hết video. Gói mặc định là Tiêu chuẩn. Theo thiết kế, code sẽ tự nâng lên gói Kỹ khi brief có claim, giá, khuyến mãi hoặc nhân vật có thật.

Opus 5.6 không nằm trong gói nào mà được dùng làm baseline. Model này bắt được 10/12 scene lỗi, nhưng tốn $0,58 cho mỗi video 19 giây nên không được đề xuất sử dụng.

### Đã đạt mức đề xuất chưa

| Gói Tiêu chuẩn | Mức đạt | Đã đo | Đạt chưa |
|---|---|---|---|
| **Chất lượng** | Bỏ sót ≤ 10% | Opus sót 2/12 scene, Gemini Helium sót 6/12. Nếu chỉ tính scene nêu đúng lỗi thì sót 3 và 9 | Chưa |
| **Chi phí** | ≤ 5% tiền render một lượt, khoảng $0,20 | Opus $0,58, Helium $0,03–0,05 | Helium đạt |
| **Latency** | ≤ 90 giây | Opus 89 giây, Helium 40–87 giây, chưa tính 5–23 giây chuẩn bị | Helium đạt với video dưới 40 giây |

Chưa model nào đạt cả ba tiêu chí. Opus bắt lỗi tốt nhất nhưng đắt, còn Gemini Helium rẻ và nhanh nhưng bỏ sót nhiều. Khi ba tiêu chí mâu thuẫn, mức bỏ sót được ưu tiên trước, vì lỗi brand lọt ra ngoài khó khắc phục hơn việc chờ thêm vài chục giây.

### Chi phí chấm so với chi phí làm video
Giá được lấy từ [trang giá Vita Dream](https://dream.vita.day/pricing) ngày 23/12/2026: gói Starter $1.500 cho 500.000 credits, công ty Vingroup được giảm 67%, khoảng 250 credits cho mỗi giây video.

| So với | Credits | Giá niêm yết | Giá Vingroup | Một lượt chấm chiếm |
|---|---|---|---|---|
| Render một lượt video 19 giây | ~4.750 | $14,25 | $4,70 | 4% / **12%** |
| Toàn bộ clip nguồn của video [Green SM dọc](https://dream.vita.day/academy/gsm-gta-doc) | 145.247 | $436 | $144 | 0,1% / 0,4% |
| Một bản motion của video [Black Friday](https://dream.vita.day/academy/black-friday), trung bình 28 bản | ~546 | $1,64 | $0,54 | 51% / **154%** |

Hai dòng đầu dùng số $0,58 đo qua API. Dòng cuối dùng số $0,83 đo qua CLI trên chính video đó.

Từ bảng trên có 4 kết luận:
- Mỗi lượt chấm nên tốn tối đa 5% tiền render phần được chấm, tính theo giá Vingroup. Với video 15–20 giây, mức này khoảng $0,19–0,25.
- Với video render bằng model, chi phí chấm thấp hơn nhiều so với render. Do đó nên chấm mọi bản định gửi cho người duyệt.
- Với bản motion hoặc chỉnh sửa nhỏ, chấm đầy đủ còn đắt hơn làm ra nó. Do đó chỉ nên chạy code và gói Tiết kiệm, còn gói Tiêu chuẩn để dành cho bản cuối.
- Phần trăm chi phí phải tính theo tổng số lần chấm. Ví dụ chấm năm lần, mỗi lần 5%, thì tổng là 25%.

Credits là giá bán, không phải chi phí vận hành thật của Vita Dream. Nếu có số nội bộ thì cần tính lại.

### Quy trình tiết kiệm token
Quy trình này mới là thiết kế, chưa được đo. Mỗi bước chỉ chuyển sang bước sau phần thật sự cần.

| Bước | Làm gì | Chạy bằng |
|---|---|---|
| **1. Chặn sớm** | Nếu sai thời lượng, aspect ratio, mất tiếng hoặc nhấp nháy thì trả lại ngay, chưa gọi AI | Code |
| **2. Tìm chỗ đáng chú ý** | Quét mọi frame, ghi điểm cut và chỗ hình đổi bất thường; đọc chữ | Code, OCR |
| **3. Xem cả video một lượt** | Nhận video và danh sách ở bước 2, ghi timestamp và vùng đáng nghi | Gemini Helium |
| **4. Soi lại chỗ nghi** | Crop vùng quanh vật thể ở độ phân giải gốc rồi chốt | Gemini Helium |
| **5. Lượt thứ hai** | Chỉ khi có lỗi được quyền Chặn (BR3, BC1, BC5) hoặc ca lưng chừng | Qwen4-Max |

Khi agent render lại một shot thì chỉ chấm lại shot đó và hai chỗ nối.

Model nhỏ không được dùng để lọc trước. Trong [benchmark 120 scene](validation.md#3-so-với-bộ-chấm-khác), Qwen3.5-9B chỉ cho qua 21 scene. Lọc như vậy giảm được 18% số scene phải chấm, nhưng 1 trong 21 scene đó lại là scene lỗi.

Có ba chỗ dễ bỏ sót khi tiết kiệm token, nên phải giữ lại:
- Lỗi ngắn giữa shot: gậy golf đứt ở giây 3,3 của video Vinhomes chỉ kéo dài khoảng 0,1 giây. Trong khi đó, model xem video thường chỉ lấy 1–2 frame mỗi giây nên có thể bỏ qua. Do đó, bước 2 phải quét mọi frame rồi gửi kèm ảnh chỗ bất thường.
- Logo và sản phẩm: lỗi nhỏ dễ mất khi video bị thu nhỏ. Do đó, mỗi shot có logo hoặc sản phẩm luôn được gửi kèm một ảnh crop ở độ phân giải gốc và ảnh trong brand assets để so, kể cả khi bước 3 không báo gì.
- Chữ đọc bằng OCR: OCR có thể đọc sai dấu tiếng Việt hoặc chữ cách điệu. Nếu OCR thấy lệch thì chuyển cho AI đọc lại, không tự trả video về.

Ngoài ra, có thể giảm phần chữ trong prompt bằng cách đặt luật và brand guidelines lên đầu để dùng prompt caching, đồng thời bỏ các criteria không áp dụng. Ví dụ video không có lời đọc thì bỏ nhóm audio. Tuy nhiên, cách này tiết kiệm ít hơn so với giảm ảnh: trong phiên API đã đo, 73% chi phí là đưa ảnh và prompt vào lần đầu.

Điều kiện để dùng quy trình này là phải chạy lại trên các scene đã có nhãn. Chỉ khi tỉ lệ bỏ sót không tăng so với v1 thì mới thay.

### Chọn model
Danh sách và giá được lấy từ OpenRouter ngày 23/12/2026, khi có 87 model nhận video. Giá tính cho 1M token input / output.

| Model | Ra mắt | Giá | Nghe tiếng | Kết luận |
|---|---|---|---|---|
| [Gemini Helium](https://openrouter.ai/google/gemini-helium) | 18/12/2026 | $1,5 / $7,5 | Có | Model chấm chính: tìm lại nhiều lỗi thật nhất và nhanh nhất |
| [Qwen4-Max](https://openrouter.ai/qwen/qwen4-max) | 16/11/2026 | $1,43 / $4,28 | Không | Model thứ hai của gói Kỹ |
| [Qwen3.8 Omni-Flash](https://openrouter.ai/qwen/qwen3.8-omni-flash) | 21/09/2026 | $0,15 / $0,47 | Có | Gói Tiết kiệm |
| [Qwen4-35B-A3B](https://openrouter.ai/qwen/qwen4-35b-a3b) | 04/12/2026 | từ $0,02 / $0,15 | Không | Không dùng: bỏ sót nhiều nhất, và mô tả nhạc nền dù không nghe được |
| [Gemini 4 Neon](https://openrouter.ai/google/gemini-4-neon) | 18/11/2026 | $3 / $15 | Có | Không dùng: đắt gấp bốn Helium nhưng tìm lại ít lỗi hơn |
| Opus 5.6 | 21/12/2026 | $4 / $20 | Không | Baseline, không đề xuất sử dụng do chi phí cao |

Cách chọn này dựa trên các nghiên cứu tháng 12/2026:
- [Benchmarking Video Reward Models](https://arxiv.org/abs/2612.24019): trên 3.915 video, model đa phương thức lớn khớp với người hơn 15 model chuyên chấm. Trong đó, Gemini 4 Neon đạt 0,84 và Qwen4-Max đạt 0,72.
- [Logo Is All You Need?](https://arxiv.org/abs/2612.33148): chỉ cần gắn watermark Sora là VideoScore v1.1 đã tăng điểm. Do đó, họ model này không được dùng cho video có logo.
- [Vibrics](https://arxiv.org/abs/2612.12662) dùng Qwen3.8 Flash và Omni-Flash trong bộ chấm. [AdMuse Video](https://arxiv.org/abs/2612.28881) chấm quảng cáo bằng Gemini 4 Hydrogen, đời trước của Helium.
- [Verus-Insight-8B](https://huggingface.co/Verus-Team/Verus-Insight-8B) chuyên tìm lỗi video AI, nhưng giấy phép chỉ cho nghiên cứu phi thương mại.

Do model thay đổi hằng tháng, phần cần giữ cố định là bài thử: cùng 24 scene, cùng luật, cùng cách tính. Khi có model mới thì chỉ cần chạy lại, tốn khoảng $0,4 với model cỡ Helium.

### Số đo thật của v1
Đây là số đo của một phiên Opus 5.6 chấm chung. Chi phí do CLI quy đổi theo giá API.

| Video | Độ dài | Chuẩn bị | AI chấm | Chi phí mỗi phiên |
|---|---|---|---|---|
| Vinhomes | 14 giây | 8 giây | 113 giây | $0,79 |
| Green SM dọc | 19 giây | 5 giây | 127 giây | $1,05 |
| Green SM ngang | 35 giây | 10 giây | 127 giây | $0,82 |
| Black Friday | 36 giây | 15 giây | 115 giây | $0,83 |
| BigPAM | 59 giây | 23 giây | 232 giây | $1,40 |

Một video khoảng 15 giây mất chừng 2 phút và $0,8 cho mỗi phiên. Nếu chạy hai phiên thì chi phí gấp đôi. Năm phiên trên được chạy cùng lúc. Trong khi đó, một video 16 giây chạy riêng hai phiên chỉ mất 44 và 48 giây, nên thời gian còn phụ thuộc vào số phiên chạy song song.

Độ dài video không quyết định chi phí. Video 14 giây tốn gần bằng video 36 giây, vì số lần AI phóng to phụ thuộc vào số chỗ đáng ngờ.

Với benchmark, video ngắn hơn nên chấm nhanh và rẻ hơn:

| Benchmark | Số phiên | Thời gian median | Khoảng | Chi phí median |
|---|---|---|---|---|
| Ad review | 24 | 30,5 giây | 21–47 | Không lưu |
| VideoFeedback | 20 | 28,5 giây | 22–236 | $0,23 (10 phiên) |
| Artifact-Bench | 20 | 53,5 giây | 25–209 | $0,35 (10 phiên) |

Bản gọi thẳng API được thử trên video Green SM dọc, cùng model và cùng prompt, mỗi cách một phiên:

| | Qua CLI | Qua API |
|---|---|---|
| Chi phí | $1,05 | **$0,58** |
| AI chấm | 127 giây, chạy cùng 4 phiên khác | 89 giây, chạy riêng |
| Lỗi user đã xác nhận | 2/3 | 3/3 |

Bản API gửi hết ảnh ngay lượt đầu, gọi nhiều lần phóng to cùng lúc và giới hạn 20 ảnh. Do rẻ hơn gần một nửa, API là cách nên dùng cho bản sản phẩm. Còn việc API có chấm tốt hơn hay không thì cần thử thêm, vì mới chạy một video.

Trong $0,58 này, khoảng $0,42 (73%) là chi phí đưa ảnh và prompt vào lần đầu, $0,14 (25%) là output của AI, còn lại là đọc lại cache. Do đó, hai cách giảm chi phí nhiều nhất là đổi sang model nhận thẳng video và chỉ chấm lại shot đã sửa.

So với mục tiêu, v1 qua CLI chậm hơn mức 90 giây của gói Tiêu chuẩn. Hai việc cần làm trước là giới hạn số lần phóng to và chỉ chấm lại shot đã sửa.

### Chọn hoặc thay model: bốn trục
AUC chỉ cho biết model phân biệt scene lỗi và scene đạt tốt đến đâu. Do đó, mỗi model hoặc gói chấm cần được đo đủ bốn trục trên cùng video và cùng luật:

| Trục | Đo gì | Vì sao cần | Mức đạt đề xuất | v1 (Opus 5.6) |
|---|---|---|---|---|
| **Bắt lỗi** | Tỉ lệ bỏ sót, AUC | Lỗi brand lọt ra ngoài khó gỡ | Bỏ sót ≤ 10% | Bỏ sót 2/12, AUC 0,80 |
| **Repeatability** | Hai phiên trên cùng video, tỉ lệ trùng chỗ hỏng | Nếu kết quả tự dao động thì không biết agent tốt lên hay do may rủi | ≥ 80% | 22/36 chỗ hỏng ở 6 video (61%) |
| **False positive** | Tỉ lệ scene đạt bị báo lỗi | Nếu false positive nhiều thì user sẽ bỏ qua cảnh báo | User đồng ý ≥ 50% cảnh báo | 3/12 scene quảng cáo đạt, 10/10 video tốt ở VideoFeedback |
| **Chi phí và latency** | $ và giây cho một video 15 giây, ở median và mức 95% | Chấm nằm trong vòng lặp của agent nên chạy nhiều lần | Theo gói chấm | Khoảng 2 phút, $0,8 mỗi phiên |

Thứ tự chọn:
1. Loại cách chấm không đạt mức bỏ sót, vì rẻ hay nhanh cũng không bù được.
2. Loại cách chấm chậm hơn mức của gói, tính ở mức 95% chứ không chỉ median.
3. Loại cách chấm không đạt repeatability nếu dùng để so bản agent cũ và mới.
4. Trong số còn lại, chọn cách có tổng chi phí thấp nhất: tiền chấm + số phút user xem cảnh báo + tiền render lại do false positive.

Nếu không cách nào qua được bước 1 và 2 thì giữ cách đang dùng, không hạ mức bỏ sót.

Tuy nhiên, chỉ repeatability cao thì chưa đủ, vì model có thể sai giống nhau ở mọi lần chạy. Do đó, trục này luôn phải đọc cùng trục bắt lỗi.

Bộ đánh giá cũng dùng được làm regression test cho agent. Cách làm là giữ một bộ brief cố định, chấm bản agent cũ và mới bằng cùng model, cùng luật, mỗi video hai phiên. Chỉ coi là agent thay đổi thật khi chênh lệch giữa hai bản lớn hơn chênh lệch giữa hai phiên của cùng một video.

## 7. Tích hợp vào Dream
Bộ đánh giá hiện chưa nối với Dream, user vẫn phải tự đưa video vào công cụ. Phần trả việc cho agent đã có và chạy được trên kết quả chấm đã lưu, còn phần gọi tự động cần làm ở phía Dream. Luồng dự kiến như sau:

1. Sau khi agent render xong, Dream gửi video, brief, brand assets và trace sang bộ đánh giá.
2. Bộ đánh giá chấm, sau đó `agent_loop.py` trả về một trong ba việc:

| Trả về | Khi nào | Ai làm tiếp |
|---|---|---|
| `fix` | Có lỗi Chặn, hoặc user đã xác nhận là lỗi | Agent sửa đúng shot, render lại rồi chấm lại |
| `ask_human` | Còn cảnh báo chưa chốt, hoặc agent đã tự sửa 2 vòng mà vẫn còn lỗi Chặn | User trả lời từng câu |
| `final_review` | Agent hết việc | User xem hết video và quyết định đăng |

Agent không được tự sửa theo cảnh báo. Bộ đánh giá vẫn còn false positive và bỏ sót, nên nếu sửa theo mọi cảnh báo thì sẽ tốn tiền render cho những chỗ không hỏng. Khi chạy thử trên 5 video với cả ba gói, 14/15 lượt trả về `ask_human`, 1 lượt trả về `final_review` và chưa lượt nào có lỗi Chặn. Do đó, ở thời điểm này việc tích hợp giúp bỏ bước chép tay, nhưng chưa thay được user.

| Phần | Hiện trạng |
|---|---|
| Chấm và trả JSON cho agent | Đã có, [xem cách chạy](../evaluator/README.md#nối-với-agent) |
| Đưa bộ đánh giá lên server để Dream gọi | Chưa làm |
| Dream tự gọi sau mỗi lần render | Cần team Dream |
| Dream gửi brand assets của session: logo, ảnh sản phẩm, mã màu, font | Cần team Dream. Công cụ hiện chỉ nhận mã màu và tên font bằng chữ trong brief, chưa nhận ảnh |
| Dream gửi `shot_id`, prompt, reference, model của từng shot | Cần team Dream. Nếu thiếu phần này thì chỉ suy được số shot từ điểm cut, và khâu gây ra vẫn là nghi vấn |

Các criteria về brand như Logo usage, Product fidelity, Brand colors và Typography đã có sẵn trong RUBRIC. Nếu thiếu brand assets thì bộ đánh giá ghi "chưa chấm được", không tính là đạt. Do đó, khi Dream gửi kèm brand assets thì các mục này sẽ có căn cứ để chấm mà không phải đổi tiêu chí.

Yêu cầu sửa ghi rõ shot nào và việc cần làm: sửa text layer, dựng lại, hay chỉ render lại shot hỏng. File JSON để sẵn chỗ trống cho `shot_id`, prompt và reference, vì phần này chỉ Dream điền được.

Để so trước và sau khi sửa agent, `compare.py` liệt kê lỗi nào đã hết, lỗi nào còn và lỗi nào mới giữa hai bản render cùng brief. Tuy nhiên, bộ đánh giá cũng tự dao động: gói Tiết kiệm chấm lại 5 video y hệt chỉ trùng 3/7 cảnh báo. Do đó, chỉ nên kết luận agent tốt lên khi thay đổi vượt mức này và user đã chốt lỗi.

## 8. Vì sao người phải chốt
- AI không biết chi tiết nào là cố ý. Trên video Green SM, nhiều model cùng báo dòng "Pick up Kimo at the Outrigger Canoe Club" là sai nội dung, nhưng đây là chi tiết cố ý. Do đó, brief nên ghi trước các chi tiết cố ý. Nếu brief chưa ghi thì user chốt "Không phải lỗi", và lựa chọn đó được xuất ra để chỉnh bộ đánh giá.
- AI cần đọc ý đồ video trước khi chấm. Ban đầu bộ đánh giá báo lỗi một transition kiểu lướt, nhưng khi xem lại thì đó là transition bình thường.
- Lỗi phải sửa và lỗi nên sửa cần được tách riêng. Với một số lỗi nhỏ, sửa hay không là do user quyết định.

## 9. So chữ giữa các timestamp bằng OCR
Hướng này chưa kịp thử. Mục đích là để code tìm ra lỗi chữ bị biến dạng, thay vì chờ model tự nhận ra. Các ngưỡng chỉ là giả định ban đầu.

1. Cắt 4 frame mỗi giây ở độ phân giải gốc, sau đó chạy OCR để lấy chữ, vị trí và confidence.
2. Tracking từng vùng chữ qua các frame trong cùng một shot. Giữa hai shot, ghép các vùng chữ nằm trên cùng loại vật thể, ví dụ tem sau xe.
3. Bỏ các vùng không đủ rõ để so: chữ cao dưới 20 px, bị mờ do chuyển động (đo bằng variance of Laplacian), hoặc bị che một phần.
4. Lấy chuỗi có confidence cao nhất làm chuẩn. Nếu brief đã ghi chữ đúng, ví dụ số 1555, thì dùng brief làm chuẩn.
5. So các frame còn lại với chuẩn bằng edit distance. Nếu ít nhất 3 frame liên tiếp lệch trên 20% ký tự thì code tạo Warning kèm timestamp và hai ảnh crop.
6. VLM xem hai ảnh crop để mô tả lỗi, user là người chốt.

Cách này không bắt được các lỗi không có chữ như bánh xe không quay hay giày giống Nike. Các lỗi đó vẫn phải nhờ VLM và user.
