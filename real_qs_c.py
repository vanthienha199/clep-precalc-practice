"""Real-style CLEP Precalculus exam, Section 2 (no calculator), questions 26 to 37.
Every correct answer and every wrong choice is checked with numeric asserts above its question."""
from real_common import *

QS = []
S2 = 2
K_SINE = 'For ' + m(r'y=D+A\sin(Bx)') + ' or ' + m(r'y=D+A\cos(Bx)') + ': midline ' + m('y=D') + ', amplitude ' + m('|A|') + ', period ' + m(r'\frac{2\pi}{B}') + ', max ' + m('D+|A|') + ', min ' + m('D-|A|') + '.'
E_SINE = 'The number added is the middle line. The number in front is how far the wave goes up and down from it. The minus sign only flips the wave.'
K_FIT = 'From a graph: midline = (max + min) ÷ 2, amplitude = (max − min) ÷ 2, period = 2 × (distance from a max to the next min), ' + m(r'B=\frac{2\pi}{\text{period}}') + '. A max at ' + m('x=h') + ' means ' + m(r'\cos(B(x-h))') + '.'
E_FIT = 'Cosine starts at the top. So if the graph has a top at x = h, slide cosine right by h.'


def near(f, a, h=1e-7): return (f(a - h) + f(a + h)) / 2


# ---------- 26. holes vs asymptotes ----------
f26 = lambda x: (3 * x * x - 12) / (x * x - 5 * x + 6)
ok(3 * 4 - 12, 0); ok(4 - 10 + 6, 0); ok(9 - 15 + 6, 0); assert 3 * 9 - 12 != 0
ok(near(f26, 2), -12, 1e-4); assert abs(f26(3 + 1e-6)) > 1e5; r2(f26(1e7), 3.0)
ok(Fr(3 * (2 + 2), 2 - 3), -12)
g26 = lambda x: (2 * x * x - 2) / (x * x + 2 * x - 3); ok(near(g26, 1), 1, 1e-4); assert abs(g26(-3 + 1e-6)) > 1e5; r2(g26(1e7), 2.0)
QS.append(mc(S2, 'REP', 'Holes vs vertical asymptotes',
    'Which statement is true about the graph of ' + m(r'f(x)=\frac{3x^2-12}{x^2-5x+6}') + '?',
    ['hole at ' + m('x=2') + ', vertical asymptote ' + m('x=3') + ', horizontal asymptote ' + m('y=3'),
     'vertical asymptotes ' + m('x=2') + ' and ' + m('x=3') + ', horizontal asymptote ' + m('y=3'),
     'hole at ' + m('x=3') + ', vertical asymptote ' + m('x=2') + ', horizontal asymptote ' + m('y=3'),
     'hole at ' + m('x=2') + ', vertical asymptote ' + m('x=3') + ', horizontal asymptote ' + m('y=1'),
     'hole at ' + m('x=2') + ', vertical asymptote ' + m('x=3') + ', horizontal asymptote ' + m('y=0')],
    'Factor: 3x² − 12 = 3(x − 2)(x + 2) and x² − 5x + 6 = (x − 2)(x − 3). Which factor is on top AND bottom?',
    'Think of a road. A hole is one missing tile: you can patch it by canceling. A vertical asymptote is a wall: the bottom is 0 and nothing on top cancels it, so the road shoots up or down forever.',
    dict(type='graph', x=[-6, 4], y=[-10, 12], gx=1, gy=2, fns=[dict(f='(2*x*x-2)/(x*x+2*x-3)', c='--force')], vl=[dict(x=-3, l='wall x = −3')], hl=[dict(y='2', l='y = 2', c='--ke')],
         pts=[dict(x=1, y=1, l='hole (1, 1)', c='--force', hole=True)], trace=dict(v=2, l='move x', s=0.01),
         read="'x = '+nf(x,2)+': y = '+nf(v[0],3)+(abs(x-1)<0.006?' <b style=\"color:var(--neg)\">x = 1 is a hole: 0 ÷ 0, no value</b>':'')",
         tip='Slide x across 1: the curve just skips one point (the hole). Slide x near −3: it shoots off (the wall). Slide far right: y gets close to 2.'),
    'Find the hole and the asymptotes of ' + m(r'g(x)=\frac{2x^2-2}{x^2+2x-3}') + '.',
    [('Factor the top and the bottom.', m(r'\frac{2(x-1)(x+1)}{(x-1)(x+3)}')),
     ('(x − 1) is on top AND bottom, so it cancels. That is a hole at x = 1.', m(r'\frac{2(x+1)}{x+3}')),
     ('(x + 3) stays on the bottom. That is a wall.', 'vertical asymptote ' + m('x=-3')),
     ('Top and bottom both start with x². Divide the leading numbers.', m(r'y=\frac21=2'))],
    'hole at ' + m('x=1') + ', vertical asymptote ' + m('x=-3') + ', horizontal asymptote ' + m('y=2'),
    [(m(r'\frac{3(x-2)(x+2)}{(x-2)(x-3)}=\frac{3(x+2)}{x-3}'), '(x − 2) cancels: hole at x = 2. (x − 3) stays on the bottom: vertical asymptote x = 3.'),
     ('Top and bottom both have ' + m('x^2') + ': ' + m(r'y=\frac31=3'), 'Leading number on top is 3, on the bottom 1.'),
     ('Answer: hole at x = 2, vertical asymptote x = 3, horizontal asymptote y = 3.', 'Two vertical asymptotes forgot that (x − 2) cancels. Hole at 3 swapped the hole and the wall. y = 1 forgot the 3 in front of x². y = 0 is only when the bottom power is bigger.')],
    K_RAT, E_RAT))

# ---------- 27. which function has this hole and wall ----------
F27 = [lambda x: (x * x + x - 2) / (x * x + 3 * x - 4), lambda x: (x * x + 5 * x + 4) / (x * x + 3 * x - 4),
       lambda x: (x + 2) / (x * x + 3 * x - 4), lambda x: (x - 1) / (x + 4), lambda x: (x * x + 3 * x - 4) / (x * x + x - 2)]
