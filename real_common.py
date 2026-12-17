"""Shared helpers for the real-style CLEP Precalculus exam (real_exam.py).
Question files real_qs_a.py .. real_qs_d.py use mc() and ne() below.
Every answer and every wrong choice is checked with numeric asserts in those files."""
from math import *
from fractions import Fraction as Fr


def m(s): return r'\(' + s + r'\)'
def ok(a, b, tol=1e-6): assert abs(a - b) < tol, (a, b)
def r2(x, v): ok(round(x, 2), v, 1e-9)
def r1(x, v): ok(round(x, 1), v, 1e-9)
def bis(f, lo, hi):
    assert f(lo) * f(hi) <= 0, (lo, hi)
    for _ in range(200):
        md = (lo + hi) / 2
        if f(lo) * f(md) <= 0: hi = md
        else: lo = md
    return lo


YES = "' <b style=\"color:var(--pos)\">"
AREAS = {'REP': 'Representations of functions', 'ALG': 'Algebraic expressions, equations and inequalities',
         'FUN': 'Functions: concept, properties and operations', 'TRIG': 'Trigonometry and its applications',
         'GEO': 'Analytic geometry', 'MOD': 'Functions as models'}


def _common(sec, area, topic, q, hint, kid, lab, wprob, wsteps, wans, how, key, easy, calc):
    assert sec in (1, 2) and area in AREAS, (sec, area)
    assert 3 <= len(wsteps) <= 6, (topic, len(wsteps))
    assert 2 <= len(how) <= 5, (topic, len(how))
    if sec == 2: assert not calc, ('no calculator in Section 2', topic)
    return dict(sec=sec, area=area, calc=calc, topic=topic, q=q, h=hint, kid=kid, lab=lab,
                watch=dict(prob=wprob, steps=[dict(say=a, m=b) for a, b in wsteps], ans=wans),
                steps=[dict(t=a, why=b) for a, b in how], key=key, easy=easy)


def mc(sec, area, topic, q, opts, hint, kid, lab, wprob, wsteps, wans, how, key, easy, calc=False):
    """Multiple choice. opts[0] is the correct answer, opts[1:] are common mistakes (5 options)."""
    assert len(opts) == 5 and len(set(opts)) == 5, (topic, opts)
    d = _common(sec, area, topic, q, hint, kid, lab, wprob, wsteps, wans, how, key, easy, calc)
    d['opts'] = opts
    return d


def ne(sec, area, topic, q, ans, tol, show, hint, kid, lab, wprob, wsteps, wans, how, key, easy, calc=False):
    """Numeric entry: the student types a number. ans = exact value, tol = accepted error, show = answer as text."""
    d = _common(sec, area, topic, q, hint, kid, lab, wprob, wsteps, wans, how, key, easy, calc)
    d['num'] = ans; d['tol'] = tol; d['show'] = show
    return d


K_EXP = m('y=ab^x') + ': a is the start (the value at x = 0), b is what you multiply by for each step of 1 in x.'
E_EXP = 'Divide the two y values. The a cancels and only b is left.'
K_WAVE = 'Wheel or wave: ' + m(r'h=\text{center}-r\cos\left(\frac{2\pi t}{T}\right)') + ' when you start at the bottom. Max = center + r, min = center − r, period T. Calculator in RADIAN mode.'
E_WAVE = 'The center height is the middle line. The radius is how far above or below the middle you can go.'
K_INT = 'Graph both sides: Y1 = left side, Y2 = right side. Then 2nd TRACE, intersect. The answer is the x of the crossing point.'
E_INT = 'If you cannot solve it with algebra, let the calculator find where the two graphs meet.'
K_RAT = 'Factor top and bottom. A factor that cancels makes a <b>hole</b>. A bottom factor that stays makes a <b>vertical asymptote</b>. Same top and bottom power: horizontal asymptote = leading number ÷ leading number. Bottom power bigger: ' + m('y=0') + '. Top power bigger: no horizontal asymptote.'
E_RAT = 'Holes are fixed by canceling. Walls (vertical asymptotes) cannot be canceled.'
K_DOM = 'Log or ln: the inside must be MORE than 0 (not equal to 0). A fraction: the bottom cannot be 0. Do both and keep only the x values that pass every rule.'
E_DOM = 'Make a list of the rules, then test numbers on a number line.'
K_LOGQ = m(r'\log_b A+\log_b B=\log_b(AB)') + '. Then ' + m(r'\log_b(\text{stuff})=c') + ' means ' + m('\\text{stuff}=b^c') + '. Always check: every log input must be positive.'
E_LOGQ = 'Combine the logs into one, rewrite as a power, solve the quadratic, then throw out answers that make a log input 0 or negative.'
K_TEQ = 'Factor like a quadratic with ' + m(r'\sin x') + ' or ' + m(r'\cos x') + ' as the letter. Set each factor = 0. Find EVERY angle on the unit circle, then keep only the ones inside the interval.'
E_TEQ = 'Never divide by sin x or cos x: you lose answers. Factor it out instead.'
K_ID = m(r'(\sin t\pm\cos t)^2=\sin^2t+\cos^2t\pm2\sin t\cos t=1\pm\sin2t') + '.'
E_ID = 'Square it, use sin² + cos² = 1, and 2 sin t cos t is sin 2t.'
K_PAR = 'A parabola is a mirror image across its axis of symmetry ' + m('x=h') + '. A point that is d to the left of the axis has a twin d to the right, at the SAME height.'
E_PAR = 'Find the distance to the axis, then jump the same distance to the other side.'
K_FUN = m('f(g(x))') + ': do g first. Inverse ' + m('f^{-1}') + ': undo f in reverse order. ' + m(r'f^{-1}(a)=b') + ' means ' + m('f(b)=a') + '.'
E_FUN = 'A function is a machine. The inverse runs the machine backwards.'
K_SH = 'For ' + m('y=a\\,f(x-h)+k') + ': inside changes x and do the OPPOSITE (x − 2 moves RIGHT 2). Outside changes y and do exactly what you see: multiply by a, then add k.'
E_SH = 'Inside the parentheses: opposite. Outside: just do it.'
K_CIR = 'Circle: ' + m('(x-h)^2+(y-k)^2=r^2') + ', center ' + m('(h,k)') + '. Tangent to the x-axis: ' + m('r=|k|') + '. Tangent to the y-axis: ' + m('r=|h|') + '.'
E_CIR = 'Tangent means it just touches. The radius is the distance from the center straight to that line.'
K_END = 'Only the biggest power matters. Even power: both ends go the same way. Odd power: ends go opposite ways. A negative leading number flips the picture.'
E_END = 'Plug in a huge number like 1000 and a huge negative like −1000 in your head. Only the first term decides.'
