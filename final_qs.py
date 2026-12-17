"""Final-day CLEP Precalculus practice: 24 new questions in two parts.
Every answer is checked with numeric asserts below. Imported by final_exam.py."""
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
QS = []
POS = [2, 0, 4, 1, 3, 3, 1, 0, 4, 2, 4, 2, 1, 3, 0, 2, 4, 0, 3, 1, 4, 2, 0, 3, 3, 0, 2, 4, 1, 1, 4, 3, 0, 2, 0, 1]


def add(part, calc, topic, q, opts, hint, kid, lab, wprob, wsteps, wans, how, key, easy):
    """opts[0] is the correct answer, opts[1:] are common mistakes."""
    n = len(QS) + 1
    assert len(opts) == 5 and len(set(opts)) == 5, (n, opts)
    assert 3 <= len(wsteps) <= 6, (n, len(wsteps))
    pos = POS[n - 1]
    o = opts[1:]; o.insert(pos, opts[0])
    QS.append(dict(n=n, part=part, calc=calc, topic=topic, q=q, o=o, a=pos, h=hint, kid=kid, lab=lab,
                   watch=dict(prob=wprob, steps=[dict(say=a, m=b) for a, b in wsteps], ans=wans),
                   steps=[dict(t=a, why=b) for a, b in how], key=key, easy=easy))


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

# ================= PART 1: with hints =================
P1, P2 = 1, 2

ok(8 * 1.5 ** 1, 12); ok(8 * 1.5 ** 4, 40.5); ok(Fr(81, 2) / 12, Fr(27, 8)); ok(1.5 ** 3, 27 / 8)
assert 12 * 1.5 ** 4 != 40.5 and 8 * 3.375 ** 4 != 40.5 and 8 * 1.125 ** 4 != 40.5 and 9.5 * 4 + 2.5 == 40.5
ok(2 * 3 ** 1, 6); ok(2 * 3 ** 3, 54)
add(P1, True, 'Exponential model from two points',
    'An exponential function ' + m('y=ab^x') + ' passes through ' + m('(1,\\ 12)') + ' and ' + m('(4,\\ 40.5)') + '. Which function is it?',
    [m('y=8(1.5)^x'), m('y=12(1.5)^x'), m('y=8(3.375)^x'), m('y=8(1.125)^x'), m('y=9.5x+2.5')],
    'Divide the two equations: ab⁴ ÷ ab¹ = b³ = 40.5 ÷ 12. Then take the cube root.',
    'A plant that grows by the same PERCENT every week. Knowing its height in week 1 and in week 4 tells you how much it multiplies by each week, and then how tall it was at the start.',
    dict(type='graph', x=[0, 4], y=[0, 80], gx=1, gy=10, params=[dict(n='a', l='start a', min=0.5, max=6, s=0.5, v=1), dict(n='b', l='multiplier b', min=1, max=5, s=0.5, v=2)],
         fns=[dict(f='p.a*p.b**x', c='--force')], pts=[dict(x=1, y=6, l='(1, 6)', c='--ke'), dict(x=3, y=54, l='(3, 54)', c='--ke')],
         read="'At x = 1: '+nf(p.a*p.b,2)+'. At x = 3: '+nf(p.a*p.b**3,2)+'.'+(abs(p.a*p.b-6)<1e-9&&abs(p.a*p.b**3-54)<1e-9?" + YES + "Both orange dots are on the curve!</b>':' Move the sliders until both dots are on the curve.')",
         tip='Change a and b until the curve goes through both orange dots.'),
    'Find ' + m('y=ab^x') + ' through ' + m('(1,\\ 6)') + ' and ' + m('(3,\\ 54)') + '.',
    [('Write one equation for each point.', m('ab=6') + ' and ' + m('ab^3=54')),
     ('Divide the second by the first. The a cancels.', m(r'\frac{ab^3}{ab}=b^2=\frac{54}{6}=9')),
     ('Undo the square.', m('b=3')),
     ('Put b back into ab = 6.', m('a\\cdot3=6') + ', so ' + m('a=2'))],
    m('y=2\\cdot3^x'),
    [(m(r'\frac{ab^4}{ab}=b^3=\frac{40.5}{12}=3.375') + ', so ' + m(r'b=\sqrt[3]{3.375}=1.5'), 'From x = 1 to x = 4 is 3 steps, so you get b³, and you need the CUBE root.'),
     (m('a(1.5)=12') + ', so ' + m('a=8') + '. Answer: ' + m('y=8(1.5)^x'), '12(1.5)^x used the first y value as a, but a is the value at x = 0. 8(3.375)^x forgot the cube root. 8(1.125)^x divided 3.375 by 3 instead of taking the cube root. 9.5x + 2.5 is a straight line, not exponential.')],
    K_EXP, E_EXP)

h3 = 30 - 25 * cos(3 * pi / 4); r1(h3, 47.7); r1(30 - 25 * sin(3 * pi / 4), 12.3); r1(30 - 25 * cos(radians(3 * pi / 4)), 5.0); r1(30 - 25 * cos(3 * pi / 8), 20.4); r1(30 - 50 * cos(3 * pi / 4), 65.4)
ok(25 - 20 * cos(2 * pi * 2 / 6), 35)
add(P1, True, 'Ferris wheel sine model',
    'A Ferris wheel is 50 m across. Its center is 30 m above the ground, and one full turn takes 8 minutes. A rider gets on at the BOTTOM. How high is the rider after 3 minutes?',
    [m(r'\approx47.7') + ' m', m(r'\approx12.3') + ' m', m(r'\approx5.0') + ' m', m(r'\approx20.4') + ' m', m(r'\approx65.4') + ' m'],
    'Radius = 50 ÷ 2 = 25. Start at the bottom: h(t) = 30 − 25 cos(2πt/8). Calculator in RADIAN mode.',
    'You sit on a Ferris wheel. You start at the bottom, go up to the top, then come back down. Your height goes up and down like a wave, around the height of the center.',
    dict(type='wheel', R=20, H=25, T=6, tip='This wheel: radius 20 m, center 25 m, one turn in 6 minutes. Slide the time to 2 minutes and read the height.'),
    'A wheel is 40 m across, its center is 25 m high, and one turn takes 6 minutes. You start at the bottom. How high are you after 2 minutes?',
    [('Radius is half the width.', m(r'r=\frac{40}{2}=20')),
     ('Start at the bottom means minus cosine.', m(r'h(t)=25-20\cos\left(\frac{2\pi t}{6}\right)')),
     ('Put in t = 2. Calculator in RADIAN mode.', m(r'h(2)=25-20\cos\left(\frac{2\pi}{3}\right)')),
     ('cos(2π/3) = −0.5, and minus times minus is plus.', m('h(2)=25+10=35') + ' m')],
    '35 m',
    [('Radius 25, center 30, period 8: ' + m(r'h(t)=30-25\cos\left(\frac{2\pi t}{8}\right)'), 'Minus cosine because the ride starts at the bottom (lowest point).'),
     (m(r'h(3)=30-25\cos\left(\frac{3\pi}{4}\right)=30-25(-0.707)\approx47.7') + ' m', '12.3 used sine or lost the minus sign. 5.0 is DEGREE mode. 20.4 used πt/8 (forgot the 2 in 2π). 65.4 used 50 as the radius.')],
    K_WAVE, E_WAVE)

xp = bis(lambda x: 2 ** x - x - 3, 0, 5); xn = bis(lambda x: 2 ** x - x - 3, -4, 0)
r2(xp, 2.44); r2(xn, -2.86); r2(xp + 3, 5.44); r2(log(3, 2), 1.58)
xw = bis(lambda x: exp(x) - x - 2, 0, 3); r2(xw, 1.15)
add(P1, True, 'Calculator: graph and intersect',
    'Use your calculator. The graphs of ' + m('y=2^x') + ' and ' + m('y=x+3') + ' cross at a point with ' + m('x\\gt0') + '. What is the x-value of that point?',
    [m(r'x\approx2.44'), m(r'x\approx-2.86'), m(r'x\approx5.44'), m(r'x\approx1.58'), m('x=3')],
    'Y1 = 2^X, Y2 = X + 3. Use 2nd TRACE, intersect, near the right crossing.',
    'Two runners on the same track: one speeds up more and more (2ˣ), the other jogs at a steady pace (x + 3). The question is the moment they are side by side.',
    dict(type='graph', x=[-3, 3], y=[-1, 8], gx=1, gy=1, fns=[dict(f='exp(x)', c='--force', l='eˣ', lx=1.9), dict(f='x+2', c='--ke', l='x + 2', lx=-2)], trace=dict(v=0.5, l='move x', s=0.01),
         read="'x = '+nf(x,2)+': eˣ = '+nf(v[0],3)+', x + 2 = '+nf(v[1],3)+(abs(v[0]-v[1])<0.03?" + YES + "they meet here</b>':'')",
         tip='Slide x until the two dots touch. That x is the answer.'),
    'Solve ' + m('e^x=x+2') + ' for ' + m('x\\gt0') + ' with the calculator.',
    [('Put each side in its own graph.', 'Y1 = ' + m('e^x') + ', Y2 = ' + m('x+2')),
     ('Graph. They cross two times: once left of 0 and once right of 0.', ''),
     ('2nd TRACE, intersect. Press ENTER on Y1, ENTER on Y2, then move near the right crossing and press ENTER.', ''),
     ('Read the x value.', m(r'x\approx1.15'))],
    m(r'x\approx1.15'),
    [('Y1 = ' + m('2^x') + ', Y2 = ' + m('x+3') + ', intersect at the right crossing: ' + m(r'x\approx2.44'), 'Check: 2^2.44 ≈ 5.44 and 2.44 + 3 = 5.44.'),
     ('So ' + m(r'x\approx2.44'), '−2.86 is the OTHER crossing, but it has x < 0. 5.44 is the y-value, not x. 1.58 is log₂3, from solving 2ˣ = 3 and forgetting the x. x = 3 is a guess: 2³ = 8 but 3 + 3 = 6.')],
    K_INT, E_INT)

f4 = lambda x: (x * x + x - 6) / (x * x - 4)
ok(2 * 2 + 2 - 6, 0); ok(2 * 2 - 4, 0); assert (-2) ** 2 + (-2) - 6 != 0; r2(f4(1e7), 1.0); ok(Fr(2 + 3, 2 + 2), Fr(5, 4))
g4 = lambda x: (3 * x * x + 3 * x - 6) / (x * x - 1); r2(g4(1e7), 3.0); ok(3 * (1 + 2) / (1 + 1), 4.5)
add(P1, False, 'Holes, vertical and horizontal asymptotes',
    'Which is true about the graph of ' + m(r'f(x)=\frac{x^2+x-6}{x^2-4}') + '?',
    ['hole at ' + m('x=2') + ', vertical asymptote ' + m('x=-2') + ', horizontal asymptote ' + m('y=1'),
     'vertical asymptotes ' + m('x=2') + ' and ' + m('x=-2') + ', horizontal asymptote ' + m('y=1'),
     'hole at ' + m('x=-2') + ', vertical asymptote ' + m('x=2') + ', horizontal asymptote ' + m('y=1'),
     'hole at ' + m('x=-3') + ', vertical asymptote ' + m('x=-2') + ', horizontal asymptote ' + m('y=1'),
     'hole at ' + m('x=2') + ', vertical asymptote ' + m('x=-2') + ', horizontal asymptote ' + m('y=0')],
    'Factor: x² + x − 6 = (x + 3)(x − 2) and x² − 4 = (x − 2)(x + 2). Which factor cancels?',
    'A road with a pothole and a wall. A pothole (hole) is one missing point you can fill by canceling. A wall (vertical asymptote) is where the bottom is 0 and nothing cancels: the graph shoots up or down forever.',
    dict(type='graph', x=[-5, 5], y=[-10, 12], gx=1, gy=2, fns=[dict(f='(3*x*x+3*x-6)/(x*x-1)', c='--force')], vl=[dict(x=-1, l='wall x = −1')], hl=[dict(y='3', l='y = 3', c='--ke')],
         pts=[dict(x=1, y=4.5, l='hole (1, 4.5)', c='--force', hole=True)], trace=dict(v=2, l='move x', s=0.01),
         read="'x = '+nf(x,2)+': y = '+nf(v[0],3)+(abs(x-1)<0.006?' <b style=\"color:var(--neg)\">x = 1 is a hole: 0 ÷ 0, no value</b>':'')",
         tip='Move x near 1: the curve passes right over the hole. Move x near −1: the curve shoots off (a wall). Move x far right: y gets close to 3.'),
    'Find the hole and the asymptotes of ' + m(r'g(x)=\frac{3x^2+3x-6}{x^2-1}') + '.',
    [('Factor the top and the bottom.', m(r'\frac{3(x+2)(x-1)}{(x-1)(x+1)}')),
     ('(x − 1) is on top AND bottom: it cancels. That makes a hole at x = 1.', m(r'\frac{3(x+2)}{x+1}')),
     ('(x + 1) stays on the bottom: wall at x = −1.', m('x=-1')),
     ('Top and bottom both have x². Divide the leading numbers.', m(r'y=\frac31=3'))],
    'hole at ' + m('x=1') + ', vertical asymptote ' + m('x=-1') + ', horizontal asymptote ' + m('y=3'),
    [(m(r'\frac{(x+3)(x-2)}{(x-2)(x+2)}=\frac{x+3}{x+2}'), '(x − 2) cancels: hole at x = 2. (x + 2) stays on the bottom: vertical asymptote x = −2.'),
     ('Both have ' + m('x^2') + ' with leading number 1: ' + m(r'y=\frac11=1'), 'Two asymptotes forgot that (x − 2) cancels. Hole at −2 swapped them. x = −3 is where the TOP is 0: that is an x-intercept. y = 0 is only when the bottom power is bigger.')],
    K_RAT, E_RAT)