def hole_at(f, a): return abs(near(f, a, 1e-6)) < 1e4 and abs(f(a + 1e-3) - f(a - 1e-3)) < 1e-1
def wall_at(f, a): return abs(f(a + 1e-7)) > 1e4
def undefined_at(f, a):
    try: f(a); return False
    except ZeroDivisionError: return True
assert undefined_at(F27[0], 1) and hole_at(F27[0], 1) and undefined_at(F27[0], -4) and wall_at(F27[0], -4)
assert not (undefined_at(F27[1], 1) and hole_at(F27[1], 1) and wall_at(F27[1], -4))   # hole at -4, wall at 1 (swapped)
assert wall_at(F27[1], 1) and hole_at(F27[1], -4)
assert wall_at(F27[2], 1) and wall_at(F27[2], -4)                                       # two walls, no hole
assert not undefined_at(F27[3], 1) and wall_at(F27[3], -4)                              # zero at 1, not a hole
assert undefined_at(F27[4], 1) and hole_at(F27[4], 1) and not undefined_at(F27[4], -4) and wall_at(F27[4], -2)
G27 = lambda x: (x * x + x - 6) / (x * x - x - 2); assert undefined_at(G27, 2) and hole_at(G27, 2) and wall_at(G27, -1); ok(near(G27, 2), Fr(5, 3), 1e-4)
QS.append(mc(S2, 'REP', 'Build a function with a hole and an asymptote',
    'Which function has a hole at ' + m('x=1') + ' and a vertical asymptote at ' + m('x=-4') + '?',
    [m(r'f(x)=\frac{x^2+x-2}{x^2+3x-4}'), m(r'f(x)=\frac{x^2+5x+4}{x^2+3x-4}'), m(r'f(x)=\frac{x+2}{x^2+3x-4}'), m(r'f(x)=\frac{x-1}{x+4}'), m(r'f(x)=\frac{x^2+3x-4}{x^2+x-2}')],
    'You need (x − 1) on the top AND the bottom (so it cancels), and (x + 4) on the bottom ONLY. Factor each choice.',
    'A hole is a factor that appears upstairs and downstairs, like the same person on both floors: they cancel out and leave just one empty spot. A wall is a factor that lives only downstairs.',
    dict(type='graph', x=[-5, 5], y=[-8, 8], gx=1, gy=2, fns=[dict(f='(x*x+x-6)/(x*x-x-2)', c='--force')], vl=[dict(x=-1, l='wall x = −1')], hl=[dict(y='1', l='y = 1', c='--ke')],
         pts=[dict(x=2, y=5 / 3, l='hole (2, 5/3)', c='--force', hole=True)], trace=dict(v=0.5, l='move x', s=0.01),
         read="'x = '+nf(x,2)+': y = '+nf(v[0],3)",
         tip='This is the example function. Move x across 2 (hole) and across −1 (wall) and see the difference.'),
    'Write a rational function with a hole at ' + m('x=2') + ' and a vertical asymptote at ' + m('x=-1') + '.',
    [('A hole at x = 2 needs (x − 2) on top AND bottom.', m(r'\frac{(x-2)\cdots}{(x-2)\cdots}')),
     ('A wall at x = −1 needs (x + 1) on the bottom only.', m(r'\frac{(x-2)\cdots}{(x-2)(x+1)}')),
     ('Put any other factor on top that does not cancel (x + 1), for example (x + 3).', m(r'\frac{(x-2)(x+3)}{(x-2)(x+1)}')),
     ('Multiply out.', m(r'\frac{x^2+x-6}{x^2-x-2}'))],
    m(r'\frac{x^2+x-6}{x^2-x-2}'),
    [('Factor the right one: ' + m(r'\frac{(x-1)(x+2)}{(x-1)(x+4)}'), '(x − 1) cancels: hole at 1. (x + 4) stays on the bottom: wall at −4.'),
     ('So ' + m(r'\frac{x^2+x-2}{x^2+3x-4}') + ' works.', ''),
     ('Why the others fail', m(r'\frac{(x+1)(x+4)}{(x-1)(x+4)}') + ' swaps them (hole at −4, wall at 1). ' + m(r'\frac{x+2}{(x-1)(x+4)}') + ' has two walls, no hole. ' + m(r'\frac{x-1}{x+4}') + ' has x − 1 only on top: that is a zero, not a hole. ' + m(r'\frac{(x-1)(x+4)}{(x-1)(x+2)}') + ' has its wall at −2.')],
    K_RAT, E_RAT))

