"""Ghép RUBRIC.md từ tiêu chí, luật chấm và mã lỗi. Sửa ở file gốc rồi chạy lại: python build_rubric.py"""
import re, os
import evaluate as E
from error_codes import M
A, B = E.rd(E.ROOT + '/docs/criteria.md'), E.rd(E.ROOT + '/docs/scoring-rules.md')
row = lambda t: {c[0]: c for c in ([x.strip() for x in l.strip('|').split('|')] for l in t.split('\n') if re.match(r'\| (BR|BC|Q|CP)\d+ \|', l))}
rule = {l.split()[1]: [x.strip() for x in l.strip('|').split('|')] for l in B.split('\n') if re.match(r'\| (BR|BC|Q|CP)\d+ \w', l)}
crit = row(A)
MOD = {'Technical checks': 'BR5 CP3 CP5 Q9', 'Text & Typography': 'BR3 BC4 BC5 Q4 CP4', 'Brand & Product': 'BC1 BC2 BC3 BC6 CP2', 'Visual & Motion': 'Q1 Q2 Q5 Q6 Q7 Q8', 'Brief': 'BR1 BR2 BR4 Q3 CP1', 'Audio': 'BR6 BC7 BC8 Q10'}
mod = {c: k for k, v in MOD.items() for c in v.split()}
CODE = {'BR5', 'CP3', 'CP5', 'Q9'}; HUM = E.HUMAN | {'BR6', 'BC7'}
who = lambda c: 'Code' if c in CODE else 'Người' if c in HUM else 'AI'
WHY = dict(BR1='Thiếu ý trong brief thì phải làm lại', BR2='Sai phong cách là sai yêu cầu của khách', BR3='Sai một dấu cũng đổi nghĩa, lộ ngay khi đăng', BR4='Thiếu hành động thì video không kể đúng chuyện', BR5='Suất quảng cáo có độ dài cố định', BR6='Đọc sai lời là sai thông điệp đã duyệt',
 BC1='Logo là dấu nhận diện chính, sai là rủi ro lớn', BC2='Khách nhận hàng khác hình quảng cáo', BC3='Lệch màu làm mất nhận diện', BC4='Sai font làm mất nhận diện', BC5='Sai giá hoặc công dụng là rủi ro pháp lý', BC6='Video AI hay làm logo, sản phẩm đổi hình giữa các shot', BC7='Đọc sai tên brand thì người nghe nhớ sai', BC8='Sai giọng thì không còn ra chất brand',
 Q1='Lỗi AI dễ bị nhận ra nhất', Q2='Mờ, nhiễu thì không đủ chuẩn đăng', Q3='Bố cục rối làm mất chủ thể', Q4='Chữ đọc không kịp thì coi như không có', Q5='Người, đồ vật tự đổi làm lộ video AI', Q6='Chuyển động vô lý làm lộ video AI', Q7='Hình đứng yên thì không còn là video', Q8='Transition lỗi trông như file hỏng', Q9='Mất tiếng thì không đăng được', Q10='Lệch tiếng gây khó chịu ngay',
 CP1='Bị gỡ bài, hại uy tín', CP2='Bị khiếu nại bản quyền', CP3='Nền tảng từ chối hoặc cắt hình', CP4='Nút của app che mất chữ, logo', CP5='Có thể gây co giật cho người nhạy sáng')
G = [('Brief adherence', 'BR', 'brief'), ('Brand consistency', 'BC', 'brand guidelines và brand assets'), ('Output quality', 'Q', 'chính video: kỹ thuật và thực tế'), ('Compliance', 'CP', 'quy định nền tảng, bản quyền, an toàn')]
def main():
    assert set(crit) == set(rule) == set(mod) == set(WHY) and len(crit) == 29 == sum(map(len, map(str.split, MOD.values())))
    n = lambda w: sum(who(c) == w for c in crit); L = lambda w: ', '.join(c for c in crit if who(c) == w)
    lv = lambda c: rule[c][1].replace(', bắt buộc xác nhận', ' (phải xác nhận)')
    o = f'''# RUBRIC: chấm video thương hiệu do AI tạo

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
| **Code** | Đo được bằng số, kết quả lặp lại được | {L('Code')} | {n('Code')} |
| **AI** báo, user chốt | Cần nhìn và hiểu nội dung | {L('AI')} | {n('AI')} |
| **Người** | Cần nghe hoặc cảm nhận, model hiện dùng không nghe được tiếng | {L('Người')} | {n('Người')} |

Code áp luật và ra verdict, còn AI chỉ báo lỗi kèm timestamp và căn cứ.

## 3. Module
| Module | Tiêu chí | Đang chạy bằng |
|---|---|---|
| **Technical checks** | {MOD['Technical checks'].replace(' ', ', ')} | Code |
| **Text & Typography** | {MOD['Text & Typography'].replace(' ', ', ')} | Model chấm chung |
| **Brand & Product** | {MOD['Brand & Product'].replace(' ', ', ')} | Model chấm chung |
| **Visual & Motion** | {MOD['Visual & Motion'].replace(' ', ', ')} | Model chấm chung; Q6 do user |
| **Brief** | {MOD['Brief'].replace(' ', ', ')} | Model chấm chung; Q3 do user |
| **Audio** | {MOD['Audio'].replace(' ', ', ')} | User nghe |

## 4. Bảng chấm
Số [n] là nguồn trong [bảng tiêu chí](criteria.md). "Tự thêm" nghĩa là không lấy từ tài liệu nào.
'''
    for g, p, s in G:
        cs = [c for c in crit if re.fullmatch(p + r'\d+', c)]
        o += f'\n### {g}: so với {s}\n| Tiêu chí | Câu hỏi | Vì sao cần | Ai chấm | Module | Mức cao nhất | Báo lỗi khi | Không báo khi | Mã lỗi | Nguồn |\n|---|---|---|---|---|---|---|---|---|---|\n'
        for c in cs: o += f"| **{c}** {crit[c][1]} | {crit[c][2]} | {WHY[c]} | {who(c)} | {mod[c]} | {lv(c)} | {rule[c][2]} | {rule[c][3]} | {', '.join(x for x in M if x.split('-')[0] == c)} | {crit[c][7]} |\n"
    o += '''
## 5. Cơ sở chọn tiêu chí
- Khung: mọi lỗi nằm ở một phần của video (hình, chữ, chuyển động, âm thanh) và sai so với một chuẩn (brief, brand, chất lượng, quy định).
- Đối chiếu: trong 124 tiêu chí từ 11 nguồn, 86 đã có trong bảng và 38 bị loại. Trong đó, 23 bị loại vì là lựa chọn sáng tạo (đã chấm qua brief nếu brief yêu cầu), 14 vì đo sức hút hoặc hiệu quả marketing, 1 vì đo cả model chứ không đo từng video.
- Cần đội brand xác nhận: cột "Vì sao cần" và ranh giới Chặn/Cảnh báo.

Chi tiết: [cơ sở thiết kế](criteria-rationale.md). Luật gốc: [luật chấm](scoring-rules.md).
'''
    open(E.ROOT + '/docs/rubric.md', 'w', encoding='utf-8').write(o); print({w: (n(w), L(w)) for w in ('Code', 'AI', 'Người')})
if __name__ == '__main__': main()
