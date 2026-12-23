"""Bước nối với agent: đọc kết quả chấm, trả JSON cho biết việc tiếp theo. Không gọi model, không tự render.
python agent_loop.py <result.json> [--trace trace.json] [--human human.json] [--round 1]

trace.json   agent gửi kèm: {"shots": [{"shot_id": "s1", "start": 0, "end": 5.7, "prompt": "...", "reference": ["..."]}]}
human.json   người chốt: {"<id cảnh báo>": "lỗi" | "bỏ qua" | "ổn", "viewed": true}

action = fix           agent sửa các mục trong "fixes", render lại rồi chấm lại với --round tăng thêm 1
         ask_human     dừng, chờ người trả lời các câu trong "questions"
         final_review  hết việc cho agent, người xem trọn video và quyết định đăng"""
import argparse, json, os, sys
from tool import advice

MAX = 2  # số vòng agent được tự sửa trước khi phải dừng chờ người
read = lambda p: json.load(open(p, encoding='utf-8'))

def shots(f, trace, cuts):
    """Shot chứa lỗi. Có trace thì lấy shot_id thật, không có thì chỉ suy số shot từ điểm cut."""
    over = lambda a, b: min(b, f['end'] + .01) - max(a, f['start']) > 0
    if trace: return [dict(shot_id=s['shot_id'], start=s['start'], end=s['end'], prompt=s.get('prompt'), reference=s.get('reference')) for s in trace['shots'] if over(s['start'], s['end'])]
    c = [0, *cuts, 1e9]; return [dict(shot_id=None, guess=i + 1) for i in range(len(c) - 1) if over(c[i], c[i + 1])]

def step(result, trace=None, human=None, rnd=1):
    H = human or {}; fixes, asks = [], []
    for f in result['findings']:
        said = H.get(str(f['id'])); st, fix = advice(f)
        x = dict(id=f['id'], code=f['code'], start=f['start'], end=f['end'], shots=shots(f, trace, result.get('cuts') or []), problem=f['evidence'], basis=f['basis'])
        if said in ('ổn', 'bỏ qua') and not (said == 'bỏ qua' and f['level'] in ('block', 'must')): continue
        if said == 'lỗi' or f['level'] == 'block': fixes.append(dict(x, stage=st, fix=fix, approved_by='người' if said == 'lỗi' else 'luật'))
        else: asks.append(dict(x, required=f['level'] == 'must', question=f.get('question') or 'Đây có phải lỗi không?'))
    auto = [f for f in fixes if f['approved_by'] == 'luật']
    if auto and rnd > MAX: act, why = 'ask_human', f'Đã tự sửa {MAX} vòng mà vẫn còn lỗi chặn.'
    elif auto: act, why = 'fix', 'Có lỗi chặn theo luật, sửa trước rồi chấm lại.'
    elif asks: act, why = 'ask_human', 'Còn cảnh báo chưa có người chốt.'
    elif fixes: act, why = 'fix', 'Người đã chốt hết, sửa các lỗi được xác nhận.'
    else: act, why = 'final_review', 'Bộ chấm có thể sót lỗi, nên người vẫn phải xem trọn video.'
    return dict(action=act, why=why, round=rnd, max_rounds=MAX, fixes=fixes, questions=asks)

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('result'); a.add_argument('--trace'); a.add_argument('--human'); a.add_argument('--round', type=int, default=1); a = a.parse_args()
    r = read(a.result); c = os.path.join(os.path.dirname(os.path.abspath(a.result)), 'case.json')
    if 'cuts' not in r and os.path.exists(c): r['cuts'] = read(c)['measures']['cuts']
    print(json.dumps(step(r, a.trace and read(a.trace), a.human and read(a.human), a.round), ensure_ascii=False, indent=1))
