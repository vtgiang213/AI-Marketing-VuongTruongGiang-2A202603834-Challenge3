"""Kiểm thử agent_loop.py, không gọi model."""
from agent_loop import step
f = lambda i, level, code='BR5', s=1, e=2: dict(id=i, code=code, level=level, start=s, end=e, evidence='x', basis='y', suspected_step='render')
R = lambda *F: dict(findings=list(F), cuts=[3, 6]); act = lambda *a, **k: step(*a, **k)['action']
assert act(R()) == 'final_review'                                                     # sạch vẫn phải có người xem, không bao giờ tự đăng
assert act(R(f(1, 'warn', 'Q1'))) == 'ask_human' and not step(R(f(1, 'warn', 'Q1')))['fixes']   # cảnh báo thì không tự sửa
assert act(R(f(1, 'block'))) == 'fix' and act(R(f(1, 'block')), rnd=2) == 'fix' and act(R(f(1, 'block')), rnd=3) == 'ask_human'  # tối đa 2 vòng
assert act(R(f(1, 'warn', 'Q1')), human={'1': 'lỗi'}) == 'fix' and act(R(f(1, 'warn', 'Q1')), human={'1': 'bỏ qua'}) == 'final_review'
assert act(R(f(1, 'must', 'BC1')), human={'1': 'bỏ qua'}) == 'ask_human'              # cảnh báo bắt buộc thì không bỏ qua được
assert act(R(f(1, 'warn', 'Q1'), f(2, 'warn', 'Q2')), human={'1': 'lỗi'}) == 'ask_human'  # chờ chốt hết mới render, đỡ tốn lượt
assert [s['guess'] for s in step(R(f(1, 'block', s=2, e=4)))['fixes'][0]['shots']] == [1, 2]
t = dict(shots=[dict(shot_id='a', start=0, end=3, prompt='p'), dict(shot_id='b', start=3, end=6)])
assert [s['shot_id'] for s in step(R(f(1, 'block', s=4, e=5)), t)['fixes'][0]['shots']] == ['b']
print('OK')
