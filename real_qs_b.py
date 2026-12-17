"""Real-style CLEP Precalculus exam, Section 1 (calculator allowed), questions 13 to 25.
Every answer and every wrong choice is checked with numeric asserts. Imported by real_qs.py."""
from real_common import *

QS = []

# ---------- 13. relative maximum (calculator) ----------
f13 = lambda x: x ** 3 - 6 * x ** 2 + 9 * x + 1
xs = [i / 10000 for i in range(-10000, 20001)]
xm = max(xs, key=f13); ok(xm, 1, 1e-3); ok(f13(1), 5)
xn = min([i / 10000 for i in range(20000, 40001)], key=f13); ok(xn, 3, 1e-3); ok(f13(3), 1)
ok(f13(2), 3); ok(f13(4), 5); ok(f13(0), 1)
g13 = lambda x: x ** 3 - 3 * x + 2
ok(max([i / 1000 for i in range(-3000, 1)], key=g13), -1, 1e-3); ok(g13(-1), 4); ok(g13(1), 0)
QS.append(mc(1, 'REP', 'Calculator: relative maximum',
    'Use your calculator. The function ' + m('f(x)=x^3-6x^2+9x+1') + ' has a relative (local) maximum. At which point is it?',
    [m('(1,\\ 5)'), m('(3,\\ 1)'), m('(2,\\ 3)'), m('(4,\\ 5)'), m('(0,\\ 1)')],
    'Graph Y1 = X^3 − 6X^2 + 9X + 1. Use 2nd TRACE, maximum, around the top of the first hill.',
    'Picture a roller coaster track. A relative maximum is the top of a hill: higher than the track just before it and just after it. It does not have to be the highest point of the whole ride.',
    dict(type='graph', x=[-3, 3], y=[-2, 6], gx=1, gy=1, fns=[dict(f='x**3-3*x+2', c='--force')], trace=dict(v=-2, l='move x', s=0.01),
         read="'x = '+nf(x,2)+', y = '+nf(v[0],3)+(abs(x+1)<0.03?" + YES + "top of the hill: relative maximum</b>':abs(x-1)<0.03?' <b style=\"color:var(--neg)\">bottom of the valley: relative minimum</b>':'')",
         tip='Slide x to the top of the hill. That point is the relative maximum.'),
    'Find the relative maximum of ' + m('g(x)=x^3-3x+2') + '.',
    [('Type the function into Y1.', 'Y1 = ' + m('x^3-3x+2')),
     ('Graph it. You see a hill on the left and a valley on the right.', ''),
     ('2nd TRACE, maximum. Move left of the hill top, ENTER, right of it, ENTER, then ENTER again.', ''),
     ('Read the point.', m('x=-1') + ', ' + m('y=4'))],
    m('(-1,\\ 4)'),
    [('Graph Y1 and use 2nd TRACE, maximum on the first hill: ' + m('x=1') + ', ' + m('y=1-6+9+1=5'), 'Check by hand: f(0) = 1 and f(2) = 3, both lower than 5, so (1, 5) really is a hill top.'),
     ('Answer: ' + m('(1,\\ 5)'), '(3, 1) is the relative MINIMUM (the valley). (2, 3) is the middle point where the curve changes bend. (4, 5) has the same height but is on the way up, not a top. (0, 1) is just the y-intercept.')],
    'Relative maximum = top of a hill. Calculator: 2nd TRACE, maximum (or minimum for a valley). Give the point as (x, y).',
    'Look for the hill top on the graph and let the calculator find it exactly.', calc=True))

# ---------- 14. ladder, right triangle (calculator) ----------
D = pi / 180
r2(20 * sin(68 * D), 18.54); r2(20 * cos(68 * D), 7.49); r2(20 * tan(68 * D), 49.50); r2(20 / sin(68 * D), 21.57); r2(20 * sin(68), -17.96)
r2(15 * sin(60 * D), 12.99)
QS.append(mc(1, 'TRIG', 'Right triangle: ladder',
    'A 20-foot ladder leans against a wall. It makes a ' + m('68^\\circ') + ' angle with the ground. About how high up the wall does the top of the ladder reach?',
    [m(r'\approx18.54') + ' ft', m(r'\approx7.49') + ' ft', m(r'\approx49.50') + ' ft', m(r'\approx21.57') + ' ft', m(r'\approx-17.96') + ' ft'],
    'The ladder is the hypotenuse. The wall height is OPPOSITE the 68° angle. Opposite = hypotenuse × sin. Calculator in DEGREE mode.',
    'A ladder, the wall and the ground make a right triangle. The ladder is the long slanted side. The steeper the ladder (bigger angle), the higher it reaches.',
    dict(type='graph', x=[0, 90], y=[0, 16], gx=10, gy=2, fns=[dict(f='15*sin(x*PI/180)', c='--force')], trace=dict(v=30, l='angle (degrees)', s=1),
         read="'Angle '+nf(x,0)+'°: height = 15 × sin('+nf(x,0)+'°) = '+nf(v[0],2)+' ft'+(abs(x-60)<0.5?" + YES + "this is the example</b>':'')",
         tip='This ladder is 15 ft long. Slide the angle to 60° and read the height.'),
    'A 15-foot ladder makes a ' + m('60^\\circ') + ' angle with the ground. How high does it reach?',
    [('Draw it. The ladder is the hypotenuse, the height is opposite the 60° angle.', ''),
     ('Opposite and hypotenuse means sine.', m(r'\sin60^\circ=\frac{h}{15}')),
     ('Multiply both sides by 15. Calculator in DEGREE mode.', m(r'h=15\sin60^\circ')),
     ('Compute.', m(r'h\approx12.99') + ' ft')],
    m(r'\approx12.99') + ' ft',
    [(m(r'\sin68^\circ=\frac{h}{20}') + ', so ' + m(r'h=20\sin68^\circ'), 'SOH: sine = opposite ÷ hypotenuse. The height is opposite the ground angle.'),
     (m(r'h\approx20(0.9272)\approx18.54') + ' ft', '7.49 used cosine (that is the distance along the ground). 49.50 used tangent. 21.57 divided by sin instead of multiplying. −17.96 is RADIAN mode: a height can never be negative.')],
    'SOH CAH TOA. Ladder = hypotenuse. Height = hypotenuse × sin(ground angle). Ground distance = hypotenuse × cos(ground angle). Degrees in, DEGREE mode.',
    'Height goes with sine, ground goes with cosine.', calc=True))

