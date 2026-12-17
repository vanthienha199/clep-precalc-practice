import json, re
from math import *

def m(s): return r'\(' + s + r'\)'
def S(t, why): return dict(t=t, why=why)
def W(prob, steps, ans, ref=None): return dict(prob=prob, steps=[S(a, b) for a, b in steps], ans=ans)
def ST(*pairs): return [S(a, b) for a, b in pairs]
def ok(a, b, tol=1e-6): assert abs(a - b) < tol, (a, b)

QS = []
POS = [0, 3, 1, 2, 3, 0, 2, 1, 3, 0, 2, 1, 0, 3, 2, 2, 0, 3, 1, 2]  # Set 2: every correct letter moved
def add(sec, q, opts, hint, watch, steps, key, easy, ref=None):
    n = len(QS) + 1
    pos = POS[(n - 1) % len(POS)]
    order = [1, 2, 3]; order.insert(pos, 0)
    o = [opts[i] for i in order]
    assert len(set(o)) == 4, (n, o)
    QS.append(dict(n=n, sec=sec, tag=sec, q=q, o=o, a=pos, h=hint, watch=watch, steps=steps, key=key, easy=easy, words=[], ref=ref))

C1 = 'Section 1 · calculator'
C2 = 'Section 2 · no calculator'
K_EXP = m('A=P(1+r)^t') + ' grows by a percent each time. ' + m(r'A=Pe^{rt}') + ' grows continuously. Half-life: ' + m(r'A=A_0\left(\tfrac12\right)^{t/h}') + '. To solve for t, take ln of both sides.'
E_EXP = 'Exponential means "multiply by the same number every step". Logs undo it and bring the exponent down.'
K_TRIG = 'Sine model: ' + m(r'y=A\sin(Bx)+D') + '. Amplitude A, midline D, max D + A, min D − A, period ' + m(r'\frac{2\pi}{B}') + '.'
E_TRIG = 'A wave goes up and down around its middle line. Amplitude is how far it swings from the middle.'
K_TRI = '<b>Law of Sines:</b> ' + m(r'\frac{a}{\sin A}=\frac{b}{\sin B}') + '. <b>Law of Cosines:</b> ' + m(r'c^2=a^2+b^2-2ab\cos C') + '. Calculator in DEGREE mode for degrees.'
E_TRI = 'Sines: two angles and a side. Cosines: three sides, or two sides and the angle between them.'
K_FUN = m('f(g(x))') + ': g first, then f. Inverse: swap x and y, solve for y. ' + m(r'f^{-1}(a)=b') + ' means ' + m('f(b)=a') + '.'
E_FUN = 'A function is a machine: input in, one output out. The inverse runs the machine backwards.'
K_GR = '<b>Wall:</b> bottom = 0 and the factor does not cancel. <b>Hole:</b> the factor cancels. <b>Floor:</b> compare the biggest powers. <b>Domain:</b> no division by 0, no square root of a negative, log only of a positive.'
E_GR = 'Find the "forbidden" x values first: they make the walls, holes and gaps.'
K_ALG = 'Factor, set each factor = 0. ' + m('|A|\\le k') + ' means ' + m('-k\\le A\\le k') + '. A quadratic is negative BETWEEN its zeros when it opens up.'
E_ALG = 'Most CLEP algebra is: move everything to one side, factor, and read the answers.'
K_GEO = 'Slope = rise ÷ run. Perpendicular: flip and change the sign. Circle: ' + m('(x-h)^2+(y-k)^2=r^2') + ', complete the square to find the center and radius.'
E_GEO = 'Lines and circles are just equations you can draw.'
K_UC = 'Every unit circle point is ' + m(r'(\cos,\ \sin)') + '. ' + m(r'\tan=\frac{\sin}{\cos}') + '. Identities: ' + m(r'\sin^2+\cos^2=1') + ', ' + m(r'\cos2x=\cos^2x-\sin^2x') + '.'
E_UC = 'Find the angle on the circle, read the point, choose the right number. Watch the sign of the quadrant.'
K_LOG = m(r'\log_b x=y') + ' means ' + m('b^y=x') + '. ' + m(r'\log a+\log b=\log(ab)') + ', ' + m(r'\log a-\log b=\log\frac ab') + '. Check answers: logs need positive inputs.'
E_LOG = 'A log asks: what power? log base 3 of 81 asks "3 to what power is 81?"'

# SET 2: the same 15 weak-spot questions with new numbers (weak15.py has the originals)
from fractions import Fraction as Fr
from math import acos, degrees, sqrt, cos, radians, log, exp, sin

# ---------- 1. Law of Cosines: largest angle (calc) ----------
cC = (49 + 100 - 196) / (2 * 7 * 10); ok(round(cC, 3), -0.336)
C = degrees(acos(cC)); ok(round(C, 1), 109.6)
ok(round(180 - C, 1), 70.4)
A_ = degrees(acos((100 + 196 - 49) / (2 * 10 * 14))); ok(round(A_, 1), 28.1)
ok(round(180 - C - A_, 1), 42.3)
add(C1, 'A triangle has sides 7, 10 and 14. What is the measure of its largest angle?', [m(r'\approx109.6^\circ'), m(r'\approx70.4^\circ'), m(r'\approx42.3^\circ'), m(r'\approx28.1^\circ')],
    'The largest angle is across from the longest side (14). Law of Cosines, then cos⁻¹ in DEGREE mode.',
    W('Sides 6, 8 and 12. Largest angle?', [], m(r'\approx117.3^\circ')),
    ST((m(r'\cos C=\frac{7^2+10^2-14^2}{2(7)(10)}=\frac{-47}{140}\approx-0.336'), 'The longest side (14) is the one with the minus.'), (m(r'C=\cos^{-1}(-0.336)\approx109.6^\circ'), '70.4° dropped the minus sign. 42.3° and 28.1° are the other two angles.')), K_TRI, E_TRI)

