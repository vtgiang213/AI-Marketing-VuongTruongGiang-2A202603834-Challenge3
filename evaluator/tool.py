"""Công cụ duyệt video.
python tool.py                  mở trên máy: chọn video, dán brief, chọn gói, xem và chốt lỗi
python tool.py demo <lỗi đã xác nhận.json> <ra.html>   xuất trang demo tĩnh từ các lượt chấm đã lưu, không gọi model"""
import glob, json, os, re, shutil, sys, threading, time, webbrowser
from concurrent.futures import ThreadPoolExecutor
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import evaluate as E, openrouter_judge as O
from error_codes import M, S
HERE = os.path.dirname(os.path.abspath(__file__)); RUNS = HERE + '/runs'; PORT = 8765; LIMIT = 0.5  # USD tối đa cho một lần chấm
O.TIER.update({'helium': ('google/gemini-helium', 1.5, 7.5, None), 'qwen4max': ('qwen/qwen4-max', 1.425, 4.275, None)})
# gói: tên, [(model trong openrouter_judge, file kết quả, nghe được tiếng)], chi phí và thời gian median đã đo trên 5 video
TIERS = {'nhanh': ('Tiết kiệm', [('tieu-chuan', 'or_tieu-chuan_1', True)], 'khoảng $0,01, 2 phút'),
         'tieu-chuan': ('Tiêu chuẩn', [('helium', 'or_helium_1', True)], 'khoảng $0,03–0,05, 1–2 phút'),
         'ky': ('Kỹ', [('helium', 'or_helium_1', True), ('qwen4max', 'or_qwen4max_1', False)], 'khoảng $0,10–0,20, 2–4 phút')}
