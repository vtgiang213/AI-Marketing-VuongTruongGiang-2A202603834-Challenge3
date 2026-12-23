"""Chấm một video bằng Claude API, cùng đề bài với bản chạy qua CLI.
python api_judge.py <tên trong runs/> --du-toan              xem thử yêu cầu, không gửi gì, không cần key
python api_judge.py <tên trong runs/> --max-usd 0.5 [--model claude-sonnet-5-6]
Key đọc từ biến môi trường ANTHROPIC_API_KEY. Dừng trước lượt gọi có thể vượt --max-usd."""
import argparse, base64, glob, json, os, re, subprocess, sys, tempfile, time, urllib.error, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); URL = 'https://api.anthropic.com/v1/messages'
PRICE = {'claude-opus-5-6': (4, 5, .2, 20), 'claude-sonnet-5-6': (2, 2.5, .1, 10)}  # USD mỗi 1M token: vào, ghi cache 5 phút, đọc cache, ra
MAX_IMG, MAX_OUT = 20, 16000  # quá 20 ảnh trong một yêu cầu thì API siết kích thước từng ảnh
ZOOM = {'name': 'zoom', 'description': 'Phóng to video tại tối đa 8 mốc giây. box là vùng cắt [x0, y0, x1, y1] theo tỉ lệ 0-1, bỏ trống thì lấy cả khung.',
        'input_schema': {'type': 'object', 'properties': {'seconds': {'type': 'array', 'items': {'type': 'number'}}, 'box': {'type': 'array', 'items': {'type': 'number'}}}, 'required': ['seconds']}}
img = lambda p: {'type': 'image', 'source': {'type': 'base64', 'media_type': 'image/jpeg', 'data': base64.b64encode(open(p, 'rb').read()).decode()}}

def build(d):
    t = open(d + '/prompt.md', encoding='utf-8').read(); P = sorted(glob.glob(d + '/frames_*.jpg')) + sorted(glob.glob(d + '/cuts_*.jpg'))
    t, a = re.subn(r'(?m)^`python "[^\n]*zoom\.py"[^\n]*$', lambda m: 'Dùng công cụ `zoom`, truyền các mốc giây và vùng cắt.', t)
    t, b = re.subn(r'(?m)^- .*[/\\]((?:frames|cuts)_\d+\.jpg)$', r'- \1', t)
    t, c = re.subn(r'Ghi đúng một file JSON theo đường dẫn được giao:', 'Câu trả lời cuối cùng chỉ gồm đúng một khối JSON theo mẫu này:', t)
    assert (a, b, c) == (1, len(P), 1), f'đề bài khác mẫu: {a, b, c}, {len(P)} ảnh'; assert len(P) < MAX_IMG, 'quá nhiều ảnh'
    return [x for p in P for x in ({'type': 'text', 'text': os.path.basename(p)}, img(p))] + [{'type': 'text', 'text': t}], len(P)

def send(body, key):
    for k in range(5):
        r = urllib.request.Request(URL, json.dumps(body).encode(), {'x-api-key': key, 'anthropic-version': '2023-06-01', 'content-type': 'application/json'})
        try: return json.loads(urllib.request.urlopen(r, timeout=600).read())
        except urllib.error.HTTPError as e:
            m = e.read().decode('utf-8', 'replace')[:400]
            if e.code not in (429, 500, 529) or k == 4: raise SystemExit(f'API lỗi {e.code}: {m}')
            time.sleep(float(e.headers.get('retry-after') or 5 * 2 ** k))

def zoom(video, a, tmp, i):
    s = [float(x) for x in a['seconds']][:8]; b = [min(1, max(0, float(x))) for x in a.get('box') or []]
    if not s or (b and (len(b) != 4 or b[2] - b[0] < .02 or b[3] - b[1] < .02)): raise ValueError('mốc giây hoặc vùng cắt không hợp lệ')
    o = f'{tmp}/z{i}.jpg'; subprocess.run([sys.executable, HERE + '/zoom.py', video, o, ','.join(map(str, s)), *map(str, b)], check=True, capture_output=True, timeout=120); return img(o)