samp = [i * 2 * pi / 3600 for i in range(3600)]
good = [x for x in samp if abs(cos(x)) > 1e-9 and tan(x) > 0]
assert all((0 < x < pi / 2) or (pi < x < 3 * pi / 2) for x in good)
assert all(tan(x) > 0 for x in samp if (0 < x < pi / 2 - 1e-6) or (pi < x < 3 * pi / 2 - 1e-6))
assert tan(0) == 0 and abs(tan(pi)) < 1e-12
add(P1, False, 'Domain of ln(tan x)',
    'For ' + m(r'0\le x\lt2\pi') + ', where is ' + m(r'f(x)=\ln(\tan x)') + ' defined?',
    [m(r'0\lt x\lt\frac{\pi}{2}') + ' or ' + m(r'\pi\lt x\lt\frac{3\pi}{2}'),
     m(r'0\lt x\lt\frac{\pi}{2}') + ' only',
     m(r'0\le x\lt\frac{\pi}{2}') + ' or ' + m(r'\pi\le x\lt\frac{3\pi}{2}'),
     m(r'\frac{\pi}{2}\lt x\lt\pi') + ' or ' + m(r'\frac{3\pi}{2}\lt x\lt2\pi'),
     m(r'0\lt x\lt\pi')],
    'ln needs a POSITIVE input, so you need tan x > 0. In which quadrants is tan positive?',
    'ln is a picky eater: it only eats positive numbers. Zero or negative and it refuses. So first find where the inside is positive.',
    dict(type='graph', x=[0, 6.3], y=[-3, 3], gx=0.785398, gy=1, fns=[dict(f='sin(x)', c='--ke', dash='5 4', l='sin x', lx=1.6), dict(f='log(sin(x))', c='--force', w=3.2)], trace=dict(v=1, l='angle x', s=0.01),
         read="'x = '+nf(x,2)+': sin x = '+nf(v[0],3)+(v[0]>0?' > 0, so ln(sin x) = '+nf(v[1],3)+' " + "<b style=\"color:var(--pos)\">defined</b>':' <b style=\"color:var(--neg)\">not positive, ln is undefined here</b>')",
         tip='The blue curve only exists where the dashed sine wave is above 0. Slide x past π and watch it disappear.'),
    'For ' + m(r'0\le x\lt2\pi') + ', where is ' + m(r'\ln(\sin x)') + ' defined?',
    [('ln needs a positive input.', m(r'\sin x\gt0')),
     ('sin is the y-value on the unit circle. y is positive in quadrants I and II.', ''),
     ('At x = 0 and x = π, sin x = 0, and ln 0 is undefined. Leave them out.', ''),
     ('So the answer is between 0 and π, not including the ends.', m(r'0\lt x\lt\pi'))],
    m(r'0\lt x\lt\pi'),
    [('Need ' + m(r'\tan x\gt0') + '. tan = sin ÷ cos is positive when both have the same sign: quadrants I and III.', 'All Students Take Calculus: All positive in I, Tan positive in III.'),
     (m(r'0\lt x\lt\frac{\pi}{2}') + ' or ' + m(r'\pi\lt x\lt\frac{3\pi}{2}'), '"I only" forgot quadrant III. Using ≤ lets in tan 0 = 0, and ln 0 is undefined. Quadrants II and IV are where tan is NEGATIVE. 0 < x < π is the answer for ln(sin x).')],
    K_DOM, E_DOM)

ok(log2(8) + log2(8 - 6), 4); assert -2 - 6 < 0; ok(8 * 8 - 6 * 8 - 16, 0); ok((-2) ** 2 - 6 * (-2) - 16, 0)
assert abs(log2(11) + log2(5) - 4) > 0.1; x5 = 3 + sqrt(17); ok(x5 * (x5 - 6), 8)
ok(log2(2) + log2(4), 3)
add(P1, False, 'Log equation that becomes a quadratic',
    'Solve ' + m(r'\log_2x+\log_2(x-6)=4') + '.',
    [m('x=8') + ' only', m('x=8') + ' or ' + m('x=-2'), m('x=-2') + ' only', m('x=11'), m(r'x=3+\sqrt{17}')],
    'Adding logs multiplies: log₂(x(x − 6)) = 4, so x(x − 6) = 2⁴ = 16.',
    'Logs are like a secret code for powers. First squeeze the two logs into one, then "decode" it into a normal equation. At the end, check that you never feed a log a negative number.',
    dict(type='graph', x=[0, 6], y=[-4, 6], gx=1, gy=1, fns=[dict(f='log2(x)+log2(x+2)', c='--force')], hl=[dict(y='3', l='y = 3', c='--neg')], trace=dict(v=1, l='move x', s=0.01),
         read="'x = '+nf(x,2)+': log₂x + log₂(x + 2) = <b>'+nf(v[0],3)+'</b>'+(abs(v[0]-3)<0.01?" + YES + "equals 3</b>':'')",
         tip='The graph only lives where x > 0. Slide x until the curve hits the red line y = 3.'),
    'Solve ' + m(r'\log_2x+\log_2(x+2)=3') + '.',
    [('Adding logs: multiply the insides.', m(r'\log_2\big(x(x+2)\big)=3')),
     ('Decode: the inside equals 2 to the power 3.', m('x(x+2)=8')),
     ('Make it a quadratic and factor.', m('x^2+2x-8=0') + ', ' + m('(x+4)(x-2)=0')),
     ('x = −4 or x = 2. Check: log₂(−4) is not allowed.', 'Keep ' + m('x=2'))],
    m('x=2'),
    [(m('x(x-6)=16') + ', so ' + m('x^2-6x-16=0') + ', ' + m('(x-8)(x+2)=0'), 'Decode: the inside equals 2⁴ = 16.'),
     ('x = 8 works. x = −2 makes ' + m(r'\log_2(-2)') + ': not allowed. Answer: x = 8 only.', 'x = 8 or −2 forgot to check. x = 11 added the insides (x + x − 6 = 16) instead of multiplying. 3 + √17 used 2 × 4 = 8 instead of 2⁴ = 16.')],
    K_LOGQ, E_LOGQ)

sol7 = [7 * pi / 6, 3 * pi / 2, 11 * pi / 6]
f7 = lambda x: 2 * sin(x) ** 2 + 3 * sin(x) + 1
for x in sol7: ok(f7(x), 0)
for x in [pi / 6, pi / 2, 5 * pi / 6, 4 * pi / 3, 5 * pi / 3]: assert abs(f7(x)) > 0.05
zs = [2 * pi * i / 200000 for i in range(200000) if abs(f7(2 * pi * i / 200000)) < 1e-4]
assert all(min(abs(z - s_) for s_ in sol7) < 0.02 for z in zs)
for x in [0, pi / 3, 5 * pi / 3]: ok(2 * cos(x) ** 2 - 3 * cos(x) + 1, 0)
add(P1, False, 'Trig equation on [0, 2π)',
    'Solve ' + m(r'2\sin^2x+3\sin x+1=0') + ' for ' + m(r'0\le x\lt2\pi') + '.',
    [m(r'x=\frac{7\pi}{6},\ \frac{3\pi}{2},\ \frac{11\pi}{6}'), m(r'x=\frac{\pi}{6},\ \frac{\pi}{2},\ \frac{5\pi}{6}'), m(r'x=\frac{7\pi}{6},\ \frac{11\pi}{6}'),
     m(r'x=\frac{7\pi}{6},\ \frac{3\pi}{2}'), m(r'x=\frac{4\pi}{3},\ \frac{3\pi}{2},\ \frac{5\pi}{3}')],
    'Let s = sin x. Factor 2s² + 3s + 1 = (2s + 1)(s + 1). Then find every angle with sin x = −1/2 and sin x = −1.',
    'It is a normal quadratic wearing a costume. Pretend sin x is just the letter s, solve, then take the costume off and find the angles on the unit circle.',
    dict(type='graph', x=[0, 6.3], y=[-1.5, 6.5], gx=0.523599, gy=1, fns=[dict(f='2*cos(x)**2-3*cos(x)+1', c='--force')], trace=dict(v=0.5, l='angle x', s=0.005),
         read="'x = '+nf(x,3)+' (= '+nf(x*180/PI,1)+'°): value = '+nf(v[0],3)+(abs(v[0])<0.02?" + YES + "a solution</b>':'')",
         tip='Every place the curve touches 0 is a solution. Grid lines are every π/6 (30°). Do not forget x = 0 at the left edge.'),
    'Solve ' + m(r'2\cos^2x-3\cos x+1=0') + ' for ' + m(r'0\le x\lt2\pi') + '.',
    [('Pretend cos x is c.', m('2c^2-3c+1=0')),
     ('Factor.', m('(2c-1)(c-1)=0')),
     ('Two cases.', m(r'\cos x=\frac12') + ' or ' + m(r'\cos x=1')),
     ('cos x = 1/2 at 60° and 300°. cos x = 1 at 0°.', m(r'x=0,\ \frac{\pi}{3},\ \frac{5\pi}{3}'))],
    m(r'x=0,\ \frac{\pi}{3},\ \frac{5\pi}{3}'),
    [(m('(2\\sin x+1)(\\sin x+1)=0') + ', so ' + m(r'\sin x=-\frac12') + ' or ' + m(r'\sin x=-1'), 'Factor like 2s² + 3s + 1 = (2s + 1)(s + 1).'),
     (m(r'\sin x=-\frac12') + ': quadrants III and IV, ' + m(r'\frac{7\pi}{6},\ \frac{11\pi}{6}') + '. ' + m(r'\sin x=-1') + ': ' + m(r'\frac{3\pi}{2}'), 'π/6, π/2, 5π/6 used + signs (sin = 1/2 and 1). Two answers missed sin x = −1 (3π/2) or missed quadrant IV (11π/6). 4π/3 and 5π/3 are where sin = −√3/2.')],
    K_TEQ, E_TEQ)