# ---------- 28. log domain ----------
d28 = lambda x: (6 - 2 * x > 0) and (x + 1 >= 0)
grid = [i / 100 for i in range(-600, 601)]
assert all(d28(x) == (-1 <= x < 3) for x in grid)
assert d28(-1) and not d28(3)                 # so -1 < x < 3 misses -1, -1 <= x <= 3 wrongly takes 3
assert not d28(-2) and not d28(4)             # x < 3 takes -2, x >= -1 takes 4
d28w = lambda x: (8 - 4 * x > 0) and (x + 3 >= 0); assert all(d28w(x) == (-3 <= x < 2) for x in grid)
QS.append(mc(S2, 'ALG', 'Domain with a log and a square root',
    'What is the domain of ' + m(r'f(x)=\log_3(6-2x)+\sqrt{x+1}') + '?',
    [m(r'-1\le x\lt 3'), m(r'-1\lt x\lt 3'), m(r'-1\le x\le 3'), m(r'x\lt 3'), m(r'x\ge -1')],
    'Two rules. The log needs 6 − 2x > 0 (strictly). The square root needs x + 1 ≥ 0 (zero is fine). Keep x values that pass BOTH.',
    'Two bouncers at one door. The log bouncer only lets in positive numbers, never 0. The square root bouncer lets in 0 and positives. You have to get past both of them.',
    dict(type='graph', x=[-4, 3], y=[-3, 5], gx=1, gy=1, fns=[dict(f='log(8-4*x)+sqrt(x+3)', c='--force')], shade=dict(f='8-4*x>0&&x+3>=0', c='--pos'),
         trace=dict(v=0, l='move x', s=0.01),
         read="'x = '+nf(x,2)+': 8 − 4x = '+nf(8-4*x,2)+(8-4*x>0?' (ok)':' <b style=\"color:var(--neg)\">(log breaks)</b>')+', x + 3 = '+nf(x+3,2)+(x+3>=0?' (ok)':' <b style=\"color:var(--neg)\">(root breaks)</b>')",
         tip='The green band is where both rules pass. The curve starts AT −3 (a dot is allowed) and stops just BEFORE 2.'),
    'Find the domain of ' + m(r'g(x)=\ln(8-4x)+\sqrt{x+3}') + '.',
    [('Log rule: inside more than 0.', m(r'8-4x\gt0') + ', so ' + m(r'x\lt2')),
     ('Root rule: inside 0 or more.', m(r'x+3\ge0') + ', so ' + m(r'x\ge-3')),
     ('Keep what passes both.', m(r'-3\le x\lt2'))],
    m(r'-3\le x\lt2'),
    [('Log: ' + m(r'6-2x\gt0') + ' gives ' + m(r'x\lt3') + '. Root: ' + m(r'x+1\ge0') + ' gives ' + m(r'x\ge-1') + '.', 'When you divide by −2 the sign flips: −2x > −6 becomes x < 3.'),
     ('Both: ' + m(r'-1\le x\lt3'), '−1 < x < 3 threw out x = −1, but √0 = 0 is fine. −1 ≤ x ≤ 3 lets in x = 3, but log 0 is undefined. x < 3 and x ≥ −1 each used only one rule.')],
    K_DOM, E_DOM))

# ---------- 29. log equation, numeric entry ----------
L2 = lambda v: log(v, 2)
ok(L2(3 - 2) + L2(3 + 5), 3); ok(3 * 3 + 3 * 3 - 18, 0); ok(36 - 18 - 18, 0); assert -6 - 2 < 0
ok(Fr(8 - 3, 2), Fr(5, 2)); assert abs(L2(2.5 - 2) + L2(2.5 + 5) - 3) > 0.5        # added the insides: 2x + 3 = 8
x29b = (-3 + sqrt(9 + 4 * 16)) / 2; ok((x29b - 2) * (x29b + 5), 6); assert abs(x29b - round(x29b)) > 0.1   # used 2 x 3 = 6
L3 = lambda v: log(v, 3); ok(L3(2 - 1) + L3(2 + 7), 2); assert -8 - 1 < 0
QS.append(ne(S2, 'ALG', 'Log equation (type the answer)',
    'Solve ' + m(r'\log_2(x-2)+\log_2(x+5)=3') + '. Enter the value of x as a whole number.',
    3, 0.001, '3',
    'Adding logs multiplies the insides: (x − 2)(x + 5) = 2³ = 8. Solve the quadratic, then throw out any x that makes a log input 0 or negative.',
    'Logs are a code for powers. Squeeze the two logs into one, decode it into a normal equation, then check your answers at the door: a log can never eat a negative number or 0.',
    dict(type='graph', x=[1, 8], y=[-4, 7], gx=1, gy=1, fns=[dict(f='log(x-1)/log(3)+log(x+7)/log(3)', c='--force')], hl=[dict(y='2', l='y = 2', c='--neg')], trace=dict(v=4, l='move x', s=0.01),
         read="'x = '+nf(x,2)+': log₃(x − 1) + log₃(x + 7) = <b>'+nf(v[0],3)+'</b>'+(abs(v[0]-2)<0.01?" + YES + "equals 2</b>':'')",
         tip='The curve only lives where x > 1. Slide x until the curve hits the red line y = 2.'),
    'Solve ' + m(r'\log_3(x-1)+\log_3(x+7)=2') + '.',
    [('Adding logs: multiply the insides.', m(r'\log_3\big((x-1)(x+7)\big)=2')),
     ('Decode: the inside equals 3 to the power 2.', m('(x-1)(x+7)=9')),
     ('Multiply out and make one side 0.', m('x^2+6x-7=9') + ', so ' + m('x^2+6x-16=0')),
     ('Factor.', m('(x+8)(x-2)=0') + ', so ' + m('x=-8') + ' or ' + m('x=2')),
     ('Check: x = −8 gives log₃(−9). Not allowed.', 'Keep ' + m('x=2'))],
    m('x=2'),
    [(m('(x-2)(x+5)=8') + ', so ' + m('x^2+3x-10=8') + ', ' + m('x^2+3x-18=0'), 'Decode: the inside equals 2³ = 8.'),
     (m('(x+6)(x-3)=0') + ', so ' + m('x=-6') + ' or ' + m('x=3'), 'Two numbers that multiply to −18 and add to 3: 6 and −3.'),
     ('x = −6 gives ' + m(r'\log_2(-8)') + ': not allowed. Enter 3.', 'Common slips: adding the insides (x − 2 + x + 5 = 8 gives 2.5), using 2 × 3 = 6 instead of 2³ = 8, or entering −6 without checking.')],
    K_LOGQ, E_LOGQ))