def cost(u, m): p = PRICE[m]; return ((u.get('input_tokens') or 0) * p[0] + (u.get('cache_creation_input_tokens') or 0) * p[1] + (u.get('cache_read_input_tokens') or 0) * p[2] + (u.get('output_tokens') or 0) * p[3]) / 1e6

def judge(name, model, max_usd, key, call=send):
    d = f'{HERE}/runs/{name}'; n = 1
    while os.path.exists(f'{d}/judge_{n}.json'): n += 1
    content, imgs = build(d); msgs = [{'role': 'user', 'content': content}]; usd, turns, t0, last = 0, 0, time.time(), 0
    U = dict.fromkeys(('input_tokens', 'cache_creation_input_tokens', 'cache_read_input_tokens', 'output_tokens'), 0)
    with tempfile.TemporaryDirectory(prefix='api_', ignore_cleanup_errors=True) as tmp:
        while True:
            # Trường hợp xấu nhất của lượt tới: toàn bộ đầu vào phải ghi lại cache, đầu ra dùng hết mức
            worst = ((last or 5000 + 5000 * imgs) + 6000) * PRICE[model][1] / 1e6 + MAX_OUT * PRICE[model][3] / 1e6
            if usd + worst > max_usd: raise SystemExit(f'Dừng: đã tốn ${usd:.3f}, lượt tới có thể vượt ${max_usd}. Chưa có kết quả.')
            r = call({'model': model, 'max_tokens': MAX_OUT, 'cache_control': {'type': 'ephemeral'}, 'tools': [ZOOM], 'messages': msgs}, key); turns += 1
            for k in U: U[k] += r['usage'].get(k) or 0
            usd += cost(r['usage'], model); last = sum(r['usage'].get(k) or 0 for k in U)
            if r['stop_reason'] != 'tool_use': break
            msgs.append({'role': 'assistant', 'content': r['content']}); res = []  # giữ nguyên cả khối thinking
            for b in r['content']:
                if b['type'] != 'tool_use': continue
                x = {'type': 'tool_result', 'tool_use_id': b['id']}
                if imgs >= MAX_IMG: x.update(content='Đã hết lượt phóng to. Hãy trả lời bằng JSON.', is_error=True)
                else:
                    try: x['content'] = [zoom(glob.glob(d + '/video.*')[0], b['input'], tmp, imgs)]; imgs += 1
                    except Exception as e: x.update(content=f'Lỗi: {str(e)[:200]}', is_error=True)
                res.append(x)
            msgs.append({'role': 'user', 'content': res})
    if r['stop_reason'] != 'end_turn': raise SystemExit(f"Dừng vì {r['stop_reason']}, đã tốn ${usd:.3f}")
    a = ''.join(b['text'] for b in r['content'] if b['type'] == 'text'); j = json.loads(a[a.index('{'):a.rindex('}') + 1]); assert isinstance(j['findings'], list)
    j['_run'] = dict(models=[model], via='api', seconds=round(time.time() - t0), turns=turns, images=imgs, usage=U, usd=round(usd, 4))
    json.dump(j, open(f'{d}/judge_{n}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(f"{name} phiên {n}: {len(j['findings'])} phát hiện, {j['_run']['seconds']} giây, ${usd:.3f}"); return j

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); A = argparse.ArgumentParser(); A.add_argument('name'); A.add_argument('--model', default='claude-opus-5-6', choices=PRICE); A.add_argument('--max-usd', type=float); A.add_argument('--du-toan', action='store_true'); a = A.parse_args()
    if a.du_toan: c, n = build(f'{HERE}/runs/{a.name}'); print(f'{a.name}: {n} ảnh, {len(json.dumps(c)) / 1e6:.1f} MB, chưa gửi gì'); print(c[-1]['text'][-900:]); sys.exit()
    if a.max_usd is None: sys.exit('Thiếu --max-usd')
    k = os.environ.get('ANTHROPIC_API_KEY') or sys.exit('Chưa đặt ANTHROPIC_API_KEY'); judge(a.name, a.model, a.max_usd, k)