yy = lambda x: -4 * cos(pi * x / 3) + 2
ok(max(yy(i / 1000) for i in range(6001)), 6); ok(min(yy(i / 1000) for i in range(6001)), -2); ok(yy(1.234), yy(1.234 + 6)); assert abs(yy(1.234) - yy(1.234 + 3)) > 0.1
ok(2 * pi / (pi / 3), 6)
add(P1, False, 'Sine model: amplitude, period, max',
    'What are the maximum value and the period of ' + m(r'y=-4\cos\left(\frac{\pi x}{3}\right)+2') + '?',
    ['max 6, period 6', 'max 2, period 6', 'max 6, period ' + m(r'\frac{2\pi}{3}'), 'max −2, period 6', 'max 6, period 3'],
    'Amplitude = |−4| = 4 and the midline is y = 2. Period = 2π ÷ B, where B = π/3.',
    'A swing goes back and forth around its resting spot. The midline is the resting spot, the amplitude is how far it swings out, and the period is how long one full back-and-forth takes.',
    dict(type='graph', x=[0, 8], y=[-5, 3], gx=1, gy=1, fns=[dict(f='3*sin(PI*x/2)-1', c='--force')], hl=[dict(y='-1', l='midline y = −1', c='--ke'), dict(y='2', l='max 2', c='--pos'), dict(y='-4', l='min −4', c='--neg')], trace=dict(v=1, l='move x', s=0.01),
         read="'x = '+nf(x,2)+': y = '+nf(v[0],3)",
         tip='The wave tops out at 2 and bottoms at −4. Slide x from one top (x = 1) to the next top (x = 5): that distance is the period.'),
    'Find the max, the min and the period of ' + m(r'y=3\sin\left(\frac{\pi x}{2}\right)-1') + '.',
    [('Midline is the number added at the end.', m('y=-1')),
     ('Amplitude is the number in front.', m('A=3')),
     ('Max = midline + amplitude, min = midline − amplitude.', 'max ' + m('-1+3=2') + ', min ' + m('-1-3=-4')),
     ('Period = 2π ÷ the number next to x.', m(r'\frac{2\pi}{\pi/2}=4'))],
    'max 2, min −4, period 4',
    [('Midline 2, amplitude ' + m('|-4|=4') + ', so max = 2 + 4 = 6 and min = 2 − 4 = −2.', 'The minus sign only flips the wave (it starts at the bottom). The amplitude is still 4.'),
     ('Period = ' + m(r'\frac{2\pi}{\pi/3}=2\pi\cdot\frac{3}{\pi}=6'), 'Max 2 is the midline. Max −2 is the min. Period 2π/3 used B = 3 (lost the π). Period 3 used π ÷ B instead of 2π ÷ B.')],
    K_WAVE, E_WAVE)

t9 = bis(lambda t: sin(t) - cos(t) - 1 / 3, 0.8, 2.5); ok(sin(2 * t9), 8 / 9)
t9b = bis(lambda t: sin(t) + cos(t) - 0.5, 1.5, 3); ok(sin(2 * t9b), -0.75)
add(P1, False, 'Identity: (sin t − cos t)² = 1 − sin 2t',
    'If ' + m(r'\sin t-\cos t=\frac13') + ', what is ' + m(r'\sin2t') + '?',
    [m(r'\frac89'), m(r'-\frac89'), m(r'\frac19'), m(r'\frac23'), m(r'\frac{10}{9}')],
    'Square both sides. sin²t + cos²t = 1 and 2 sin t cos t = sin 2t.',
    'Squaring is like opening a package: (sin t − cos t)² unpacks into three pieces, and two of them (sin² + cos²) always add up to 1. What is left is the piece you want.',
    dict(type='graph', x=[0, 6.3], y=[-0.5, 2.5], gx=0.785398, gy=0.5, fns=[dict(f='(sin(x)+cos(x))**2', c='--force', w=5, o=0.45), dict(f='1+sin(2*x)', c='--ke', dash='6 4')], trace=dict(v=1, l='angle t', s=0.01),
         read="'t = '+nf(x,2)+': (sin t + cos t)² = '+nf(v[0],4)+' and 1 + sin 2t = '+nf(v[1],4)+" + YES + "always the same</b>'",
         tip='The thick curve and the dashed curve sit on top of each other at every t. That is what an identity means.'),
    'If ' + m(r'\sin t+\cos t=\frac12') + ', find ' + m(r'\sin2t') + '.',
    [('Square both sides.', m(r'(\sin t+\cos t)^2=\frac14')),
     ('Unpack the left side.', m(r'\sin^2t+2\sin t\cos t+\cos^2t=\frac14')),
     ('sin² + cos² = 1 and 2 sin t cos t = sin 2t.', m(r'1+\sin2t=\frac14')),
     ('Subtract 1.', m(r'\sin2t=-\frac34'))],
    m(r'\sin2t=-\frac34'),
    [('Square: ' + m(r'\sin^2t-2\sin t\cos t+\cos^2t=\frac19') + ', so ' + m(r'1-\sin2t=\frac19'), 'Minus in the middle because of the minus between sin and cos.'),
     (m(r'\sin2t=1-\frac19=\frac89'), '−8/9 forgot that the middle term is MINUS sin 2t. 1/9 stopped after squaring. 2/3 doubled 1/3. 10/9 added 1 instead of subtracting, and sin can never be more than 1.')],
    K_ID, E_ID)

par = lambda x: 2 * (x - 3) ** 2 - 25; ok(par(-1), 7); ok(par(7), 7); assert par(1) != 7 and par(4) != 7 and par(5) != 7
pw = lambda x: (x + 1) ** 2 - 4; ok(pw(2), 5); ok(pw(-4), 5)
add(P1, False, 'Parabola: axis of symmetry and a mirror point',
    'A parabola has axis of symmetry ' + m('x=3') + '. The point ' + m('(-1,\\ 7)') + ' is on the parabola. Which other point MUST be on it?',
    [m('(7,\\ 7)'), m('(1,\\ 7)'), m('(-1,\\ -7)'), m('(4,\\ 7)'), m('(5,\\ 7)')],
    'How far is x = −1 from the axis x = 3? Jump that same distance to the other side, same height.',
    'Fold a paper along the axis line. Every point lands on its twin on the other side: same height, same distance from the fold.',
    dict(type='graph', x=[-6, 4], y=[-6, 12], gx=1, gy=2, fns=[dict(f='(x+1)**2-4', c='--force')], vl=[dict(x=-1, l='axis x = −1', c='--ke')], pts=[dict(x=2, y=5, l='(2, 5)', c='--neg'), dict(x=-4, y=5, l='twin?', c='--pos')], trace=dict(v=2, l='move x', s=0.01),
         read="'x = '+nf(x,2)+' is '+nf(abs(x+1),2)+' from the axis. y = '+nf(v[0],3)+'. Twin point: x = '+nf(-2-x,2)+', same y.'",
         tip='Slide x. Every point has a twin the same distance on the other side of the dashed axis.'),
    'A parabola has axis ' + m('x=-1') + ' and passes through ' + m('(2,\\ 5)') + '. Find another point on it.',
    [('Distance from x = 2 to the axis x = −1.', m('2-(-1)=3')),
     ('Go 3 to the OTHER side of the axis.', m('-1-3=-4')),
     ('Same height.', m('y=5')),
     ('The mirror point is', m('(-4,\\ 5)'))],
    m('(-4,\\ 5)'),
    [('Distance from −1 to 3: ' + m('3-(-1)=4') + '. Go 4 past the axis: ' + m('3+4=7') + '.', 'The twin is the same distance on the other side.'),
     ('Same height 7: ' + m('(7,\\ 7)'), '(1, 7) mirrored over the y-axis, not x = 3. (−1, −7) flipped over the x-axis. (4, 7) and (5, 7) did not go the full distance of 4.')],
    K_PAR, E_PAR)

f11 = lambda x: 2 * x - 5; finv = lambda y: (y + 5) / 2; g11 = lambda x: (x + 1) / 3
ok(g11(8), 3); ok(finv(g11(8)), 4); ok(f11(4), 3); ok(f11(g11(8)), 1); ok(g11(finv(8)), 2.5); ok((g11(8) - 5) / 2, -1); ok(finv(8), 6.5)
ok((3 ** 2 - 2 - 1) / 3, 2)
add(P1, False, 'Composition and inverse',
    'Let ' + m('f(x)=2x-5') + ' and ' + m(r'g(x)=\frac{x+1}{3}') + '. What is ' + m(r'f^{-1}\big(g(8)\big)') + '?',
    ['4', '1', '2.5', '−1', '6.5'],
    'Inside first: g(8). Then f⁻¹ of that: which x makes 2x − 5 equal to it?',
    'f is a machine: double, then subtract 5. The inverse machine runs backwards: add 5, then halve. Do the inside machine g first, then run f backwards.',
    dict(type='machine', x=[0, 5, 1, 3], rows=[dict(l='g first', ops=[dict(l='square', f='x*x'), dict(l='− 2', f='x-2')]), dict(l='then f⁻¹', frm=0, ops=[dict(l='− 1', f='x-1'), dict(l='÷ 3', f='x/3')])],
         note='f(x) = 3x + 1 runs "× 3 then + 1". Backwards it is "− 1 then ÷ 3".',
         tip='Slide x to 3. The first row runs g. The second row takes that output and runs f backwards.'),
    'Let ' + m('f(x)=3x+1') + ' and ' + m('g(x)=x^2-2') + '. Find ' + m(r'f^{-1}\big(g(3)\big)') + '.',
    [('Inside first.', m('g(3)=9-2=7')),
     ('f⁻¹(7) asks: which x gives f(x) = 7?', m('3x+1=7')),
     ('Undo + 1, then undo × 3.', m('3x=6') + ', ' + m('x=2')),
     ('Check: f(2) = 7.', m(r'f^{-1}\big(g(3)\big)=2'))],
    '2',
    [(m(r'g(8)=\frac{8+1}{3}=3'), 'Always start inside.'),
     (m('2x-5=3') + ', so ' + m('2x=8') + ', ' + m('x=4'), '1 is f(g(8)): used f instead of f⁻¹. 2.5 is g(f⁻¹(8)): wrong order. −1 undid f in the wrong order ((3 − 5) ÷ 2). 6.5 is f⁻¹(8): skipped g.')],
    K_FUN, E_FUN)

ok(1 + 2, 3); ok(-4 + 3, -1)
add(P1, False, 'Transformations of a point',
    'The point ' + m('(1,\\ 4)') + ' is on the graph of ' + m('y=f(x)') + '. Which point must be on the graph of ' + m('y=-f(x-2)+3') + '?',
    [m('(3,\\ -1)'), m('(-1,\\ -1)'), m('(3,\\ 7)'), m('(3,\\ -7)'), m('(1,\\ -1)')],
    'Inside (x − 2): move RIGHT 2, so x becomes 1 + 2. Outside: flip y (4 becomes −4), then add 3.',
    'Think of a sticker on a window. Inside the parentheses is a trick: x − 2 slides it RIGHT. Outside is honest: a minus flips it upside down, + 3 lifts it up 3.',
    dict(type='graph', x=[-2, 6], y=[-2, 9], gx=1, gy=1, fns=[dict(f='x+2', c='--ke', l='f', lx=-1), dict(f='2*(x+1+2)-4', c='--force', l='g', lx=2.5)], pts=[dict(x=3, y=5, l='(3, 5) on f', c='--ke'), dict(x=2, y=6, l='(2, 6) on g', c='--force')], trace=dict(v=2, l='move x', s=0.01),
         read="'x = '+nf(x,2)+': f(x) = '+nf(v[0],2)+', g(x) = 2f(x + 1) − 4 = '+nf(v[1],2)",
         tip='Here f(x) = x + 2 goes through (3, 5). Slide x to 2: g(2) = 2f(3) − 4 = 6.'),
    'The point ' + m('(3,\\ 5)') + ' is on ' + m('y=f(x)') + '. Find a point on ' + m('y=2f(x+1)-4') + '.',
    [('Inside: x + 1 means move LEFT 1 (the opposite).', m('x:\\ 3-1=2')),
     ('Outside: multiply y by 2.', m('5\\times2=10')),
     ('Then subtract 4.', m('10-4=6')),
     ('The new point is', m('(2,\\ 6)'))],
    m('(2,\\ 6)'),
    [('x: ' + m('x-2') + ' moves right 2, so ' + m('1+2=3') + '.', 'Inside the parentheses do the opposite of what you see.'),
     ('y: flip ' + m('4\\to-4') + ', then ' + m('-4+3=-1') + '. Point: ' + m('(3,\\ -1)'), '(−1, −1) moved left. (3, 7) forgot the flip. (3, −7) added 3 first, then flipped. (1, −1) forgot to move x.')],
    K_SH, E_SH)

