"""Kiểm phần áp luật bằng dữ liệu giả. Chạy: python -X utf8 test_evaluate.py"""
import json, os, shutil, evaluate as E
P = f'{E.HERE}/runs/_test'
def run(findings=((),), human=None, code=(), na=()):
    shutil.rmtree(P, ignore_errors=True); os.makedirs(P)
    E.dump(dict(brief=dict(requirements=['Kết bằng logo brand']), measures=dict(duration_s=8), code_findings=list(code), not_assessed=list(na)), P + '/case.json')
    for i, f in enumerate(findings, 1): E.dump(dict(intent='', findings=list(f), not_assessed=[]), f'{P}/judge_{i}.json')
    if human: E.dump(human, P + '/human.json')
    E.decide('_test'); return json.loads(E.rd(P + '/result.json'))
f = lambda c, **k: dict(dict(code=c, start=1, end=2, evidence='x', basis_type='defect', basis='méo', sure=True, question='?'), **k)
lv = lambda r: [x['level'] for x in r['findings']]
r = run(); assert r['verdict'] == 'Needs review'                                   # chưa ai xem
assert run(human={'viewed': True})['verdict'].startswith('Publish-ready')
assert run(human={'viewed': True}, na=[('CP4', 'x')])['verdict'] == 'Needs review'  # còn mục chưa chấm được
r = run([[f('BC1')]]); assert lv(r) == ['must'] and r['verdict'] == 'Needs review'  # một phiên thì không được chặn
r = run([[f('BC1')], [f('BC1')]]); assert lv(r) == ['block'] and r['verdict'] == 'Not ready'
assert lv(run([[f('BC1')], [f('BC1', sure=False)]])) == ['must']
assert lv(run([[f('Q1')], [f('Q1')]])) == ['warn']                                  # Q1 không bao giờ chặn
assert run([[f('Q1')]], {'viewed': True, '1': 'bỏ qua'})['verdict'].startswith('Publish-ready')
assert run([[f('BC2')]], {'viewed': True, '1': 'bỏ qua'})['verdict'] == 'Needs review'  # bắt buộc thì không bỏ qua được
assert run([[f('BC2')]], {'viewed': True, '1': 'lỗi'})['verdict'] == 'Not ready'
for bad in (f('Q3'), f('BR5'), f('Q1', start=50, end=51), f('Q1', basis=''), f('BR1', basis_type='brief', basis='câu bịa')): r = run([[bad]]); assert not r['findings'] and len(r['dropped']) == 1
assert len(run([[f('BR1', basis_type='brief', basis='Kết bằng logo brand')]])['findings']) == 1
r = run([[f('BC1', start=1, end=2), f('BC1', start=2.1, end=5)], [f('BC1', start=2.1, end=5)]])  # sát giây nhưng khác lỗi thì không ghép nhầm
assert {(x['start'], len(x['judges'])) for x in r['findings']} == {(1, 1), (2.1, 2)}
M = dict(duration_s=16, width=720, height=1280, ratio=.5625, size_mb=5, bitrate_kbps=2000, format='mp4', max_flashes_per_s=0, has_audio=True, silent=[], lufs=-14)
prof = json.loads(E.rd(E.ROOT + '/platform_profiles.json'))['tiktok']
c = lambda b, p=prof, **k: [(x['code'], x['level']) for x in E.code_checks(dict(M, **k), b, p)[0]]
assert c({}) == []
assert c(dict(duration=dict(value=15, hard=True))) == [('BR5', 'block')] and c(dict(duration=dict(value=15, hard=False))) == [('BR5', 'warn')]
assert c({}, width=360, height=640) == [('CP3', 'block')] and c({}, ratio=1.0, width=1080, height=1080) == [('CP3', 'warn')]
assert c({}, max_flashes_per_s=5) == [('CP5', 'block')] and c({}, max_flashes_per_s=3) == []
assert c(dict(audio_required=True), has_audio=False) == [('Q9', 'block')] and c({}, silent=[[2, 5]]) == [('Q9', 'warn')] and c({}, silent=[[13, 16]]) == []
assert c(dict(lufs=-16), lufs=-19) == [('Q9', 'warn')]
for pf in ('facebook_feed', 'instagram_reels', 'youtube_shorts'): E.code_checks(M, {}, json.loads(E.rd(E.ROOT + '/platform_profiles.json'))[pf])
assert E.gemini_text({'steps': [{'type': 'thought'}, {'type': 'model_output', 'content': [{'type': 'text', 'text': '{}'}]}]}) == '{}'
if os.path.exists(E.HERE + '/runs/gsm_doc/prompt.md'): p = E.gemini_prompt(E.rd(E.HERE + '/runs/gsm_doc/prompt.md')); assert 'zoom.py' not in p and 'frames_' not in p and 'không nghe được' not in p and 'BC6' in p
shutil.rmtree(P); print('OK')