# ---------- 15. law of cosines (calculator) ----------
c15 = sqrt(49 + 100 - 2 * 7 * 10 * cos(50 * D)); r2(c15, 7.68)
r2(sqrt(149 - 70 * cos(50 * D)), 10.20); r2(sqrt(149 - 140 * cos(50)), 3.73); r2(sqrt(149 + 140 * cos(50 * D)), 15.46); r2(sqrt(149), 12.21)
c15w = sqrt(36 + 81 - 108 * cos(40 * D)); r2(c15w, 5.85)
QS.append(mc(1, 'TRIG', 'Law of cosines',
    'Two sides of a triangle are 7 cm and 10 cm, and the angle between them is ' + m('50^\\circ') + '. About how long is the third side?',
    [m(r'\approx7.68') + ' cm', m(r'\approx10.20') + ' cm', m(r'\approx3.73') + ' cm', m(r'\approx15.46') + ' cm', m(r'\approx12.21') + ' cm'],
    'Two sides and the angle BETWEEN them: law of cosines. c² = a² + b² − 2ab cos C. DEGREE mode.',
    'Two sticks are joined by a hinge. Open the hinge to 50° and the gap between the free ends is the third side. Open it wider and the gap grows. The law of cosines measures that gap.',
    dict(type='tri', mode='sss', v=dict(a=6, b=9, c=5.85), sl=[dict(n='c', l='side c', min=3, max=14, s=0.01)],
         tip='Sides a = 6 and b = 9 meet at angle C. Move side c until angle C reads 40°. Then c is the answer to the example.'),
    'Two sides are 6 and 9, and the angle between them is ' + m('40^\\circ') + '. Find the third side.',
    [('Write the law of cosines.', m(r'c^2=a^2+b^2-2ab\cos C')),
     ('Put in the numbers.', m(r'c^2=6^2+9^2-2(6)(9)\cos40^\circ')),
     ('Compute in DEGREE mode.', m(r'c^2=117-108(0.766)\approx34.27')),
     ('Take the square root.', m(r'c\approx5.85'))],
    m(r'c\approx5.85'),
    [(m(r'c^2=7^2+10^2-2(7)(10)\cos50^\circ=149-140(0.6428)\approx59.01'), 'The angle between the two known sides goes in the cosine.'),
     (m(r'c=\sqrt{59.01}\approx7.68') + ' cm', '10.20 forgot the 2 in 2ab. 3.73 is RADIAN mode. 15.46 used + instead of −. 12.21 is the Pythagorean theorem, which only works for a 90° angle.')],
    'Law of cosines: ' + m(r'c^2=a^2+b^2-2ab\cos C') + ', where C is the angle between sides a and b. Use it for SAS (two sides and the angle between) or SSS.',
    'If C were 90°, cos C = 0 and you get the Pythagorean theorem back. The −2ab cos C part fixes it for other angles.', calc=True))