# ================= PART 2: exam mode, no hints =================
pop = 15000 * (15000 / 12000) ** 2; ok(pop, 23437.5); ok(12000 * (15000 / 12000) ** 3, 23437.5)
ok(15000 + 2 * 3000, 21000); ok(15000 * 1.25, 18750); ok(12000 * 1.25 ** 4, 29296.875)
ok(10000 * 1.25 ** 2, 15625)
add(P2, True, 'Exponential growth from two data points',
    'A town had 12,000 people in 2015 and 15,000 people in 2020. If the population grows exponentially, about how many people will live there in 2030?',
    ['about 23,438', 'about 21,000', 'about 18,750', 'about 30,000', 'about 29,297'],
    'Every 5 years the town multiplies by 15,000 ÷ 12,000 = 1.25. From 2020 to 2030 is two 5-year steps.',
    'A rumor spreads by the same percent every 5 years. If you know how much it grew in one 5-year block, you can keep multiplying by that same number for each new block.',
    dict(type='graph', x=[0, 14], y=[0, 18000], gx=2, gy=2000, fns=[dict(f='8000*1.25**(x/4)', c='--force')], pts=[dict(x=0, y=8000, l='2010', c='--ke'), dict(x=4, y=10000, l='2014', c='--ke')], trace=dict(v=4, l='years after 2010', s=0.05),
         read="'Year '+(Math.round((2010+x)*10)/10)+': about <b>'+nf(v[0],0)+'</b> people'",
         tip='The town multiplies by 1.25 every 4 years. Slide to 12 (the year 2022).'),
    'A town had 8,000 people in 2010 and 10,000 in 2014. Growing exponentially, how many in 2022?',
    [('Growth factor for each 4-year step.', m(r'\frac{10000}{8000}=1.25')),
     ('From 2014 to 2022 is 8 years: two 4-year steps.', m(r'\frac{8}{4}=2')),
     ('Multiply 10,000 by 1.25 two times.', m('10000(1.25)^2')),
     ('Calculate.', m('=15{,}625'))],
    '15,625 people',
    [('Factor per 5 years: ' + m(r'\frac{15000}{12000}=1.25') + '. 2020 to 2030 is two steps.', 'Exponential means multiply by the same number each step.'),
     (m('15000(1.25)^2=23{,}437.5\\approx23{,}438'), '21,000 is linear (adding 3,000 each step). 18,750 did only one step. 30,000 doubled. 29,297 counted 4 steps from 2015 instead of 3.')],
    K_EXP, E_EXP)

lo14, hi14 = 10 / 3, 20 / 3
hh = lambda t: 21 - 18 * cos(pi * t / 5)
ok(hh(lo14), 30); ok(hh(hi14), 30); n_above = sum(1 for i in range(100000) if hh(10 * i / 100000) > 30) / 100000 * 10; r2(n_above, 3.33)
r2(10 - (hi14 - lo14), 6.67); r2(25 / 3, 8.33); r2((hi14 - lo14) / 2, 1.67)
hw = lambda t: 12 - 10 * cos(pi * t / 2); r2(sum(1 for i in range(40000) if hw(4 * i / 40000) > 17) / 40000 * 4, 1.33)
add(P2, True, 'Ferris wheel: time above a height',
    'A Ferris wheel has radius 18 m and its center is 21 m above the ground. One turn takes 10 minutes and riders get on at the bottom. During one turn, for about how many minutes is a rider MORE than 30 m above the ground?',
    [m(r'\approx3.33') + ' min', m(r'\approx6.67') + ' min', m(r'5.00') + ' min', m(r'\approx1.67') + ' min', m(r'\approx8.33') + ' min'],
    'h(t) = 21 − 18 cos(2πt/10). Graph it with y = 30 and find the two crossing times. Subtract them.',
    'You only see over the trees when you are near the top of the wheel. The question asks how long that "view time" lasts in one ride.',
    dict(type='wheel', R=10, H=12, T=4, tip='This wheel: radius 10 m, center 12 m, one turn in 4 minutes. Find the times when the height is exactly 17 m.'),
    'A wheel has radius 10 m, center 12 m high, one turn every 4 minutes, start at the bottom. How long is a rider above 17 m?',
    [('Write the height.', m(r'h(t)=12-10\cos\left(\frac{2\pi t}{4}\right)')),
     ('Set it equal to 17.', m(r'\cos\left(\frac{\pi t}{2}\right)=-\frac12')),
     ('Graph and intersect (or use the unit circle): the two times.', m(r't=\frac43\approx1.33') + ' and ' + m(r't=\frac83\approx2.67')),
     ('Above 17 m between them.', m(r'2.67-1.33\approx1.33') + ' minutes')],
    m(r'\approx1.33') + ' minutes',
    [(m(r'21-18\cos\left(\frac{\pi t}{5}\right)=30') + ' gives ' + m(r'\cos\left(\frac{\pi t}{5}\right)=-\frac12') + ', so ' + m(r't=\frac{10}{3}\approx3.33') + ' and ' + m(r't=\frac{20}{3}\approx6.67'), 'Graph Y1 = 21 − 18cos(πX/5) and Y2 = 30 in RADIAN mode, intersect twice.'),
     ('Above 30 m from 3.33 to 6.67: ' + m(r'6.67-3.33\approx3.33') + ' min', '6.67 is the time BELOW 30 m (or the second crossing). 5.00 is half a turn. 1.67 is only from 3.33 up to the top at 5. 8.33 is 25/3, a crossing time from using sine.')],
    K_WAVE, E_WAVE)

x15 = bis(lambda x: 3 * cos(x) - x, 0, 2); r2(x15, 1.17)
r2(bis(lambda x: 3 * cos(radians(x)) - x, 0, 4), 3.00); r2(bis(lambda x: cos(x) - 3 * x, 0, 1), 0.32); r2(acos(1 / 3), 1.23); assert abs(3 * cos(-1.17) + 1.17) > 1
x15w = bis(lambda x: 2 * cos(x) - x, 0, 2); r2(x15w, 1.03)
add(P2, True, 'Calculator: graph and intersect with trig',
    'Use your calculator in RADIAN mode. Solve ' + m(r'3\cos x=x') + '.',
    [m(r'x\approx1.17'), m(r'x\approx3.00'), m(r'x\approx0.32'), m(r'x\approx1.23'), m(r'x\approx-1.17')],
    'Y1 = 3cos(X), Y2 = X, intersect.',
    'A wave and a straight ramp. The wave goes up and down between −3 and 3, the ramp keeps climbing. Where do they touch?',
    dict(type='graph', x=[-1, 3], y=[-2.5, 3], gx=0.5, gy=0.5, fns=[dict(f='2*cos(x)', c='--force', l='2cos x', lx=0.3), dict(f='x', c='--ke', l='y = x', lx=2.6)], trace=dict(v=0.5, l='move x', s=0.005),
         read="'x = '+nf(x,3)+': 2cos x = '+nf(v[0],3)+', x = '+nf(v[1],3)+(abs(v[0]-v[1])<0.02?" + YES + "they meet</b>':'')",
         tip='Slide x until the two dots touch.'),
    'Solve ' + m(r'2\cos x=x') + ' with the calculator.',
    [('MODE: RADIAN. Then Y1 = 2cos(X), Y2 = X.', ''),
     ('Graph. There is only one crossing, a little right of 1.', ''),
     ('2nd TRACE, intersect, ENTER three times.', ''),
     ('Read x.', m(r'x\approx1.03'))],
    m(r'x\approx1.03'),
    [('RADIAN mode. Y1 = 3cos(X), Y2 = X. One crossing: ' + m(r'x\approx1.17'), 'Check: 3cos(1.17) ≈ 1.17.'),
     ('Answer ' + m(r'x\approx1.17'), '3.00 is DEGREE mode. 0.32 swapped the sides (cos x = 3x). 1.23 is cos⁻¹(1/3): you cannot divide the x away. −1.17 is not a solution: 3cos(−1.17) is positive.')],
    K_INT, E_INT)

a16 = asin(1 / 3); r2(pi + a16, 3.48); r2(2 * pi - a16, 5.94); r2(-a16, -0.34); r2(a16, 0.34); r2(pi - a16, 2.80)
for x in [pi + a16, 2 * pi - a16]: ok(3 * sin(x) + 1, 0); assert pi <= x <= 2 * pi
w16 = asin(0.75); r2(pi + w16, 3.99); r2(2 * pi - w16, 5.44)
add(P2, True, 'Trig equation on [π, 2π] with a calculator',
    'Solve ' + m(r'3\sin x+1=0') + ' for ' + m(r'\pi\le x\le2\pi') + '. Round to two decimals.',
    [m(r'x\approx3.48') + ' and ' + m(r'x\approx5.94'), m(r'x\approx-0.34') + ' and ' + m(r'x\approx3.48'), m(r'x\approx3.48') + ' only',
     m(r'x\approx5.94') + ' only', m(r'x\approx0.34') + ' and ' + m(r'x\approx2.80')],
    'sin x = −1/3. The calculator gives sin⁻¹(−1/3) ≈ −0.34, which is not in the interval. Use the reference angle 0.34 in quadrants III and IV.',
    'The calculator only tells you ONE angle, like a GPS that gives one route. You must find the other routes yourself on the unit circle and keep only the ones inside the interval.',
    dict(type='graph', x=[0, 6.3], y=[-1.5, 7.5], gx=0.785398, gy=1, fns=[dict(f='4*sin(x)+3', c='--force')], vl=[dict(x=3.14159, l='π'), dict(x=6.28318, l='2π')], hl=[dict(y='0', l='', c='--muted')], trace=dict(v=4, l='angle x', s=0.005),
         read="'x = '+nf(x,3)+': 4 sin x + 3 = '+nf(v[0],3)+(abs(v[0])<0.03?" + YES + "a solution</b>':'')+(x<PI-0.001?' (outside [π, 2π])':'')",
         tip='Only look between the two red lines (π to 2π). Find both places the curve hits 0.'),
    'Solve ' + m(r'4\sin x+3=0') + ' for ' + m(r'\pi\le x\le2\pi') + '.',
    [('Get sin alone.', m(r'\sin x=-0.75')),
     ('Reference angle: use the POSITIVE number.', m(r'\sin^{-1}(0.75)\approx0.848')),
     ('sin is negative in quadrants III and IV.', m(r'\pi+0.848\approx3.99') + ', ' + m(r'2\pi-0.848\approx5.44')),
     ('Both are between π ≈ 3.14 and 2π ≈ 6.28.', m(r'x\approx3.99,\ 5.44'))],
    m(r'x\approx3.99') + ' and ' + m(r'x\approx5.44'),
    [(m(r'\sin x=-\frac13') + '. Reference angle ' + m(r'\sin^{-1}\frac13\approx0.34'), 'sin is negative in quadrants III and IV.'),
     (m(r'\pi+0.34\approx3.48') + ' and ' + m(r'2\pi-0.34\approx5.94'), '−0.34 is the calculator answer, outside [π, 2π]. One answer only missed the other quadrant. 0.34 and 2.80 used sin = +1/3.')],
    K_TEQ, E_TEQ)

ok(2 * 9 - 15 - 3, 0); ok(9 - 9, 0); assert 2 * 0 + 0 - 3 != 0
hq = lambda x: (x * x - x - 2) / (x * x - 2 * x); ok((2 + 1) / 2, 1.5)
add(P2, False, 'Vertical asymptote vs hole',
    'Where are the vertical asymptotes of ' + m(r'f(x)=\frac{2x^2+5x-3}{x^2+3x}') + '?',
    [m('x=0') + ' only', m('x=0') + ' and ' + m('x=-3'), m('x=-3') + ' only', m(r'x=\frac12') + ' and ' + m('x=-3'), m('y=2')],
    '',
    'Some "zero bottoms" are walls and some are just potholes. A pothole happens when the same factor is on top and bottom and cancels.',
    dict(type='graph', x=[-4, 4], y=[-6, 8], gx=1, gy=1, fns=[dict(f='(x*x-x-2)/(x*x-2*x)', c='--force')], vl=[dict(x=0, l='wall x = 0')], pts=[dict(x=2, y=1.5, l='hole (2, 1.5)', c='--force', hole=True)], trace=dict(v=1, l='move x', s=0.01),
         read="'x = '+nf(x,2)+': y = '+nf(v[0],3)",
         tip='Near x = 0 the curve shoots off: a wall. Near x = 2 it passes smoothly over a hole.'),
    'Find the vertical asymptotes of ' + m(r'g(x)=\frac{x^2-x-2}{x^2-2x}') + '.',
    [('Factor.', m(r'\frac{(x-2)(x+1)}{x(x-2)}')),
     ('(x − 2) cancels: that is a hole at x = 2, not a wall.', m(r'\frac{x+1}{x}')),
     ('x stays on the bottom.', 'wall at ' + m('x=0')),
     ('So the only vertical asymptote is', m('x=0'))],
    m('x=0') + ' only',
    [('Factor: ' + m(r'\frac{(2x-1)(x+3)}{x(x+3)}=\frac{2x-1}{x}'), '(x + 3) cancels, so x = −3 is a HOLE.'),
     ('Only ' + m('x') + ' stays on the bottom: vertical asymptote ' + m('x=0') + ' only.', 'x = 0 and −3 forgot the cancel. x = 1/2 is where the top is 0 (an x-intercept). y = 2 is the HORIZONTAL asymptote.')],
    K_RAT, E_RAT)

