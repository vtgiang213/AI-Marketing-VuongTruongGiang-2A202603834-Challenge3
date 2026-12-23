"""Phiếu lỗi: gom lỗi NGƯỜI đã xác nhận thành thống kê và phiếu có trace. python phieu_loi.py <xac_nhan.json> <ra.html>"""
import sys, os, json, html, base64, hashlib, cv2, evaluate as E
from collections import defaultdict
from error_codes import M, S
h = lambda s: html.escape(str(s)); sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()[:12]
def shot(v, t, b):
    c = cv2.VideoCapture(v); fps = c.get(5); n = min(int(c.get(7)) - 1, round(t * fps)); c.set(1, n); ok, f = c.read(); assert ok, (v, t)
    H, W = f.shape[:2]; b = b or [0, 0, 1, 1]; f = f[int(b[1] * H):int(b[3] * H), int(b[0] * W):int(b[2] * W)]
    k = min(620 / f.shape[1], 460 / f.shape[0]); f = cv2.resize(f, None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC)
    return f'<figure><img alt="Khung hình giây {t}" src="data:image/jpeg;base64,{base64.b64encode(cv2.imencode(".jpg", f, [1, 85])[1]).decode()}"><figcaption>{t} giây, frame {n}</figcaption></figure>'
num = lambda t: f'{t:g}'.replace('.', ',')
WHY = {'Reference': ('lỗi lộ ra khi so hai shot khác nhau', 'Hai shot dùng reference khác nhau thì chốt Reference. Dùng chung mà vẫn lệch thì chuyển sang Generation.'),
       'Generation': ('hình sai ngay trong shot, hoặc model vẽ hỏng chữ', 'Prompt và reference của shot đều đúng thì chốt Generation. Sai một trong hai thì chuyển về khâu đó.'),
       'Prompt': ('chi tiết thừa mà brief không yêu cầu', 'Prompt không nói về logo trên trang phục thì chốt Prompt. Đã cấm mà vẫn có thì chuyển sang Generation.'),
       'Typography': ('chữ được chèn lên sau khi có hình', 'Clip gốc chưa có chữ thì chốt Typography. Chữ nằm sẵn trong clip gốc thì chuyển sang Generation.')}
def flow(x, stage, meas):
    c = [0] + meas['cuts'] + [meas['duration_s']]; sh = sorted({max(i for i in range(len(c) - 1) if c[i] <= t) for t in x['t']}); a, b = WHY[stage]
    return ('<ol class="flow"><li><b>Giây lỗi</b>' + ', '.join(map(num, x['t'])) + '</li><li><b>Shot</b>' + '; '.join(f'shot {i + 1} ({num(c[i])}–{num(c[i + 1])} giây)' for i in sh) + '<small>Suy ra từ chỗ cắt cảnh</small></li>'
            f'<li class="miss"><b>Prompt, reference, model</b>Chưa có, cần trace từ Dream</li><li><b>Khâu nghi gây ra</b>{stage}: {a}</li></ol><p><b>Khi có trace:</b> {b}</p>')