# ---------- 16. log domain ----------
q16 = lambda x: x * x - 4 * x - 5
assert q16(-2) > 0 and q16(0) < 0 and q16(6) > 0 and q16(-1) == 0 and q16(5) == 0 and q16(-1.0001) > 0 and q16(5.0001) > 0 and q16(4.9) < 0
w16 = lambda x: x * x - x - 6
assert w16(-2) == 0 and w16(3) == 0 and w16(-3) > 0 and w16(0) < 0 and w16(4) > 0
QS.append(mc(1, 'ALG', 'Domain of a log function',
    'What is the domain of ' + m(r'f(x)=\ln(x^2-4x-5)') + '?',
    [m(r'x\lt-1') + ' or ' + m(r'x\gt5'), m(r'-1\lt x\lt5'), m(r'x\le-1') + ' or ' + m(r'x\ge5'), m(r'x\gt5') + ' only', 'all real numbers except ' + m('x=-1') + ' and ' + m('x=5')],
    'The inside of ln must be MORE than 0. Factor: x² − 4x − 5 = (x − 5)(x + 1). Where is it positive?',
    'A log is a picky eater: it only eats positive numbers. Not zero, not negatives. So you find every x that makes the inside positive.',
    dict(type='graph', x=[-5, 6], y=[-8, 10], gx=1, gy=2, fns=[dict(f='x*x-x-6', c='--force', l='x² − x − 6', lx=4.6)], shade=dict(f='x*x-x-6>0', c='--pos'), trace=dict(v=0, l='move x', s=0.05),
         read="'x = '+nf(x,2)+': inside = '+nf(v[0],2)+(v[0]>0?" + YES + "positive: ln works</b>':' <b style=\"color:var(--neg)\">0 or negative: ln is undefined</b>')",
         tip='Green on the x-axis is where the inside is positive. Those x values are the domain.'),
    'Find the domain of ' + m(r'g(x)=\ln(x^2-x-6)') + '.',
    [('Rule: the inside must be more than 0.', m(r'x^2-x-6\gt0')),
     ('Factor.', m(r'(x-3)(x+2)\gt0')),
     ('Zeros are −2 and 3. The parabola opens up, so it is positive OUTSIDE the zeros.', ''),
     ('Leave out the zeros themselves (ln 0 is undefined).', m(r'x\lt-2') + ' or ' + m(r'x\gt3'))],
    m(r'x\lt-2') + ' or ' + m(r'x\gt3'),
    [(m(r'x^2-4x-5\gt0') + ', so ' + m(r'(x-5)(x+1)\gt0') + '. Zeros: −1 and 5.', 'Test x = 0: 0 − 0 − 5 = −5, negative, so the middle is OUT. Test x = 6: 7, positive.'),
     ('Positive outside the zeros: ' + m(r'x\lt-1') + ' or ' + m(r'x\gt5'), '−1 < x < 5 is where the inside is NEGATIVE. ≤ and ≥ include the zeros, but ln(0) is undefined. "x > 5 only" forgot the left side. "All reals except −1 and 5" only removed the zeros and kept the negative middle.')],
    K_DOM, E_DOM))

# ---------- 17. log equation, numeric entry ----------
for x in (9, -1): ok(x * (x - 8), 9)
ok(log(9, 3) + log(1, 3), 2)
assert -1 <= 0  # x = -1 makes log_3(x) undefined
for x in (4, -1): ok(x * (x - 3), 4)
ok(log2(4) + log2(1), 2)
QS.append(ne(1, 'ALG', 'Log equation',
    'Solve ' + m(r'\log_3 x+\log_3(x-8)=2') + '. Enter the value of x.',
    9, 0.001, '9',
    'Adding logs: multiply the insides. Then log₃(stuff) = 2 means stuff = 3². Throw out any answer that makes a log input 0 or negative.',
    'A log asks: "what power?" log₃(stuff) = 2 says "3 to the power 2 gives the stuff". So the stuff must be 9. After that it is just a quadratic, but you must check your answers because logs only take positive inputs.',
    dict(type='graph', x=[0, 8], y=[-4, 5], gx=1, gy=1, fns=[dict(f='log2(x)+log2(x-3)', c='--force', l='log₂x + log₂(x − 3)', lx=6.5), dict(f='2', c='--ke', l='y = 2', lx=1.2)], trace=dict(v=5, l='move x', s=0.01),
         read="'x = '+nf(x,2)+': left side = '+(isFinite(v[0])?nf(v[0],3):'undefined (log of a number that is not positive)')+(abs(x-4)<0.02?" + YES + "equals 2 here: x = 4</b>':'')",
         tip='The curve only exists for x > 3. It meets y = 2 only once, at x = 4. The other quadratic answer, x = −1, is not on the graph.'),
    'Solve ' + m(r'\log_2x+\log_2(x-3)=2') + '.',
    [('Combine the logs: adding means multiply the insides.', m(r'\log_2\big(x(x-3)\big)=2')),
     ('Rewrite as a power.', m('x(x-3)=2^2=4')),
     ('Make it equal 0 and factor.', m('x^2-3x-4=0') + ', ' + m('(x-4)(x+1)=0')),
     ('Check: x = −1 gives log₂(−1), undefined. Throw it out.', m('x=4'))],
    m('x=4'),
    [(m(r'\log_3\big(x(x-8)\big)=2') + ', so ' + m('x(x-8)=3^2=9'), 'Adding logs with the same base = log of the product.'),
     (m('x^2-8x-9=0') + ', ' + m('(x-9)(x+1)=0') + ', so ' + m('x=9') + ' or ' + m('x=-1'), 'Two numbers that multiply to −9 and add to −8: −9 and 1.'),
     ('Check: ' + m('x=-1') + ' makes ' + m(r'\log_3(-1)') + ' undefined, so throw it out. Answer: ' + m('x=9'), 'Common slips: typing −1 (not checking), or 17 (writing x + x − 8 = 9 instead of multiplying), or 10 (using 2 · 3 = 6 instead of 3² = 9: x² − 8x − 6 = 0 does not even factor).')],
    K_LOGQ, E_LOGQ))

