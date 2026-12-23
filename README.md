# Biết xem lại giây nào và sửa khâu nào trước khi gửi duyệt

Vương Trường Giang · Challenge 3

![Cùng một xe, tem 1555 ở giây 7,0 và giây 16,8](images/garbled-text.jpg)

Cùng một chiếc xe trong video Green SM, số tổng đài **1555** biến thành chữ vô nghĩa sau 10 giây. Xem lướt rất dễ bỏ qua. Bộ đánh giá báo đúng giây, nêu căn cứ và đề xuất cách sửa.

### [▶ Mở công cụ duyệt video](demo/review-tool.html)
Có sẵn 5 video Vita Dream công khai. Bấm vào lỗi để nhảy tới đúng giây, chốt mức lỗi, rồi chép yêu cầu sửa cho agent.

[Báo cáo 7 lỗi thật](demo/error-report.html) · [RUBRIC](docs/rubric.md) · [Kiến trúc](docs/architecture.md) · [Kiểm chứng](docs/validation.md)

## Dùng ở đâu trong công việc

| Câu hỏi | Trả lời |
|---|---|
| **Ai dùng** | Người làm video với agent, trước khi gửi bản render cho người duyệt |
| **Bước nào** | Sau khi render, trước khi duyệt đăng |
| **Nhận được gì** | Danh sách chỗ cần xem lại theo giây, và yêu cầu sửa viết sẵn cho agent |

**Dùng được ngay để hỗ trợ người duyệt, chưa dùng được để tự quyết định đăng.** Model của gói Tiêu chuẩn sót ít nhất một nửa số scene lỗi trong benchmark, nên người vẫn phải xem hết video. Giá trị hiện tại là bắt thêm lỗi dễ lọt và viết sẵn yêu cầu sửa; chưa đo được có tiết kiệm thời gian hay không.

## Cách hoạt động
![Kiến trúc: kiểm thông số, chấm, áp luật, người chốt, rồi dùng phiếu lỗi để sửa agent](images/architecture.svg)

- **29 tiêu chí** trong 4 nhóm: đúng brief, đúng brand, chất lượng, quy định nền tảng.
- **Code** chấm 4 tiêu chí đo được bằng số. **AI** báo lỗi ở 19 tiêu chí cần nhìn. **Người** chấm 6 tiêu chí cần nghe hoặc cảm nhận.
- **AI không tự kết luận.** Lỗi chỉ bị Chặn khi đối chiếu được với brief, file gốc, quy định hoặc số đo.
- **Không tính điểm trung bình.** Hình đẹp không bù được logo sai.

## Từ lỗi đến việc cần sửa ở agent
Mỗi lỗi thành một phiếu: trace, mô tả, khâu nghi gây ra, đề xuất. Gom 7 lỗi trong báo cáo mẫu, trên 4 video công khai:

| Khâu nghi gây ra | Số lỗi | Đề xuất |
|---|---|---|
| **Reference** | 3, ở 3 video | Dùng chung một bộ ảnh mẫu cho nhân vật, sản phẩm, đạo cụ ở mọi shot |
| Generation | 2, ở 1 video | Ghép logo và chữ thật bằng tracking, không để model vẽ; render lại shot hỏng |
| Prompt | 1 | Yêu cầu trang phục không logo |
| Typography | 1 | Kéo dài thời gian hiện chữ theo số từ |

**Yêu cầu sửa ghi rõ shot nào và việc gì:** sửa lớp chữ, dựng lại, hay chỉ render lại shot hỏng. Bản JSON để sẵn chỗ trống cho `shot_id`, prompt và reference, là phần chỉ Dream điền được.

**So trước và sau khi sửa agent:** `compare.py` liệt kê lỗi nào hết, còn, mới giữa hai bản render cùng brief. Bộ chấm cũng tự dao động: gói Tiết kiệm chấm lại 5 video y hệt chỉ trùng 3/7 cảnh báo. Vì vậy chỉ nói agent tốt lên khi thay đổi vượt mức này và người đã chốt lỗi.

## Tích hợp vào Dream
**Chưa nối với Dream.** Hiện người dùng tự đưa video vào công cụ. Phần trả việc cho agent đã có và chạy được trên kết quả chấm đã lưu; phần gọi tự động cần làm ở phía Dream.

1. **Agent render xong,** Dream gửi video, brief và trace sang bộ đánh giá.
2. **Bộ đánh giá chấm,** rồi `agent_loop.py` trả về một trong ba việc:

