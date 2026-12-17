"""All 48 questions for real_exam.html, in exam order.
Section 1 (calculator allowed): real_qs_a.py + real_qs_b.py = 25 questions.
Section 2 (no calculator): real_qs_c.py + real_qs_d.py = 23 questions.
Each part file checks its own answers and wrong choices with numeric asserts on import."""
import importlib.util


def _load(name):
    sp = importlib.util.spec_from_file_location(name, name + '.py')
    mod = importlib.util.module_from_spec(sp); sp.loader.exec_module(mod)
    return mod.QS


A, B, C, D = (_load('real_qs_' + k) for k in 'abcd')
assert (len(A), len(B), len(C), len(D)) == (12, 13, 12, 11), (len(A), len(B), len(C), len(D))
RAW = A + B + C + D
assert [q['sec'] for q in RAW] == [1] * 25 + [2] * 23

# Where the correct choice goes (0 = A ... 4 = E), spread evenly so no letter pattern helps.
POS = [2, 0, 3, 1, 4, 1, 3, 0, 2, 4, 0, 3, 1, 4, 2, 2, 0, 4, 1, 3, 3, 1, 4, 0, 2,
       1, 4, 0, 3, 2, 0, 2, 4, 1, 3, 4, 3, 1, 0, 2, 1, 0, 3, 4, 2, 3, 1, 0]
assert len(POS) == 48

# Sine-graph reading questions count as Representations of functions (College Board says trig runs across many areas).
AREA_FIX = {35: 'REP', 36: 'REP'}
QS = []
for i, q in enumerate(RAW):
    q = dict(q); q['n'] = i + 1
    q['area'] = AREA_FIX.get(i + 1, q['area'])
    if 'num' in q:
        q['o'] = None; q['a'] = None
    else:
        o = list(q['opts'][1:]); o.insert(POS[i], q['opts'][0])
        q['o'] = o; q['a'] = POS[i]
    q.pop('opts', None)
    QS.append(q)

# Nothing may repeat an earlier page's question stem.
import re, glob
def norm(t): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', t)).strip().lower()
old = ''
for f in ['mock.html', 'mock2.html', 'weak15.html', 'weak15b.html', 'checkup.html', 'final.html']:
    old += open(f).read().lower()
for q in QS:
    stem = norm(q['q'])[:70]
    assert len(stem) < 40 or stem not in old, ('duplicate stem', q['n'], stem)

if __name__ == '__main__':
    for q in QS:
        ans = q['show'] if q['o'] is None else 'ABCDE'[q['a']]
        print(q['n'], q['sec'], q['area'], 'calc' if q['calc'] else '-', ans, q['topic'])