# ---------- 2. Law of Cosines: find a side (calc) ----------
c = sqrt(36 + 121 - 2 * 6 * 11 * cos(radians(60))); ok(round(c, 2), 9.54); ok(c * c, 91)
ok(round(sqrt(157), 2), 12.53); ok(round(sqrt(157 - 132 * cos(60)), 2), 16.81); ok(sqrt(157 - 132), 5)
add(C1, 'In a triangle, two sides are 6 and 11 and the angle between them is 60°. How long is the third side?', [m(r'\approx9.54'), m(r'\approx12.53'), m(r'\approx16.81'), m('5.00')],
    'Two sides and the angle BETWEEN them: Law of Cosines. Calculator in DEGREE mode.',
    W('Sides 5 and 8 with a 60° angle between them. Third side?', [], '7'),
    ST((m(r'c^2=6^2+11^2-2(6)(11)\cos60^\circ=36+121-66=91'), 'cos 60° = 0.5.'), (m(r'c=\sqrt{91}\approx9.54'), '12.53 forgot the cosine part. 16.81 used RADIAN mode. 5.00 left out the cosine (157 − 132 = 25).')), K_TRI, E_TRI)

# ---------- 3. Which function is odd ----------
f3 = lambda x: x**5 + 3 * x
for x in (1, 2, 3.5): ok(f3(-x), -f3(x))
ok((-2)**4 - 3 * (-2)**2, 2**4 - 3 * 2**2)  # x^4 - 3x^2 is even
assert (-2)**5 + 3 != -(2**5 + 3)  # x^5 + 3 is not odd
assert abs(-2) - (-2) != -(abs(2) - 2)  # |x| - x is not odd
add(C2, 'Which function is ODD?', [m('f(x)=x^5+3x'), m('f(x)=x^4-3x^2'), m('f(x)=x^5+3'), m('f(x)=|x|-x')],
    'Put in −x. Odd means every sign flips: f(−x) = −f(x).',
    W('Is ' + m('h(x)=x^3-5x') + ' even, odd or neither?', [], 'Odd'),
    ST((m('(-x)^5+3(-x)=-x^5-3x=-(x^5+3x)'), 'Odd powers keep the minus, so every sign flips.'), ('The others: ' + m('x^4-3x^2') + ' is even (nothing flips). ' + m('x^5+3') + ': the +3 does not flip, so neither. ' + m('|x|-x') + ': neither.', 'A plain number added on (like +3) breaks oddness.')), K_FUN, E_FUN)

# ---------- 4. Odd function value ----------
ok(-(-9), 9)
add(C2, 'f is an odd function and ' + m('f(4)=-9') + '. What is ' + m('f(-4)') + '?', ['9', '−9', '0', m(r'-\frac19')],
    'Odd: f(−x) = −f(x). Flip the sign of the output.',
    W('g is odd and ' + m('g(2)=5') + '. Find ' + m('g(-2)') + '.', [], '−5'),
    ST((m('f(-4)=-f(4)=-(-9)=9'), 'Odd functions are symmetric through the origin: opposite input, opposite output.'), ('−9 is what an EVEN function would give.', 'Even: same output. Odd: opposite output.')), K_FUN, E_FUN)

# ---------- 5. Piecewise with three pieces ----------
def f5(x): return x + 7 if x < -2 else (x * x if x <= 3 else 12 - x)
ok(f5(-4) + f5(-2) + f5(5), 14)
ok((-4 + 7) + (-2 + 7) + 7, 15); ok(3 + 4 + 25, 32); ok(3 + (-2) + 7, 8)
add(C2, 'Let ' + m(r'f(x)=\begin{cases}x+7 & x\lt-2\\ x^2 & -2\le x\le3\\ 12-x & x\gt3\end{cases}') + '. What is ' + m('f(-4)+f(-2)+f(5)') + '?', ['14', '15', '32', '8'],
    'For each input, find which rule it belongs to FIRST. Watch the ≤ signs at −2.',
    W('Let ' + m(r'g(x)=\begin{cases}2x & x\lt0\\ x+1 & 0\le x\le3\\ 7-x & x\gt3\end{cases}') + '. Find ' + m('g(-2)+g(0)+g(5)') + '.', [], '−1'),
    ST((m('f(-4)=-4+7=3') + ', ' + m('f(-2)=(-2)^2=4') + ', ' + m('f(5)=12-5=7'), '−2 belongs to the middle rule because of the ≤ sign.'), (m('3+4+7=14'), '15 put −2 into x + 7. 32 put 5 into x². 8 used −2 instead of (−2)² = 4.')), K_FUN, E_FUN)

# ---------- 6. Quadratic inequality >= ----------
for z in (-4, 6): ok(z * z - 2 * z - 24, 0)
assert 0 * 0 - 2 * 0 - 24 < 0 and (-5)**2 - 2 * (-5) - 24 > 0 and 7 * 7 - 14 - 24 > 0
add(C2, 'Solve ' + m(r'x^2-2x-24\ge0') + '.', [m(r'x\le-4') + ' or ' + m(r'x\ge6'), m(r'-4\le x\le6'), m(r'x\le-6') + ' or ' + m(r'x\ge4'), m(r'-6\le x\le4')],
    'Factor, find the two zeros. The U opens up, so it is ≥ 0 OUTSIDE the zeros.',
    W('Solve ' + m(r'x^2-x-6\ge0') + '.', [], m(r'x\le-2') + ' or ' + m(r'x\ge3')),
    ST((m('(x+4)(x-6)=0') + ': zeros −4 and 6', 'Two numbers that multiply to −24 and add to −2: 4 and −6.'), ('Opens up, ≥ 0: outside. ' + m(r'x\le-4') + ' or ' + m(r'x\ge6'), '"Between" is the answer for ≤ 0. ±4/±6 swapped the signs of the zeros.')), K_ALG, E_ALG)