# ---------- 18. (sin t + cos t)^2 identity ----------
s18 = 1.3 ** 2 - 1; ok(s18, 0.69)
ok(2 * 1.3, 2.6); ok(1.3 - 1, 0.3); ok(1.3 ** 2, 1.69); ok(1.3 ** 2 / 2, 0.845)
t18 = bis(lambda t: sin(t) + cos(t) - 1.3, 0, pi / 4); ok(sin(2 * t18), 0.69, 1e-9)
t18w = bis(lambda t: sin(t) - cos(t) - 0.6, 0, pi / 2); ok(sin(2 * t18w), 0.64, 1e-9)
QS.append(mc(1, 'TRIG', 'Identity: (sin t + cos t)²',
    'If ' + m(r'\sin t+\cos t=1.3') + ', what is the value of ' + m(r'\sin 2t') + '?',
    [m('0.69'), m('2.6'), m('0.3'), m('1.69'), m('0.845')],
    'Square both sides. (sin t + cos t)² = sin²t + cos²t + 2 sin t cos t = 1 + sin 2t.',
    'Squaring a sum makes three pieces: sin², cos², and a middle piece. The first two always add to 1, like two halves of a pizza. The middle piece, 2 sin t cos t, has a short name: sin 2t.',
    dict(type='graph', x=[0, 6.3], y=[-0.5, 2.5], gx=1, gy=0.5, fns=[dict(f='(sin(x)+cos(x))**2', c='--force', w=5, o=0.5, l='(sin t + cos t)²', lx=0.9), dict(f='1+sin(2*x)', c='--ke', dash='6 4', l='1 + sin 2t', lx=3.9)], trace=dict(v=0.5, l='move t', s=0.01),
         read="'t = '+nf(x,2)+': (sin t + cos t)² = '+nf(v[0],3)+' and 1 + sin 2t = '+nf(v[1],3)+'. Always the same!'",
         tip='The two curves sit exactly on top of each other for every t. That is the identity.'),
    'If ' + m(r'\sin t-\cos t=0.6') + ', find ' + m(r'\sin 2t') + '.',
    [('Square both sides.', m(r'(\sin t-\cos t)^2=0.36')),
     ('Expand. The middle piece has a minus sign.', m(r'\sin^2t+\cos^2t-2\sin t\cos t=0.36')),
     ('Replace sin² + cos² with 1 and 2 sin t cos t with sin 2t.', m(r'1-\sin2t=0.36')),
     ('Solve.', m(r'\sin2t=0.64'))],
    m(r'\sin 2t=0.64'),
    [('Square: ' + m(r'(\sin t+\cos t)^2=1.3^2=1.69'), 'Square the WHOLE left side and the whole right side.'),
     (m(r'1+\sin2t=1.69') + ', so ' + m(r'\sin2t=0.69'), '2.6 doubled 1.3 instead of squaring. 0.3 subtracted 1 without squaring. 1.69 forgot to subtract the 1 from sin² + cos². 0.845 halved 1.69 as if 2 sin t cos t were sin 2t ÷ 2.')],
    K_ID, E_ID))

# ---------- 19. parabola mirror point ----------
f19 = lambda x: 2 * x * x - 12 * x + 11
ok(f19(1), 1); ok(f19(5), 1); ok(-(-12) / (2 * 2), 3)
for (x, y) in [(-7, 1), (11, 1), (-1, 1), (1, -1)]: assert f19(x) != y, (x, y)
ok(2 * -3 - 1, -7); ok(2 * 6 - 1, 11)  # mirror of x = 1 across x = -3 and x = 6
w19 = lambda x: x * x + 4 * x - 1
ok(w19(1), 4); ok(w19(-5), 4); ok(-4 / 2, -2)
QS.append(mc(1, 'REP', 'Parabola: axis of symmetry',
    'The point ' + m('(1,\\ 1)') + ' is on the graph of ' + m('y=2x^2-12x+11') + '. Which other point must also be on the graph?',
    [m('(5,\\ 1)'), m('(-7,\\ 1)'), m('(11,\\ 1)'), m('(-1,\\ 1)'), m('(1,\\ -1)')],
    'Axis of symmetry: x = −b ÷ (2a) = 12 ÷ 4 = 3. The point (1, 1) is 2 left of the axis. Its mirror twin is 2 right of it.',
    'Fold a paper parabola along its axis. Every point lands on a twin point on the other side, at the SAME height. So you only need the fold line and the distance to it.',
    dict(type='graph', x=[-7, 3], y=[-6, 8], gx=1, gy=1, fns=[dict(f='x*x+4*x-1', c='--force')], vl=[dict(x=-2, l='axis x = −2', c='--ke')], pts=[dict(x=1, y=4, l='(1, 4)', c='--ink'), dict(x=-5, y=4, l='(−5, 4)', c='--pos')], trace=dict(v=1, l='move x', s=0.05),
         read="'x = '+nf(x,2)+', y = '+nf(v[0],2)+'. Distance to the axis: '+nf(abs(x+2),2)+'. Its twin: x = '+nf(-4-x,2)+', same y.'",
         tip='Slide x. The twin point is always the same distance on the other side of the dashed axis.'),
    'The point ' + m('(1,\\ 4)') + ' is on ' + m('y=x^2+4x-1') + '. Find another point at the same height.',
    [('Axis of symmetry.', m(r'x=-\frac{b}{2a}=-\frac{4}{2}=-2')),
     ('Distance from the point to the axis.', m('1-(-2)=3')),
     ('Jump the same distance to the other side.', m('-2-3=-5')),
     ('Same height.', m('(-5,\\ 4)') + '. Check: 25 − 20 − 1 = 4.')],
    m('(-5,\\ 4)'),
    [('Axis: ' + m(r'x=-\frac{-12}{2(2)}=3') + '. The point x = 1 is 2 to the left of it.', 'In ' + m('y=ax^2+bx+c') + ', a = 2 and b = −12. Watch the minus signs.'),
     ('Twin: ' + m('3+2=5') + ', same height: ' + m('(5,\\ 1)') + '. Check: 50 − 60 + 11 = 1.', '(−7, 1) used the axis x = −3 (lost the minus in −b). (11, 1) used x = 6 (forgot the 2 in 2a). (−1, 1) mirrored across the y-axis. (1, −1) mirrored across the x-axis. None of those satisfy the equation.')],
    K_PAR + ' Axis: ' + m(r'x=-\frac{b}{2a}') + '.', E_PAR))