def main(src, out):
    X = json.loads(E.rd(src)); by_code, by_stage, cards = defaultdict(list), defaultdict(list), []
    for i, x in enumerate(X, 1):
        r = f"{E.HERE}/runs/{x['run']}"; res = json.loads(E.rd(r + '/result.json')); f = next(f for f in res['findings'] if f['id'] == x['finding']); m = {**M[x['code']], **{k: x[k] for k in ('stage', 'fix') if k in x}}; c = json.loads(E.rd(r + '/case.json'))
        v = r + '/video.mp4'; by_code[x['code']].append(x); by_stage[m['stage']].append(x)
        who = 'phải sửa' if x['weight'] == 2 else 'nên sửa'; link = f"{x['url']}#t={max(0, f['start'] - .5):g},{f['end'] + .5:g}" if x.get('url') else ''
        J = json.loads(E.rd(f"{r}/judge_1.json")).get('_run', {}).get('models', ['Opus 5.6'])[0]
        tr = [('Video', h(os.path.basename(c['video'])) + (f' · <a href="{h(link)}">mở đúng đoạn</a>' if link else ' · video không kèm theo')), ('Thời điểm', f"{f['start']}–{f['end']} giây"),
              ('Căn cứ', h(f['basis'])), ('Tiêu chí', f"{f['code']} {h(E.rules()[f['code']]['name'])}" + (f" (người xếp lại thành {x['code'].split('-')[0]})" if x['code'].split('-')[0] != f['code'] else '')),
              ('Phiên báo', f"{len(f.get('judges', []))}/{res['judges']} phiên · {h(J)} · {'chắc' if f.get('sure') else 'chưa chắc'}"), ('Người chốt', h(x['said'])),
              ('Mã kiểm lại', f'video {sha(v)} · đề bài {sha(r + "/prompt.md")} · kết quả {sha(r + "/judge_1.json")}')]
        cards.append(f'''<article id="p{i}" data-film="{h(x['film'])}"><header><h3><code>{x['code']}</code> {h(m['name'])}</h3></header><p class="film">{h(x['film'])}</p>
<div class="shots">{''.join(shot(v, t, x.get('box')) for t in x['t'])}</div><h4>Mô tả lỗi</h4><p>{h(x['desc'])}</p>
<div class="two"><div><h4>Khâu nghi gây ra</h4><p><b>{m['stage']}</b>: {S[m['stage']]}</p></div><div><h4>Đề xuất</h4><p>{h(m['fix'])}</p></div></div>
<div class="vote" role="group" aria-label="Bạn chốt lỗi này thế nào?"><b>Bạn chốt:</b><button data-v="phai">Phải sửa</button><button data-v="nen">Nên sửa</button><button data-v="khong">Không phải lỗi</button><span class="fs"></span><span class="prev" hidden>Người duyệt trước: {who}</span></div>
<details{' open' if i == 1 else ''}><summary>Trace: từ giây lỗi đến khâu gây ra</summary>{flow(x, m['stage'], c['measures'])}</details>
<details><summary>Thông tin để kiểm lại</summary><dl>{''.join(f'<dt>{a}</dt><dd>{b}</dd>' for a, b in tr)}</dl></details></article>''')
    sc = lambda L: sum(x['weight'] for x in L); vid = lambda L: len({x['film'] for x in L})
    st = sorted(by_stage.items(), key=lambda a: -sc(a[1])); mx = sc(st[0][1])
    rows = ''.join(f'<tr><th>{k}<small>{S[k]}</small></th><td>{len(L)}</td><td>{vid(L)}</td><td><i style="width:{sc(L) / mx * 110:.0f}px"></i><b>{sc(L)}</b></td><td>{", ".join(sorted({x["code"] for x in L}))}</td></tr>' for k, L in st)
    page = f'''<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Báo cáo lỗi video</title><style>
body{{font:16px/1.55 "Segoe UI",system-ui,sans-serif;color:#1c2430;background:#f4f5f7;margin:0}}main{{max-width:1000px;margin:auto;padding:32px 20px 64px}}h1{{font-size:28px;margin:0 0 4px}}h2{{font-size:20px;margin:36px 0 10px}}h3{{font-size:18px;margin:0}}h4{{font-size:14px;margin:14px 0 2px;color:#566173}}p{{margin:0 0 6px}}
code{{font:600 15px Consolas,monospace;background:#e6eaf0;padding:2px 6px;border-radius:4px;white-space:nowrap}}.wrap{{overflow-x:auto}}table{{border-collapse:collapse;width:100%;background:#fff}}th,td{{text-align:left;padding:10px 12px;border-bottom:1px solid #dfe3e9;vertical-align:top}}thead th{{font-size:14px;color:#566173}}small{{display:block;font-weight:400;color:#566173}}td i{{display:inline-block;height:10px;background:#2f6fb3;margin-right:8px;border-radius:2px}}td:nth-child(4){{min-width:160px}}
article{{background:#fff;padding:20px;margin:0 0 18px;border-radius:8px;border:1px solid #dfe3e9}}header{{display:flex;gap:12px;align-items:center;justify-content:space-between;flex-wrap:wrap}}.film{{color:#566173}}.sev{{font-size:14px;font-weight:600;padding:3px 10px;border-radius:4px}}.s2{{background:#fbe3e0;color:#8f1f14}}.s1{{background:#fdf0cf;color:#6d4c00}}
.shots{{display:flex;gap:10px;flex-wrap:wrap;margin-top:8px}}figure{{margin:0;flex:1 1 240px;max-width:460px}}img{{width:100%;display:block;border-radius:4px}}figcaption{{font-size:14px;color:#566173}}.two{{display:grid;grid-template-columns:1fr 1fr;gap:20px}}@media(max-width:600px){{.two{{grid-template-columns:1fr;gap:0}}}}summary{{cursor:pointer;margin-top:12px;font-weight:600}}dl{{display:grid;grid-template-columns:130px 1fr;gap:4px 12px;margin:8px 0 0;font-size:15px}}dt{{color:#566173}}dd{{margin:0;overflow-wrap:anywhere}}a{{color:#1c5a99}}
button{{font:inherit;font-size:15px;padding:6px 14px;border:1px solid #8a94a3;border-radius:6px;background:#fff;color:#1c2430;cursor:pointer}}button:hover{{background:#eef1f5}}button[aria-pressed=true]{{background:#1c5a99;border-color:#1c5a99;color:#fff}}:focus-visible{{outline:3px solid #1c5a99;outline-offset:2px}}
.vote{{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin:16px 0 4px}}.prev{{color:#566173}}.sn{{background:#fbe3e0;color:#8f1f14}}.sr{{background:#fdf0cf;color:#6d4c00}}.sp{{background:#dcf0e3;color:#14532d}}
.flow{{list-style:none;padding:0;margin:10px 0;display:grid;grid-template-columns:repeat(4,1fr);gap:10px}}.flow li{{border:1px solid #cfd6df;border-radius:6px;padding:10px 12px;font-size:15px}}.flow b{{display:block;font-size:14px;color:#566173}}.flow .miss{{border-style:dashed}}@media(max-width:760px){{.flow{{grid-template-columns:1fr}}}}</style>
<main><h1>Báo cáo lỗi video</h1><p>{len(X)} lỗi đã được một người xác nhận, trong {vid(X)} video. Đây là các lỗi chọn trước để xem, chưa phải thống kê đại diện.</p>
<p>Bấm chốt từng lỗi, trạng thái video đổi theo.</p><h2>Trạng thái video</h2><div class="wrap"><table id="st"><thead><tr><th>Video</th><th>Đã chốt</th><th>Trạng thái</th></tr></thead><tbody aria-live="polite"></tbody></table></div><p><small>Chỉ tính các lỗi có trong báo cáo này. Để được Publish-ready thật, video còn phải xử lý hết cảnh báo khác và được người xem một lượt có tiếng.</small> <button id="rs">Làm lại</button></p>
<h2>Nên sửa khâu nào trước</h2><div class="wrap"><table><thead><tr><th>Khâu nghi gây ra</th><th>Số lỗi</th><th>Số video</th><th>Điểm ưu tiên</th><th>Mã lỗi</th></tr></thead><tbody>{rows}</tbody></table></div><p><small>Điểm ưu tiên = tổng mức nặng: phải sửa 2, nên sửa 1. Khâu gây ra là nghi vấn từ video, cần trace của agent để xác nhận.</small></p>
<h2>Phiếu lỗi</h2>{''.join(cards)}</main><script>
const A=[...document.querySelectorAll('article')],F=[...new Set(A.map(a=>a.dataset.film))],B=document.querySelector('#st tbody');
function draw(){{B.replaceChildren(...F.map(f=>{{const v=A.filter(a=>a.dataset.film==f).map(a=>a.dataset.v||''),d=v.filter(Boolean).length,[t,c]=v.includes('phai')?['Not ready','sn']:d<v.length?['Needs review','sr']:['Publish-ready (đề xuất)','sp'],r=document.createElement('tr');
for(const x of [f,d+'/'+v.length+' lỗi'])r.append(Object.assign(document.createElement('td'),{{textContent:x}}));A.filter(a=>a.dataset.film==f).forEach(a=>a.querySelector('.fs').replaceChildren('Video: ',Object.assign(document.createElement('span'),{{className:'sev '+c,textContent:t}})));const e=document.createElement('td');e.append(Object.assign(document.createElement('span'),{{className:'sev '+c,textContent:t}}));r.append(e);return r}}));
A.forEach(a=>{{a.querySelectorAll('.vote button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v==a.dataset.v));a.querySelector('.prev').hidden=!a.dataset.v}})}}
A.forEach(a=>a.querySelectorAll('.vote button').forEach(b=>b.onclick=()=>{{a.dataset.v=a.dataset.v==b.dataset.v?'':b.dataset.v;draw()}}));document.getElementById('rs').onclick=()=>{{A.forEach(a=>a.dataset.v='');draw()}};draw()</script></html>'''
    open(out, 'w', encoding='utf-8').write(page); print(len(X), 'phiếu;', [(k, len(L), vid(L), sc(L)) for k, L in st], os.path.getsize(out) // 1024, 'KB')
if __name__ == '__main__': sys.stdout.reconfigure(encoding='utf-8'); main(*sys.argv[1:])