NAME = {'tieu-chuan': 'Qwen3.8 Omni-Flash', 'helium': 'Gemini Helium', 'qwen4max': 'Qwen4-Max'}
STAGE = {'brief': 'Brief', 'prompt': 'Prompt', 'reference': 'Reference', 'render': 'Generation', 'typography': 'Typography', 'dựng': 'Editing'}
VI = {'BR1': 'Đúng nội dung brief', 'BR2': 'Đúng phong cách', 'BR3': 'Đúng chữ bắt buộc', 'BR4': 'Hành động và góc máy', 'BR5': 'Thời lượng', 'BR6': 'Đúng lời đọc', 'BC1': 'Logo', 'BC2': 'Đúng sản phẩm', 'BC3': 'Màu brand', 'BC4': 'Font chữ', 'BC5': 'Thông tin, ưu đãi', 'BC6': 'Logo, sản phẩm giữ nguyên', 'BC7': 'Đọc đúng tên brand', 'BC8': 'Giọng điệu brand', 'Q1': 'Cơ thể người', 'Q2': 'Chất lượng hình', 'Q3': 'Thẩm mỹ', 'Q4': 'Chữ dễ đọc', 'Q5': 'Nhất quán giữa các shot', 'Q6': 'Chuyển động tự nhiên', 'Q7': 'Mức chuyển động', 'Q8': 'Transition', 'Q9': 'Tiếng rõ', 'Q10': 'Tiếng khớp hình', 'CP1': 'Nội dung an toàn', 'CP2': 'Quyền sử dụng', 'CP3': 'Thông số file', 'CP4': 'Safe zone', 'CP5': 'Nhấp nháy'}
FIX = {'Brief': 'Kiểm lại thông tin trong brief', 'Prompt': 'Sửa prompt của shot đó theo brief', 'Reference': 'Dùng chung một reference cho các shot liên quan', 'Generation': 'Regenerate shot', 'Typography': 'Sửa nội dung hoặc cách hiện của lớp chữ theo brief', 'Editing': 'Chỉnh điểm cắt', 'Audio mix': 'Mix lại tiếng', 'Compositing': 'Ghép lại từ file gốc'}
dump = lambda o, p: json.dump(o, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
read = lambda p: json.load(open(p, encoding='utf-8'))
say = lambda s: re.sub(r'\bphim\b', 'video', re.sub(r'\bPhim\b', 'Video', str(s or '')))

def clean(j):
    """Model có thể trả thiếu trường hoặc số dạng chữ. Điền mặc định thận trọng, để luật loại phần không hợp lệ."""
    out = []
    for f in j.get('findings', []):
        if not isinstance(f, dict): continue
        try: s, e = float(f.get('start') or 0), float(f.get('end') or f.get('start') or 0)
        except (TypeError, ValueError): continue
        out.append(dict(f, code=str(f.get('code', '')), start=s, end=e, evidence=str(f.get('evidence') or ''), basis=str(f.get('basis') or ''), basis_type=str(f.get('basis_type') or ''), sure=f.get('sure') is True))
    na = [dict(code=str(x.get('code', '')), reason=str(x.get('reason') or '')) for x in j.get('not_assessed', []) if isinstance(x, dict)]
    return dict(j, intent=str(j.get('intent') or ''), findings=out, not_assessed=na)

def advice(f):
    """Khâu nghi gây ra và cách sửa. Nhiều mã con cùng khớp thì đưa hết lựa chọn."""
    own = [c for c in M if c.split('-')[0] == f['code']]; st = STAGE.get(str(f.get('suspected_step', '')).lower()) or (M[own[0]]['stage'] if own else 'Chưa rõ'); fx = list(dict.fromkeys(M[c]['fix'] for c in own if M[c]['stage'] == st))
    return st, 'Chọn một: ' + '; '.join(fx) if len(fx) > 1 else fx[0] if fx else FIX.get(st, '')

def result(cid, tier):
    """Áp luật của evaluate.py lên các lượt chấm của một gói."""
    d = f'{RUNS}/{cid}'; g = f'{d}/goi_{tier}'; shutil.rmtree(g, ignore_errors=True); os.makedirs(g); shutil.copy(d + '/case.json', g); J = [read(f'{d}/{f}.json') for _, f, _ in TIERS[tier][1]]
    for i, j in enumerate(J, 1): dump(clean(j), f'{g}/judge_{i}.json')
    E.decide(f'{cid}/goi_{tier}'); r = read(g + '/result.json'); R = E.rules(); F = []
    for f in r['findings']:
        st, fix = advice(f)
        F.append(dict(code=f['code'], name=R[f['code']]['name'], vi=VI.get(f['code'], ''), level=f['level'], start=f['start'], end=f['end'], evidence=say(f['evidence']), basis=say(f['basis']), question=say(f.get('question')), stage=st, fix=fix,
                      by=[NAME[TIERS[tier][1][int(x.split()[1]) - 1][0]] for x in f['judges']] if f.get('judges') else ['Code đo'], sure=bool(f.get('sure', True))))
    run = [j['_run'] for j in J]
    return dict(models=[NAME[t] for t, _, _ in TIERS[tier][1]], seconds=max(x['seconds'] for x in run), usd=sum(x['usd'] for x in run), findings=F, dropped=len(r['dropped']),
                na=[dict(code=c, name=R[c]['name'], reason=say(x)) for c, x in sorted(r['not_assessed'].items()) if c not in {f['code'] for f in F}], audio=next(({k: say(j['audio'].get(k)) if k != 'heard' else j['audio'].get(k) is True for k in ('heard', 'music', 'effects')} for j, w in zip(J, TIERS[tier][1]) if w[2] and isinstance(j.get('audio'), dict)), None))

def record(cid, title, url, tiers, page=''):
    c = read(f'{RUNS}/{cid}/case.json'); b = c['brief']
    return dict(id=cid, title=title, url=url, page=page, duration=c['measures']['duration_s'], cuts=c['measures']['cuts'], width=c['measures']['width'], height=c['measures']['height'],
                brief=dict(brand=b.get('brand'), intent=say(b.get('intent')), requirements=[say(x) for x in b.get('requirements') or []], copy=b.get('copy') or []), tiers={t: result(cid, t) for t in tiers}, known=[])

def page(data): return open(HERE + '/tool.html', encoding='utf-8').read().replace('/*DATA*/null', json.dumps(data, ensure_ascii=False).replace('</', '<\\/'))
labels = lambda: {k: dict(name=v[0], models=[NAME[t] for t, _, _ in v[1]], cost=v[2]) for k, v in TIERS.items()}

# ---- demo tĩnh ----
CDN = 'https://d39c7ass7745v2.cloudfront.net/academy/%s/film.mp4'
DEMO = [('gsm_doc', 'Green SM dọc', 'gsm-gta-doc'), ('gsm_ngang', 'Green SM ngang', 'gsm-gta-ngang'), ('black_friday', 'Black Friday', 'black-friday'), ('bigpam', 'BigPAM', 'bigpam-mv'), ('vinhomes', 'Vinhomes Global Gate', 'vinhomes-global-gate')]
HIT = {('gsm_doc', 2): 'helium', ('gsm_doc', 3): 'helium', ('black_friday', 5): 'helium qwen4max', ('bigpam', 2): 'helium tieu-chuan'}  # model nào tìm lại lỗi đã xác nhận, đối chiếu bằng mắt
OPUS = {('gsm_doc', 2), ('gsm_doc', 3), ('gsm_ngang', 2), ('gsm_ngang', 5), ('black_friday', 5), ('bigpam', 2)}  # lượt chấm thứ hai của Opus, độc lập với lượt đã tìm ra các lỗi này
def demo(known, out):
    TIERS['opus'] = ('Baseline', [('opus', 'opus_lap', False)], 'khoảng $0,58–1,40, 1,5–4 phút'); NAME['opus'] = 'Opus 5.6'  # chỉ có trong demo
    for k in OPUS: HIT[k] = HIT.get(k, '') + ' opus'
    K = read(known); V = []
    for cid, title, slug in DEMO:
        r = record(cid, title, CDN % slug, TIERS, 'https://dream.vita.day/academy/' + slug)
        r['known'] = [dict(t=min(k['t']), desc=say(k['desc']), hit=[t for t, v in TIERS.items() if {m for m, _, _ in v[1]} & set(HIT.get((cid, k['finding']), '').split())]) for k in K if k['run'] == cid]; V.append(r)
    open(out, 'w', encoding='utf-8').write(page(dict(local=False, stages=list(S), tiers=labels(), videos=V))); print(out, os.path.getsize(out) // 1024, 'KB')

# ---- bản chạy trên máy ----
JOBS, RUN = {}, threading.Lock()
def key():
    k = os.environ.get('OPENROUTER_API_KEY')
    if not k and os.name == 'nt':
        import winreg
        try: k = winreg.QueryValueEx(winreg.OpenKey(winreg.HKEY_CURRENT_USER, 'Environment'), 'OPENROUTER_API_KEY')[0]
        except OSError: pass
    return k

def brief(f):
    lines = lambda s: [x.strip(' -•\t') for x in str(s or '').splitlines() if x.strip(' -•\t')]
    if not str(f.get('brand') or '').strip(): raise ValueError('Chưa nhập brand.')
    if not lines(f.get('brief')): raise ValueError('Chưa dán brief.')
    d = str(f.get('duration') or '').replace(',', '.').strip()
    if d and not re.fullmatch(r'\d+(\.\d+)?', d): raise ValueError('Thời lượng phải là số giây.')
    L = lines(f['brief'])
    return dict(brand=f['brand'].strip(), platform=f.get('platform') or None, purpose='organic', duration=dict(value=float(d), hard=bool(f.get('hard'))) if d else None, aspect_ratio=f.get('ratio') or None,
                audio_required=bool(f.get('audio')), intent=L[0], requirements=L[1:] or L, copy=lines(f.get('copy')) or None)

def work(cid, tier, ask=None):
    J = JOBS[cid]; d = f'{RUNS}/{cid}'
    try:
        with RUN:
            J['step'] = 'Đo thông số và cắt ảnh'; 
            try: E.prepare(cid, d + '/tai_len.mp4', d + '/brief.json', J['platform'])
            except (Exception, SystemExit) as e: raise ValueError('Không đọc được video. File có thể hỏng hoặc không phải MP4 chuẩn.') from e
            os.remove(d + '/tai_len.mp4'); W = TIERS[tier][1]
            J['step'] = 'Đang chấm bằng ' + ' và '.join(NAME[t] for t, _, _ in W); O.MAX_USD = O.spent() + LIMIT; audio = read(d + '/case.json')['measures']['has_audio']
            def one(w): j = (ask or O.ask)(w[0], O.build(d, w[2] and audio), cid); assert isinstance(j.get('findings'), list), 'model trả sai mẫu'; dump(j, f'{d}/{w[1]}.json')
            with ThreadPoolExecutor(2) as p: list(p.map(one, W))
            J['step'] = 'Áp luật'; dump(dict(title=J['title'], tier=tier), d + '/tool.json'); J['record'] = record(cid, J['title'], f'/video/{cid}', [tier]); J['done'] = True
    except Exception as e: J['error'] = str(e)[:400] or type(e).__name__

def saved():
    for p in sorted(glob.glob(RUNS + '/t_*/tool.json'), reverse=True):
        c = os.path.basename(os.path.dirname(p)); t = read(p)
        try: yield record(c, t['title'], f'/video/{c}', [t['tier']])
        except Exception as e: print('bỏ qua', c, e)

class H(BaseHTTPRequestHandler):
    def log_message(s, *a): pass
    def ok(s, b, t='application/json; charset=utf-8', code=200): b = b if isinstance(b, bytes) else json.dumps(b, ensure_ascii=False).encode(); s.send_response(code); s.send_header('Content-Type', t); s.send_header('Content-Length', str(len(b))); s.end_headers(); s.wfile.write(b)
    def local(s): return s.headers.get('Host') in (f'127.0.0.1:{s.server.server_port}', f'localhost:{s.server.server_port}')  # chặn trang web khác gọi vào
    def do_GET(s):
        if not s.local(): return s.ok({'error': 'Từ chối'}, code=403)
        if s.path == '/': return s.ok(page(dict(local=True, stages=list(S), key=bool(key()), limit=LIMIT, tiers=labels(), platforms={k: v['label'] for k, v in read(os.path.dirname(HERE) + '/platform_profiles.json').items() if isinstance(v, dict) and 'label' in v}, videos=list(saved()))).encode(), 'text/html; charset=utf-8')
        m = re.fullmatch(r'/(job|video)/(t_\d+)', s.path)
        if not m: return s.ok({'error': 'Không có'}, code=404)
        if m[1] == 'job': return s.ok(JOBS.get(m[2]) or {'error': 'Không có lượt chấm này'})
        p = f'{RUNS}/{m[2]}/video.mp4'
        if not os.path.exists(p): return s.ok({'error': 'Không có'}, code=404)
        n = os.path.getsize(p); r = re.match(r'bytes=(\d*)-(\d*)$', s.headers.get('Range') or ''); a, b = 0, n - 1
        if r and (r[1] or r[2]): a, b = (int(r[1]), min(int(r[2] or n - 1), n - 1)) if r[1] else (max(0, n - int(r[2])), n - 1)
        if a > b: s.send_response(416); s.send_header('Content-Range', f'bytes */{n}'); s.send_header('Content-Length', '0'); return s.end_headers()
        s.send_response(206 if r else 200); s.send_header('Content-Type', 'video/mp4'); s.send_header('Accept-Ranges', 'bytes'); s.send_header('Content-Length', str(b - a + 1)); r and s.send_header('Content-Range', f'bytes {a}-{b}/{n}'); s.end_headers()
        with open(p, 'rb') as f:
            f.seek(a); left = b - a + 1
            try:
                while left > 0 and (c := f.read(min(1 << 20, left))): s.wfile.write(c); left -= len(c)
            except ConnectionError: pass
    def do_POST(s):
        if not s.local() or s.headers.get('X-Tool') != '1' or s.path != '/cham': return s.ok({'error': 'Từ chối'}, code=403)
        n = int(s.headers.get('Content-Length') or 0); d = ''
        try:
            if n > 200e6: raise ValueError('Video lớn hơn 200 MB.')
            raw = s.rfile.read(n); k = int(s.headers['X-Form-Length']); f = json.loads(raw[:k]); v = raw[k:]
            if v[4:8] != b'ftyp': raise ValueError('Chỉ nhận video MP4.')
            if f.get('tier') not in TIERS: raise ValueError('Chưa chọn gói.')
            if not key(): raise ValueError('Chưa đặt OPENROUTER_API_KEY trên máy này.')
            b = brief(f); os.environ['OPENROUTER_API_KEY'] = key(); cid = f't_{time.time_ns() // 1000000}'; d = f'{RUNS}/{cid}'; os.makedirs(d); open(d + '/tai_len.mp4', 'wb').write(v); dump(b, d + '/brief.json')
        except (ValueError, KeyError) as e: return s.ok({'error': str(e)}, code=400)
        JOBS[cid] = dict(step='Đang chờ', title=str(f.get('title') or 'Video mới')[:80], platform=b['platform'], done=False); threading.Thread(target=work, args=(cid, f['tier']), daemon=True).start(); s.ok({'id': cid})

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    if sys.argv[1:2] == ['demo']: demo(*sys.argv[2:])
    else: u = f'http://127.0.0.1:{PORT}/'; print('Mở', u, '(Ctrl+C để dừng)', flush=True); '--no-open' in sys.argv or webbrowser.open(u); ThreadingHTTPServer(('127.0.0.1', PORT), H).serve_forever()