L = lambda f: f(1e7)
r2(L(lambda x: (4 * x * x - 1) / (2 * x * x + x)), 2.0); assert L(lambda x: (2 * x ** 3 + 1) / (x * x - 4)) > 1e6
r2(L(lambda x: (2 * x + 1) / (x * x - 4)), 0.0); r2(L(lambda x: (x * x + 2) / (2 * x * x - 1)), 0.5); assert L(lambda x: 2 * x * x / (x - 2)) > 1e6
r2(L(lambda x: (6 * x * x + 1) / (2 * x * x - 5)), 3.0)
add(P2, False, 'Horizontal asymptote',
    'Which function has the horizontal asymptote ' + m('y=2') + '?',
    [m(r'f(x)=\frac{4x^2-1}{2x^2+x}'), m(r'f(x)=\frac{2x^3+1}{x^2-4}'), m(r'f(x)=\frac{2x+1}{x^2-4}'), m(r'f(x)=\frac{x^2+2}{2x^2-1}'), m(r'f(x)=\frac{2x^2}{x-2}')],
    '',
    'Far, far away (x = a million), only the biggest powers matter. The small stuff is like a few coins next to a million dollars.',
    dict(type='graph', x=[-20, 20], y=[-6, 10], gx=5, gy=1, fns=[dict(f='(6*x*x+1)/(2*x*x-5)', c='--force')], hl=[dict(y='3', l='y = 3', c='--ke')], trace=dict(v=10, l='move x', s=0.05),
         read="'x = '+nf(x,2)+': y = '+nf(v[0],4)",
         tip='Slide x far right or far left. y gets closer and closer to 3.'),
    'What is the horizontal asymptote of ' + m(r'\frac{6x^2+1}{2x^2-5}') + '?',
    [('Biggest power on top: ' + m('6x^2') + '. On the bottom: ' + m('2x^2') + '.', ''),
     ('Same power (2 and 2).', ''),
     ('Divide the leading numbers.', m(r'\frac62=3')),
     ('Horizontal asymptote', m('y=3'))],
    m('y=3'),
    [('Same power on top and bottom: divide the leading numbers. ' + m(r'\frac{4x^2}{2x^2}\to\frac42=2'), 'Only the first answer has equal powers with a ratio of 2.'),
     ('So ' + m(r'\frac{4x^2-1}{2x^2+x}'), '2x³ over x² has a bigger top power: no horizontal asymptote. (2x + 1)/(x² − 4) has a bigger bottom: y = 0. (x² + 2)/(2x² − 1) gives 1/2. 2x²/(x − 2) has a bigger top: no horizontal asymptote.')],
    K_RAT, E_RAT)

def in_dom19(x): return 9 - x * x > 0 and x != 1
for x in [-2.9, -1, 0, 0.99, 1.01, 2, 2.9]: assert in_dom19(x)
for x in [-3, 3, 1, -4, 4]: assert not in_dom19(x)
def in_dom19w(x): return 16 - x * x > 0 and x != -2
assert in_dom19w(0) and not in_dom19w(-2) and not in_dom19w(4)
add(P2, False, 'Domain of a log over a rational',
    'What is the domain of ' + m(r'f(x)=\frac{\ln(9-x^2)}{x-1}') + '?',
    [m(r'-3\lt x\lt3') + ', ' + m(r'x\ne1'), m(r'-3\lt x\lt3'), m(r'x\lt-3') + ' or ' + m(r'x\gt3'), m(r'-3\le x\le3') + ', ' + m(r'x\ne1'), 'all x except ' + m(r'x=\pm3') + ' and ' + m('x=1')],
    '',
    'Two bouncers at a door. Bouncer 1 (the ln) only lets in numbers that make the inside positive. Bouncer 2 (the fraction) kicks out any number that makes the bottom 0. You need to pass both.',
    dict(type='graph', x=[-5, 5], y=[-5, 5], gx=1, gy=1, fns=[dict(f='log(16-x*x)/(x+2)', c='--force')], vl=[dict(x=-2, l='x ≠ −2'), dict(x=-4, l='', c='--muted'), dict(x=4, l='', c='--muted')], trace=dict(v=0, l='move x', s=0.01),
         read="'x = '+nf(x,2)+': 16 − x² = '+nf(16-x*x,2)+(16-x*x<=0?' <b style=\"color:var(--neg)\">not positive: ln undefined</b>':abs(x+2)<0.006?' <b style=\"color:var(--neg)\">bottom is 0</b>':' → y = '+nf(v[0],3))",
         tip='Slide x below −4 or above 4: the curve disappears (ln of a negative). At x = −2 the bottom is 0.'),
    'Find the domain of ' + m(r'\frac{\ln(16-x^2)}{x+2}') + '.',
    [('ln rule: inside more than 0.', m(r'16-x^2\gt0') + ', so ' + m(r'x^2\lt16')),
     ('That means x is between −4 and 4 (not equal).', m(r'-4\lt x\lt4')),
     ('Fraction rule: bottom not 0.', m(r'x\ne-2')),
     ('Put both together.', m(r'-4\lt x\lt4,\ x\ne-2'))],
    m(r'-4\lt x\lt4') + ', ' + m(r'x\ne-2'),
    [('ln: ' + m(r'9-x^2\gt0') + ', so ' + m(r'-3\lt x\lt3') + '. Bottom: ' + m(r'x\ne1') + '.', 'x² < 9 means x is BETWEEN −3 and 3.'),
     ('Domain: ' + m(r'-3\lt x\lt3,\ x\ne1'), 'Forgetting x ≠ 1 divides by 0. "x < −3 or x > 3" is where 9 − x² is negative. Including ±3 gives ln 0. "All x except ±3 and 1" ignored the ln rule.')],
    K_DOM, E_DOM)

ok(log(5 + 4, 3) + log(5 - 4, 3), 2); assert -5 - 4 < 0; ok(25 - 16, 9); ok(log2(3 + 1) + log2(3 - 1), 3)
add(P2, False, 'Log equation that becomes a quadratic',
    'Solve ' + m(r'\log_3(x+4)+\log_3(x-4)=2') + '.',
    [m('x=5') + ' only', m(r'x=\pm5'), m('x=-5') + ' only', m(r'x=\sqrt{22}'), m('x=4.5')],
    '',
    'Same trick as before: squeeze two logs into one, decode it into a normal equation, then check every answer.',
    dict(type='graph', x=[0, 6], y=[-4, 6], gx=1, gy=1, fns=[dict(f='log2(x+1)+log2(x-1)', c='--force')], hl=[dict(y='3', l='y = 3', c='--neg')], trace=dict(v=2, l='move x', s=0.01),
         read="'x = '+nf(x,2)+': '+(x<=1?'<b style=\"color:var(--neg)\">log₂(x − 1) is undefined here</b>':'value = <b>'+nf(v[0],3)+'</b>'+(abs(v[0]-3)<0.01?" + YES + "equals 3</b>':''))",
         tip='The curve only starts after x = 1. Find where it reaches the red line.'),
    'Solve ' + m(r'\log_2(x+1)+\log_2(x-1)=3') + '.',
    [('Multiply the insides.', m(r'\log_2\big((x+1)(x-1)\big)=3')),
     ('Decode: inside = 2³.', m('x^2-1=8')),
     ('Solve.', m('x^2=9') + ', ' + m(r'x=\pm3')),
     ('x = −3 makes log₂(−2): not allowed.', m('x=3') + ' only')],
    m('x=3') + ' only',
    [(m('(x+4)(x-4)=3^2') + ', so ' + m('x^2-16=9') + ', ' + m('x^2=25'), 'Adding logs multiplies the insides. Decode with 3² = 9.'),
     (m(r'x=\pm5') + '. x = −5 gives ' + m(r'\log_3(-1)') + ': not allowed. So x = 5 only.', '±5 forgot to check. √22 used 3 × 2 = 6 instead of 3² = 9. 4.5 added the insides instead of multiplying.')],
    K_LOGQ, E_LOGQ)

s21 = [4 * pi / 3, 3 * pi / 2]
for x in s21: ok(2 * cos(x) ** 2 + cos(x), 0); assert pi <= x <= 2 * pi
for x in [pi / 2, 2 * pi / 3]: ok(2 * cos(x) ** 2 + cos(x), 0); assert not (pi <= x <= 2 * pi)
assert abs(2 * cos(5 * pi / 3) ** 2 + cos(5 * pi / 3)) > 0.1
for x in [pi, 2 * pi]: ok(2 * sin(x) ** 2 - sin(x), 0)
add(P2, False, 'Trig equation on [π, 2π]',
    'Solve ' + m(r'2\cos^2x+\cos x=0') + ' for ' + m(r'\pi\le x\le2\pi') + '.',
    [m(r'x=\frac{4\pi}{3},\ \frac{3\pi}{2}'), m(r'x=\frac{4\pi}{3}') + ' only', m(r'x=\frac{\pi}{2},\ \frac{2\pi}{3},\ \frac{4\pi}{3},\ \frac{3\pi}{2}'), m(r'x=\frac{3\pi}{2},\ \frac{5\pi}{3}'), m(r'x=\frac{\pi}{2},\ \frac{2\pi}{3}')],
    '',
    'Same costume trick: cos x is just a letter. Factor it out, never divide by it. Then keep only the angles in the bottom half of the circle (π to 2π).',
    dict(type='graph', x=[0, 6.3], y=[-1, 3], gx=0.523599, gy=0.5, fns=[dict(f='2*sin(x)**2-sin(x)', c='--force')], vl=[dict(x=3.14159, l='π'), dict(x=6.28318, l='2π')], trace=dict(v=4, l='angle x', s=0.005),
         read="'x = '+nf(x,3)+' (= '+nf(x*180/PI,1)+'°): value = '+nf(v[0],3)+(abs(v[0])<0.02?" + YES + "a solution</b>':'')+(x<PI-0.001?' (outside [π, 2π])':'')",
         tip='There are 4 zeros from 0 to 2π, but only some are between the red lines.'),
    'Solve ' + m(r'2\sin^2x-\sin x=0') + ' for ' + m(r'\pi\le x\le2\pi') + '.',
    [('Factor out sin x. Do NOT divide by it.', m(r'\sin x(2\sin x-1)=0')),
     ('Case 1.', m(r'\sin x=0') + ': ' + m(r'x=\pi,\ 2\pi')),
     ('Case 2.', m(r'\sin x=\frac12') + ': ' + m(r'\frac{\pi}{6},\ \frac{5\pi}{6}') + ', both outside [π, 2π]'),
     ('Keep only the ones in the interval.', m(r'x=\pi,\ 2\pi'))],
    m(r'x=\pi,\ 2\pi'),
    [(m(r'\cos x(2\cos x+1)=0') + ': ' + m(r'\cos x=0') + ' or ' + m(r'\cos x=-\frac12'), 'Factor out cos x.'),
     ('In [π, 2π]: cos x = 0 at ' + m(r'\frac{3\pi}{2}') + ', cos x = −1/2 at ' + m(r'\frac{4\pi}{3}') + '.', '"4π/3 only" divided by cos x and lost cos x = 0. Four answers ignored the interval. 5π/3 is where cos = +1/2. π/2 and 2π/3 are in [0, π], the wrong half.')],
    K_TEQ, E_TEQ)