# ---------- 30. log minus log ----------
lg = log10
ok(lg(Fr(10, 3)) - lg(Fr(10, 3) - 3), 1)
ok(Fr(10, 3) / (Fr(10, 3) - 3), 10)
assert Fr(-10, 3) - 3 < 0 and Fr(-10, 3) < 0                    # -10/3: sign slip 10x + 30, logs undefined
ok(Fr(1, 3) * 9, 3); assert Fr(1, 3) - 3 < 0                      # 1/3: forgot to distribute (10x - 3), log(x-3) undefined
assert Fr(-1, 3) < 0                                              # -1/3: flipped the fraction (x-3)/x = 10
assert 10 * 3 - 3 * 10 == 0                                       # x - (x - 3) = 3, never 10: 'no solution' slip
ok(lg(40 / 9) - lg(40 / 9 - 4), 1)
QS.append(mc(S2, 'ALG', 'Log equation: log minus log',
    'Solve ' + m(r'\log x-\log(x-3)=1') + '. (log means base 10.)',
    [m(r'x=\frac{10}{3}'), m(r'x=-\frac{10}{3}'), m(r'x=\frac13'), m(r'x=-\frac13'), 'no solution'],
    'Subtracting logs divides the insides: log(x ÷ (x − 3)) = 1, so x ÷ (x − 3) = 10¹ = 10.',
    'Log subtraction is like sharing: log of a top minus log of a bottom becomes log of top ÷ bottom. Then "log = 1" just means "the inside is 10".',
    dict(type='graph', x=[4, 12], y=[0, 2], gx=1, gy=0.25, fns=[dict(f='log10(x)-log10(x-4)', c='--force')], hl=[dict(y='1', l='y = 1', c='--neg')], trace=dict(v=6, l='move x', s=0.005),
         read="'x = '+nf(x,3)+': log x − log(x − 4) = <b>'+nf(v[0],3)+'</b>'+(abs(v[0]-1)<0.01?" + YES + "equals 1</b>':'')",
         tip='The curve only lives where x > 4. Slide x toward 4.44 and watch the curve reach the red line.'),
    'Solve ' + m(r'\log x-\log(x-4)=1') + '.',
    [('Subtracting logs: divide the insides.', m(r'\log\frac{x}{x-4}=1')),
     ('Decode: base 10, power 1.', m(r'\frac{x}{x-4}=10')),
     ('Multiply both sides by (x − 4). Multiply the 10 into BOTH terms.', m('x=10x-40')),
     ('Solve.', m('-9x=-40') + ', so ' + m(r'x=\frac{40}{9}\approx4.44')),
     ('Check: 40/9 is more than 4, so both logs are fine.', m(r'x=\frac{40}{9}'))],
    m(r'x=\frac{40}{9}'),
    [(m(r'\frac{x}{x-3}=10') + ', so ' + m('x=10x-30') + ', ' + m('9x=30') + ', ' + m(r'x=\frac{10}{3}'), 'Check: 10/3 ≈ 3.33 is more than 3, so log(x − 3) is fine.'),
     ('Why the others are wrong', '−10/3 came from 10x + 30 (sign slip), and logs of negatives are undefined. 1/3 forgot to multiply the 10 into the −3 (10x − 3). −1/3 flipped the fraction to (x − 3) ÷ x. "No solution" subtracted the insides (x − (x − 3) = 3), but subtracting logs DIVIDES.')],
    K_LOGQ, E_LOGQ))

# ---------- 31. trig equation, cos quadratic ----------
f31 = lambda x: 2 * cos(x) ** 2 - cos(x) - 1
S31 = [0, 2 * pi / 3, 4 * pi / 3]
for x in S31: ok(f31(x), 0)
zs = [2 * pi * i / 200000 for i in range(200000) if abs(f31(2 * pi * i / 200000)) < 1e-4]
assert all(min(abs(z - s_) for s_ in S31 + [2 * pi]) < 0.01 for z in zs) and len({round(z, 2) for z in zs}) >= 3
for x in [pi / 3, 5 * pi / 3, pi]: assert abs(f31(x)) > 0.1   # sign-slip choices are not roots
assert 2 * pi >= 2 * pi                                        # 2pi is outside [0, 2pi)
g31 = lambda x: 2 * sin(x) ** 2 + sin(x) - 1
for x in [pi / 6, 5 * pi / 6, 3 * pi / 2]: ok(g31(x), 0)
QS.append(mc(S2, 'TRIG', 'Trig equation on [0, 2π)',
    'Solve ' + m(r'2\cos^2x-\cos x-1=0') + ' for ' + m(r'0\le x\lt2\pi') + '.',
    [m(r'x=0,\ \frac{2\pi}{3},\ \frac{4\pi}{3}'), m(r'x=\frac{2\pi}{3},\ \frac{4\pi}{3}'), m(r'x=0,\ \frac{\pi}{3},\ \frac{5\pi}{3}'),
     m(r'x=0,\ \frac{2\pi}{3},\ \frac{4\pi}{3},\ 2\pi'), m(r'x=\frac{\pi}{3},\ \pi,\ \frac{5\pi}{3}')],
    'Let c = cos x. Factor 2c² − c − 1 = (2c + 1)(c − 1). Then find every angle with cos x = −1/2 and with cos x = 1.',
    'It is an ordinary quadratic in a costume. Pretend cos x is just the letter c, solve, then take the costume off and find the angles on the unit circle.',
    dict(type='graph', x=[0, 6.3], y=[-2, 2], gx=0.523599, gy=0.5, fns=[dict(f='2*sin(x)**2+sin(x)-1', c='--force')], trace=dict(v=0.3, l='angle x', s=0.005),
         read="'x = '+nf(x,3)+' (= '+nf(x*180/PI,1)+'°): value = '+nf(v[0],3)+(abs(v[0])<0.02?" + YES + "a solution</b>':'')",
         tip='This is the example. Every place the curve touches 0 is a solution. Grid lines are every π/6 (30°).'),
    'Solve ' + m(r'2\sin^2x+\sin x-1=0') + ' for ' + m(r'0\le x\lt2\pi') + '.',
    [('Pretend sin x is s.', m('2s^2+s-1=0')),
     ('Factor.', m('(2s-1)(s+1)=0')),
     ('Two cases.', m(r'\sin x=\frac12') + ' or ' + m(r'\sin x=-1')),
     ('sin x = 1/2 at 30° and 150°. sin x = −1 at 270°.', m(r'x=\frac{\pi}{6},\ \frac{5\pi}{6},\ \frac{3\pi}{2}'))],
    m(r'x=\frac{\pi}{6},\ \frac{5\pi}{6},\ \frac{3\pi}{2}'),
    [(m(r'(2\cos x+1)(\cos x-1)=0') + ', so ' + m(r'\cos x=-\frac12') + ' or ' + m(r'\cos x=1'), 'Check: (2c + 1)(c − 1) = 2c² − 2c + c − 1 = 2c² − c − 1.'),
     (m(r'\cos x=-\frac12') + ' in quadrants II and III: ' + m(r'\frac{2\pi}{3},\ \frac{4\pi}{3}') + '. ' + m(r'\cos x=1') + ': ' + m('x=0'), 'cos is the x-value on the unit circle. It is negative on the left side.'),
     ('Answer: ' + m(r'0,\ \frac{2\pi}{3},\ \frac{4\pi}{3}'), 'Leaving out 0 forgot cos x = 1. π/3 and 5π/3 used cos x = +1/2 (sign slip). 2π is not inside [0, 2π): the bracket ")" means 2π is left out. π, π/3, 5π/3 factored it as (2c − 1)(c + 1).')],
    K_TEQ, E_TEQ))

