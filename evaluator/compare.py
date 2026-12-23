"""So hai lượt chấm cùng brief: lỗi nào hết, còn, mới.
python compare.py <trước.json> <sau.json>              hai bản render, sau khi sửa agent
python compare.py --noise <lượt 1.json> <lượt 2.json>  cùng một video chấm hai lần, để biết bộ chấm tự dao động bao nhiêu
Nhận nhiều cặp liên tiếp. Ghép hai cảnh báo khi cùng mã tiêu chí và đoạn giây chồng nhau, nên chỉ đúng khi hai bản có nhịp dựng gần giống nhau."""
import json, sys

def pair(a, b):
    """Ghép một-một, ưu tiên đoạn chồng nhau nhiều nhất."""
    def over(x, y): return min(x['end'], y['end']) - max(x['start'], y['start']) + .01
    C = sorted(((over(x, y), i, j) for i, x in enumerate(a) for j, y in enumerate(b) if x['code'] == y['code'] and over(x, y) > 0), reverse=True); A, B = {}, set()
    for _, i, j in C:
        if i not in A and j not in B: A[i] = j; B.add(j)
    return [x for i, x in enumerate(a) if i not in A], [(a[i], b[j]) for i, j in sorted(A.items())], [y for j, y in enumerate(b) if j not in B]

def main(args):
    noise = args[:1] == ['--noise']; P = args[1:] if noise else args
    if not P or len(P) % 2: raise SystemExit(__doc__)
    T = [0, 0, 0]; line = lambda s, f: print(f"  {s:4} {f['code']:4} {f['start']:g}–{f['end']:g} giây  {f['evidence'][:110]}")
    for p, q in zip(P[::2], P[1::2]):
        gone, same, new = pair(*(json.load(open(x, encoding='utf-8'))['findings'] for x in (p, q))); T = [t + len(x) for t, x in zip(T, (gone, same, new))]; print(f'{p} -> {q}')
        for f in gone: line('Hết', f)
        for _, f in same: line('Còn', f)
        for f in new: line('Mới', f)
    n = sum(T); print(f'\nHết {T[0]} · Còn {T[1]} · Mới {T[2]}')
    if noise: print(f'Cùng video, chấm hai lần: {T[1]}/{n} cảnh báo lặp lại. Phần còn lại là dao động của bộ chấm, không phải thay đổi của video.')
    else: print('Chỉ kết luận bản sau tốt hơn khi thay đổi vượt mức dao động đo bằng --noise và người đã chốt các lỗi.')

if __name__ == '__main__': sys.stdout.reconfigure(encoding='utf-8'); main(sys.argv[1:])