t22 = bis(lambda t: sin(2 * t) + 0.6, 1.6, 2.4); ok((sin(t22) + cos(t22)) ** 2, 0.4)
t22b = bis(lambda t: sin(2 * t) - 0.25, 0, 0.7); ok((sin(t22b) - cos(t22b)) ** 2, 0.75)
add(P2, False, 'Identity: (sin t + cos t)² = 1 + sin 2t',
    'If ' + m(r'\sin2t=-\frac35') + ', what is ' + m(r'(\sin t+\cos t)^2') + '?',
    [m(r'\frac25'), m(r'\frac85'), '1', m(r'\frac{9}{25}'), m(r'\frac{4}{25}')],
    '',
    'Unpack the square: two pieces always add to 1, and the middle piece is sin 2t.',
    dict(type='graph', x=[0, 6.3], y=[-0.5, 2.5], gx=0.785398, gy=0.5, fns=[dict(f='(sin(x)-cos(x))**2', c='--force', w=5, o=0.45), dict(f='1-sin(2*x)', c='--ke', dash='6 4')], trace=dict(v=1, l='angle t', s=0.01),
         read="'t = '+nf(x,2)+': (sin t − cos t)² = '+nf(v[0],4)+' and 1 − sin 2t = '+nf(v[1],4)",
         tip='The two curves are the same curve: that is the identity.'),
    'If ' + m(r'\sin2t=\frac14') + ', find ' + m(r'(\sin t-\cos t)^2') + '.',
    [('Unpack.', m(r'\sin^2t-2\sin t\cos t+\cos^2t')),
     ('sin² + cos² = 1.', m(r'1-2\sin t\cos t')),
     ('2 sin t cos t = sin 2t.', m(r'1-\sin2t')),
     ('Put in 1/4.', m(r'1-\frac14=\frac34'))],
    m(r'\frac34'),
    [(m(r'(\sin t+\cos t)^2=1+\sin2t'), 'Plus in the middle, so + sin 2t.'),
     (m(r'1+\left(-\frac35\right)=\frac25'), '8/5 subtracted (that is the formula for sin t − cos t). 1 forgot the middle term. 9/25 squared −3/5. 4/25 squared (1 − 3/5).')],
    K_ID, E_ID)

ok(abs(3), 3); assert (0 + 2) ** 2 + (0 - 3) ** 2 != 9
add(P2, False, 'Circle tangent to the x-axis',
    'A circle has center ' + m('(-2,\\ 3)') + ' and is tangent to the x-axis. What is its equation?',
    [m('(x+2)^2+(y-3)^2=9'), m('(x-2)^2+(y+3)^2=9'), m('(x+2)^2+(y-3)^2=4'), m('(x+2)^2+(y-3)^2=3'), m('(x+2)^2+(y-3)^2=13')],
    '',
    'A ball sitting on the floor. The floor is the x-axis. The radius is how high the center is above the floor.',
    dict(type='graph', x=[-1, 9], y=[-6, 4], gx=1, gy=1, fns=[dict(f='-1+sqrt(16-(x-4)**2)', c='--force'), dict(f='-1-sqrt(16-(x-4)**2)', c='--force')], vl=[dict(x=0, l='y-axis', c='--ke')], pts=[dict(x=4, y=-1, l='center (4, −1)', c='--neg'), dict(x=0, y=-1, l='touch', c='--ke')],
         read="'The center (4, −1) is 4 away from the y-axis, so the radius is 4.'",
         tip='The circle just touches the y-axis at one point. The radius is the distance from the center to that line.'),
    'A circle has center ' + m('(4,\\ -1)') + ' and is tangent to the y-axis. Find its equation.',
    [('Tangent to the y-axis: the radius is the distance from the center to x = 0.', m('r=|4|=4')),
     ('Put the center in. Signs flip inside.', m('(x-4)^2+(y+1)^2')),
     ('Right side is r squared.', m('r^2=16')),
     ('Equation', m('(x-4)^2+(y+1)^2=16'))],
    m('(x-4)^2+(y+1)^2=16'),
    [('Tangent to the x-axis: radius = distance from the center to y = 0 = ' + m('|3|=3') + '.', 'The y-coordinate gives the distance to the x-axis.'),
     (m('(x+2)^2+(y-3)^2=9'), 'Signs (x − 2), (y + 3) are flipped. 4 used the x-coordinate (that is tangent to the y-axis). 3 forgot to square r. 13 is the distance to the origin squared.')],
    K_CIR, E_CIR)

fe = lambda x: -2 * x ** 5 + 3 * x ** 4 - x + 7; assert fe(1000) < -1e10 and fe(-1000) > 1e10
fw = lambda x: -3 * x ** 3 + x * x + 4; assert fw(1000) < 0 and fw(-1000) > 0
add(P2, False, 'Polynomial end behavior',
    'Which describes the end behavior of ' + m('f(x)=-2x^5+3x^4-x+7') + '?',
    ['As ' + m(r'x\to\infty') + ', ' + m(r'f(x)\to-\infty') + '; as ' + m(r'x\to-\infty') + ', ' + m(r'f(x)\to\infty'),
     'As ' + m(r'x\to\infty') + ', ' + m(r'f(x)\to\infty') + '; as ' + m(r'x\to-\infty') + ', ' + m(r'f(x)\to-\infty'),
     'As ' + m(r'x\to\pm\infty') + ', ' + m(r'f(x)\to-\infty'),
     'As ' + m(r'x\to\pm\infty') + ', ' + m(r'f(x)\to\infty'),
     'As ' + m(r'x\to\pm\infty') + ', ' + m(r'f(x)\to7')],
    '',
    'In a race between powers, the biggest power always wins when x is huge. So only the first term decides where the ends of the graph go.',
    dict(type='graph', x=[-3, 3], y=[-40, 40], gx=1, gy=10, fns=[dict(f='-3*x**3+x*x+4', c='--force')], trace=dict(v=2, l='move x', s=0.01),
         read="'x = '+nf(x,2)+': f(x) = '+nf(v[0],2)+(x>0?' (right side goes DOWN)':' (left side goes UP)')",
         tip='Slide x far right: f goes down. Far left: f goes up.'),
    'What is the end behavior of ' + m('g(x)=-3x^3+x^2+4') + '?',
    [('Look only at the first term.', m('-3x^3')),
     ('Odd power: the two ends go opposite ways.', ''),
     ('x = 1000: ' + m('-3(1000)^3') + ' is a huge negative.', 'right end DOWN'),
     ('x = −1000: ' + m('-3(-1000)^3') + ' is a huge positive.', 'left end UP')],
    'right end down, left end up',
    [('Leading term ' + m('-2x^5') + ': odd power, negative number.', 'Odd: ends go opposite ways. Negative: the right end goes down.'),
     (m(r'x\to\infty') + ': ' + m(r'f\to-\infty') + '. ' + m(r'x\to-\infty') + ': ' + m(r'f\to\infty') + '.', 'The second option ignored the minus. Both ends the same is for EVEN powers. 7 is the y-intercept, not an end.')],
    K_END, E_END)


# ================= PART 3: exam mode, set 2 =================
P3 = 3
b25 = (12500 / 18000) ** (1 / 3); a25 = 18000 / b25 ** 2
ok(a25 * b25 ** 2, 18000); ok(a25 * b25 ** 5, 12500); ok(round(a25), 22953)
ok(round(18000 + 2 * 5500 / 3), 21667); ok(round(18000 / b25), 20326); ok(round(18000 / (12500 / 18000) ** 2), 37325); ok(18000 * 18000 / 12500, 25920)
ok(12500 * 0.8, 10000); ok(12500 * 0.8 ** 3, 6400)
add(P3, True, 'Exponential model from two data points',
    'A used car is worth $18,000 two years after it was bought and $12,500 five years after it was bought. Its value drops exponentially. About how much was it worth when it was new?',
    ['about $22,953', 'about $21,667', 'about $20,326', 'about $37,325', 'about $25,920'],
    '',
    'A phone loses the same PERCENT of its value every year, not the same number of dollars. Two price tags at two times tell you the yearly multiplier, and then you can run time backwards to day 0.',
    dict(type='graph', x=[0, 5], y=[0, 14000], gx=1, gy=2000, fns=[dict(f='12500*0.8**x', c='--force')], pts=[dict(x=1, y=10000, l='(1, 10000)', c='--ke'), dict(x=3, y=6400, l='(3, 6400)', c='--ke')], trace=dict(v=0, l='years t', s=0.05),
         read="'Year '+nf(x,2)+': worth about <b>$'+nf(v[0],0)+'</b>'",
         tip='Slide back to t = 0 to read the value when new.'),
    'A machine is worth $10,000 after 1 year and $6,400 after 3 years, dropping exponentially. What was it worth new?',
    [('One equation per data point.', m('ab=10000') + ' and ' + m('ab^3=6400')),
     ('Divide. The a cancels.', m(r'b^2=\frac{6400}{10000}=0.64')),
     ('Square root.', m('b=0.8') + ' (keeps 80% each year)'),
     ('Run back one year from year 1.', m(r'a=\frac{10000}{0.8}=12{,}500'))],
    '$12,500',
    [(m(r'b^3=\frac{12500}{18000}\approx0.694') + ', so ' + m(r'b=\sqrt[3]{0.694}\approx0.886'), 'From year 2 to year 5 is 3 steps, so cube root.'),
     (m(r'a=\frac{18000}{b^2}\approx\frac{18000}{0.784}\approx22{,}953'), '$21,667 is a straight-line guess. $20,326 divided by b only once (went back 1 year, not 2). $37,325 forgot the cube root. $25,920 multiplied by 18,000 ÷ 12,500 (the 3-year ratio) instead of going back 2 years.')],
    K_EXP, E_EXP)

a26 = asin(8 / 14); T26 = lambda h: 62 + 14 * sin(pi * (h - 9) / 12)
h1 = 9 + a26 * 12 / pi; r2(h1, 11.32); ok(T26(h1), 70); r2(9 + (pi - a26) * 12 / pi, 18.68); ok(T26(9 + (pi - a26) * 12 / pi), 70)
r2(a26 * 12 / pi, 2.32); r2(9 - a26 * 12 / pi, 6.68); r2(9 + 8 / 14, 9.57); assert abs(T26(9.57) - 70) > 1 and abs(T26(2.32) - 70) > 1 and abs(T26(6.68) - 70) > 1
assert all(T26(i / 1000) < 70 for i in range(0, int(h1 * 1000) - 1))
ok(50 + 10 * sin(pi * (10 - 8) / 12), 55)
add(P3, True, 'Sine model: when does it reach a value?',
    'The temperature is ' + m(r'T(h)=62+14\sin\left(\frac{\pi(h-9)}{12}\right)') + ' degrees F, h hours after midnight. Use RADIAN mode. What is the FIRST time after midnight that the temperature is 70 degrees F?',
    [m(r'h\approx11.32'), m(r'h\approx18.68'), m(r'h\approx2.32'), m(r'h\approx6.68'), m(r'h\approx9.57')],
    '',
    'The temperature rises in the morning and falls at night, like a slow wave that repeats every day. Ask: at what clock time does the wave first reach the line you want?',
    dict(type='graph', x=[0, 24], y=[35, 65], gx=2, gy=5, fns=[dict(f='50+10*sin(PI*(x-8)/12)', c='--force')], hl=[dict(y='55', l='55°', c='--neg')], trace=dict(v=6, l='hour h', s=0.02),
         read="'h = '+nf(x,2)+': T = '+nf(v[0],2)+'°'+(abs(v[0]-55)<0.05?" + YES + "reaches 55</b>':'')",
         tip='Slide the hour until the curve first meets the red line.'),
    'The temperature is ' + m(r'T(h)=50+10\sin\left(\frac{\pi(h-8)}{12}\right)') + '. When does it first reach 55 degrees?',
    [('Set it equal to 55.', m(r'50+10\sin\left(\frac{\pi(h-8)}{12}\right)=55')),
     ('Subtract 50, divide by 10.', m(r'\sin\left(\frac{\pi(h-8)}{12}\right)=0.5')),
     ('sin is 0.5 first at π/6.', m(r'\frac{\pi(h-8)}{12}=\frac{\pi}{6}')),
     ('Multiply by 12/π, then add 8.', m('h-8=2') + ', so ' + m('h=10') + ' (10 AM)')],
    m('h=10'),
    [(m(r'\sin\left(\frac{\pi(h-9)}{12}\right)=\frac{8}{14}\approx0.571') + ', so ' + m(r'\frac{\pi(h-9)}{12}\approx0.608'), 'Or graph Y1 = T(X) and Y2 = 70 and intersect.'),
     (m(r'h-9\approx0.608\cdot\frac{12}{\pi}\approx2.32') + ', so ' + m(r'h\approx11.32'), '18.68 is the SECOND time. 2.32 forgot to add 9. 6.68 subtracted 9. 9.57 added 8/14 to 9 without undoing the sine.')],
    K_WAVE, E_WAVE)