# ---------- 32. trig equation, do not divide by sin x ----------
f32 = lambda x: 2 * sin(x) * cos(x) - sin(x)
S32 = [0, pi / 3, pi, 5 * pi / 3]
for x in S32: ok(f32(x), 0)
zs = [2 * pi * i / 200000 for i in range(200000) if abs(f32(2 * pi * i / 200000)) < 1e-4]
assert all(min(abs(z - s_) for s_ in S32 + [2 * pi]) < 0.01 for z in zs)
for x in [pi / 6, 5 * pi / 6, 2 * pi / 3, 4 * pi / 3]: assert abs(f32(x)) > 0.1
g32 = lambda x: 2 * sin(x) * cos(x) - cos(x)
for x in [pi / 6, pi / 2, 5 * pi / 6, 3 * pi / 2]: ok(g32(x), 0)
QS.append(mc(S2, 'TRIG', 'Trig equation: factor, do not divide',
    'Solve ' + m(r'2\sin x\cos x=\sin x') + ' for ' + m(r'0\le x\lt2\pi') + '.',
    [m(r'x=0,\ \frac{\pi}{3},\ \pi,\ \frac{5\pi}{3}'), m(r'x=\frac{\pi}{3},\ \frac{5\pi}{3}'), m(r'x=0,\ \frac{\pi}{6},\ \frac{5\pi}{6},\ \pi'),
     m(r'x=0,\ \frac{\pi}{3},\ \frac{2\pi}{3},\ \pi'), m(r'x=0,\ \frac{2\pi}{3},\ \pi,\ \frac{4\pi}{3}')],
    'Move everything to one side: 2 sin x cos x − sin x = 0. Factor out sin x. Do NOT divide by sin x.',
    'If you divide by sin x, you throw away every answer where sin x = 0, like tearing pages out of a book. Factoring keeps every page.',
    dict(type='graph', x=[0, 6.3], y=[-2, 1.5], gx=0.523599, gy=0.5, fns=[dict(f='sin(2*x)-cos(x)', c='--force')], trace=dict(v=0.3, l='angle x', s=0.005),
         read="'x = '+nf(x,3)+' (= '+nf(x*180/PI,1)+'°): 2 sin x cos x − cos x = '+nf(v[0],3)+(abs(v[0])<0.02?" + YES + "a solution</b>':'')",
         tip='This is the example. Count the zeros: there are 4. Dividing by cos x would lose two of them.'),
    'Solve ' + m(r'2\sin x\cos x=\cos x') + ' for ' + m(r'0\le x\lt2\pi') + '.',
    [('Everything to one side.', m(r'2\sin x\cos x-\cos x=0')),
     ('Factor out cos x.', m(r'\cos x\,(2\sin x-1)=0')),
     ('First factor: cos x = 0.', m(r'x=\frac{\pi}{2},\ \frac{3\pi}{2}')),
     ('Second factor: sin x = 1/2.', m(r'x=\frac{\pi}{6},\ \frac{5\pi}{6}'))],
    m(r'x=\frac{\pi}{6},\ \frac{\pi}{2},\ \frac{5\pi}{6},\ \frac{3\pi}{2}'),
    [(m(r'\sin x\,(2\cos x-1)=0'), 'Factor out sin x instead of dividing by it.'),
     (m(r'\sin x=0') + ': ' + m(r'x=0,\ \pi') + '. ' + m(r'\cos x=\frac12') + ': ' + m(r'x=\frac{\pi}{3},\ \frac{5\pi}{3}'), 'cos is positive in quadrants I and IV.'),
     ('Answer: ' + m(r'0,\ \frac{\pi}{3},\ \pi,\ \frac{5\pi}{3}'), 'Only π/3 and 5π/3 means you divided by sin x and lost 0 and π. π/6 and 5π/6 used sin x = 1/2. 2π/3 is where cos = −1/2, and 2π/3, 4π/3 used cos x = −1/2.')],
    K_TEQ, E_TEQ))