# ---------- 7. Quadratic inequality < with a leading 2 ----------
for z in (1.5, 4): ok(2 * z * z - 11 * z + 12, 0)
assert 2 * 9 - 33 + 12 < 0 and 12 > 0 and 2 * 25 - 55 + 12 > 0  # x=3 inside below 0, x=0 and x=5 above
add(C2, 'Solve ' + m(r'2x^2-11x+12\lt0') + '.', [m(r'\frac32\lt x\lt4'), m(r'x\lt\frac32') + ' or ' + m(r'x\gt4'), m(r'-4\lt x\lt-\frac32'), m(r'\frac32\le x\le4')],
    'Factor (2x − 3)(x − 4). Opens up and "< 0": BETWEEN the zeros, and the ends are not included.',
    W('Solve ' + m(r'2x^2-5x+2\lt0') + '.', [], m(r'\frac12\lt x\lt2')),
    ST((m('(2x-3)(x-4)=0') + ': zeros ' + m(r'\frac32') + ' and 4', 'Check: 2x · x = 2x², −3 · −4 = 12, middle −8x − 3x = −11x.'), ('Below 0 between them: ' + m(r'\frac32\lt x\lt4'), 'The ≤ version includes the ends, but "<" does not. Outside is the answer for "> 0".')), K_ALG, E_ALG)

# ---------- 8. Circle: complete the square ----------
ok(-20 + 25 + 4, 9)
for (px, py) in ((5 + 3, -2), (5, -2 + 3), (2, -2)): ok(px * px + py * py - 10 * px + 4 * py + 20, 0)
add(C2, 'What are the center and radius of ' + m('x^2+y^2-10x+4y+20=0') + '?', ['center (5, −2), radius 3', 'center (−5, 2), radius 3', 'center (5, −2), radius 9', 'center (10, −4), radius 20'],
    'Complete the square for x and for y. The center signs flip. Radius = square root.',
    W(m('x^2+y^2-6x+2y-6=0'), [], 'center (3, −1), radius 4'),
    ST((m('(x-5)^2+(y+2)^2=-20+25+4=9'), 'Half of −10 is −5 (add 25). Half of 4 is 2 (add 4). Add them to the right side too.'), ('Center (5, −2), radius ' + m(r'\sqrt{9}=3'), '(−5, 2) forgot that signs flip. Radius 9 forgot the square root.')), K_GEO, E_GEO)

# ---------- 9. Exponential in quadratic form ----------
ok(exp(2 * log(3)) - 7 * exp(log(3)) + 12, 0); ok(exp(2 * log(4)) - 7 * exp(log(4)) + 12, 0)
assert abs(exp(2 * 3) - 7 * exp(3) + 12) > 1 and abs(exp(2 * log(12)) - 7 * 12 + 12) > 1
add(C2, 'Solve ' + m('e^{2x}-7e^x+12=0') + '.', [m(r'x=\ln3') + ' or ' + m(r'x=\ln4'), m('x=3') + ' or ' + m('x=4'), m(r'x=\ln12'), m(r'x=\ln3') + ' only'],
    'Let u = eˣ. Then e^(2x) = u². Solve the quadratic in u, then go back with ln.',
    W('Solve ' + m('e^{2x}-4e^x+3=0') + '.', [], m('x=0') + ' or ' + m(r'x=\ln3')),
    ST((m('u^2-7u+12=(u-3)(u-4)=0') + ', so ' + m('e^x=3') + ' or ' + m('e^x=4'), 'u is just a nickname for eˣ.'), (m(r'x=\ln3') + ' or ' + m(r'x=\ln4'), '3 and 4 are the values of u = eˣ, not x. Both are positive, so both are kept.')), K_LOG, E_LOG)

# ---------- 10. Range of a sine wave ----------
ys = [1 - 5 * sin(k * pi / 2000) for k in range(4001)]
ok(round(min(ys), 6), -4); ok(round(max(ys), 6), 6)
add(C2, 'What is the range of ' + m(r'y=1-5\sin x') + '?', [m(r'-4\le y\le6'), m(r'-6\le y\le4'), m(r'-5\le y\le5'), m(r'-4\le y\le1')],
    'Middle line = 1. Swing = 5 (the minus only flips the wave). Range: middle − swing to middle + swing.',
    W('Range of ' + m(r'y=2-3\cos x'), [], m(r'-1\le y\le5')),
    ST(('Middle 1, swing 5', 'sin x goes from −1 to 1, so −5 sin x goes from −5 to 5.'), (m(r'1-5=-4') + ' to ' + m('1+5=6'), '−5 ≤ y ≤ 5 forgot the +1. −6 ≤ y ≤ 4 subtracted the 1. −4 ≤ y ≤ 1 stopped at the middle line.')), K_TRIG, E_TRIG)

# ---------- 11. Inverse of a linear rational ----------
f11 = lambda x: (3 * x - 4) / 5; g11 = lambda x: (5 * x + 4) / 3
for x in (-2, 0, 1, 7): ok(g11(f11(x)), x); ok(f11(g11(x)), x)
assert abs((5 * f11(7) - 4) / 3 - 7) > 1  # (5x - 4)/3 is not the inverse
add(C2, 'If ' + m(r'f(x)=\frac{3x-4}{5}') + ', what is ' + m(r'f^{-1}(x)') + '?', [m(r'\frac{5x+4}{3}'), m(r'\frac{5x-4}{3}'), m(r'\frac{5}{3x-4}'), m(r'\frac{3x+4}{5}')],
    'f does: × 3, − 4, ÷ 5. Undo in reverse order: × 5, + 4, ÷ 3.',
    W('Find the inverse of ' + m(r'f(x)=\frac{x-7}{4}') + '.', [], m('f^{-1}(x)=4x+7')),
    ST(('Swap: ' + m(r'x=\frac{3y-4}{5}') + ', so ' + m('5x=3y-4'), 'Multiply both sides by 5.'), (m(r'3y=5x+4\Rightarrow y=\frac{5x+4}{3}'), 'The inverse is not 1 over f. The − 4 becomes + 4 when undone.')), K_FUN, E_FUN)

# ---------- 12. Inverse value ----------
f12 = lambda x: 7 - 2 * x
ok(f12(-4), 15); ok(f12(15), -23); assert f12(4) != 15 and f12(11) != 15
add(C2, 'If ' + m('f(x)=7-2x') + ', what is ' + m(r'f^{-1}(15)') + '?', ['−4', '4', '−23', '11'],
    'f⁻¹(15) asks: which input gives OUTPUT 15? Solve 7 − 2x = 15.',
    W('If ' + m('f(x)=5-3x') + ', find ' + m(r'f^{-1}(11)') + '.', [], '−2'),
    ST((m('7-2x=15\\Rightarrow-2x=8\\Rightarrow x=-4'), 'Subtract 7, then divide by −2.'), ('Check: ' + m('f(-4)=7+8=15') + ' ✓', '−23 is f(15), the wrong direction. 4 lost the minus sign. 11 added 7 instead of subtracting it.')), K_FUN, E_FUN)