# ---------- 20. depreciation, numeric entry (calculator) ----------
v20 = lambda n: 24000 * 0.85 ** n
assert v20(5) >= 10000 and v20(6) < 10000
ok(round(v20(5)), 10649); ok(round(v20(6)), 9052)
r2(log(10000 / 24000) / log(0.85), 5.39)
ok(24000 * 0.15, 3600); assert 24000 - 3600 * 4 < 10000 <= 24000 - 3600 * 3
w20 = lambda n: 18000 * 0.8 ** n
assert w20(3) >= 8000 and w20(4) < 8000; ok(w20(3), 9216); ok(w20(4), 7372.8)
QS.append(ne(1, 'MOD', 'Exponential decay: depreciation',
    'A car is worth $24,000. Its value drops by 15% every year. After how many whole years is the car first worth LESS than $10,000? Enter a whole number.',
    6, 0.001, '6',
    'Losing 15% means keeping 85%: value = 24000(0.85)ⁿ. Use the table on your calculator, or solve with logs and round UP.',
    'Each birthday the car keeps 85 cents of every dollar it was worth. It loses a smaller amount each year because 15% of a smaller number is smaller. Count the years until it dips under the line.',
    dict(type='grow', start=18000, mult=0.8, ml='0.8', nmax=6, word='years', pre='$', unit='$', d=0, read='Find the FIRST bar that is below $8,000.',
         tip='This car starts at $18,000 and keeps 80% each year. Add years one at a time.'),
    'A car worth $18,000 loses 20% of its value each year. After how many whole years is it first worth less than $8,000?',
    [('Losing 20% means keeping 80%.', m('V=18000(0.8)^n')),
     ('Try n = 3.', m('18000(0.8)^3=9216') + ', still more than 8,000'),
     ('Try n = 4.', m('18000(0.8)^4\\approx7373') + ', less than 8,000'),
     ('So the first whole year is 4.', 'Logs give ' + m(r'n=\frac{\ln(8000/18000)}{\ln0.8}\approx3.63') + ', round UP to 4.')],
    '4 years',
    [(m('24000(0.85)^n\\lt10000') + ', so ' + m(r'n\gt\frac{\ln(10000/24000)}{\ln0.85}\approx5.39'), 'Dividing by ln 0.85 (a negative number) flips the inequality sign.'),
     ('Check: ' + m(r'24000(0.85)^5\approx10{,}649') + ' (not yet) and ' + m(r'24000(0.85)^6\approx9{,}052') + ' (below). Answer: ' + m('6'), '5 rounded 5.39 down, but after 5 years it is still above $10,000. 4 treats it as linear (losing $3,600 every year). Using 0.15 instead of 0.85 makes the car worthless right away.')],
    'Decay by r percent: ' + m('V=V_0(1-r)^n') + '. "First year below" means round UP the log answer, then check the two whole years around it.',
    'Use the calculator table: Y1 = 24000(0.85)^X and scroll until it drops below the target.', calc=True))