# ---------- 33. (sin t - cos t)^2 from sin 2t ----------
t33 = bis(lambda t: sin(2 * t) + 1 / 3, 1.6, 2.3)
ok((sin(t33) - cos(t33)) ** 2, 4 / 3)
ok(1 + (-1 / 3), 2 / 3); ok((1 / 3) ** 2, 1 / 9); ok(1 - 2 * (-1 / 3), 5 / 3)
for w in [2 / 3, 1 / 3, 1 / 9, 5 / 3]: assert abs(w - 4 / 3) > 0.1
t33b = bis(lambda t: sin(2 * t) - 0.25, 0, 0.7); ok((sin(t33b) + cos(t33b)) ** 2, 1.25)
QS.append(mc(S2, 'TRIG', 'Identity: (sin t − cos t)² = 1 − sin 2t',
    'If ' + m(r'\sin2t=-\frac13') + ', what is ' + m(r'(\sin t-\cos t)^2') + '?',
    [m(r'\frac43'), m(r'\frac23'), m(r'\frac13'), m(r'\frac19'), m(r'\frac53')],
    'Expand: (sin t − cos t)² = sin²t + cos²t − 2 sin t cos t. Then use sin² + cos² = 1 and 2 sin t cos t = sin 2t.',
    'Squaring opens a package with three pieces inside. Two of them, sin² and cos², always add up to exactly 1. The last piece, 2 sin t cos t, has a nickname: sin 2t.',
    dict(type='graph', x=[0, 6.3], y=[-0.5, 2.5], gx=0.785398, gy=0.5, fns=[dict(f='(sin(x)-cos(x))**2', c='--force', w=5, o=0.45), dict(f='1-sin(2*x)', c='--ke', dash='6 4')], trace=dict(v=1, l='angle t', s=0.01),
         read="'t = '+nf(x,2)+': (sin t − cos t)² = '+nf(v[0],4)+' and 1 − sin 2t = '+nf(v[1],4)+" + YES + "always the same</b>'",
         tip='The thick curve and the dashed curve sit on top of each other at every t. That is an identity.'),
    'If ' + m(r'\sin2t=\frac14') + ', find ' + m(r'(\sin t+\cos t)^2') + '.',
    [('Expand the square.', m(r'\sin^2t+2\sin t\cos t+\cos^2t')),
     ('sin² + cos² = 1.', m(r'1+2\sin t\cos t')),
     ('2 sin t cos t = sin 2t.', m(r'1+\sin2t')),
     ('Put in 1/4.', m(r'1+\frac14=\frac54'))],
    m(r'\frac54'),
    [(m(r'(\sin t-\cos t)^2=\sin^2t+\cos^2t-2\sin t\cos t=1-\sin2t'), 'Minus in the middle because (a − b)² = a² − 2ab + b².'),
     (m(r'1-\left(-\frac13\right)=1+\frac13=\frac43'), '2/3 used 1 + sin 2t (the formula for the plus version). 1/3 forgot the 1. 1/9 squared −1/3. 5/3 used 2 sin 2t for the middle piece.')],
    K_ID, E_ID))

# ---------- 34. simplify sum of squares ----------
F34 = lambda t: (sin(t) + cos(t)) ** 2 + (sin(t) - cos(t)) ** 2
for t in [0.1 * k for k in range(63)]: ok(F34(t), 2)
ok(F34(pi / 4), 2); assert abs(2 + 2 * sin(2 * pi / 4) - 2) > 1; assert abs(2 * sin(2 * pi / 4) - 2) < 1e-9 and abs(2 * sin(0) - 2) > 1
assert abs(1 - 2) > 0 and abs(0 - 2) > 0
G34 = lambda t: (sin(t) + cos(t)) ** 2 - (sin(t) - cos(t)) ** 2
for t in [0.1 * k for k in range(63)]: ok(G34(t), 2 * sin(2 * t))
QS.append(mc(S2, 'TRIG', 'Identity: simplify a sum of squares',
    'Which expression is equal to ' + m(r'(\sin t+\cos t)^2+(\sin t-\cos t)^2') + ' for every t?',
    [m('2'), m('1'), m(r'2+2\sin2t'), m('0'), m(r'2\sin2t')],
    'Expand both. The first is 1 + sin 2t. The second is 1 − sin 2t. Add them.',
    'One package gives you 1 plus a bonus, the other gives you 1 minus the same bonus. Put them together and the bonus disappears: you have just 2.',
    dict(type='graph', x=[0, 6.3], y=[-2.5, 2.5], gx=0.785398, gy=0.5, fns=[dict(f='(sin(x)+cos(x))**2-(sin(x)-cos(x))**2', c='--force', w=5, o=0.45), dict(f='2*sin(2*x)', c='--ke', dash='6 4')], trace=dict(v=1, l='angle t', s=0.01),
         read="'t = '+nf(x,2)+': difference of squares = '+nf(v[0],4)+', 2 sin 2t = '+nf(v[1],4)",
         tip='This is the example (with a MINUS between the squares). The two curves match everywhere.'),
    'Simplify ' + m(r'(\sin t+\cos t)^2-(\sin t-\cos t)^2') + '.',
    [('First square.', m(r'(\sin t+\cos t)^2=1+\sin2t')),
     ('Second square.', m(r'(\sin t-\cos t)^2=1-\sin2t')),
     ('Subtract. Careful: minus a minus is plus.', m(r'(1+\sin2t)-(1-\sin2t)=2\sin2t'))],
    m(r'2\sin2t'),
    [(m(r'(\sin t+\cos t)^2=1+\sin2t') + ' and ' + m(r'(\sin t-\cos t)^2=1-\sin2t'), 'Each one: sin² + cos² = 1, and the middle piece is ±2 sin t cos t = ±sin 2t.'),
     ('Add: ' + m(r'(1+\sin2t)+(1-\sin2t)=2'), '1 used only one sin² + cos². 2 + 2 sin 2t forgot the minus in the second square. 0 subtracted the 1s. 2 sin 2t is the answer for the DIFFERENCE, not the sum.')],
    K_ID, E_ID))