# ---------- 13. Transformations with a reflection ----------
f13 = lambda x: -(x + 5)**2 - 3
ok(f13(-5), -3); assert f13(-4) < -3 and f13(-6) < -3  # vertex (-5, -3) is the top
add(C2, 'How is the graph of ' + m('y=-(x+5)^2-3') + ' made from ' + m('y=x^2') + '?', ['flip over the x-axis, left 5, down 3', 'flip over the x-axis, right 5, down 3', 'left 5, up 3, no flip', 'flip over the y-axis, left 5, down 3'],
    'Minus in front: flip upside down (over the x-axis). Inside (x + 5): LEFT 5. Outside − 3: down 3.',
    W('How is ' + m('y=-(x-2)^2+4') + ' made from ' + m('y=x^2') + '?', [], 'flip over the x-axis, right 2, up 4'),
    ST(('Minus in front of everything: upside-down U', 'A minus outside flips over the x-axis. A minus inside (−x) would flip over the y-axis.'), ('(x + 5): left 5. − 3: down 3. Vertex (−5, −3).', 'Inside numbers move the opposite way of their sign.')), K_GR, E_GR)

# ---------- 14. End behavior, odd degree, negative ----------
f14 = lambda x: -2 * x**7 + 5 * x**3 + 6
assert f14(100) < -1e10 and f14(-100) > 1e10
add(C2, 'What is the end behavior of ' + m('f(x)=-2x^7+5x^3+6') + '?', ['up on the left, down on the right', 'down on the left, up on the right', 'down on both ends', 'up on both ends'],
    'Only the biggest power matters far away: −2x⁷. Odd power: arms point opposite ways. Negative: the right arm goes DOWN.',
    W('End behavior of ' + m('g(x)=-2x^3+x') + '?', [], 'up on the left, down on the right'),
    ST(('Leading term ' + m('-2x^7') + ': odd power, negative', 'Odd = opposite ends.'), ('Right end: big positive x gives a big negative number, so DOWN. Left end: UP.', 'A positive x⁷ would be down-left, up-right. Even powers point the same way on both ends.')), K_GR, E_GR)

# ---------- 15. Domain of ln with a quadratic inside ----------
g15 = lambda x: x * x - 6 * x
assert g15(-0.01) > 0 and g15(6.01) > 0 and g15(3) < 0 and g15(0) == 0 and g15(6) == 0
add(C2, 'What is the domain of ' + m(r'f(x)=\ln(x^2-6x)') + '?', [m(r'x\lt0') + ' or ' + m(r'x\gt6'), m(r'0\lt x\lt6'), m(r'x\gt6'), m(r'x\le0') + ' or ' + m(r'x\ge6')],
    'ln only takes POSITIVE inputs: x² − 6x > 0. Factor x(x − 6). Opens up: positive OUTSIDE the zeros.',
    W('Domain of ' + m(r'\ln(x^2-2x)'), [], m(r'x\lt0') + ' or ' + m(r'x\gt2')),
    ST((m(r'x(x-6)\gt0') + ', zeros 0 and 6', 'The inside must be greater than 0, not equal.'), (m(r'x\lt0') + ' or ' + m(r'x\gt6'), '0 < x < 6 is where the inside is NEGATIVE. ≤/≥ wrongly includes ln 0. x > 6 forgot the left side.')), K_LOG, E_LOG)

# ================= Watch me: stories, plain-word steps, labs =================
E = {}
E[1] = dict(kid='Three sticks make a triangle. The longest stick always sits across from the widest corner, like the biggest mouth opening across from the longest lip. The Law of Cosines turns three stick lengths into that corner\'s angle.',
    steps=[('Find the longest side: 12. The largest angle is across from it.', ''), ('Write the Law of Cosines for that angle. The side across from it gets the minus.', m(r'\cos C=\frac{6^2+8^2-12^2}{2\cdot6\cdot8}')),
           ('Calculate the top and the bottom.', m(r'\frac{36+64-144}{96}=\frac{-44}{96}\approx-0.458')), ('The cosine is negative, so the angle is more than 90°. Press cos⁻¹ (DEGREE mode).', m(r'C\approx117.3^\circ')),
           ('Check: the biggest angle must be across from the longest side, and a negative cosine means a wide angle. Both match.', '')],
    lab=dict(type='tri', mode='sss', v=dict(a=6, b=8, c=12), sl=[dict(n='a', l='side a', min=2, max=14), dict(n='b', l='side b', min=2, max=14), dict(n='c', l='side c', min=2, max=16)], tip='The red angle is the largest. Make side c longer and watch it open wider than 90°.'))
E[2] = dict(kid='Open a pair of scissors to 60° and measure the distance between the two tips. The Law of Cosines tells you that distance from the two blade lengths and the opening angle.',
    steps=[('You know two sides (5 and 8) and the angle BETWEEN them (60°). That is the Law of Cosines job.', ''), ('Write it with the unknown side c alone.', m(r'c^2=5^2+8^2-2(5)(8)\cos60^\circ')),
           ('cos 60° is exactly 1/2.', m(r'c^2=25+64-80\cdot\tfrac12=89-40=49')), ('Take the square root.', m('c=7')), ('In the lab, sides 5 and 8 with c = 7 make the angle C exactly 60°.', '')],
    lab=dict(type='tri', mode='sss', v=dict(a=5, b=8, c=7), sl=[dict(n='a', l='side a', min=2, max=14), dict(n='b', l='side b', min=2, max=14), dict(n='c', l='side c', min=2, max=14)], tip='With a = 5, b = 8, c = 7 the angle C reads 60°. Change c and C changes.'))