# ---------- 21. composition (calculator) ----------
f21 = lambda x: sqrt(x + 5); g21 = lambda x: x * x - 1
ok(g21(3), 8); r2(f21(g21(3)), 3.61)
ok(g21(f21(3)), 7); r2(sqrt(g21(3)), 2.83); r2(f21(3) * g21(3), 22.63); r2(f21(3) + g21(3), 10.83)
fw = lambda x: sqrt(2 * x + 1); gw = lambda x: x * x + 3
ok(gw(2), 7); r2(fw(gw(2)), 3.87)
QS.append(mc(1, 'FUN', 'Composition of functions',
    'Let ' + m(r'f(x)=\sqrt{x+5}') + ' and ' + m('g(x)=x^2-1') + '. What is ' + m('f(g(3))') + ', to the nearest hundredth?',
    [m(r'\approx3.61'), m('7'), m(r'\approx2.83'), m(r'\approx22.63'), m(r'\approx10.83')],
    'Work from the inside out. First g(3), then put that number into f.',
    'Two machines in a row. The first machine (g) squares your number and takes away 1. Whatever comes out goes straight into the second machine (f), which adds 5 and takes the square root.',
    dict(type='machine', x=[-4, 4, 1, 2], rows=[dict(l='g first', ops=[dict(l='square', f='x*x'), dict(l='+ 3', f='x+3')]), dict(l='then f', frm=0, ops=[dict(l='× 2', f='x*2'), dict(l='+ 1', f='x+1'), dict(l='√', f='sqrt(x)')])],
         tip='Set the input to 2. The output of g feeds into f.'),
    'Let ' + m(r'f(x)=\sqrt{2x+1}') + ' and ' + m('g(x)=x^2+3') + '. Find ' + m('f(g(2))') + '.',
    [('Inside first: g(2).', m('g(2)=2^2+3=7')),
     ('Now put 7 into f.', m(r'f(7)=\sqrt{2(7)+1}=\sqrt{15}')),
     ('Calculator.', m(r'\sqrt{15}\approx3.87'))],
    m(r'\approx3.87'),
    [('Inside first: ' + m('g(3)=3^2-1=8'), 'f(g(3)) means g goes first.'),
     (m(r'f(8)=\sqrt{8+5}=\sqrt{13}\approx3.61'), '7 is g(f(3)), the wrong order. 2.83 is √8, it forgot the + 5. 22.63 multiplied f(3) by g(3). 10.83 added f(3) and g(3).')],
    K_FUN, E_FUN, calc=True))

# ---------- 22. angle of elevation (calculator) ----------
a22 = degrees(atan(45 / 30)); r1(a22, 56.3)
r1(degrees(atan(30 / 45)), 33.7); r2(atan(45 / 30), 0.98); r1(degrees(asin(30 / 45)), 41.8); r1(degrees(acos(30 / 45)), 48.2)
r2(degrees(atan(12 / 20)), 30.96)
QS.append(mc(1, 'TRIG', 'Angle of elevation',
    'A building is 45 m tall. You stand on level ground 30 m from its base. What is the angle of elevation from the ground where you stand to the top of the building?',
    [m(r'\approx56.3^\circ'), m(r'\approx33.7^\circ'), m(r'\approx0.98^\circ'), m(r'\approx41.8^\circ'), m(r'\approx48.2^\circ')],
    'Height is OPPOSITE the angle, the 30 m is ADJACENT. Opposite and adjacent means tangent: angle = tan⁻¹(45/30). DEGREE mode.',
    'You lie on the ground and look up at the roof. How far you tip your head back is the angle of elevation. A taller building, or standing closer, means a bigger angle.',
    dict(type='graph', x=[0, 40], y=[0, 70], gx=5, gy=10, fns=[dict(f='atan(x/20)*180/PI', c='--force')], trace=dict(v=6, l='height (m)', s=0.1),
         read="'Height '+nf(x,1)+' m, 20 m away: angle = tan⁻¹('+nf(x,1)+' ÷ 20) = '+nf(v[0],2)+'°'+(abs(x-12)<0.1?" + YES + "this is the example</b>':'')",
         tip='You stand 20 m away. Slide the height to 12 m and read the angle.'),
    'A tree is 12 m tall. You stand 20 m from it. Find the angle of elevation to its top.',
    [('Draw the right triangle. Tree = opposite, ground = adjacent.', ''),
     ('Opposite and adjacent means tangent.', m(r'\tan\theta=\frac{12}{20}=0.6')),
     ('Undo tan with tan⁻¹. DEGREE mode.', m(r'\theta=\tan^{-1}(0.6)')),
     ('Compute.', m(r'\theta\approx30.96^\circ'))],
    m(r'\approx30.96^\circ'),
    [(m(r'\tan\theta=\frac{45}{30}=1.5') + ', so ' + m(r'\theta=\tan^{-1}(1.5)'), 'TOA: tangent = opposite ÷ adjacent. The building is opposite the angle at your feet.'),
     (m(r'\theta\approx56.3^\circ'), '33.7° flipped the fraction (30 ÷ 45). 0.98 is the answer in RADIANS. 41.8° and 48.2° used sin⁻¹ or cos⁻¹ of 30 ÷ 45, treating 45 as the hypotenuse, but the slanted side is longer than 45.')],
    'Finding an ANGLE: use the inverse key (sin⁻¹, cos⁻¹, tan⁻¹). Height and ground distance: ' + m(r'\theta=\tan^{-1}\left(\frac{\text{height}}{\text{distance}}\right)') + '.',
    'Tall over far, then tan⁻¹. Check: if height is bigger than distance, the angle is more than 45°.', calc=True))