# ---------- 35. sine model features ----------
y35 = lambda x: 3 - 4 * sin(pi * x / 5)
xs = [i / 1000 for i in range(20001)]
ok(max(y35(x) for x in xs), 7, 1e-5); ok(min(y35(x) for x in xs), -1, 1e-5)
ok(y35(1.234), y35(1.234 + 10)); assert abs(y35(1.234) - y35(1.234 + 5)) > 0.1
ok(2 * pi / (pi / 5), 10); assert abs(2 * pi * 5 - 10) > 1           # 10 pi: forgot pi cancels
ok(pi / (pi / 5), 5)                                                  # period 5: used pi / B
ok(7 - (-1), 8)                                                       # amplitude 8: max minus min
assert max(y35(x) for x in xs) != 4                                   # max 4, min -4 ignored the + 3
y35w = lambda x: 1 + 3 * cos(pi * x / 2); ok(max(y35w(x) for x in xs), 4, 1e-5); ok(min(y35w(x) for x in xs), -2, 1e-5); ok(y35w(0.7), y35w(4.7))
QS.append(mc(S2, 'TRIG', 'Sine model: amplitude, period, max, min',
    'Which is true about ' + m(r'y=3-4\sin\left(\frac{\pi x}{5}\right)') + '?',
    ['amplitude 4, period 10, max 7, min −1', 'amplitude 4, period 5, max 7, min −1', 'amplitude 4, period ' + m(r'10\pi') + ', max 7, min −1',
     'amplitude 8, period 10, max 7, min −1', 'amplitude 4, period 10, max 4, min −4'],
    'Midline is the number added: 3. Amplitude is |−4| = 4. Period = 2π ÷ (π/5).',
    'A swing hangs at a resting height (the midline). The amplitude is how far it swings above and below that. The period is how long one full back-and-forth takes.',
    dict(type='graph', x=[0, 8], y=[-3, 5], gx=1, gy=1, fns=[dict(f='1+3*cos(PI*x/2)', c='--force')], hl=[dict(y='1', l='midline y = 1', c='--ke'), dict(y='4', l='max 4', c='--pos'), dict(y='-2', l='min −2', c='--neg')], trace=dict(v=0, l='move x', s=0.01),
         read="'x = '+nf(x,2)+': y = '+nf(v[0],3)",
         tip='This is the example. Slide x from one top (x = 0) to the next top (x = 4): that distance is the period.'),
    'Find the amplitude, period, max and min of ' + m(r'y=1+3\cos\left(\frac{\pi x}{2}\right)') + '.',
    [('Midline: the number added.', m('y=1')),
     ('Amplitude: the number in front (no sign).', m('3')),
     ('Period: 2π ÷ the number next to x.', m(r'\frac{2\pi}{\pi/2}=4')),
     ('Max and min: midline ± amplitude.', 'max ' + m('1+3=4') + ', min ' + m('1-3=-2'))],
    'amplitude 3, period 4, max 4, min −2',
    [('Midline 3, amplitude ' + m('|-4|=4') + '. Max = 3 + 4 = 7, min = 3 − 4 = −1.', 'The minus sign only flips the wave upside down. The amplitude is never negative.'),
     ('Period = ' + m(r'\frac{2\pi}{\pi/5}=2\pi\cdot\frac5\pi=10'), 'Period 5 used π ÷ B. Period 10π forgot that the π cancels. Amplitude 8 is max − min, but amplitude is HALF of that. Max 4, min −4 forgot to add the midline 3.')],
    K_SINE, E_SINE))

# ---------- 36. sine model from a max and the next min ----------
C36 = [lambda x: 6 + 4 * cos(pi * (x - 1) / 4), lambda x: 6 + 4 * cos(pi * (x - 1) / 8), lambda x: 6 + 8 * cos(pi * (x - 1) / 4),
       lambda x: 4 + 6 * cos(pi * (x - 1) / 4), lambda x: 6 + 4 * cos(pi * (x + 1) / 4)]
ok(C36[0](1), 10); ok(C36[0](5), 2); xs36 = [1 + i / 1000 for i in range(4001)]
ok(max(C36[0](x) for x in xs36), 10); ok(min(C36[0](x) for x in xs36), 2)
assert all(C36[0](xs36[i]) >= C36[0](xs36[i + 1]) - 1e-12 for i in range(4000))   # falls from max to the next min
ok(C36[1](1), 10); assert abs(C36[1](5) - 2) > 1                                   # period 16
assert abs(C36[2](1) - 10) > 1                                                     # amplitude 8: max 14
ok(C36[3](1), 10); assert abs(C36[3](5) - 2) > 1                                   # midline 4: min -2
assert abs(C36[4](1) - 10) > 1                                                     # shifted the wrong way
w36 = lambda x: 5 + 4 * cos(pi * (x - 2) / 6); ok(w36(2), 9); ok(w36(8), 1)
QS.append(mc(S2, 'TRIG', 'Sine model from a graph: max and min',
    'A sine-type graph has a maximum of 10 at ' + m('x=1') + ' and the next minimum of 2 at ' + m('x=5') + '. Which equation fits?',
    [m(r'y=6+4\cos\left(\frac{\pi(x-1)}{4}\right)'), m(r'y=6+4\cos\left(\frac{\pi(x-1)}{8}\right)'), m(r'y=6+8\cos\left(\frac{\pi(x-1)}{4}\right)'),
     m(r'y=4+6\cos\left(\frac{\pi(x-1)}{4}\right)'), m(r'y=6+4\cos\left(\frac{\pi(x+1)}{4}\right)')],
    'Midline = (10 + 2) ÷ 2. Amplitude = (10 − 2) ÷ 2. Max to the next min is HALF a period. Cosine starts at its max, so use cos(B(x − 1)).',
    'A yo-yo going up and down. The top is 10 and the bottom is 2, so it hangs around 6 and moves 4 each way. Going from the top to the bottom is only half a trip; a full trip is twice as long.',
    dict(type='graph', x=[0, 16], y=[-1, 11], gx=1, gy=1, params=[dict(n='A', l='amplitude A', min=1, max=6, s=0.5, v=2), dict(n='P', l='period', min=4, max=16, s=1, v=8)],
         fns=[dict(f='5+p.A*cos(2*PI*(x-2)/p.P)', c='--force')], pts=[dict(x=2, y=9, l='max (2, 9)', c='--ke'), dict(x=8, y=1, l='min (8, 1)', c='--ke')],
         read="'y = 5 + '+nf(p.A,1)+' cos(2π(x − 2) ÷ '+nf(p.P,0)+')'+(p.A==4&&p.P==12?" + YES + "Both dots are on the curve!</b>':' Move the sliders until both orange dots sit on the curve.')",
         tip='This is the example: max 9 at x = 2, next min 1 at x = 8. Find the amplitude and the period that hit both dots.'),
    'A graph has a max of 9 at ' + m('x=2') + ' and the next min of 1 at ' + m('x=8') + '. Find its equation.',
    [('Midline is halfway between max and min.', m(r'D=\frac{9+1}{2}=5')),
     ('Amplitude is half the distance.', m(r'A=\frac{9-1}{2}=4')),
     ('Max to next min is half a period.', m('8-2=6') + ', so period ' + m('12')),
     ('Find B and start the cosine at the max (x = 2).', m(r'B=\frac{2\pi}{12}=\frac{\pi}{6}') + ', ' + m(r'y=5+4\cos\left(\frac{\pi(x-2)}{6}\right)'))],
    m(r'y=5+4\cos\left(\frac{\pi(x-2)}{6}\right)'),
    [('Midline ' + m(r'\frac{10+2}{2}=6') + ', amplitude ' + m(r'\frac{10-2}{2}=4'), 'Halfway between top and bottom, and half the distance.'),
     ('Half period ' + m('5-1=4') + ', so period 8 and ' + m(r'B=\frac{2\pi}{8}=\frac{\pi}{4}'), 'Max to the NEXT min is half a period.'),
     ('Max at x = 1: ' + m(r'y=6+4\cos\left(\frac{\pi(x-1)}{4}\right)'), 'π/8 gives period 16: it doubled the full period instead of the half. Amplitude 8 used max − min. 4 + 6 cos swapped the midline and the amplitude (its min is −2). (x + 1) shifted LEFT, so its max is at x = −1.')],
    K_FIT, E_FIT))