E[3] = dict(kid='Spin a graph half a turn around the middle point (0, 0). If it lands exactly on itself, it is ODD. A pinwheel is odd. A face in a mirror (left = right) is EVEN.',
    steps=[('Put −x in place of every x.', m('h(-x)=(-x)^3-5(-x)')), ('An odd power keeps the minus: (−x)³ = −x³.', m('h(-x)=-x^3+5x')),
           ('Pull out a minus: that is the opposite of h(x).', m('h(-x)=-(x^3-5x)=-h(x)')), ('Every sign flipped, so it is ODD. If nothing flipped, EVEN. If some flipped and some did not, NEITHER.', '')],
    lab=dict(type='graph', x=[-3, 3], y=[-6, 6], fns=[dict(f='x**3-5*x', c='--force')], trace=dict(v=1.5, l='move x', s=0.05),
             read="'h('+nf(x,2)+') = '+nf(v[0],2)+' and h('+nf(-x,2)+') = '+nf(Math.pow(-x,3)+5*x,2)+' <b>(always opposite: odd)</b>'", tip='Slide x. The value at −x is always the opposite of the value at x.'))
E[4] = dict(kid='An odd function is like a seesaw through the middle: if one side is 5 up, the other side is 5 down. Same distance from the middle, opposite direction.',
    steps=[('Odd means: opposite input, opposite output.', m('g(-x)=-g(x)')), ('Use it with x = 2.', m('g(-2)=-g(2)')), ('Put in the value.', m('g(-2)=-5')),
           ('For an EVEN function it would be the same output (5). For odd, flip the sign.', '')],
    lab=dict(type='graph', x=[-3, 3], y=[-8, 8], gy=2, fns=[dict(f='x**3-4*x+0', c='--force')], trace=dict(v=2.5, l='move x', s=0.05),
             read="'f('+nf(x,2)+') = '+nf(v[0],2)+' &nbsp; f('+nf(-x,2)+') = '+nf(-v[0],2)+' <b>(opposite)</b>'", tip='This odd graph: every point has a twin with the opposite input AND the opposite output.'))
E[5] = dict(kid='A piecewise function is like a water park with three zones: under 0, from 0 to 3, and over 3. Each zone has its own rule. First find the zone of each number, then use only that zone\'s rule.',
    steps=[('g(−2): is −2 less than 0? Yes. Use 2x.', m('g(-2)=2(-2)=-4')), ('g(0): 0 is NOT less than 0, but 0 ≤ 0 ≤ 3 is true. Use x + 1.', m('g(0)=0+1=1')),
           ('g(5): 5 > 3. Use 7 − x.', m('g(5)=7-5=2')), ('Add the three outputs.', m('-4+1+2=-1')), ('Trap: the edge numbers (0 and 3 here) belong to the zone with the "≤" sign.', '')],
    lab=dict(type='graph', x=[-4, 7], y=[-8, 6], gy=2, fns=[dict(f='x<0?2*x:NaN', c='--force', l='2x', lx=-3), dict(f='(x>=0&&x<=3)?x+1:NaN', c='--ke', l='x + 1', lx=1.5), dict(f='x>3?7-x:NaN', c='--pos', l='7 − x', lx=5.5)], pts=[dict(x=0, y=0, hole=True, c='--force'), dict(x=0, y=1, c='--ke'), dict(x=3, y=4, c='--ke'), dict(x=3, y=4, hole=True, c='--pos')], trace=dict(v=-2, l='move x', s=0.5),
             read="'x = '+nf(x,1)+': '+(x<0?'zone 1, use <b>2x</b> = '+nf(2*x,2):x<=3?'zone 2, use <b>x + 1</b> = '+nf(x+1,2):'zone 3, use <b>7 − x</b> = '+nf(7-x,2))", tip='Slide x across 0 and 3. The rule changes at each edge.'))
E[6] = dict(kid='A U-shaped graph is a valley. "≥ 0" asks: where is the valley at or above the ground? On the two hills OUTSIDE the low part.',
    steps=[('Find where it touches the ground: factor.', m('x^2-x-6=(x-3)(x+2)=0')), ('The zeros are −2 and 3.', ''), ('It opens up, so it is above the ground on the OUTSIDE.', ''),
           ('≥ includes the zeros.', m(r'x\le-2') + ' or ' + m(r'x\ge3')), ('Check x = 0: 0 − 0 − 6 = −6, below 0, so 0 is not an answer. It sits between the zeros. ✓', '')],
    lab=dict(type='graph', x=[-5, 6], y=[-8, 10], gy=2, fns=[dict(f='x*x-x-6', c='--force')], shade=dict(f='x*x-x-6>=0', c='--pos'), pts=[dict(x=-2, y=0, l='−2'), dict(x=3, y=0, l='3')], trace=dict(v=0, l='move x', s=0.05),
             read="'x = '+nf(x,2)+': value '+nf(v[0],2)+(v[0]>=0?' <b style=\"color:var(--pos)\">≥ 0 yes</b>':' <b style=\"color:var(--neg)\">no</b>')", tip='Green on the x-axis = the answer.'))
E[7] = dict(kid='Same valley idea, but now "< 0" asks where the valley dips BELOW the ground. That is only the part between the two zeros, and the zeros themselves do not count.',
    steps=[('Factor. The 2 in front goes with one of the x\'s.', m('2x^2-5x+2=(2x-1)(x-2)')), ('Set each part to 0.', m(r'x=\frac12') + ' and ' + m('x=2')),
           ('Opens up, below 0 between the zeros.', m(r'\frac12\lt x\lt2')), ('"<" means the ends are NOT included (open circles).', '')],
    lab=dict(type='graph', x=[-1, 3.5], y=[-2, 5], fns=[dict(f='2*x*x-5*x+2', c='--force')], shade=dict(f='2*x*x-5*x+2<0', c='--pos'), pts=[dict(x=0.5, y=0, l='1/2', hole=True), dict(x=2, y=0, l='2', hole=True)], trace=dict(v=1, l='move x', s=0.01),
             read="'x = '+nf(x,2)+': value '+nf(v[0],3)+(v[0]<0?' <b style=\"color:var(--pos)\">below 0 yes</b>':' <b style=\"color:var(--neg)\">no</b>')", tip='Only the green part between 1/2 and 2 is below the ground.'))