| Trả về | Khi nào | Ai làm tiếp |
|---|---|---|
| `fix` | Có lỗi Chặn, hoặc người đã chốt là lỗi | Agent sửa đúng shot, render lại, chấm lại |
| `ask_human` | Còn cảnh báo chưa chốt, hoặc đã tự sửa 2 vòng mà vẫn còn lỗi Chặn | Người trả lời từng câu |
| `final_review` | Agent hết việc | Người xem trọn video và quyết định đăng |

**Agent không tự sửa theo cảnh báo.** Bộ chấm còn báo sai và còn sót, nên sửa theo mọi cảnh báo sẽ tốn tiền render cho chỗ không hỏng. Chạy thử trên 5 video với cả ba gói: 14/15 lượt trả về `ask_human`, 1 lượt `final_review`, chưa lượt nào có lỗi Chặn. Tức là lúc này tích hợp giúp bỏ việc chép tay, chưa bỏ được người chốt.

| Phần | Hiện trạng |
|---|---|
| Chấm và trả JSON cho agent | Đã có, [xem cách chạy](evaluator/README.md#nối-với-agent) |
| Đưa bộ đánh giá lên server để Dream gọi | Chưa làm |
| Dream tự gọi sau mỗi lần render | Cần team Dream |
| Dream gửi `shot_id`, prompt, reference, model của từng shot | Cần team Dream. Thiếu phần này thì chỉ suy được số shot từ điểm cut, và khâu gây ra vẫn là nghi vấn |

## Ba gói theo chi phí

| Gói | Model | Chi phí mỗi video | Dùng khi |
|---|---|---|---|
| Tiết kiệm | Code + Qwen3.8 Omni-Flash | \$0,007 | Bản nháp. Rẻ nhất nhưng không nhanh hơn, median 119 giây. Báo ít, nhưng không có false positive nào trên 12 scene đạt |
| **Tiêu chuẩn** | Code + Gemini Helium | \$0,034 | Bản đưa người duyệt |
| Kỹ | Code + Helium + Qwen4-Max, lấy mọi cảnh báo | \$0,10 | Bản sắp đăng |

Gói Kỹ bắt 8/12 scene lỗi, false positive 3/12, nhưng đọc lại thì chỉ nêu đúng lỗi ở 4/12. Helium kèm frame nét có thể là lựa chọn tốt hơn.

| Gói Tiêu chuẩn | Mức đạt | Đã đo | Đạt chưa |
|---|---|---|---|
| **Chất lượng** | Bỏ sót ≤ 10% | Opus sót 2/12 scene, Gemini Helium sót 6/12. Đọc kỹ thì sót 3 và 9 | Chưa |
| **Chi phí** | ≤ 5% tiền render một lượt, khoảng $0,20 | Opus $0,58, Helium $0,03–0,05 | Helium đạt |
| **Latency** | ≤ 90 giây | Opus 89 giây, Helium 40–87 giây, chưa tính 5–23 giây chuẩn bị | Helium đạt với video dưới 40 giây |

**Chưa model nào đạt cả ba.** Opus bắt lỗi tốt nhất nhưng đắt; Gemini Helium rẻ và nhanh nhưng sót nhiều. Lỗi brand lọt ra ngoài khó gỡ hơn vài chục giây chờ, nên khi ba thứ mâu thuẫn, giữ mức bỏ sót trước.

[Kết quả thử sáu model](docs/validation.md#model-rẻ-hơn-opus) · [Vì sao chọn các model này](docs/architecture.md#chọn-model) · [Vì sao là 5% tiền render](docs/architecture.md#chi-phí-chấm-so-với-chi-phí-làm-video)

## Bộ đánh giá có đáng tin không?
Bảng này đo với Opus 5.6, model dùng để thử cách chấm. Kết quả của các model rẻ hơn, gồm model trong ba gói, nằm ở trang [Kiểm chứng](docs/validation.md#model-rẻ-hơn-opus).

**Scene** là một đoạn 3–4 giây trong video quảng cáo, không phải cả video. **False positive** là scene đạt nhưng bị báo lỗi.

| Câu hỏi | Kết quả |
|---|---|
| Bắt được lỗi logo, sản phẩm không? | **10/12 scene lỗi** [55–95%] |
| False positive bao nhiêu? | 3/12 scene đạt [9–53%] |
| Bắt được lỗi hình của video AI không? | **19/20 video lỗi** [76–99%], nhưng cũng tìm ra lỗi ở **10/10 video tốt** |
| Phân biệt scene lỗi và scene đạt? | AUC **0,80**. Bộ chấm của tác giả benchmark, có thêm ảnh sản phẩm gốc, đạt 0,88 |
| Phân biệt video kém và tốt theo số lỗi? | AUC **0,92** trên 20 video |
| Cảnh báo trên video làm bằng Vita Dream có đúng không? | 8/12 cảnh báo đã xem lại là lỗi thật, gồm một video chưa công khai nên không đăng ở đây |
| Chấm lại có giống không? | Tìm lại **7/8 lỗi thật**, nhưng chỉ trùng 61% khi tính mọi cảnh báo |

**Có lỗi chưa có nghĩa là không đăng được.** Trên VideoFeedback, bộ đánh giá tìm ra lỗi ở cả 10 video được người chấm cho điểm tốt. Thứ giúp phân biệt là lỗi nhiều và nặng đến đâu, nên mỗi lỗi cần mức **phải sửa** hoặc **nên sửa**, và người chốt mức đó.

Số liệu benchmark lấy từ 64 scene và video của ba benchmark công khai: [Ad review](https://arxiv.org/abs/2611.13178), [VideoFeedback](https://arxiv.org/abs/2406.15252), [Artifact-Bench](https://arxiv.org/abs/2605.18984). Luật, code và cách tính được khóa trước khi mở nhãn; sau đó chỉ thống nhất thuật ngữ trong luật, prompt và lời AI chấm. Ngoặc vuông là confidence interval 95%. 12 cảnh báo trên video Vita Dream được chọn để xem trước, nên chưa phải tỉ lệ chung.

**Thử xong thì chỉnh tiếp.** Đọc lại từng scene cho thấy Helium nhiều lần chỉ viết "có chữ LIX trên áo" mà không nói sai gì; bỏ những lần đó thì nó nêu đúng lỗi ở 3/12 scene. Thêm 5 frame nét, con số này lên 6/12. Mới chạy một lần, nên chênh lệch vẫn có thể do ngẫu nhiên. [Chi tiết](docs/validation.md#model-rẻ-hơn-opus).

## Đề xuất thử trong một tuần
Đây là kế hoạch, chưa chạy.
- **Cách làm:** một người chấm mọi bản sắp gửi duyệt bằng gói Tiêu chuẩn. Người duyệt vẫn xem hết video.
- **Ghi ba số:** cảnh báo được đồng ý, lỗi máy bỏ sót, số vòng sửa trước khi đăng.
- **Dừng lại nếu** dưới một nửa số cảnh báo được đồng ý.
- **Điều kiện:** chỉ dùng video được phép gửi ra dịch vụ bên ngoài.

## Vì sao người phải chốt
- **AI không biết chi tiết nào là cố ý.** Trên video Green SM, nhiều model cùng báo dòng "Pick up Kimo at the Outrigger Canoe Club" là sai nội dung, nhưng đó là chi tiết cố ý. Brief nên ghi trước các chi tiết cố ý; người duyệt chốt "Không phải lỗi" và lựa chọn đó được xuất ra để chỉnh bộ chấm.
- **Đọc ý đồ video trước khi chấm.** Ban đầu bộ đánh giá báo lỗi một transition kiểu lướt, xem lại thì đó là transition bình thường.
- **Tách phải sửa và nên sửa.** Có lỗi nhỏ, sửa hay không tùy người làm.

## Chưa chứng minh được
- **Khớp với quyết định đăng của người.** Benchmark công khai chỉ hỏi video có lỗi không, không hỏi đăng được chưa.
- **Agent tốt lên sau khi sửa.** Cần render lại cùng brief rồi so trước và sau.
- **Bỏ sót dưới 10%.** Cần ít nhất 29 video có lỗi mà không sót video nào; hiện mới có 12 scene quảng cáo có lỗi, sót 2.
- **Âm thanh, chữ tiếng Việt.** Gemini Helium và Omni-Flash nghe được lời thoại trong video Black Friday, nhưng chưa có bộ video lỗi tiếng để đo. Benchmark đã dùng không đo chữ tiếng Việt.

---
Chi tiết: [45 mã lỗi](docs/error-codes.md) · [Nguồn của tiêu chí](docs/criteria.md) · [Cơ sở chọn tiêu chí](docs/criteria-rationale.md) · [Luật chấm](docs/scoring-rules.md)