f27 = lambda x: log(x + 2) - 0.5 * x
big27 = bis(f27, 0, 5); sm27 = bis(f27, -1.99, -1); r2(big27, 3.36); r2(sm27, -1.54); r2(0.5 * big27, 1.68)
r2(bis(lambda x: log10(x + 2) - 0.5 * x, -1.5, 2), 0.94); r2(exp(2) - 2, 5.39); assert abs(f27(5.39)) > 0.5
assert f27(-1.99) < 0 and f27(10) < 0 and f27(0) > 0
tw27 = bis(lambda x: log(x + 1) - x / 3, 1, 10); r2(tw27, 5.71)
add(P3, True, 'Calculator: graph and intersect with ln',
    'Use your calculator. The equation ' + m(r'\ln(x+2)=0.5x') + ' has two solutions. What is the LARGER one?',
    [m(r'x\approx3.36'), m(r'x\approx-1.54'), m(r'x\approx1.68'), m(r'x\approx0.94'), m(r'x\approx5.39')],
    '',
    'A slow climber (ln) and a steady ramp (a straight line). They cross twice. The question wants the crossing farther to the right.',
    dict(type='graph', x=[-1, 8], y=[-1, 4], gx=1, gy=1, fns=[dict(f='log(x+1)', c='--force', l='ln(x + 1)', lx=1.5), dict(f='x/3', c='--ke', l='x/3', lx=7)], trace=dict(v=3, l='move x', s=0.01),
         read="'x = '+nf(x,2)+': ln(x + 1) = '+nf(v[0],3)+', x/3 = '+nf(v[1],3)+(abs(v[0]-v[1])<0.01?" + YES + "they meet</b>':'')",
         tip='The two graphs meet at x = 0 and once more on the right. Slide x to find the right one.'),
    'Solve ' + m(r'\ln(x+1)=\frac x3') + ': find the larger solution.',
    [('Y1 = ln(X + 1), Y2 = X/3.', ''),
     ('Graph. They meet at x = 0 and again on the right.', ''),
     ('2nd TRACE, intersect, move the cursor near the right crossing.', ''),
     ('Read x.', m(r'x\approx5.71'))],
    m(r'x\approx5.71'),
    [('Y1 = ln(X + 2), Y2 = 0.5X. They cross near −1.54 and near 3.36.', 'Use ln (the LN key), not LOG.'),
     ('Larger: ' + m(r'x\approx3.36'), '−1.54 is the smaller crossing. 1.68 is the y-value. 0.94 used LOG (base 10) instead of LN. 5.39 is e² − 2, from setting ln(x + 2) = 2.')],
    K_INT, E_INT)

c28 = acos(0.4)
r2(c28, 1.16); r2(2 * pi - c28, 5.12); r2(pi - c28, 1.98); r2(pi + c28, 4.30)
for x in [c28, 2 * pi - c28]: ok(5 * cos(x) - 2, 0)
for x in [pi - c28, pi + c28]: ok(5 * cos(x) + 2, 0)
s28 = asin(0.25); r2(s28, 0.25); r2(pi - s28, 2.89); ok(4 * sin(pi - s28) - 1, 0)
add(P3, True, 'Trig equation on [0, 2π) with a calculator',
    'Solve ' + m(r'5\cos x-2=0') + ' for ' + m(r'0\le x\lt2\pi') + '. Round to two decimals.',
    [m(r'x\approx1.16') + ' and ' + m(r'x\approx5.12'), m(r'x\approx1.16') + ' only', m(r'x\approx1.16') + ' and ' + m(r'x\approx1.98'), m(r'x\approx1.16') + ' and ' + m(r'x\approx4.30'), m(r'x\approx1.98') + ' and ' + m(r'x\approx4.30')],
    '',
    'The calculator hands you one angle. The unit circle always has a twin angle with the same cos (mirror over the x-axis). Find both.',
    dict(type='graph', x=[0, 6.3], y=[-6, 4], gx=0.785398, gy=1, fns=[dict(f='4*sin(x)-1', c='--force')], trace=dict(v=1, l='angle x', s=0.005),
         read="'x = '+nf(x,3)+': 4 sin x − 1 = '+nf(v[0],3)+(abs(v[0])<0.03?" + YES + "a solution</b>':'')",
         tip='Find both places from 0 to 2π where the curve crosses 0.'),
    'Solve ' + m(r'4\sin x-1=0') + ' for ' + m(r'0\le x\lt2\pi') + '.',
    [('Get sin alone.', m(r'\sin x=0.25')),
     ('Calculator, RADIAN mode.', m(r'\sin^{-1}(0.25)\approx0.25')),
     ('sin is also positive in quadrant II: π minus the angle.', m(r'\pi-0.25\approx2.89')),
     ('Both answers.', m(r'x\approx0.25,\ 2.89'))],
    m(r'x\approx0.25') + ' and ' + m(r'x\approx2.89'),
    [(m(r'\cos x=0.4') + ', ' + m(r'\cos^{-1}(0.4)\approx1.16'), 'cos is positive in quadrants I and IV.'),
     (m(r'2\pi-1.16\approx5.12') + '. Answers: 1.16 and 5.12', '"1.16 only" missed quadrant IV. 1.98 is π − 1.16, the sine twin, not the cosine twin. 4.30 is π + 1.16. 1.98 and 4.30 solve cos x = −0.4.')],
    K_TEQ, E_TEQ)

f29 = lambda x: (x * x - 5 * x + 6) / (x * x - x - 6)
ok(9 - 15 + 6, 0); ok(9 - 3 - 6, 0); ok(Fr(3 - 2, 3 + 2), Fr(1, 5)); r2(f29(3.000001), 0.2); assert 4 + 2 - 6 == 0 and 4 - 10 + 6 == 0 and f29(1e7) > 0.99
ok(Fr(2 + 1, 2 + 2), Fr(3, 4))
add(P3, False, 'Where is the hole?',
    'The graph of ' + m(r'f(x)=\frac{x^2-5x+6}{x^2-x-6}') + ' has a hole. Where is it?',
    [m(r'\left(3,\ \frac15\right)'), m('(3,\\ 0)'), m(r'\left(-2,\ \frac15\right)'), m('(2,\\ 0)'), m('(3,\\ 1)')],
    '',
    'A hole is a single missing point, like one missing tile in a floor. To find how high the missing tile is, cancel first, then plug in.',
    dict(type='graph', x=[-1, 5], y=[-3, 4], gx=1, gy=1, fns=[dict(f='(x*x-x-2)/(x*x-4)', c='--force')], pts=[dict(x=2, y=0.75, l='hole (2, 3/4)', c='--force', hole=True)], trace=dict(v=1, l='move x', s=0.01),
         read="'x = '+nf(x,2)+': y = '+nf(v[0],3)+(abs(x-2)<0.006?' <b style=\"color:var(--neg)\">0 ÷ 0: the hole</b>':'')",
         tip='Slide x close to 2. y gets close to 0.75, but at exactly x = 2 there is no point.'),
    'Find the hole in ' + m(r'g(x)=\frac{x^2-x-2}{x^2-4}') + '.',
    [('Factor.', m(r'\frac{(x-2)(x+1)}{(x-2)(x+2)}')),
     ('(x − 2) cancels: hole at x = 2.', m(r'\frac{x+1}{x+2}')),
     ('Plug x = 2 into what is LEFT.', m(r'\frac{2+1}{2+2}=\frac34')),
     ('The hole is at', m(r'\left(2,\ \frac34\right)'))],
    m(r'\left(2,\ \frac34\right)'),
    [(m(r'\frac{(x-2)(x-3)}{(x-3)(x+2)}=\frac{x-2}{x+2}') + ', hole at x = 3', '(x − 3) cancels.'),
     ('y: ' + m(r'\frac{3-2}{3+2}=\frac15') + '. Hole ' + m(r'\left(3,\ \frac15\right)'), '(3, 0) did not find the y. x = −2 is the vertical asymptote. (2, 0) is the x-intercept. y = 1 is the horizontal asymptote.')],
    K_RAT, E_RAT)

L30 = lambda f: f(1e7)
r2(L30(lambda x: (3 - 8 * x ** 3) / (4 * x ** 3 + x)), -2.0); r2(L30(lambda x: (5 * x * x - 1) / (3 - x * x)), -5.0)
assert Fr(-8, 4) == -2 and Fr(3, 1) == 3
add(P3, False, 'Horizontal asymptote',
    'What is the horizontal asymptote of ' + m(r'f(x)=\frac{3-8x^3}{4x^3+x}') + '?',
    [m('y=-2'), m('y=2'), m('y=3'), m('y=0'), 'no horizontal asymptote'],
    '',
    'When x is a billion, the small terms are like pennies next to a fortune. Only the biggest-power terms matter.',
    dict(type='graph', x=[-20, 20], y=[-10, 4], gx=5, gy=1, fns=[dict(f='(5*x*x-1)/(3-x*x)', c='--force')], hl=[dict(y='-5', l='y = −5', c='--ke')], trace=dict(v=10, l='move x', s=0.05),
         read="'x = '+nf(x,2)+': y = '+nf(v[0],4)",
         tip='Slide x far left or far right: y settles near −5.'),
    'Horizontal asymptote of ' + m(r'\frac{5x^2-1}{3-x^2}') + '?',
    [('Find the biggest power on top and bottom (they may not be written first).', m('5x^2') + ' and ' + m('-x^2')),
     ('Same power.', ''),
     ('Divide the numbers in front, signs included.', m(r'\frac{5}{-1}=-5')),
     ('Asymptote', m('y=-5'))],
    m('y=-5'),
    [('Biggest powers: ' + m('-8x^3') + ' on top, ' + m('4x^3') + ' on the bottom.', 'The leading term is the biggest power, even when it is written second.'),
     (m(r'\frac{-8}{4}=-2') + ', so ' + m('y=-2'), 'y = 2 lost the minus. y = 3 used the first number written (3). y = 0 is for a bigger bottom power. The powers are equal, so there IS a horizontal asymptote.')],
    K_RAT, E_RAT)

def dom31(x): return x * x - 3 * x - 10 > 0
for x in [-5, -2.01, 5.01, 9]: assert dom31(x)
for x in [-2, 0, 3, 5]: assert not dom31(x)
assert all((x * x + x - 12 > 0) == (x < -4 or x > 3) for x in [i / 7 for i in range(-100, 100)])
assert all(dom31(x) == (x < -2 or x > 5) for x in [i / 7 for i in range(-100, 100)])
add(P3, False, 'Domain of a log of a quadratic',
    'What is the domain of ' + m(r'f(x)=\log(x^2-3x-10)') + '?',
    [m(r'x\lt-2') + ' or ' + m(r'x\gt5'), m(r'-2\lt x\lt5'), m(r'x\gt5'), m(r'x\le-2') + ' or ' + m(r'x\ge5'), 'all x except ' + m('-2') + ' and ' + m('5')],
    '',
    'log is a picky eater: only positive inputs. Find where the quadratic is above 0. A smile-shaped parabola is above 0 OUTSIDE its zeros.',
    dict(type='graph', x=[-5, 6], y=[-14, 10], gx=1, gy=2, fns=[dict(f='x*x+x-12', c='--ke', dash='5 4', l='x² + x − 12', lx=4.5)], shade=dict(f='x*x+x-12>0', c='--pos'), trace=dict(v=0, l='move x', s=0.01),
         read="'x = '+nf(x,2)+': x² + x − 12 = '+nf(v[0],2)+(v[0]>0?" + YES + "positive: log works</b>':' <b style=\"color:var(--neg)\">not positive: log undefined</b>')",
         tip='Green on the x-axis marks where the dashed curve is above 0. That is the domain.'),
    'Domain of ' + m(r'\log(x^2+x-12)') + '?',
    [('Need the inside positive.', m(r'x^2+x-12\gt0')),
     ('Factor.', m(r'(x+4)(x-3)\gt0')),
     ('Zeros at −4 and 3. It opens up, so it is positive OUTSIDE them.', ''),
     ('Domain', m(r'x\lt-4') + ' or ' + m(r'x\gt3'))],
    m(r'x\lt-4') + ' or ' + m(r'x\gt3'),
    [(m(r'x^2-3x-10=(x-5)(x+2)\gt0'), 'Zeros at 5 and −2. Opens up: positive outside the zeros.'),
     (m(r'x\lt-2') + ' or ' + m(r'x\gt5'), 'Between −2 and 5 the inside is negative. x > 5 forgot the left part. ≤ and ≥ allow log 0. "All x except −2 and 5" treats it like a fraction, not a log.')],
    K_DOM, E_DOM)