E[8] = dict(kid='A messy circle equation is a messy room. Completing the square puts everything in its box: (x − h)² + (y − k)² = r². Then you read the center and radius like a label.',
    steps=[('Group x and y, move the plain number right.', m('(x^2-6x)+(y^2+2y)=6')), ('x: half of −6 is −3, and (−3)² = 9. Add 9 to both sides.', m('(x-3)^2')),
           ('y: half of 2 is 1, and 1² = 1. Add 1 to both sides.', m('(y+1)^2')), ('Right side: 6 + 9 + 1 = 16.', m('(x-3)^2+(y+1)^2=16')),
           ('Read it. The center signs flip. Radius is the square root of 16.', 'center (3, −1), radius 4')],
    lab=dict(type='graph', x=[-3, 9], y=[-6, 5], fns=[dict(f='-1+sqrt(16-(x-3)**2)', c='--force'), dict(f='-1-sqrt(16-(x-3)**2)', c='--force')], pts=[dict(x=3, y=-1, l='center (3, −1)', c='--neg'), dict(x=7, y=-1, l='r = 4', c='--ke')],
             read="'Center (3, −1). Count 4 squares to the edge in any direction.'", tip='The red dot is the center. The orange dot is 4 away: the radius.'))
E[9] = dict(kid='e^(2x) looks scary, but it is just (eˣ)², like 9 = 3². Give eˣ a nickname, u, and the problem turns into a normal quadratic you already know.',
    steps=[('Let u = eˣ. Then e^(2x) = u².', m('u^2-4u+3=0')), ('Factor: multiply to 3, add to −4: −1 and −3.', m('(u-1)(u-3)=0')),
           ('So u = 1 or u = 3. That means eˣ = 1 or eˣ = 3.', ''), ('Undo e with ln.', m(r'x=\ln1=0') + ' or ' + m(r'x=\ln3\approx1.10')), ('If a u comes out negative, throw it away: e to a power is always positive.', '')],
    lab=dict(type='graph', x=[-2, 1.6], y=[-2, 4], fns=[dict(f='exp(2*x)-4*exp(x)+3', c='--force')], pts=[dict(x=0, y=0, l='0', c='--neg'), dict(x=1.0986, y=0, l='ln 3', c='--neg')], trace=dict(v=0.5, l='move x', s=0.01),
             read="'x = '+nf(x,2)+', u = eˣ = '+nf(Math.exp(x),3)+': value '+nf(v[0],3)+(Math.abs(v[0])<0.03?' <b style=\"color:var(--pos)\">zero!</b>':'')", tip='The graph crosses 0 where u = 1 (x = 0) and where u = 3 (x = ln 3).'))
E[10] = dict(kid='A swing hangs at a middle height and swings the same amount up and down. The number added is the middle. The number in front of sin or cos is the swing. A minus sign only makes it start the other way.',
    steps=[('Middle line: the plain number.', 'middle = 2'), ('Swing: the number in front, without its sign.', 'swing = 3'), ('Top = middle + swing.', '2 + 3 = 5'),
           ('Bottom = middle − swing.', '2 − 3 = −1'), ('Range.', m(r'-1\le y\le5'))],
    lab=dict(type='graph', x=[0, 13], y=[-8, 8], gy=2, fns=[dict(f='p.D+p.A*cos(x)', c='--force')], params=[dict(n='A', l='number in front A', min=-5, max=5, s=1, v=-3), dict(n='D', l='number added D', min=-3, max=4, s=1, v=2)], hl=[dict(y='p.D+Math.abs(p.A)', l='top', c='--pos'), dict(y='p.D-Math.abs(p.A)', l='bottom', c='--neg')],
             read="'Middle '+nf(p.D,0)+', swing '+nf(Math.abs(p.A),0)+'. <b>Range: '+nf(p.D-Math.abs(p.A),0)+' ≤ y ≤ '+nf(p.D+Math.abs(p.A),0)+'</b>'", tip='Make A negative: the wave flips, but the top and bottom lines stay put.'))
E[11] = dict(kid='Getting dressed: socks, then shoes. Undressing: shoes off first, then socks. An inverse undoes the steps in the opposite order, each with the opposite operation.',
    steps=[('What does f do? First − 7, then ÷ 4.', ''), ('Undo backwards: first × 4, then + 7.', ''), ('Write the rule.', m('f^{-1}(x)=4x+7')),
           ('Swap-and-solve gives the same: x = (y − 7)/4, so 4x = y − 7, so y = 4x + 7.', ''), ('Check: f(11) = (11 − 7)/4 = 1, and f⁻¹(1) = 4 + 7 = 11. Back to the start.', '')],
    lab=dict(type='machine', x=[-5, 15, 1, 11], rows=[dict(l='f', ops=[dict(l='− 7', f='x-7'), dict(l='÷ 4', f='x/4')]), dict(l='f⁻¹', frm=0, ops=[dict(l='× 4', f='x*4'), dict(l='+ 7', f='x+7')])], tip='The bottom row undoes the top row and lands on your number again.'))
E[12] = dict(kid='f⁻¹(11) is a "reverse riddle": the machine spat out 11. What number went IN? You solve for the input, you do not plug 11 in.',
    steps=[('Set the OUTPUT equal to 11.', m('5-3x=11')), ('Subtract 5 from both sides.', m('-3x=6')), ('Divide by −3.', m('x=-2')),
           ('Check by running the machine: f(−2) = 5 − 3(−2) = 5 + 6 = 11. ✓', ''), ('Trap: f(11) = 5 − 33 = −28 answers a different question.', '')],
    lab=dict(type='machine', x=[-5, 5, 1, -2], rows=[dict(l='f', ops=[dict(l='× (−3)', f='x*-3'), dict(l='+ 5', f='x+5')]), dict(l='f⁻¹', frm=0, ops=[dict(l='− 5', f='x-5'), dict(l='÷ (−3)', f='x/-3')])], tip='Slide the input until f gives 11. That input is f⁻¹(11).'))