# ---------- 23. transformation of a point ----------
T23 = lambda x, y: (x - 1, -2 * y + 3)
assert T23(2, 5) == (1, -7)
assert (2 + 1, -2 * 5 + 3) == (3, -7); assert 2 * 5 + 3 == 13; assert -2 * (5 + 3) == -16
Tw = lambda x, y: (x + 2, 3 * y + 1); assert Tw(4, -2) == (6, -5)
QS.append(mc(1, 'REP', 'Transformations of a graph',
    'The point ' + m('(2,\\ 5)') + ' is on the graph of ' + m('y=f(x)') + '. Which point must be on the graph of ' + m('y=-2f(x+1)+3') + '?',
    [m('(1,\\ -7)'), m('(3,\\ -7)'), m('(1,\\ 13)'), m('(1,\\ -16)'), m('(3,\\ 13)')],
    'Inside (x + 1): do the OPPOSITE to x, so move LEFT 1. Outside: do exactly what you see to y, multiply by −2 first, then add 3.',
    'The inside of the parentheses is a mirror world: + 1 moves the point left, not right. The outside is the real world: × −2 then + 3 happens to the height in normal order.',
    dict(type='graph', x=[-4, 8], y=[-8, 10], gx=1, gy=2, params=[dict(n='a', l='stretch a', min=-3, max=3, s=1, v=1), dict(n='h', l='shift h', min=-3, max=3, s=1, v=0), dict(n='k', l='lift k', min=-4, max=4, s=1, v=0)],
         fns=[dict(f='(x-2)**2', c='--muted', dash='6 4'), dict(f='p.a*(x-p.h-2)**2+p.k', c='--force')], pts=[dict(x=4, y=4, l='(4, 4)', c='--muted'), dict(x='4+p.h', y='4*p.a+p.k', l='moved point', c='--ke')],
         read="'y = '+nf(p.a,0)+'·f(x − ('+nf(p.h,0)+')) + '+nf(p.k,0)+'. The point (4, 4) moves to ('+nf(4+p.h,0)+', '+nf(4*p.a+p.k,0)+').'",
         tip='Grey is f. Set a = 3, h = 2, k = 1 and watch the point (4, 4) jump to (6, 13). x changes by h, y is multiplied by a then k is added.'),
    'The point ' + m('(4,\\ -2)') + ' is on ' + m('y=f(x)') + '. Find the matching point on ' + m('y=3f(x-2)+1') + '.',
    [('Inside: x − 2 means move RIGHT 2.', m('x:\\ 4+2=6')),
     ('Outside: multiply the height by 3.', m('y:\\ 3(-2)=-6')),
     ('Then add 1.', m('-6+1=-5')),
     ('Put them together.', m('(6,\\ -5)'))],
    m('(6,\\ -5)'),
    [('x: inside is x + 1, so move LEFT 1: ' + m('2-1=1'), 'f(x + 1) at x = 1 is f(2), the old point. That is why it goes left.'),
     ('y: ' + m('-2(5)+3=-7') + '. Point: ' + m('(1,\\ -7)'), '(3, −7) moved right instead of left. (1, 13) lost the minus in −2. (1, −16) added 3 before multiplying. (3, 13) made both mistakes.')],
    K_SH, E_SH))

# ---------- 24. ellipse foci ----------
c24 = sqrt(25 - 9); ok(c24, 4)
assert sqrt(25) == 5 and sqrt(9) == 3; r2(sqrt(25 + 9), 5.83); ok(sqrt(34) ** 2, 34)
ok(sqrt(169 - 25), 12)
QS.append(mc(1, 'GEO', 'Ellipse: foci',
    'Where are the foci of the ellipse ' + m(r'\frac{x^2}{25}+\frac{y^2}{9}=1') + '?',
    [m(r'(\pm4,\ 0)'), m(r'(\pm5,\ 0)'), m(r'(\pm3,\ 0)'), m(r'(0,\ \pm4)'), m(r'(\pm\sqrt{34},\ 0)')],
    'For an ellipse, c² = a² − b² with a² the BIGGER number. The bigger number is under x², so the foci are on the x-axis.',
    'An ellipse is a stretched circle. The two foci are two special pins inside it on the long direction. If you tie a string to both pins and pull a pencil around, you draw the ellipse.',
    dict(type='graph', x=[-14, 14], y=[-8, 8], gx=2, gy=2, params=[dict(n='a', l='a (half the long way)', min=6, max=13, s=1, v=13), dict(n='b', l='b (half the short way)', min=1, max=5, s=1, v=5)],
         fns=[dict(f='p.b*sqrt(1-x*x/(p.a*p.a))', c='--force'), dict(f='-p.b*sqrt(1-x*x/(p.a*p.a))', c='--force')],
         pts=[dict(x='sqrt(p.a*p.a-p.b*p.b)', y=0, l='focus', c='--ke'), dict(x='-sqrt(p.a*p.a-p.b*p.b)', y=0, c='--ke')],
         read="'a = '+nf(p.a,0)+', b = '+nf(p.b,0)+'. c = √(a² − b²) = √('+nf(p.a*p.a,0)+' − '+nf(p.b*p.b,0)+') = '+nf(sqrt(p.a*p.a-p.b*p.b),2)+'. Foci at (±'+nf(sqrt(p.a*p.a-p.b*p.b),2)+', 0).'",
         tip='Make the ellipse rounder (b closer to a) and the foci move toward the center.'),
    'Find the foci of ' + m(r'\frac{x^2}{169}+\frac{y^2}{25}=1') + '.',
    [('The bigger number, 169, is under x². The long direction is the x-axis.', m('a^2=169,\\ b^2=25')),
     ('Ellipse rule: subtract.', m('c^2=a^2-b^2=169-25=144')),
     ('Square root.', m('c=12')),
     ('Foci on the x-axis.', m(r'(\pm12,\ 0)'))],
    m(r'(\pm12,\ 0)'),
    [(m('a^2=25,\\ b^2=9') + ', so ' + m('c^2=25-9=16') + ', ' + m('c=4'), 'Ellipse: SUBTRACT. (Hyperbola is the one that adds.)'),
     ('25 is under x², so the foci are on the x-axis: ' + m(r'(\pm4,\ 0)'), '(±5, 0) are the vertices (ends of the long axis). (±3, 0) used b. (0, ±4) put the foci on the wrong axis. (±√34, 0) added like a hyperbola.')],
    'Ellipse ' + m(r'\frac{x^2}{a^2}+\frac{y^2}{b^2}=1') + ' with a > b: vertices ' + m(r'(\pm a,0)') + ', foci ' + m(r'(\pm c,0)') + ', ' + m('c^2=a^2-b^2') + '. Hyperbola: ' + m('c^2=a^2+b^2') + '.',
    'The foci are always INSIDE the ellipse, so c must be smaller than a.'))