ok(log(2) + log(2 + 3), log(10)); ok(4 + 6 - 10, 0); ok(25 - 15 - 10, 0); assert -5 < 0
assert abs(log(3.5) + log(6.5) - log(10)) > 0.1 and abs(log(7) + log(10) - log(10)) > 0.1
ok(log(2) + log(3), log(6))
add(P3, False, 'Log equation that becomes a quadratic',
    'Solve ' + m(r'\ln x+\ln(x+3)=\ln10') + '.',
    [m('x=2') + ' only', m('x=2') + ' or ' + m('x=-5'), m('x=-5') + ' only', m('x=3.5'), m('x=7')],
    '',
    'Two logs added are one log of a product. When ln(A) = ln(B), the insides are equal. Then check: ln only takes positive inputs.',
    dict(type='graph', x=[0, 5], y=[-3, 4], gx=1, gy=1, fns=[dict(f='log(x)+log(x+1)', c='--force')], hl=[dict(y=str(1.791759), l='ln 6', c='--neg')], trace=dict(v=1, l='move x', s=0.01),
         read="'x = '+nf(x,2)+': ln x + ln(x + 1) = '+nf(v[0],3)+(abs(v[0]-log(6))<0.01?" + YES + "equals ln 6</b>':'')",
         tip='Slide x until the curve meets the red line (ln 6).'),
    'Solve ' + m(r'\ln x+\ln(x+1)=\ln6') + '.',
    [('Combine.', m(r'\ln\big(x(x+1)\big)=\ln6')),
     ('Insides are equal.', m('x^2+x=6')),
     ('Factor.', m('(x+3)(x-2)=0')),
     ('x = −3 makes ln(−3): not allowed.', m('x=2') + ' only')],
    m('x=2'),
    [(m('x(x+3)=10') + ', so ' + m('x^2+3x-10=0') + ', ' + m('(x+5)(x-2)=0'), 'ln A + ln B = ln(AB), and ln(AB) = ln 10 means AB = 10.'),
     ('x = −5 gives ' + m(r'\ln(-5)') + ': thrown out. So x = 2 only.', '2 or −5 forgot to check. 3.5 added the insides (x + x + 3 = 10). 7 set only x + 3 = 10.')],
    K_LOGQ, E_LOGQ)

s33 = [pi / 3, 2 * pi / 3, 4 * pi / 3, 5 * pi / 3]
for x in s33: ok(tan(x) ** 2, 3)
for x in [pi / 6, 5 * pi / 6, 7 * pi / 6, 11 * pi / 6]: ok(tan(x) ** 2, 1 / 3)
for x in [pi / 4, 3 * pi / 4, 5 * pi / 4, 7 * pi / 4]: ok(tan(x) ** 2, 1)
add(P3, False, 'Trig equation with a square',
    'Solve ' + m(r'\tan^2x=3') + ' for ' + m(r'0\le x\lt2\pi') + '.',
    [m(r'x=\frac{\pi}{3},\ \frac{2\pi}{3},\ \frac{4\pi}{3},\ \frac{5\pi}{3}'), m(r'x=\frac{\pi}{3},\ \frac{4\pi}{3}'), m(r'x=\frac{\pi}{3}') + ' only', m(r'x=\frac{\pi}{6},\ \frac{5\pi}{6},\ \frac{7\pi}{6},\ \frac{11\pi}{6}'), m(r'x=\frac{\pi}{3},\ \frac{2\pi}{3}')],
    '',
    'Undoing a square gives TWO answers, a plus one and a minus one, like √9 being 3 or −3. Then each of those has angles all around the circle.',
    dict(type='graph', x=[0, 6.3], y=[-1, 3], gx=0.785398, gy=0.5, fns=[dict(f='tan(x)**2', c='--force')], hl=[dict(y='1', l='y = 1', c='--neg')], trace=dict(v=0.5, l='angle x', s=0.005),
         read="'x = '+nf(x,3)+' (= '+nf(x*180/PI,1)+'°): tan²x = '+nf(v[0],3)+(abs(v[0]-1)<0.02?" + YES + "a solution</b>':'')",
         tip='Grid lines are every π/4 (45°). Count every place the curve meets the red line.'),
    'Solve ' + m(r'\tan^2x=1') + ' for ' + m(r'0\le x\lt2\pi') + '.',
    [('Square root both sides: plus AND minus.', m(r'\tan x=1') + ' or ' + m(r'\tan x=-1')),
     ('tan x = 1 in quadrants I and III.', m(r'\frac{\pi}{4},\ \frac{5\pi}{4}')),
     ('tan x = −1 in quadrants II and IV.', m(r'\frac{3\pi}{4},\ \frac{7\pi}{4}')),
     ('All four.', m(r'\frac{\pi}{4},\ \frac{3\pi}{4},\ \frac{5\pi}{4},\ \frac{7\pi}{4}'))],
    'four answers: ' + m(r'\frac{\pi}{4},\ \frac{3\pi}{4},\ \frac{5\pi}{4},\ \frac{7\pi}{4}'),
    [(m(r'\tan x=\pm\sqrt3'), 'A square root gives plus and minus.'),
     (m(r'\tan x=\sqrt3') + ': ' + m(r'\frac{\pi}{3},\ \frac{4\pi}{3}') + '. ' + m(r'\tan x=-\sqrt3') + ': ' + m(r'\frac{2\pi}{3},\ \frac{5\pi}{3}'), 'π/3 and 4π/3 forgot the minus. π/3 only forgot the minus and quadrant III. π/6 and friends solve tan x = ±1/√3. π/3 and 2π/3 stopped at π.')],
    K_TEQ, E_TEQ)

for t in [0.3, 1.1, 2.0, 4.4]:
    ok((sin(t) + cos(t)) ** 2 + (sin(t) - cos(t)) ** 2, 2)
    ok((sin(t) + cos(t)) ** 2 - (sin(t) - cos(t)) ** 2, 2 * sin(2 * t))
for t in [0.3, 1.1]:
    for wrong in [1, 2 + 2 * sin(2 * t), 2 * sin(2 * t), 0]: assert abs(wrong - 2) > 0.05
add(P3, False, 'Identity: add the two squares',
    'Simplify ' + m(r'(\sin x+\cos x)^2+(\sin x-\cos x)^2') + '.',
    ['2', '1', m(r'2+2\sin2x'), m(r'2\sin2x'), '0'],
    '',
    'Two packages, each unpacks into three pieces. The middle pieces are opposites, like +5 and −5, so they cancel.',
    dict(type='graph', x=[0, 6.3], y=[-2.5, 2.5], gx=0.785398, gy=0.5, fns=[dict(f='(sin(x)+cos(x))**2-(sin(x)-cos(x))**2', c='--force', w=5, o=0.45), dict(f='2*sin(2*x)', c='--ke', dash='6 4')], trace=dict(v=1, l='angle x', s=0.01),
         read="'x = '+nf(x,2)+': difference of squares = '+nf(v[0],4)+', 2 sin 2x = '+nf(v[1],4)",
         tip='The thick curve and the dashed curve are the same curve at every x.'),
    'Simplify ' + m(r'(\sin x+\cos x)^2-(\sin x-\cos x)^2') + '.',
    [('First square.', m(r'1+2\sin x\cos x')),
     ('Second square.', m(r'1-2\sin x\cos x')),
     ('Subtract: the 1s cancel, the middles add.', m(r'4\sin x\cos x')),
     ('2 sin x cos x = sin 2x.', m(r'2\sin2x'))],
    m(r'2\sin2x'),
    [(m(r'(1+\sin2x)+(1-\sin2x)'), 'Each square is 1 ± sin 2x.'),
     ('The sin 2x parts cancel: ' + m('=2'), '1 counted the 1 only once. 2 + 2 sin 2x added the middles instead of canceling. 2 sin 2x is the answer for the DIFFERENCE. 0 canceled everything.')],
    K_ID, E_ID)

ok(abs(3 - (-2)), 5); ok(abs(-2), 2); ok(abs(1), 1)
ok(abs(2 - (-1)), 3)
add(P3, False, 'Circle tangent to a line',
    'A circle has center ' + m('(1,\\ -2)') + ' and is tangent to the line ' + m('y=3') + '. What is its equation?',
    [m('(x-1)^2+(y+2)^2=25'), m('(x-1)^2+(y+2)^2=5'), m('(x+1)^2+(y-2)^2=25'), m('(x-1)^2+(y+2)^2=4'), m('(x-1)^2+(y+2)^2=1')],
    '',
    'A balloon tied so it just touches a ceiling. The radius is the straight-up distance from the center to the ceiling.',
    dict(type='graph', x=[-7, 3], y=[-2, 6], gx=1, gy=1, fns=[dict(f='2+sqrt(9-(x+3)**2)', c='--force'), dict(f='2-sqrt(9-(x+3)**2)', c='--force')], hl=[dict(y='-1', l='line y = −1', c='--ke')], pts=[dict(x=-3, y=2, l='center (−3, 2)', c='--neg'), dict(x=-3, y=-1, l='touch', c='--ke')],
         read="'From the center (−3, 2) straight down to y = −1 is 3. Radius 3, so r² = 9.'",
         tip='The circle just touches the line at one point, straight below the center.'),
    'Center ' + m('(-3,\\ 2)') + ', tangent to ' + m('y=-1') + '. Equation?',
    [('Distance from the center to the line: compare y-values.', m('|2-(-1)|=3')),
     ('That is the radius.', m('r=3') + ', ' + m('r^2=9')),
     ('Center in, signs flip.', m('(x+3)^2+(y-2)^2')),
     ('Equation', m('(x+3)^2+(y-2)^2=9'))],
    m('(x+3)^2+(y-2)^2=9'),
    [('Radius = distance from y = −2 up to y = 3: ' + m('|3-(-2)|=5') + '.', 'For a horizontal line, only the y-values matter.'),
     (m('(x-1)^2+(y+2)^2=25'), '5 forgot to square. Flipped signs use center (−1, 2). 4 is the distance to the x-axis squared. 1 is the distance to the y-axis squared.')],
    K_CIR, E_CIR)

f36 = lambda x: x * (3 - x) ** 3; assert f36(1000) < -1e10 and f36(-1000) < -1e10
w36 = lambda x: x * x * (1 - x); assert w36(1000) < 0 and w36(-1000) > 0
add(P3, False, 'End behavior from factored form',
    'Which describes the end behavior of ' + m('f(x)=x(3-x)^3') + '?',
    ['As ' + m(r'x\to\pm\infty') + ', ' + m(r'f(x)\to-\infty'),
     'As ' + m(r'x\to\pm\infty') + ', ' + m(r'f(x)\to\infty'),
     'As ' + m(r'x\to\infty') + ', ' + m(r'f(x)\to-\infty') + '; as ' + m(r'x\to-\infty') + ', ' + m(r'f(x)\to\infty'),
     'As ' + m(r'x\to\infty') + ', ' + m(r'f(x)\to\infty') + '; as ' + m(r'x\to-\infty') + ', ' + m(r'f(x)\to-\infty'),
     'As ' + m(r'x\to\pm\infty') + ', ' + m(r'f(x)\to0')],
    '',
    'You do not need to multiply everything out. Just multiply the biggest piece of each factor to find the leading term.',
    dict(type='graph', x=[-2, 2.5], y=[-8, 4], gx=0.5, gy=2, fns=[dict(f='x*x*(1-x)', c='--force')], trace=dict(v=1.5, l='move x', s=0.01),
         read="'x = '+nf(x,2)+': f(x) = '+nf(v[0],2)",
         tip='Slide x far right: the curve dives. Far left: it climbs.'),
    'End behavior of ' + m('g(x)=x^2(1-x)') + '?',
    [('Biggest piece of each factor.', m('x^2') + ' and ' + m('-x')),
     ('Multiply them: the leading term.', m('-x^3')),
     ('Odd power, negative number.', ''),
     ('Right end down, left end up.', m(r'x\to\infty:\ g\to-\infty') + ', ' + m(r'x\to-\infty:\ g\to\infty'))],
    'right end down, left end up',
    [('Leading term: ' + m('x\\cdot(-x)^3=-x^4'), '(3 − x)³ has biggest piece (−x)³ = −x³.'),
     ('Even power, negative: both ends go DOWN.', 'Both up ignored the minus inside (3 − x). Opposite ends are for odd powers. 0 is wrong: polynomials never level off.')],
    K_END, E_END)

assert len(QS) == 36
assert [q['part'] for q in QS] == [1] * 12 + [2] * 12 + [3] * 12