E[13] = dict(kid='The graph is a sticker. A minus in FRONT flips it upside down. The number INSIDE with x slides it left or right, the sneaky opposite way. The number OUTSIDE slides it up or down, the honest way.',
    steps=[('Minus in front: flip upside down (over the x-axis).', ''), ('(x − 2) inside: RIGHT 2 (opposite of the sign).', ''), ('+ 4 outside: UP 4 (same as the sign).', ''),
           ('The top of the upside-down U is at (2, 4).', 'flip over the x-axis, right 2, up 4')],
    lab=dict(type='graph', x=[-6, 6], y=[-8, 8], gy=2, fns=[dict(f='x*x', c='--line', l='y = x²', lx=-2.4), dict(f='p.s*(x-p.h)**2+p.k', c='--force')], params=[dict(n='s', l='flip (−1) or not (1)', min=-1, max=1, s=2, v=-1), dict(n='h', l='h in (x − h)²', min=-5, max=5, s=1, v=2), dict(n='k', l='k added', min=-5, max=5, s=1, v=4)],
             read="(p.s<0?'Flipped upside down. ':'Not flipped. ')+'Vertex at <b>('+nf(p.h,0)+', '+nf(p.k,0)+')</b>: '+(p.h<0?'left '+nf(-p.h,0):'right '+nf(p.h,0))+', '+(p.k<0?'down '+nf(-p.k,0):'up '+nf(p.k,0))", tip='Try s = −1, h = −5, k = −3 for the test question.'))
E[14] = dict(kid='Far away, only the biggest power talks, like the loudest kid in a room. Look at it alone: its power (odd or even) and its sign (+ or −) tell where the two arms point.',
    steps=[('Loudest term: −2x³.', ''), ('Power 3 is odd: the arms point opposite ways.', ''), ('Try a big positive x, like 10: −2(1000) = −2000. Negative, so the right arm goes DOWN.', ''),
           ('So the left arm goes UP.', 'up on the left, down on the right')],
    lab=dict(type='graph', x=[-2.5, 2.5], y=[-20, 20], gy=5, fns=[dict(f='-2*x**3+x', c='--force')], trace=dict(v=2, l='move x', s=0.01),
             read="'x = '+nf(x,2)+': y = <b>'+nf(v[0],1)+'</b>'", tip='Slide far left (up) and far right (down).'))
E[15] = dict(kid='The ln machine only accepts positive tickets. Zero or negative tickets are rejected at the door. So the inside must be greater than 0, never equal to 0.',
    steps=[('Inside must be positive.', m(r'x^2-2x\gt0')), ('Factor.', m(r'x(x-2)\gt0') + ', zeros 0 and 2'), ('A U that opens up is positive OUTSIDE the zeros.', ''),
           ('Strict ">": the zeros are not included.', m(r'x\lt0') + ' or ' + m(r'x\gt2')), ('Check x = 1: 1 − 2 = −1, negative, rejected. ✓', '')],
    lab=dict(type='graph', x=[-3, 5], y=[-4, 6], fns=[dict(f='x*x-2*x', c='--line', l='inside x² − 2x', lx=-1.6), dict(f='log(x*x-2*x)', c='--force', l='ln(x² − 2x)', lx=4.2)], shade=dict(f='x*x-2*x>0', c='--pos'), trace=dict(v=3, l='move x', s=0.05),
             read="'x = '+nf(x,2)+': inside = '+nf(x*x-2*x,2)+(x*x-2*x>0?' <b style=\"color:var(--pos)\">positive, ln works</b>':' <b style=\"color:var(--neg)\">not positive, ln does not exist</b>')", tip='The blue ln graph exists only where the grey inside is above 0.'))

assert len(QS) == 15, len(QS)
import importlib.util
class _w: pass
_w.E = E
assert sorted(_w.E) == list(range(1, 16)), sorted(_w.E)
for q in QS:
    e = _w.E[q['n']]
    q['kid'] = e['kid']; q['lab'] = e['lab']
    q['q'] = ('<div class="calc yes">CALCULATOR: YES. You may use the calculator on this question.</div>' if q['sec'] == C1 else '<div class="calc no">CALCULATOR: NO. Solve this one by hand, no calculator.</div>') + q['q']
    q['watch']['prob'] = ('<span class="calcs yes">calculator OK</span>' if q['sec'] == C1 else '<span class="calcs no">no calculator</span>') + q['watch']['prob']
    q['watch']['steps'] = [dict(say=a_, m=b_) for a_, b_ in e['steps']]
print('mock exam', len(QS), sum(1 for q in QS if q['sec'] == C1), 'calc,', sum(1 for q in QS if q['sec'] == C2), 'no calc')

s = open('checkup_src.html').read().replace('/*BASE*/', open('base.css').read())
TIMER = r'''<div id="timerbox" style="display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:10px 0 4px"><button class="btn" id="t1">Start Section 1 (50 min, calculator)</button><button class="btn" id="t2">Start Section 2 (40 min, no calculator)</button><b id="tclock" style="font-size:22px;font-variant-numeric:tabular-nums"></b></div>
<script>(function(){let end=0,iv=null;const c=document.getElementById('tclock');function go(min,label){end=Date.now()+min*60000;clearInterval(iv);iv=setInterval(()=>{const s=Math.max(0,Math.round((end-Date.now())/1000));c.textContent=label+': '+Math.floor(s/60)+':'+String(s%60).padStart(2,'0')+(s===0?'  TIME!':'');if(!s)clearInterval(iv);},500);}document.getElementById('t1').onclick=()=>go(50,'Section 1');document.getElementById('t2').onclick=()=>go(40,'Section 2');})();</script>'''
reps = [('<title>Trig Test Practice</title>', '<title>CLEP Precalculus: Fix My Weak Spots, Set 2 (new numbers)</title>'),
        ('<h1>Trig Test Practice</h1>', '<h1>Fix My Weak Spots, Set 2: Same 15 Questions, New Numbers</h1>'),
        ("const KEY='trig-test-practice-v1'", "const KEY='clep-weak15b-v1'"),
        ("let pick=null,hintOn=false,last=-1,refFor=-1;", "let pick=null,hintOn=false,last=-1,refFor=-1,lastW='';"),
        ("st={cur:0,ans:{}};save();last=-1;refFor=-1;render();", "st={cur:0,ans:{}};save();last=-1;refFor=-1;lastW='';render();")]