# ---------- 25. doubling time, compound interest (calculator) ----------
t25 = log(2) / (4 * log(1.01)); r1(t25, 17.4); ok(3000 * 1.01 ** (4 * t25), 6000, 1e-6)
r1(log(2) / log(1.04), 17.7); r1(log(2) / (4 * log(1.04)), 4.4); ok(1 / 0.04, 25); r1(log(2) / 0.04, 17.3)
tw = log(2) / (12 * log(1.005)); r2(tw, 11.58)
QS.append(mc(1, 'MOD', 'Compound interest: doubling time',
    '$3,000 is invested at 4% per year, compounded quarterly. About how many years will it take for the money to double?',
    [m(r'\approx17.4') + ' years', m(r'\approx17.7') + ' years', m(r'\approx4.4') + ' years', '25 years', m(r'\approx17.3') + ' years'],
    'Quarterly: 4 times a year at 4% ÷ 4 = 1% each time. Solve 3000(1.01)^(4t) = 6000. Or graph both sides and intersect.',
    'Your money gets a tiny raise 4 times a year, and each raise is on the money you already have, raises included. Doubling means it grows to 2 times the start, no matter how much you started with.',
    dict(type='graph', x=[0, 15], y=[0, 5000], gx=1, gy=500, fns=[dict(f='2000*(1+0.06/12)**(12*x)', c='--force', l='2000(1.005)¹²ᵗ', lx=4)], hl=[dict(y='4000', l='double: $4,000', c='--ke')], trace=dict(v=5, l='years t', s=0.01),
         read="'t = '+nf(x,2)+' years: $'+nf(v[0],2)+(v[0]>=4000?" + YES + "doubled</b>':'')",
         tip='This is $2,000 at 6% compounded monthly. Slide t until the money first reaches the $4,000 line.'),
    '$2,000 at 6% compounded monthly. How long until it doubles?',
    [('Monthly: 12 times a year, each time 6% ÷ 12 = 0.5%.', m(r'A=2000\left(1+\frac{0.06}{12}\right)^{12t}')),
     ('Doubling: set A = 4000 and divide by 2000.', m('(1.005)^{12t}=2')),
     ('Take ln of both sides.', m(r'12t\ln1.005=\ln2')),
     ('Solve.', m(r't=\frac{\ln2}{12\ln1.005}\approx11.58') + ' years')],
    m(r'\approx11.58') + ' years',
    [(m(r'3000(1.01)^{4t}=6000') + ', so ' + m('(1.01)^{4t}=2') + ' and ' + m(r't=\frac{\ln2}{4\ln1.01}'), 'The $3,000 cancels: doubling time does not depend on the starting amount.'),
     (m(r't\approx17.4') + ' years', '17.7 compounds once a year. 4.4 used 4% every quarter (forgot to divide the rate by 4). 25 is simple interest (4% of the start each year). 17.3 is continuous compounding (ln 2 ÷ 0.04).')],
    'Compound interest: ' + m(r'A=P\left(1+\frac{r}{n}\right)^{nt}') + '. Continuous: ' + m('A=Pe^{rt}') + '. To find t, take ln of both sides, or graph Y1 = A(t), Y2 = target and intersect.',
    'Divide by P first. Then logs bring the exponent down.', calc=True))

assert len(QS) == 13, len(QS)
for q in QS:
    assert q['sec'] == 1
    import json
    s = json.dumps(q, ensure_ascii=False)
    assert '\u2014' not in s, q['topic']

if __name__ == '__main__':
    for i, q in enumerate(QS, 13):
        print(i, q['area'], 'calc' if q['calc'] else 'no-calc', q['topic'], '|', q.get('opts', [None])[0] if 'opts' in q else 'NE ' + q['show'])