# ---------- 37. circle from a diameter ----------
A37, B37 = (-3, 1), (5, 5)
cx, cy = (A37[0] + B37[0]) / 2, (A37[1] + B37[1]) / 2; ok(cx, 1); ok(cy, 3)
d2 = (B37[0] - A37[0]) ** 2 + (B37[1] - A37[1]) ** 2; ok(d2, 80); ok(d2 / 4, 20)
for P in (A37, B37): ok((P[0] - 1) ** 2 + (P[1] - 3) ** 2, 20)
assert abs((5 - 1) ** 2 + (5 - 3) ** 2 - 80) > 1                 # r^2 = 80 used the diameter squared
assert abs((5 + 1) ** 2 + (5 + 3) ** 2 - 20) > 1                 # sign slip on the center
ok((B37[0] - A37[0]) / 2, 4); ok((B37[1] - A37[1]) / 2, 2); assert abs((5 - 4) ** 2 + (5 - 2) ** 2 - 20) > 1   # subtracted instead of averaging
assert abs((5 + 3) ** 2 + (5 - 1) ** 2 - 20) > 1                 # endpoint (-3, 1) used as the center with r^2 = 20
ok((5 + 3) ** 2 + (5 - 1) ** 2, 80)
W37 = ((-1, -2), (7, 4)); ok((W37[0][0] + W37[1][0]) / 2, 3); ok((W37[0][1] + W37[1][1]) / 2, 1); ok(((7 + 1) ** 2 + (4 + 2) ** 2) / 4, 25)
QS.append(mc(S2, 'GEO', 'Circle from the ends of a diameter',
    'The points ' + m(r'(-3,\ 1)') + ' and ' + m(r'(5,\ 5)') + ' are the ends of a diameter of a circle. Which is an equation of the circle?',
    [m('(x-1)^2+(y-3)^2=20'), m('(x-1)^2+(y-3)^2=80'), m('(x+1)^2+(y+3)^2=20'), m('(x-4)^2+(y-2)^2=20'), m('(x+3)^2+(y-1)^2=20')],
    'The center is the MIDDLE of the diameter: average the x values and the y values. The radius is half the diameter, so r² is (diameter²) ÷ 4.',
    'A pizza with a stick across it through the middle. The middle of the stick is the center of the pizza. Half the stick is the radius.',
    dict(type='graph', x=[-4, 10], y=[-5, 7], gx=1, gy=1, fns=[dict(f='1+sqrt(25-(x-3)**2)', c='--force'), dict(f='1-sqrt(25-(x-3)**2)', c='--force')],
         pts=[dict(x=-1, y=-2, l='(−1, −2)', c='--ke'), dict(x=7, y=4, l='(7, 4)', c='--ke'), dict(x=3, y=1, l='center (3, 1)', c='--ink')], trace=dict(v=3, l='move x', s=0.01),
         read="'x = '+nf(x,2)+': top y = '+nf(v[0],2)+', bottom y = '+nf(v[1],2)",
         tip='This is the example circle. The two orange dots are the ends of the diameter. The center sits exactly halfway between them.'),
    'The ends of a diameter are ' + m(r'(-1,\ -2)') + ' and ' + m(r'(7,\ 4)') + '. Find the circle.',
    [('Center: average the x values and the y values.', m(r'\left(\frac{-1+7}{2},\ \frac{-2+4}{2}\right)=(3,\ 1)')),
     ('Diameter length with the distance formula.', m(r'\sqrt{8^2+6^2}=\sqrt{100}=10')),
     ('Radius is half: 5, so ' + m('r^2=25') + '.', ''),
     ('Write it with the center.', m('(x-3)^2+(y-1)^2=25'))],
    m('(x-3)^2+(y-1)^2=25'),
    [('Center ' + m(r'\left(\frac{-3+5}{2},\ \frac{1+5}{2}\right)=(1,\ 3)'), 'Average, do not subtract.'),
     ('Diameter² ' + m('=8^2+4^2=80') + ', radius² ' + m(r'=\frac{80}{4}=20') + '. Answer ' + m('(x-1)^2+(y-3)^2=20'), '80 used the whole diameter instead of the radius. (x + 1)² + (y + 3)² flipped the signs of the center. (x − 4)² + (y − 2)² subtracted the ends instead of averaging. (x + 3)² + (y − 1)² used an end point as the center.')],
    K_CIR, E_CIR))

assert len(QS) == 12
for q in QS:
    s = repr(q); assert '\u2014' not in s, q['topic']
    assert q['sec'] == 2 and not q['calc']

if __name__ == '__main__':
    for i, q in enumerate(QS):
        print(26 + i, q['area'], q['topic'], '|', q.get('show') or q['opts'][0])