for a, b in reps:
    assert s.count(a) == 1, a[:70]
    s = s.replace(a, b)
s = re.sub(r'<p>54 test-style questions:.*?</p>', '<p><b>Set 2:</b> the same 15 questions as before, now with new numbers. Topics: Law of Cosines, odd and even functions, piecewise functions, quadratic inequalities, circles, exponential equations, ranges of sine and cosine, inverse functions, graph transformations, end behavior and log domains. Try them without looking at Set 1. <b>Every question has a story, a lab and a Watch me example on the left.</b> Answer, then lock. After you lock, the steps for YOUR question open.</p>', s, count=1, flags=re.S)
assert 'Fix My Weak Spots, Set 2' in s and "const KEY='clep-weak15b-v1'" in s

def fix(x):
    if isinstance(x, str):
        return re.sub(r'\\\((.*?)\\\)', lambda mm: '\\(' + mm.group(1).replace('<', ' \\lt ').replace('>', ' \\gt ') + '\\)', x, flags=re.S)
    if isinstance(x, list): return [fix(v) for v in x]
    if isinstance(x, dict): return {k: fix(v) for k, v in x.items()}
    return x
def big(t): return re.sub(r'(?<!d)\\frac', r'\\dfrac', t)
Q = [fix(q) for q in QS]
for q in Q:
    q['q'] = big(q['q']); q['o'] = [big(t) for t in q['o']]; q['watch']['prob'] = big(q['watch']['prob'])
    for st_ in q['watch']['steps']: st_['m'] = big(st_['m'])
NEWWATCH = r"""function watch(q){const W=q.watch,box=$('wm');box.innerHTML='';
  el('div','lbl g','Watch me',box);el('div','sub','1. Read the story. 2. Play with the lab. 3. Follow the example one step at a time.',box);
  if(q.kid)el('div','kid','<b>Think of it like this</b>'+q.kid,box);
  lab(box,q.lab);
  el('div','wprob','<span class="exl">Example</span>'+W.prob,box);
  const sw=el('div','',W.steps.map((t,i)=>`<div class="step${i>0?' hide':''}"><span class="sn">${i+1}</span><div><div class="say">${t.say}</div>${t.m?'<div class="sm">'+t.m+'</div>':''}</div></div>`).join(''),box);
  const an=el('div','wans','Answer: '+W.ans,box);an.style.display='none';
  const bb=el('div','btns','',box);const nb=el('button','btn main','Next step',bb),ab=el('button','btn','Show all steps',bb);
  let n=1;const rows=[...sw.querySelectorAll('.step')];const up=()=>{rows.forEach((r,i)=>r.classList.toggle('hide',i>=n));an.style.display=n>=rows.length?'':'none';nb.style.display=ab.style.display=n>=rows.length?'none':'';};
  nb.onclick=()=>{n++;up();};ab.onclick=()=>{n=rows.length;up();};up();
  el('div','key','<b class="t">Formula to remember</b>'+q.key,box);el('div','easy','<b>The easy way:</b> '+q.easy,box);
  math(box);}
"""
LABCSS = """.kid{background:var(--card);border:1.5px solid color-mix(in oklab,var(--ke) 45%,var(--card));border-left:5px solid var(--ke);border-radius:12px;padding:10px 14px;margin:6px 0 12px;font-size:15.5px;line-height:1.6}
.kid b:first-child{display:block;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--ke);margin-bottom:3px}
.labbox{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:10px 12px;margin:0 0 12px}
.ltip{font-size:14px;color:var(--muted);margin:2px 0 6px}
.labsvg{width:100%;max-width:420px;display:block;margin:4px auto;background:var(--paper);border-radius:10px}
.labsvg text{font-family:inherit}
.lread{font-size:14.5px;line-height:1.65;margin:6px 2px;min-height:1.6em}
.lrow{display:grid;grid-template-columns:minmax(110px,auto) 1fr 54px;gap:10px;align-items:center;margin:5px 0;font-size:14px}
.lrow input{width:100%;accent-color:var(--force)}.lrow .lv{text-align:right;font-variant-numeric:tabular-nums}
.mach{font-size:15px}.mrow{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin:8px 0}
.mlab{font-weight:800;min-width:120px;color:var(--force)}.mbox{border:2px solid var(--ink);border-radius:8px;padding:2px 10px;font-weight:800;background:var(--paper);font-variant-numeric:tabular-nums}
.mbox.in{border-color:var(--force);color:var(--force)}.marrow{color:var(--muted);font-size:13.5px}.marrow i{color:var(--ke);font-style:normal;font-weight:700}
.mnote{font-size:14px;color:var(--muted);margin-top:4px}
.exl{display:inline-block;background:var(--pos);color:#fff;border-radius:6px;padding:0 8px;font-size:12px;letter-spacing:.06em;text-transform:uppercase;margin-right:8px;vertical-align:2px}
.calc{display:block;font-size:15px;font-weight:800;letter-spacing:.02em;border-radius:10px;padding:8px 12px;margin:2px 0 10px;border:2px solid}
.calc.yes{color:var(--pos);background:color-mix(in oklab,var(--pos) 10%,var(--card));border-color:var(--pos)}
.calc.no{color:var(--neg);background:color-mix(in oklab,var(--neg) 9%,var(--card));border-color:var(--neg)}
.calcs{display:inline-block;font-size:12px;font-weight:800;border-radius:6px;padding:0 8px;margin-right:8px;vertical-align:2px;border:1.5px solid}
.calcs.yes{color:var(--pos);border-color:var(--pos)}.calcs.no{color:var(--neg);border-color:var(--neg)}
.say{font-size:15.5px;line-height:1.55}.sm{margin-top:4px;font-size:16.5px}
"""
i0 = s.index('function watch(q){'); i1 = s.index('function render(){')
s = s[:i0] + open('labs_clep.js').read() + '\n' + NEWWATCH + s[i1:]
assert s.count('</style>') == 1
s = s.replace('</style>', LABCSS + '</style>')
s = s.replace('/*Q*/', json.dumps(Q, ensure_ascii=False).replace('</', '<\\/'))
open('weak15b.html', 'w').write(s)
print('wrote weak15b.html', len(s))
